"""Embed chunks and upsert into Qdrant.

Uses BAAI/bge-small-en-v1.5 (384-dim) on CPU via sentence-transformers.
Uploads to the ``enlightcloud_docs`` Qdrant collection.
"""

from __future__ import annotations

import logging
from dataclasses import asdict
from typing import Optional

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)
from sentence_transformers import SentenceTransformer

from ingestion.chunk import Chunk

logger = logging.getLogger(__name__)

VECTOR_DIM = 384
BATCH_SIZE = 64


def get_embedder(model_name: str = "BAAI/bge-small-en-v1.5", device: str = "cpu") -> SentenceTransformer:
    """Load and return the sentence-transformer embedding model."""
    logger.info("Loading embedding model: %s on %s", model_name, device)
    return SentenceTransformer(model_name, device=device)


def get_qdrant_client(host: str = "localhost", port: int = 6333) -> QdrantClient:
    """Create and return a Qdrant client."""
    return QdrantClient(host=host, port=port)


def ensure_collection(
    client: QdrantClient,
    collection_name: str = "enlightcloud_docs",
    vector_dim: int = VECTOR_DIM,
) -> None:
    """Create the Qdrant collection if it does not already exist."""
    existing = [c.name for c in client.get_collections().collections]
    if collection_name not in existing:
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(size=vector_dim, distance=Distance.COSINE),
        )
        logger.info("Created Qdrant collection: %s", collection_name)
    else:
        logger.info("Qdrant collection already exists: %s", collection_name)


def embed_and_upsert(
    chunks: list[Chunk],
    embedder: SentenceTransformer,
    client: QdrantClient,
    collection_name: str = "enlightcloud_docs",
    batch_size: int = BATCH_SIZE,
) -> int:
    """Embed all *chunks* and upsert into Qdrant.

    Returns the number of vectors upserted.
    """
    if not chunks:
        return 0

    total = 0
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i : i + batch_size]
        texts = [c.text for c in batch]
        vectors = embedder.encode(texts, show_progress_bar=False, normalize_embeddings=True)

        points = [
            PointStruct(
                id=chunk.chunk_id,
                vector=vec.tolist(),
                payload={
                    "chunk_id": chunk.chunk_id,
                    "source_url": chunk.source_url,
                    "title": chunk.title,
                    "section": chunk.section,
                    "breadcrumbs": chunk.breadcrumbs,
                    "heading_path": chunk.heading_path,
                    "word_count": chunk.word_count,
                    "char_count": chunk.char_count,
                    "indexed_at": chunk.indexed_at,
                    "file_path": chunk.file_path,
                    "text": chunk.text,
                },
            )
            for chunk, vec in zip(batch, vectors)
        ]

        client.upsert(collection_name=collection_name, points=points)
        total += len(batch)
        logger.info("Upserted batch %d-%d (%d total)", i, i + len(batch), total)

    return total


def count_vectors(client: QdrantClient, collection_name: str = "enlightcloud_docs") -> int:
    """Return the number of vectors currently in the collection."""
    info = client.get_collection(collection_name)
    return info.points_count or 0

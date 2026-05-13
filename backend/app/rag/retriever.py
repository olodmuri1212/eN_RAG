"""Hybrid BM25 + Qdrant retriever with Reciprocal Rank Fusion.

Retrieval pipeline:
  1. Embed query with bge-small-en-v1.5
  2. Qdrant cosine search → top-20
  3. BM25 keyword search → top-20
  4. Merge via RRF (k=60) → top-20 candidates for reranker
"""

from __future__ import annotations

import pickle
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from qdrant_client import QdrantClient
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer

from backend.app.core.logging import get_logger

logger = get_logger(__name__)

RRF_K = 60


class RetrievalError(Exception):
    """Raised when retrieval fails."""


@dataclass
class RetrievedChunk:
    """A single retrieved chunk with its merged RRF score."""

    chunk_id: str
    text: str
    source_url: str
    title: str
    section: str
    heading_path: str
    rrf_score: float


class HybridRetriever:
    """Hybrid BM25 + vector retriever with RRF merging."""

    def __init__(
        self,
        embedder: SentenceTransformer,
        qdrant_client: QdrantClient,
        bm25_index: BM25Okapi,
        bm25_metadata: list[dict[str, Any]],
        collection_name: str = "enlightcloud_docs",
        top_k_vector: int = 20,
        top_k_bm25: int = 20,
        top_k_merged: int = 20,
    ) -> None:
        self._embedder = embedder
        self._qdrant = qdrant_client
        self._bm25 = bm25_index
        self._bm25_meta = bm25_metadata
        self._collection = collection_name
        self._top_k_vector = top_k_vector
        self._top_k_bm25 = top_k_bm25
        self._top_k_merged = top_k_merged

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    async def retrieve(self, query: str) -> list[RetrievedChunk]:
        """Run hybrid retrieval and return top-merged candidates.

        Raises RetrievalError on failure.
        """
        try:
            vector_hits = self._vector_search(query)
            bm25_hits = self._bm25_search(query)
            merged = self._rrf_merge(vector_hits, bm25_hits)
            logger.debug("retrieval.complete", query=query[:80], results=len(merged))
            return merged
        except Exception as exc:
            raise RetrievalError(f"Retrieval failed: {exc}") from exc

    # ------------------------------------------------------------------
    # Vector search
    # ------------------------------------------------------------------

    def _vector_search(self, query: str) -> list[dict[str, Any]]:
        """Embed query and search Qdrant, returning top-k payload dicts."""
        vector = self._embedder.encode(query, normalize_embeddings=True).tolist()
        response = self._qdrant.query_points(
            collection_name=self._collection,
            query=vector,
            limit=self._top_k_vector,
            with_payload=True,
        )
        hits = []
        for r in response.points:
            payload = r.payload or {}
            hits.append(
                {
                    "chunk_id": payload.get("chunk_id", str(r.id)),
                    "text": payload.get("text", ""),
                    "source_url": payload.get("source_url", ""),
                    "title": payload.get("title", ""),
                    "section": payload.get("section", ""),
                    "heading_path": payload.get("heading_path", ""),
                    "score": r.score,
                }
            )
        return hits

    # ------------------------------------------------------------------
    # BM25 search
    # ------------------------------------------------------------------

    def _bm25_search(self, query: str) -> list[dict[str, Any]]:
        """Tokenise query and score BM25 index, returning top-k."""
        tokens = query.lower().split()
        scores = self._bm25.get_scores(tokens)
        top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[
            : self._top_k_bm25
        ]
        hits = []
        for idx in top_indices:
            meta = self._bm25_meta[idx]
            hits.append(
                {
                    "chunk_id": meta["chunk_id"],
                    "text": meta["text"],
                    "source_url": meta.get("source_url", ""),
                    "title": meta.get("title", ""),
                    "section": meta.get("section", ""),
                    "heading_path": meta.get("heading_path", ""),
                    "score": float(scores[idx]),
                }
            )
        return hits

    # ------------------------------------------------------------------
    # Reciprocal Rank Fusion
    # ------------------------------------------------------------------

    def _rrf_merge(
        self,
        vector_hits: list[dict[str, Any]],
        bm25_hits: list[dict[str, Any]],
    ) -> list[RetrievedChunk]:
        """Merge two ranked lists using RRF and return top-merged_k chunks."""
        rrf_scores: dict[str, float] = {}
        chunk_data: dict[str, dict[str, Any]] = {}

        for rank, hit in enumerate(vector_hits):
            cid = hit["chunk_id"]
            rrf_scores[cid] = rrf_scores.get(cid, 0.0) + 1.0 / (RRF_K + rank + 1)
            chunk_data[cid] = hit

        for rank, hit in enumerate(bm25_hits):
            cid = hit["chunk_id"]
            rrf_scores[cid] = rrf_scores.get(cid, 0.0) + 1.0 / (RRF_K + rank + 1)
            if cid not in chunk_data:
                chunk_data[cid] = hit

        sorted_ids = sorted(rrf_scores, key=lambda k: rrf_scores[k], reverse=True)
        merged: list[RetrievedChunk] = []
        for cid in sorted_ids[: self._top_k_merged]:
            d = chunk_data[cid]
            merged.append(
                RetrievedChunk(
                    chunk_id=cid,
                    text=d["text"],
                    source_url=d["source_url"],
                    title=d["title"],
                    section=d["section"],
                    heading_path=d["heading_path"],
                    rrf_score=rrf_scores[cid],
                )
            )
        return merged


# ------------------------------------------------------------------
# Factory helpers used in lifespan
# ------------------------------------------------------------------

def load_bm25(index_dir: Path) -> tuple[BM25Okapi, list[dict[str, Any]]]:
    """Load BM25 index and metadata from *index_dir*."""
    import json

    pkl_path = index_dir / "bm25_index.pkl"
    meta_path = index_dir / "bm25_index_meta.json"

    with pkl_path.open("rb") as f:
        bm25: BM25Okapi = pickle.load(f)

    with meta_path.open(encoding="utf-8") as f:
        metadata: list[dict[str, Any]] = json.load(f)

    logger.info("bm25.loaded", docs=len(metadata), path=str(index_dir))
    return bm25, metadata

"""Build and persist a BM25 index from ingested chunks.

The index is stored as a pickle file alongside chunk metadata so the backend
can load it at startup without re-running ingestion.
"""

from __future__ import annotations

import json
import logging
import pickle
from pathlib import Path
from typing import Any

from rank_bm25 import BM25Okapi

from ingestion.chunk import Chunk

logger = logging.getLogger(__name__)


def _tokenise(text: str) -> list[str]:
    """Simple whitespace + lowercase tokeniser for BM25."""
    return text.lower().split()


def build_bm25_index(chunks: list[Chunk]) -> tuple[BM25Okapi, list[dict[str, Any]]]:
    """Build a BM25Okapi index from *chunks*.

    Returns:
        bm25: Fitted BM25Okapi instance.
        metadata: List of dicts (one per chunk) with retrieval payload.
    """
    tokenised_corpus = [_tokenise(c.text) for c in chunks]
    bm25 = BM25Okapi(tokenised_corpus)

    metadata = [
        {
            "chunk_id": c.chunk_id,
            "text": c.text,
            "source_url": c.source_url,
            "title": c.title,
            "section": c.section,
            "breadcrumbs": c.breadcrumbs,
            "heading_path": c.heading_path,
        }
        for c in chunks
    ]

    logger.info("Built BM25 index with %d documents", len(chunks))
    return bm25, metadata


def save_bm25_index(
    bm25: BM25Okapi,
    metadata: list[dict[str, Any]],
    output_dir: Path,
    index_name: str = "bm25_index",
) -> None:
    """Persist the BM25 index and metadata to *output_dir*.

    Creates two files:
      - ``<index_name>.pkl``   — the serialised BM25Okapi object
      - ``<index_name>_meta.json`` — chunk metadata as JSON
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    pkl_path = output_dir / f"{index_name}.pkl"
    with pkl_path.open("wb") as f:
        pickle.dump(bm25, f)
    logger.info("Saved BM25 index to %s", pkl_path)

    meta_path = output_dir / f"{index_name}_meta.json"
    with meta_path.open("w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    logger.info("Saved BM25 metadata to %s", meta_path)


def load_bm25_index(
    output_dir: Path,
    index_name: str = "bm25_index",
) -> tuple[BM25Okapi, list[dict[str, Any]]]:
    """Load a previously saved BM25 index from *output_dir*."""
    pkl_path = output_dir / f"{index_name}.pkl"
    with pkl_path.open("rb") as f:
        bm25: BM25Okapi = pickle.load(f)

    meta_path = output_dir / f"{index_name}_meta.json"
    with meta_path.open("r", encoding="utf-8") as f:
        metadata: list[dict[str, Any]] = json.load(f)

    logger.info("Loaded BM25 index (%d docs) from %s", len(metadata), output_dir)
    return bm25, metadata

"""Ingestion pipeline: clean → chunk → embed → index.

Usage:
    python ingestion/pipeline.py --data-dir ./data/html --output-dir ./data/processed

The pipeline:
1. Reads all Markdown files from ``--data-dir``, skipping ``change_logs`` paths.
2. Cleans each file (encoding fixes, image strip, whitespace normalisation).
3. Chunks each file into header-aware overlapping chunks.
4. Embeds all chunks with bge-small-en-v1.5 and upserts into Qdrant.
5. Builds a BM25 index and saves it to ``--output-dir``.
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Optional

# ---------------------------------------------------------------------------
# Allow running as `python ingestion/pipeline.py` from the project root
# ---------------------------------------------------------------------------
_project_root = Path(__file__).resolve().parent.parent
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))

from ingestion.bm25_builder import build_bm25_index, save_bm25_index
from ingestion.chunk import Chunk, chunk_file
from ingestion.clean import clean_encoding_artifacts, clean_file
from ingestion.embed import (
    count_vectors,
    embed_and_upsert,
    ensure_collection,
    get_embedder,
    get_qdrant_client,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("pipeline")


def _load_manifest(data_dir: Path) -> dict[str, dict[str, str]]:
    """Load manifest.json if available, keyed by filename stem → metadata."""
    manifest_path = data_dir.parent / "manifest.json"
    if not manifest_path.exists():
        return {}
    with manifest_path.open(encoding="utf-8") as f:
        entries: list[dict[str, str]] = json.load(f)
    # Key by the basename of the file path
    return {Path(e["path"]).name: e for e in entries}


def _is_excluded(path: Path) -> bool:
    """Return True if *path* should be skipped (change_logs section)."""
    return "change_logs" in path.parts or "change_logs" in path.name


def run_pipeline(
    data_dir: Path,
    output_dir: Path,
    qdrant_host: str = "localhost",
    qdrant_port: int = 6333,
    collection_name: str = "enlightcloud_docs",
    embed_model: str = "BAAI/bge-small-en-v1.5",
    embed_device: str = "cpu",
    skip_qdrant: bool = False,
) -> dict[str, object]:
    """Execute the full ingestion pipeline.

    Returns a summary dict with counts and skipped-file info.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    # ── 1. Discover files ──────────────────────────────────────────────────
    all_files = sorted(data_dir.glob("*.md"))
    manifest = _load_manifest(data_dir)

    skipped: list[dict[str, str]] = []
    to_process: list[Path] = []
    for f in all_files:
        if _is_excluded(f):
            skipped.append({"file": f.name, "reason": "change_logs excluded"})
        else:
            to_process.append(f)

    logger.info("Found %d files total; %d to process, %d skipped", len(all_files), len(to_process), len(skipped))

    # ── 2. Clean + chunk ───────────────────────────────────────────────────
    all_chunks: list[Chunk] = []
    for path in to_process:
        meta = manifest.get(path.name, {})
        source_url: str = meta.get("source_url", "")
        title: str = clean_encoding_artifacts(
            meta.get("title", path.stem.replace("__", " / ").replace("_", " "))
        )

        try:
            cleaned = clean_file(path)
        except Exception as exc:
            logger.warning("Failed to clean %s: %s", path.name, exc)
            skipped.append({"file": path.name, "reason": f"clean error: {exc}"})
            continue

        if not cleaned.strip():
            skipped.append({"file": path.name, "reason": "empty after cleaning"})
            continue

        try:
            chunks = chunk_file(path, cleaned, source_url, title)
        except Exception as exc:
            logger.warning("Failed to chunk %s: %s", path.name, exc)
            skipped.append({"file": path.name, "reason": f"chunk error: {exc}"})
            continue

        all_chunks.extend(chunks)
        logger.debug("  %s → %d chunks", path.name, len(chunks))

    logger.info("Total chunks produced: %d", len(all_chunks))

    # ── 3. Embed + upsert into Qdrant ─────────────────────────────────────
    vector_count = 0
    if not skip_qdrant:
        embedder = get_embedder(embed_model, embed_device)
        client = get_qdrant_client(qdrant_host, qdrant_port)
        ensure_collection(client, collection_name)
        vector_count = embed_and_upsert(all_chunks, embedder, client, collection_name)
        final_count = count_vectors(client, collection_name)
        logger.info("Qdrant collection '%s': %d vectors total", collection_name, final_count)
    else:
        logger.info("Skipping Qdrant upsert (--skip-qdrant flag set)")

    # ── 4. Build BM25 index ────────────────────────────────────────────────
    bm25, bm25_meta = build_bm25_index(all_chunks)
    save_bm25_index(bm25, bm25_meta, output_dir)
    logger.info("BM25 index saved to %s", output_dir)

    summary = {
        "files_processed": len(to_process) - len([s for s in skipped if s["reason"] != "change_logs excluded"]),
        "files_skipped": len(skipped),
        "chunks_created": len(all_chunks),
        "vectors_upserted": vector_count,
        "bm25_index_size": len(bm25_meta),
        "skipped_files": skipped,
    }

    logger.info(
        "Pipeline complete. %d chunks, %d vectors, BM25 index=%d docs",
        summary["chunks_created"],
        summary["vectors_upserted"],
        summary["bm25_index_size"],
    )
    return summary


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(description="EnlightCloud RAG ingestion pipeline")
    parser.add_argument("--data-dir", type=Path, default=Path("data/html"), help="Directory with corpus .md files")
    parser.add_argument("--output-dir", type=Path, default=Path("data/processed"), help="Directory for BM25 index output")
    parser.add_argument("--qdrant-host", default="localhost")
    parser.add_argument("--qdrant-port", type=int, default=6333)
    parser.add_argument("--collection", default="enlightcloud_docs")
    parser.add_argument("--embed-model", default="BAAI/bge-small-en-v1.5")
    parser.add_argument("--embed-device", default="cpu")
    parser.add_argument("--skip-qdrant", action="store_true", help="Skip Qdrant upsert (BM25 only)")
    args = parser.parse_args()

    summary = run_pipeline(
        data_dir=args.data_dir,
        output_dir=args.output_dir,
        qdrant_host=args.qdrant_host,
        qdrant_port=args.qdrant_port,
        collection_name=args.collection,
        embed_model=args.embed_model,
        embed_device=args.embed_device,
        skip_qdrant=args.skip_qdrant,
    )

    print("\n=== Pipeline Summary ===")
    print(f"  Files processed : {summary['files_processed']}")
    print(f"  Files skipped   : {summary['files_skipped']}")
    print(f"  Chunks created  : {summary['chunks_created']}")
    print(f"  Vectors upserted: {summary['vectors_upserted']}")
    print(f"  BM25 index size : {summary['bm25_index_size']}")
    if summary["skipped_files"]:
        print("\n  Skipped files:")
        for s in summary["skipped_files"]:  # type: ignore[union-attr]
            print(f"    {s['file']}: {s['reason']}")


if __name__ == "__main__":
    main()

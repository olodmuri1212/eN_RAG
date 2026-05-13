"""FastAPI lifespan: load models and connect services on startup.

All heavy objects (embedder, reranker, retriever, Redis, Qdrant) are stored
on ``app.state`` so routes can access them without re-instantiation.
"""

from __future__ import annotations

from contextlib import asynccontextmanager
from typing import AsyncGenerator

import httpx
import redis.asyncio as aioredis
from fastapi import FastAPI
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

from backend.app.core.config import get_settings
from backend.app.core.logging import configure_logging, get_logger
from backend.app.rag.llm_client import OllamaClient
from backend.app.rag.reranker import Reranker
from backend.app.rag.retriever import HybridRetriever, load_bm25
from backend.app.services.cache import ResponseCache
from backend.app.services.session import SessionManager

logger = get_logger(__name__)


async def _warmup_model(base_url: str, model: str) -> None:
    """Send a single-token generation to load the model into memory."""
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            await client.post(
                f"{base_url}/api/generate",
                json={"model": model, "prompt": "hi", "stream": False, "num_predict": 1},
            )
        logger.info("startup.model_warmed_up", model=model)
    except Exception as exc:
        logger.warning("startup.warmup_failed", error=str(exc))


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Startup → yield → shutdown lifecycle manager."""
    settings = get_settings()
    configure_logging(settings.log_level)

    logger.info("startup.begin")

    # ── Embedding model ─────────────────────────────────────────────────
    logger.info("startup.loading_embedder", model=settings.embed_model)
    embedder = SentenceTransformer(settings.embed_model, device=settings.embed_device)

    # ── Reranker ─────────────────────────────────────────────────────────
    logger.info("startup.loading_reranker", model=settings.reranker_model)
    reranker = Reranker(
        model_name=settings.reranker_model,
        top_k=settings.retrieval_top_k_reranked,
        confidence_threshold=settings.retrieval_confidence_threshold,
    )

    # ── BM25 index ───────────────────────────────────────────────────────
    logger.info("startup.loading_bm25", path=str(settings.bm25_index_dir))
    bm25_index, bm25_meta = load_bm25(settings.bm25_index_dir)

    # ── Qdrant client ────────────────────────────────────────────────────
    logger.info("startup.connecting_qdrant", host=settings.qdrant_host, port=settings.qdrant_port)
    qdrant_client = QdrantClient(host=settings.qdrant_host, port=settings.qdrant_port)

    # ── Hybrid retriever ─────────────────────────────────────────────────
    retriever = HybridRetriever(
        embedder=embedder,
        qdrant_client=qdrant_client,
        bm25_index=bm25_index,
        bm25_metadata=bm25_meta,
        collection_name=settings.qdrant_collection,
        top_k_vector=settings.retrieval_top_k_vector,
        top_k_bm25=settings.retrieval_top_k_bm25,
        top_k_merged=20,
    )

    # ── Redis ─────────────────────────────────────────────────────────────
    logger.info("startup.connecting_redis", url=settings.redis_url)
    redis_client: aioredis.Redis = aioredis.from_url(  # type: ignore[type-arg]
        settings.redis_url, decode_responses=True
    )
    await redis_client.ping()

    # ── Services ──────────────────────────────────────────────────────────
    session_manager = SessionManager(redis_client, ttl=settings.session_ttl_seconds)
    response_cache = ResponseCache(redis_client)

    # ── LLM client ────────────────────────────────────────────────────────
    llm_client = OllamaClient(
        base_url=settings.ollama_base_url,
        model=settings.ollama_model,
    )

    # ── Model warm-up ─────────────────────────────────────────────────────
    logger.info("startup.warming_up_model", model=settings.ollama_model)
    await _warmup_model(settings.ollama_base_url, settings.ollama_model)

    # Attach everything to app.state
    app.state.settings = settings
    app.state.embedder = embedder
    app.state.reranker = reranker
    app.state.retriever = retriever
    app.state.redis = redis_client
    app.state.session_manager = session_manager
    app.state.response_cache = response_cache
    app.state.llm_client = llm_client

    logger.info("startup.complete")

    yield  # ── Application runs ──────────────────────────────────────────

    # ── Shutdown ──────────────────────────────────────────────────────────
    logger.info("shutdown.begin")
    await redis_client.aclose()
    qdrant_client.close()
    logger.info("shutdown.complete")

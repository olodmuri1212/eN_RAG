"""Shared pytest fixtures for backend tests."""

from __future__ import annotations

from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator
from typing import Any
from unittest.mock import AsyncMock, MagicMock

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient


# ---------------------------------------------------------------------------
# Low-level stubs
# ---------------------------------------------------------------------------

@pytest.fixture
def mock_embedder() -> MagicMock:
    """Stub SentenceTransformer that returns a fixed 384-dim vector."""
    import numpy as np

    m = MagicMock()
    m.encode.return_value = np.ones(384, dtype="float32")
    return m


@pytest.fixture
def mock_qdrant_client() -> MagicMock:
    """Stub QdrantClient that returns two fake search results."""
    from qdrant_client.models import ScoredPoint

    points = [
        ScoredPoint(
            id="chunk-1",
            version=0,
            score=0.92,
            payload={
                "chunk_id": "chunk-1",
                "text": "To create a VM, click Create in the top-left corner of the Cloud dashboard.",
                "source_url": "https://docs.enlightcloud.com/latest/Cloud/VM/",
                "title": "VM",
                "section": "Cloud",
                "heading_path": "VM > VM Create",
            },
        ),
        ScoredPoint(
            id="chunk-2",
            version=0,
            score=0.85,
            payload={
                "chunk_id": "chunk-2",
                "text": "Select the required project, region and POD before creating a virtual machine.",
                "source_url": "https://docs.enlightcloud.com/latest/Cloud/VM/",
                "title": "VM",
                "section": "Cloud",
                "heading_path": "VM > VM Create > Prerequisites",
            },
        ),
    ]
    query_response = MagicMock()
    query_response.points = points

    client = MagicMock()
    client.query_points.return_value = query_response
    client.get_collections.return_value = MagicMock(collections=[])
    return client


@pytest.fixture
def sample_bm25_data() -> tuple[Any, list[dict[str, Any]]]:
    """Return a tiny in-memory BM25 index for testing."""
    from rank_bm25 import BM25Okapi

    corpus = [
        "create virtual machine VM cloud dashboard eNlight",
        "auto scaling horizontal vertical threshold CPU RAM",
        "security group firewall rules inbound outbound",
        "patch management deployment agents scanning",
        "IPAM SDN network subnet IP pool",
    ]
    meta = [
        {
            "chunk_id": f"bm25-{i}",
            "text": text,
            "source_url": f"https://docs.enlightcloud.com/latest/doc{i}/",
            "title": f"Doc {i}",
            "section": "Cloud",
            "heading_path": f"Section {i}",
        }
        for i, text in enumerate(corpus)
    ]
    tokenised = [t.lower().split() for t in corpus]
    bm25 = BM25Okapi(tokenised)
    return bm25, meta


@pytest.fixture
def mock_redis() -> AsyncMock:
    """Stub async Redis client."""
    r = AsyncMock()
    r.get.return_value = None
    r.set.return_value = True
    r.rpush.return_value = 1
    r.expire.return_value = True
    r.ping.return_value = True
    return r


@pytest.fixture
def mock_reranker() -> MagicMock:
    """Stub Reranker that returns its inputs with a fixed high score."""
    from backend.app.rag.reranker import RerankerResult, RankedChunk

    m = MagicMock()

    def _rerank(query: str, chunks: list) -> RerankerResult:  # type: ignore[type-arg]
        ranked = [
            RankedChunk(
                chunk_id=c.chunk_id,
                text=c.text,
                source_url=c.source_url,
                title=c.title,
                section=c.section,
                heading_path=c.heading_path,
                reranker_score=0.85,
            )
            for c in chunks[:5]
        ]
        return RerankerResult(chunks=ranked, low_confidence=False, top_score=0.85)

    m.rerank.side_effect = _rerank
    return m


@pytest.fixture
def mock_llm() -> MagicMock:
    """Stub OllamaClient with a simple streaming response."""

    async def _stream(prompt: str) -> AsyncGenerator[str, None]:  # type: ignore[type-arg]
        for word in ["To", " create", " a", " VM,", " click", " the", " Create", " button."]:
            yield word

    m = MagicMock()
    m.stream_tokens = _stream
    m.complete = AsyncMock(return_value="How do I configure VM flavors?\nWhat is auto-scaling?")
    return m


# ---------------------------------------------------------------------------
# App client fixture — bypasses real lifespan, injects mocks directly
# ---------------------------------------------------------------------------

@pytest.fixture
def app_client(
    mock_embedder: MagicMock,
    mock_qdrant_client: MagicMock,
    sample_bm25_data: tuple[Any, list[dict[str, Any]]],
    mock_redis: AsyncMock,
    mock_reranker: MagicMock,
    mock_llm: MagicMock,
) -> TestClient:
    """TestClient with all heavy dependencies replaced by stubs.

    Sets app.state directly before the TestClient starts so no real lifespan
    (model loading, DB connections) is needed.
    """
    from backend.app.main import create_app
    from backend.app.rag.retriever import HybridRetriever
    from backend.app.services.cache import ResponseCache
    from backend.app.services.session import SessionManager

    bm25, meta = sample_bm25_data

    retriever = HybridRetriever(
        embedder=mock_embedder,
        qdrant_client=mock_qdrant_client,
        bm25_index=bm25,
        bm25_metadata=meta,
        collection_name="enlightcloud_docs",
    )
    session_mgr = SessionManager(mock_redis, ttl=1800)
    cache = ResponseCache(mock_redis)

    # No-op lifespan — state is pre-set below
    @asynccontextmanager
    async def _noop_lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
        yield

    test_app = create_app()
    test_app.router.lifespan_context = _noop_lifespan

    # Set all state BEFORE TestClient is created (Starlette 1.x compatible)
    test_app.state.retriever = retriever
    test_app.state.reranker = mock_reranker
    test_app.state.llm_client = mock_llm
    test_app.state.session_manager = session_mgr
    test_app.state.response_cache = cache
    test_app.state.redis = mock_redis

    return TestClient(test_app, raise_server_exceptions=False)

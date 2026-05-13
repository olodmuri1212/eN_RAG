"""Tests for backend/app/rag/retriever.py."""

from __future__ import annotations

from typing import Any
from unittest.mock import MagicMock

import numpy as np
import pytest
from rank_bm25 import BM25Okapi

from backend.app.rag.retriever import HybridRetriever, RetrievedChunk, RetrievalError


def _make_retriever(
    mock_embedder: MagicMock,
    mock_qdrant_client: MagicMock,
    sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
) -> HybridRetriever:
    bm25, meta = sample_bm25_data
    return HybridRetriever(
        embedder=mock_embedder,
        qdrant_client=mock_qdrant_client,
        bm25_index=bm25,
        bm25_metadata=meta,
        collection_name="enlightcloud_docs",
        top_k_vector=5,
        top_k_bm25=5,
        top_k_merged=10,
    )


class TestHybridRetriever:
    @pytest.mark.asyncio
    async def test_retrieve_returns_list(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        results = await retriever.retrieve("how do I create a VM")
        assert isinstance(results, list)
        assert len(results) > 0
        assert all(isinstance(r, RetrievedChunk) for r in results)

    @pytest.mark.asyncio
    async def test_retrieve_has_rrf_score(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        results = await retriever.retrieve("virtual machine")
        for r in results:
            assert r.rrf_score > 0.0

    @pytest.mark.asyncio
    async def test_retrieve_sorted_by_rrf(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        results = await retriever.retrieve("create VM")
        scores = [r.rrf_score for r in results]
        assert scores == sorted(scores, reverse=True)

    @pytest.mark.asyncio
    async def test_retrieve_respects_top_k(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        results = await retriever.retrieve("VM")
        assert len(results) <= 10  # top_k_merged=10

    @pytest.mark.asyncio
    async def test_retrieve_error_wraps_exception(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        mock_qdrant_client.query_points.side_effect = RuntimeError("connection refused")
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        with pytest.raises(RetrievalError):
            await retriever.retrieve("VM")

    def test_rrf_merge_deduplicates(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        hit = {
            "chunk_id": "shared-chunk",
            "text": "content",
            "source_url": "http://x.com",
            "title": "T",
            "section": "S",
            "heading_path": "H",
            "score": 0.9,
        }
        merged = retriever._rrf_merge([hit], [hit])
        ids = [c.chunk_id for c in merged]
        assert ids.count("shared-chunk") == 1

    def test_rrf_score_formula(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        """A chunk ranked #0 in both lists should have score ≈ 2/(60+1)."""
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        hit = {
            "chunk_id": "c1",
            "text": "t",
            "source_url": "",
            "title": "",
            "section": "",
            "heading_path": "",
            "score": 1.0,
        }
        merged = retriever._rrf_merge([hit], [hit])
        expected = 2.0 / (60 + 1)
        assert abs(merged[0].rrf_score - expected) < 1e-6

    def test_vector_search_calls_qdrant(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        retriever._vector_search("test query")
        mock_qdrant_client.query_points.assert_called_once()

    def test_bm25_search_returns_results(
        self,
        mock_embedder: MagicMock,
        mock_qdrant_client: MagicMock,
        sample_bm25_data: tuple[BM25Okapi, list[dict[str, Any]]],
    ) -> None:
        retriever = _make_retriever(mock_embedder, mock_qdrant_client, sample_bm25_data)
        results = retriever._bm25_search("create virtual machine")
        assert len(results) > 0
        assert results[0]["text"] == "create virtual machine VM cloud dashboard eNlight"

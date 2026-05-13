"""Tests for backend/app/rag/reranker.py."""

from __future__ import annotations

from unittest.mock import MagicMock, patch

import numpy as np
import pytest

from backend.app.rag.reranker import RankedChunk, Reranker, RerankerResult
from backend.app.rag.retriever import RetrievedChunk


def _make_chunks(n: int = 3) -> list[RetrievedChunk]:
    return [
        RetrievedChunk(
            chunk_id=f"chunk-{i}",
            text=f"Content about topic {i} in eNlight 360 cloud platform.",
            source_url=f"https://docs.enlightcloud.com/doc{i}/",
            title=f"Doc {i}",
            section="Cloud",
            heading_path=f"Section {i}",
            rrf_score=0.9 - i * 0.1,
        )
        for i in range(n)
    ]


def _make_reranker_with_mock(scores: list[float], top_k: int = 5, threshold: float = 0.3) -> Reranker:
    """Create a Reranker whose CrossEncoder is mocked to return fixed scores."""
    with patch("backend.app.rag.reranker.CrossEncoder") as MockCE:
        instance = MockCE.return_value
        instance.predict.return_value = np.array(scores)
        reranker = Reranker.__new__(Reranker)
        reranker._model = instance
        reranker._top_k = top_k
        reranker._threshold = threshold
    return reranker


class TestReranker:
    def test_rerank_returns_result(self) -> None:
        reranker = _make_reranker_with_mock([0.9, 0.7, 0.5])
        chunks = _make_chunks(3)
        result = reranker.rerank("create VM", chunks)
        assert isinstance(result, RerankerResult)
        assert isinstance(result.chunks, list)

    def test_rerank_orders_by_score(self) -> None:
        reranker = _make_reranker_with_mock([0.3, 0.9, 0.6])
        chunks = _make_chunks(3)
        result = reranker.rerank("VM", chunks)
        scores = [c.reranker_score for c in result.chunks]
        assert scores == sorted(scores, reverse=True)

    def test_rerank_respects_top_k(self) -> None:
        reranker = _make_reranker_with_mock([0.9, 0.8, 0.7, 0.6, 0.5, 0.4], top_k=3)
        chunks = _make_chunks(6)
        result = reranker.rerank("VM", chunks)
        assert len(result.chunks) <= 3

    def test_low_confidence_when_below_threshold(self) -> None:
        reranker = _make_reranker_with_mock([0.1, 0.05], threshold=0.3)
        chunks = _make_chunks(2)
        result = reranker.rerank("unrelated query", chunks)
        assert result.low_confidence is True
        assert result.top_score < 0.3

    def test_high_confidence_when_above_threshold(self) -> None:
        reranker = _make_reranker_with_mock([0.85, 0.7], threshold=0.3)
        chunks = _make_chunks(2)
        result = reranker.rerank("create VM", chunks)
        assert result.low_confidence is False
        assert result.top_score >= 0.3

    def test_empty_chunks_returns_low_confidence(self) -> None:
        reranker = _make_reranker_with_mock([], threshold=0.3)
        result = reranker.rerank("anything", [])
        assert result.low_confidence is True
        assert result.chunks == []
        assert result.top_score == 0.0

    def test_top_score_reflects_best_chunk(self) -> None:
        reranker = _make_reranker_with_mock([0.4, 0.92, 0.3])
        chunks = _make_chunks(3)
        result = reranker.rerank("VM", chunks)
        assert abs(result.top_score - 0.92) < 1e-4

    def test_ranked_chunk_has_correct_fields(self) -> None:
        reranker = _make_reranker_with_mock([0.8])
        chunks = _make_chunks(1)
        result = reranker.rerank("VM", chunks)
        c = result.chunks[0]
        assert isinstance(c, RankedChunk)
        assert c.chunk_id == "chunk-0"
        assert c.reranker_score == pytest.approx(0.8, abs=1e-4)

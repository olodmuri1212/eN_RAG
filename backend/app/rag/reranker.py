"""CrossEncoder reranker: scores top-20 retrieved chunks → returns top-5.

Uses cross-encoder/ms-marco-MiniLM-L-6-v2. If the best score after reranking
is below the confidence threshold, sets low_confidence=True so the guardrail
can bypass the LLM entirely.
"""

from __future__ import annotations

from dataclasses import dataclass

from sentence_transformers import CrossEncoder

from backend.app.core.logging import get_logger
from backend.app.rag.retriever import RetrievedChunk

logger = get_logger(__name__)

DEFAULT_CONFIDENCE_THRESHOLD = 0.3
DEFAULT_TOP_K = 5


@dataclass
class RankedChunk:
    """A chunk with its cross-encoder relevance score."""

    chunk_id: str
    text: str
    source_url: str
    title: str
    section: str
    heading_path: str
    reranker_score: float


@dataclass
class RerankerResult:
    """Output of the reranker: top chunks + confidence flag."""

    chunks: list[RankedChunk]
    low_confidence: bool
    top_score: float


class Reranker:
    """Wraps a CrossEncoder model and scores retrieved chunks against a query."""

    def __init__(
        self,
        model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2",
        top_k: int = DEFAULT_TOP_K,
        confidence_threshold: float = DEFAULT_CONFIDENCE_THRESHOLD,
    ) -> None:
        logger.info("reranker.loading", model=model_name)
        self._model = CrossEncoder(model_name)
        self._top_k = top_k
        self._threshold = confidence_threshold

    def rerank(self, query: str, chunks: list[RetrievedChunk]) -> RerankerResult:
        """Score *chunks* against *query* and return top-k with confidence flag.

        Returns an empty RerankerResult with low_confidence=True if there are
        no chunks to score.
        """
        if not chunks:
            return RerankerResult(chunks=[], low_confidence=True, top_score=0.0)

        pairs = [(query, c.text) for c in chunks]
        scores: list[float] = self._model.predict(pairs).tolist()  # type: ignore[union-attr]

        ranked = sorted(zip(scores, chunks), key=lambda x: x[0], reverse=True)
        top_score = ranked[0][0]
        low_confidence = top_score < self._threshold

        top_chunks = [
            RankedChunk(
                chunk_id=c.chunk_id,
                text=c.text,
                source_url=c.source_url,
                title=c.title,
                section=c.section,
                heading_path=c.heading_path,
                reranker_score=score,
            )
            for score, c in ranked[: self._top_k]
        ]

        logger.debug(
            "reranker.done",
            top_score=round(top_score, 4),
            low_confidence=low_confidence,
            returned=len(top_chunks),
        )
        return RerankerResult(chunks=top_chunks, low_confidence=low_confidence, top_score=top_score)

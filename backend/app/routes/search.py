"""POST /search — synchronous doc-card retrieval, no LLM."""

from __future__ import annotations

import time

from fastapi import APIRouter, Request

from backend.app.core.logging import get_logger
from backend.app.models.requests import SearchRequest
from backend.app.models.responses import DocCard, SearchResponse
from backend.app.rag.guardrails import check_prompt_injection
from backend.app.rag.prompt_builder import make_excerpt
from backend.app.rag.reranker import Reranker, RerankerResult
from backend.app.rag.retriever import HybridRetriever
from backend.app.services.cache import ResponseCache

router = APIRouter()
logger = get_logger(__name__)


@router.post("/search", response_model=SearchResponse)
async def search(request: Request, body: SearchRequest) -> SearchResponse:
    """Retrieve top-k doc cards for *body.query* without calling the LLM.

    Used by the widget to pre-warm doc suggestions on page load.
    """
    t0 = time.monotonic()
    check_prompt_injection(body.query)

    cache: ResponseCache = request.app.state.response_cache
    cached = await cache.get_search(body.query)
    if cached:
        logger.info("search.cache_hit", query=body.query[:60], ms=round((time.monotonic() - t0) * 1000))
        return SearchResponse(cards=[DocCard(**c) for c in cached["cards"]])

    retriever: HybridRetriever = request.app.state.retriever
    reranker: Reranker = request.app.state.reranker

    candidates = await retriever.retrieve(body.query)
    result: RerankerResult = reranker.rerank(body.query, candidates)

    top_k = min(body.top_k, len(result.chunks))
    cards = [
        DocCard(
            title=c.title,
            excerpt=make_excerpt(c.text),
            url=c.source_url,
            section=c.section,
            score=round(c.reranker_score, 4),
        )
        for c in result.chunks[:top_k]
    ]

    await cache.set_search(body.query, {"cards": [c.model_dump() for c in cards]})

    elapsed_ms = round((time.monotonic() - t0) * 1000)
    logger.info("search.done", query=body.query[:60], results=len(cards), ms=elapsed_ms)
    return SearchResponse(cards=cards)

"""POST /chat — SSE streaming chat with session history and response cache.

SSE event sequence (per CLAUDE.md section 6):
  1. stream "token" events word-by-word from Ollama
  2. send one "cards" event with top-5 doc cards
  3. send one "suggestions" event with 2-3 follow-up questions
  4. send "done" event with message_id
  (on any error: send "error" event)
"""

from __future__ import annotations

import asyncio
import time
import uuid
from collections.abc import AsyncGenerator

from fastapi import APIRouter, Request
from sse_starlette.sse import EventSourceResponse

from backend.app.core.logging import get_logger
from backend.app.models.requests import ChatRequest
from backend.app.models.responses import (
    CardsEvent,
    DocCard,
    DoneEvent,
    ErrorEvent,
    SuggestionsEvent,
    TokenEvent,
)
from backend.app.rag.guardrails import check_prompt_injection, is_low_confidence
from backend.app.rag.llm_client import OllamaClient
from backend.app.rag.prompt_builder import (
    FALLBACK_MESSAGE,
    build_prompt,
    make_excerpt,
)
from backend.app.rag.reranker import Reranker
from backend.app.rag.retriever import HybridRetriever
from backend.app.services.cache import ResponseCache
from backend.app.services.session import SessionManager

router = APIRouter()
logger = get_logger(__name__)

_SECTION_SUGGESTIONS: dict[str, list[str]] = {
    "Cloud": ["How do I configure VM flavors?", "What is the auto-scaling policy?"],
    "Terraform": ["How do I set up the Terraform provider?", "What is drift detection?"],
    "API": ["How do I authenticate API requests?", "What are the billing APIs?"],
    "IAM": ["How do I create user roles?", "How do I manage admin permissions?"],
    "Patch_Management": ["How do I schedule patches?", "What is the patch template?"],
    "Security_Groups": ["How do I add a firewall rule?", "What are security group limits?"],
    "IPAM": ["How do I manage SDN networks?", "What is the IPAM system?"],
    "Getting_Started": ["What are the installation requirements?", "How do I upgrade?"],
    "how_to": ["Can you show me a related guide?", "What are the prerequisites?"],
    "default": ["Can you explain further?", "What are the related features?"],
}


def _get_suggestions(section: str | None) -> list[str]:
    """Return section-based template suggestions without an LLM call."""
    return _SECTION_SUGGESTIONS.get(section or "", _SECTION_SUGGESTIONS["default"])


@router.post("/chat")
async def chat(request: Request, body: ChatRequest) -> EventSourceResponse:
    """Stream a RAG answer back to the client as Server-Sent Events."""
    # Guardrail: reject prompt injections immediately (raises HTTP 400)
    check_prompt_injection(body.message)

    return EventSourceResponse(
        _chat_stream(request, body),
        media_type="text/event-stream",
    )


async def _chat_stream(
    request: Request,
    body: ChatRequest,
) -> AsyncGenerator[dict[str, str], None]:
    """Inner async generator that produces SSE event dicts."""
    message_id = str(uuid.uuid4())
    t0 = time.monotonic()

    retriever: HybridRetriever = request.app.state.retriever
    reranker: Reranker = request.app.state.reranker
    llm: OllamaClient = request.app.state.llm_client
    session_mgr: SessionManager = request.app.state.session_manager
    cache: ResponseCache = request.app.state.response_cache

    # ── Cache check ──────────────────────────────────────────────────────
    history_tail = [{"role": m.role, "content": m.content} for m in (body.history or [])[-2:]]
    cached = await cache.get(body.message, history_tail)
    if cached:
        logger.info("chat.cache_hit", session_id=body.session_id, ms=round((time.monotonic() - t0) * 1000))
        full_text: str = cached.get("full_text", cached.get("answer", ""))
        cards_data: list[dict] = cached.get("cards", [])  # type: ignore[type-arg]
        suggestions_data: list[str] = cached.get("suggestions", [])

        # Send full text as single event — instant, no token-by-token replay
        yield {"data": TokenEvent(content=full_text).model_dump_json()}
        yield {"data": CardsEvent(cards=[DocCard(**c) for c in cards_data]).model_dump_json()}
        yield {"data": SuggestionsEvent(questions=suggestions_data).model_dump_json()}
        yield {"data": DoneEvent(message_id=message_id).model_dump_json()}
        return

    try:
        # ── Retrieval ────────────────────────────────────────────────────
        candidates = await retriever.retrieve(body.message)
        reranker_result = reranker.rerank(body.message, candidates)

        # ── Build doc cards ──────────────────────────────────────────────
        doc_cards = [
            DocCard(
                title=c.title,
                excerpt=make_excerpt(c.text),
                url=c.source_url,
                section=c.section,
                score=round(c.reranker_score, 4),
            )
            for c in reranker_result.chunks
        ]

        # ── Low-confidence fallback ──────────────────────────────────────
        if is_low_confidence(reranker_result.top_score):
            logger.info(
                "chat.low_confidence",
                score=reranker_result.top_score,
                session_id=body.session_id,
            )
            for word in FALLBACK_MESSAGE.split(" "):
                yield {"data": TokenEvent(content=word + " ").model_dump_json()}
            yield {"data": CardsEvent(cards=doc_cards).model_dump_json()}
            yield {"data": SuggestionsEvent(questions=[]).model_dump_json()}
            yield {"data": DoneEvent(message_id=message_id).model_dump_json()}
            return

        # ── Build prompt ─────────────────────────────────────────────────
        history = body.history or await session_mgr.get_history(body.session_id)
        prompt = build_prompt(body.message, reranker_result.chunks, history)

        # ── Stream LLM tokens (batched: flush every 3 tokens or 50ms) ───
        full_answer_parts: list[str] = []
        first_token = True
        token_buffer: list[str] = []
        last_flush = time.monotonic()

        async for token in llm.stream_tokens(prompt):
            if first_token:
                ttft_ms = round((time.monotonic() - t0) * 1000)
                logger.info("chat.first_token", ms=ttft_ms, session_id=body.session_id)
                first_token = False
            full_answer_parts.append(token)
            token_buffer.append(token)
            now = time.monotonic()
            if len(token_buffer) >= 3 or (now - last_flush) >= 0.05:
                yield {"data": TokenEvent(content="".join(token_buffer)).model_dump_json()}
                token_buffer = []
                last_flush = now
                await asyncio.sleep(0)

        if token_buffer:
            yield {"data": TokenEvent(content="".join(token_buffer)).model_dump_json()}

        full_answer = "".join(full_answer_parts)

        # ── Cards event ──────────────────────────────────────────────────
        yield {"data": CardsEvent(cards=doc_cards).model_dump_json()}

        # ── Suggestions event (section-based, no LLM call) ───────────────
        top_section = doc_cards[0].section if doc_cards else None
        suggestions = _get_suggestions(top_section)

        yield {"data": SuggestionsEvent(questions=suggestions).model_dump_json()}

        # ── Done event ───────────────────────────────────────────────────
        yield {"data": DoneEvent(message_id=message_id).model_dump_json()}

        total_ms = round((time.monotonic() - t0) * 1000)
        logger.info("chat.done", session_id=body.session_id, ms=total_ms, message_id=message_id)

        # ── Persist to session + cache ───────────────────────────────────
        await session_mgr.append_turn(body.session_id, body.message, full_answer)

        cards_serialisable = [c.model_dump() for c in doc_cards]
        await cache.set(
            body.message,
            {"full_text": full_answer, "cards": cards_serialisable, "suggestions": suggestions},
            history_tail,
        )

    except Exception as exc:
        logger.error("chat.error", error=str(exc), session_id=body.session_id)
        yield {"data": ErrorEvent(message=str(exc)).model_dump_json()}

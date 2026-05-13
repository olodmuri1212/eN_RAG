"""Response models for the RAG API."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field


class DocCard(BaseModel):
    """A single source document card returned alongside an answer."""

    title: str
    excerpt: str
    url: str
    section: str
    score: float


class SearchResponse(BaseModel):
    """Response body for POST /search."""

    cards: list[DocCard]


class FeedbackResponse(BaseModel):
    """Response body for POST /feedback."""

    ok: bool = True


# ---------------------------------------------------------------------------
# SSE event payloads (serialised as JSON in each `data:` line)
# ---------------------------------------------------------------------------

class TokenEvent(BaseModel):
    """Streaming token chunk."""

    type: Literal["token"] = "token"
    content: str


class CardsEvent(BaseModel):
    """Doc-cards event sent after streaming is complete."""

    type: Literal["cards"] = "cards"
    cards: list[DocCard]


class SuggestionsEvent(BaseModel):
    """Suggested follow-up questions."""

    type: Literal["suggestions"] = "suggestions"
    questions: list[str]


class DoneEvent(BaseModel):
    """Terminal event — signals end of SSE stream."""

    type: Literal["done"] = "done"
    message_id: str


class ErrorEvent(BaseModel):
    """Error event streamed back to the client."""

    type: Literal["error"] = "error"
    message: str

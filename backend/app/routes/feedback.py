"""POST /feedback — store thumbs up/down in Redis."""

from __future__ import annotations

import json
from datetime import datetime, timezone

import redis.asyncio as aioredis
from fastapi import APIRouter, Request

from backend.app.core.logging import get_logger
from backend.app.models.requests import FeedbackRequest
from backend.app.models.responses import FeedbackResponse

router = APIRouter()
logger = get_logger(__name__)

_FEEDBACK_LIST_KEY = "feedback"


@router.post("/feedback", response_model=FeedbackResponse)
async def feedback(request: Request, body: FeedbackRequest) -> FeedbackResponse:
    """Persist a thumbs up/down rating to the Redis feedback list."""
    redis: aioredis.Redis = request.app.state.redis  # type: ignore[type-arg]

    entry = {
        "message_id": body.message_id,
        "rating": body.rating,
        "comment": body.comment,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    await redis.rpush(_FEEDBACK_LIST_KEY, json.dumps(entry))
    logger.info("feedback.stored", message_id=body.message_id, rating=body.rating)
    return FeedbackResponse(ok=True)

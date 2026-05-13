"""Redis session manager.

Stores per-session conversation history as a JSON list in Redis with a
rolling TTL (refreshed on every read/write).
"""

from __future__ import annotations

import json

import redis.asyncio as aioredis

from backend.app.core.logging import get_logger
from backend.app.models.requests import HistoryMessage

logger = get_logger(__name__)

_SESSION_PREFIX = "session:"


class SessionManager:
    """Manages conversation history in Redis."""

    def __init__(self, redis: aioredis.Redis, ttl: int = 1800) -> None:  # type: ignore[type-arg]
        self._redis = redis
        self._ttl = ttl

    def _key(self, session_id: str) -> str:
        return f"{_SESSION_PREFIX}{session_id}"

    async def get_history(self, session_id: str) -> list[HistoryMessage]:
        """Return stored history for *session_id*, or empty list."""
        key = self._key(session_id)
        raw = await self._redis.get(key)
        if not raw:
            return []
        try:
            data: list[dict[str, str]] = json.loads(raw)
            history = [HistoryMessage(**item) for item in data]
            await self._redis.expire(key, self._ttl)
            return history
        except Exception as exc:
            logger.warning("session.load_error", session_id=session_id, error=str(exc))
            return []

    async def append_turn(
        self,
        session_id: str,
        user_message: str,
        assistant_message: str,
    ) -> None:
        """Append a user+assistant turn to the session history.

        Caps history at 20 messages (10 turns) to avoid unbounded growth.
        """
        key = self._key(session_id)
        history = await self.get_history(session_id)

        history.append(HistoryMessage(role="user", content=user_message))
        history.append(HistoryMessage(role="assistant", content=assistant_message))

        # Keep last 20 messages (10 turns)
        history = history[-20:]

        serialised = json.dumps([m.model_dump() for m in history])
        await self._redis.set(key, serialised, ex=self._ttl)

    async def delete_session(self, session_id: str) -> None:
        """Remove a session from Redis."""
        await self._redis.delete(self._key(session_id))

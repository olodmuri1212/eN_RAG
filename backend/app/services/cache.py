"""Response cache: skip LLM for repeated identical queries.

Stores (query → full_response_payload) in Redis with a 1-hour TTL.
The cache key is a hash of the query text (lowercased, stripped).
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any

import redis.asyncio as aioredis

from backend.app.core.logging import get_logger

logger = get_logger(__name__)

_CACHE_PREFIX = "cache:"
_CACHE_TTL = 86400       # 24 hours
_SEARCH_CACHE_PREFIX = "scache:"
_SEARCH_CACHE_TTL = 21600  # 6 hours


def _normalize(query: str) -> str:
    """Lowercase, strip punctuation, collapse whitespace for fuzzy cache keys."""
    query = query.lower().strip()
    query = re.sub(r"[^\w\s]", "", query)
    query = re.sub(r"\s+", " ", query)
    return query


class ResponseCache:
    """Fuzzy response cache backed by Redis with 24h chat / 6h search TTL."""

    def __init__(self, redis: aioredis.Redis) -> None:  # type: ignore[type-arg]
        self._redis = redis

    def _key(self, query: str, history_tail: list[dict[str, str]] | None = None) -> str:
        """Hash of normalized query + last 2 history messages."""
        tail = history_tail[-2:] if history_tail else []
        raw = _normalize(query) + json.dumps(tail, sort_keys=True)
        digest = hashlib.sha256(raw.encode()).hexdigest()[:16]
        return f"{_CACHE_PREFIX}{digest}"

    def _search_key(self, query: str) -> str:
        """Hash of normalized query for search cache."""
        digest = hashlib.sha256(_normalize(query).encode()).hexdigest()[:16]
        return f"{_SEARCH_CACHE_PREFIX}{digest}"

    async def get(
        self, query: str, history_tail: list[dict[str, str]] | None = None
    ) -> dict[str, Any] | None:
        """Return cached response payload, or None on miss."""
        raw = await self._redis.get(self._key(query, history_tail))
        if not raw:
            return None
        try:
            result: dict[str, Any] = json.loads(raw)
            logger.debug("cache.hit", query=query[:60])
            return result
        except Exception:
            return None

    async def set(
        self,
        query: str,
        payload: dict[str, Any],
        history_tail: list[dict[str, str]] | None = None,
    ) -> None:
        """Cache *payload* for *query* with a 24-hour TTL."""
        try:
            serialised = json.dumps(payload)
            await self._redis.set(self._key(query, history_tail), serialised, ex=_CACHE_TTL)
            logger.debug("cache.set", query=query[:60])
        except Exception as exc:
            logger.warning("cache.set_error", error=str(exc))

    async def get_search(self, query: str) -> dict[str, Any] | None:
        """Return cached search payload, or None on miss."""
        raw = await self._redis.get(self._search_key(query))
        if not raw:
            return None
        try:
            result: dict[str, Any] = json.loads(raw)
            logger.debug("search_cache.hit", query=query[:60])
            return result
        except Exception:
            return None

    async def set_search(self, query: str, payload: dict[str, Any]) -> None:
        """Cache search *payload* for *query* with a 6-hour TTL."""
        try:
            await self._redis.set(self._search_key(query), json.dumps(payload), ex=_SEARCH_CACHE_TTL)
            logger.debug("search_cache.set", query=query[:60])
        except Exception as exc:
            logger.warning("search_cache.set_error", error=str(exc))

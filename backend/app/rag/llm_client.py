"""Ollama streaming LLM client.

Streams tokens from the Ollama /api/generate endpoint using httpx.
Provides both a streaming async generator and a synchronous (non-streaming)
completion for short utility calls (e.g. suggestion generation).
"""

from __future__ import annotations

import json
from collections.abc import AsyncGenerator

import httpx

from backend.app.core.logging import get_logger

logger = get_logger(__name__)

_GENERATE_PATH = "/api/generate"
_TIMEOUT = httpx.Timeout(connect=5.0, read=120.0, write=10.0, pool=5.0)


class LLMError(Exception):
    """Raised when the LLM call fails."""


class OllamaClient:
    """Async client for the Ollama REST API."""

    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3.2:3b") -> None:
        self._base_url = base_url.rstrip("/")
        self._model = model

    async def stream_tokens(self, prompt: str) -> AsyncGenerator[str, None]:
        """Yield raw text tokens from a streaming Ollama generate call.

        Raises LLMError on connection or decode failures.
        """
        url = f"{self._base_url}{_GENERATE_PATH}"
        payload = {
            "model": self._model,
            "prompt": prompt,
            "stream": True,
            "options": {
                "num_predict": 400,
                "num_ctx": 2048,
                "temperature": 0.1,
                "top_k": 10,
                "top_p": 0.9,
                "repeat_penalty": 1.1,
                "num_thread": 4,
            },
        }

        try:
            async with httpx.AsyncClient(timeout=_TIMEOUT) as client:
                async with client.stream("POST", url, json=payload) as resp:
                    resp.raise_for_status()
                    async for line in resp.aiter_lines():
                        if not line.strip():
                            continue
                        try:
                            data = json.loads(line)
                        except json.JSONDecodeError:
                            continue
                        token = data.get("response", "")
                        if token:
                            yield token
                        if data.get("done", False):
                            break
        except httpx.HTTPStatusError as exc:
            raise LLMError(f"Ollama HTTP error {exc.response.status_code}") from exc
        except httpx.ConnectError as exc:
            raise LLMError(f"Cannot connect to Ollama at {self._base_url}") from exc
        except Exception as exc:
            raise LLMError(f"LLM stream error: {exc}") from exc

    async def complete(self, prompt: str) -> str:
        """Non-streaming completion — returns the full response text.

        Used for short utility calls such as suggestion generation.
        Raises LLMError on failure.
        """
        url = f"{self._base_url}{_GENERATE_PATH}"
        payload = {
            "model": self._model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": 400,
                "num_ctx": 2048,
                "temperature": 0.1,
                "top_k": 10,
                "top_p": 0.9,
                "repeat_penalty": 1.1,
                "num_thread": 4,
            },
        }

        try:
            async with httpx.AsyncClient(timeout=_TIMEOUT) as client:
                resp = await client.post(url, json=payload)
                resp.raise_for_status()
                data = resp.json()
                return data.get("response", "")
        except httpx.HTTPStatusError as exc:
            raise LLMError(f"Ollama HTTP error {exc.response.status_code}") from exc
        except httpx.ConnectError as exc:
            raise LLMError(f"Cannot connect to Ollama at {self._base_url}") from exc
        except Exception as exc:
            raise LLMError(f"LLM completion error: {exc}") from exc

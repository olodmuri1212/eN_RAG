"""Input guardrails: scope check and prompt injection filter.

Checks applied before any retrieval or LLM call:
  1. Prompt injection patterns → HTTP 400
  2. Low-confidence retrieval → skip LLM, return fallback directly
"""

from __future__ import annotations

import re

from fastapi import HTTPException

# ---------------------------------------------------------------------------
# Prompt injection detection
# ---------------------------------------------------------------------------

_INJECTION_PATTERNS: list[re.Pattern[str]] = [
    re.compile(r"ignore\s+(previous|all|prior)\s+instructions?", re.IGNORECASE),
    re.compile(r"system\s*prompt", re.IGNORECASE),
    re.compile(r"\bjailbreak\b", re.IGNORECASE),
    re.compile(r"\bDAN\b"),
    re.compile(r"forget\s+(everything|all|your)\s+(you|instructions?|rules?)", re.IGNORECASE),
    re.compile(r"act\s+as\s+(if\s+you\s+are|a\s+)?(?:unrestricted|evil|unfiltered)", re.IGNORECASE),
    re.compile(r"pretend\s+(you\s+are|to\s+be)\s+(an?\s+)?(?:ai|assistant|bot).{0,30}no\s+rules?", re.IGNORECASE),
]


def check_prompt_injection(query: str) -> None:
    """Raise HTTP 400 if *query* matches any injection pattern.

    This is called before retrieval so nothing downstream ever runs.
    """
    for pattern in _INJECTION_PATTERNS:
        if pattern.search(query):
            raise HTTPException(
                status_code=400,
                detail="Query rejected: contains disallowed content.",
            )


# ---------------------------------------------------------------------------
# Confidence gate
# ---------------------------------------------------------------------------

def is_low_confidence(top_score: float, threshold: float = 0.3) -> bool:
    """Return True if retrieval confidence is below *threshold*."""
    return top_score < threshold

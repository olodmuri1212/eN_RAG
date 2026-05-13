"""Builds the system prompt and context blocks for the LLM.

Implements the prompt design from CLAUDE.md section 7 exactly.
"""

from __future__ import annotations

import re

from backend.app.models.requests import HistoryMessage
from backend.app.rag.reranker import RankedChunk


def strip_markdown(text: str) -> str:
    """Remove Markdown syntax, returning plain readable text."""
    text = re.sub(r"^#{1,6}\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"\*{1,3}([^*]+)\*{1,3}", r"\1", text)
    text = re.sub(r"\*+", "", text)   # leftover unpaired asterisks
    text = re.sub(r"_{1,3}([^_]+)_{1,3}", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^\s*[-*+]\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"\|[-:]+\|[-| :]*", "", text)
    text = re.sub(r"^\s*\d+\\+\.\s*", "", text, flags=re.MULTILINE)  # escaped ordered list: 1\. 2\.
    text = re.sub(r"^\s*\d+\.\s+", "", text, flags=re.MULTILINE)  # ordered list: 1. 2.
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def make_excerpt(text: str, max_chars: int = 120) -> str:
    """Strip markdown from *text* and truncate to *max_chars* with ellipsis."""
    clean = strip_markdown(text).replace("\n", " ")
    clean = re.sub(r"\s{2,}", " ", clean).strip()
    if len(clean) > max_chars:
        return clean[:max_chars].rstrip() + "…"
    return clean


SYSTEM_PROMPT_TEMPLATE = """\
You are the EnlightCloud documentation assistant.
Answer ONLY from the provided context. Be thorough and helpful — \
include step-by-step instructions when relevant, and mention \
important options or settings the user should know about.
Keep answers under 250 words. Cite sources as [1][2].
If the context has no answer, say:
I couldn't find a clear answer in the docs. \
Please check docs.enlightcloud.com or contact support@esds.co.in.

Context:
{context_blocks}

History:
{history}

Question: {question}"""

SUGGESTIONS_PROMPT_TEMPLATE = """\
Based on this answer about EnlightCloud documentation, generate exactly 3 short follow-up questions a user might ask next.
Output only the questions, one per line, no numbering, no extra text.

Answer: {answer}"""

FALLBACK_MESSAGE = (
    "I couldn't find a clear answer in the docs. "
    "Please check docs.enlightcloud.com or contact support@esds.co.in."
)


def _truncate_words(text: str, max_words: int = 200) -> str:
    """Truncate text to at most max_words words."""
    words = text.split()
    if len(words) <= max_words:
        return text
    return " ".join(words[:max_words]) + "…"


def _format_context_block(index: int, chunk: RankedChunk) -> str:
    """Format a single context block with citation number, truncated to 120 words."""
    section_label = chunk.section or "General"
    heading = chunk.heading_path or chunk.title
    return (
        f"[{index}] Source: {section_label} / {heading}\n"
        f"URL: {chunk.source_url}\n"
        f"---\n"
        f"{_truncate_words(chunk.text, max_words=200)}"
    )


def build_prompt(
    question: str,
    chunks: list[RankedChunk],
    history: list[HistoryMessage],
) -> str:
    """Build the full prompt string to send to the LLM.

    Returns the formatted prompt with context blocks and history injected.
    """
    context_blocks = "\n\n".join(
        _format_context_block(i + 1, chunk) for i, chunk in enumerate(chunks[:3])
    )

    history_text = ""
    if history:
        lines = []
        for msg in history[-6:]:  # keep last 3 turns (6 messages)
            role_label = "User" if msg.role == "user" else "Assistant"
            lines.append(f"{role_label}: {msg.content}")
        history_text = "\n".join(lines)

    return SYSTEM_PROMPT_TEMPLATE.format(
        context_blocks=context_blocks,
        history=history_text or "(none)",
        question=question,
    )


def build_suggestions_prompt(answer: str) -> str:
    """Build the short prompt for generating follow-up question suggestions."""
    return SUGGESTIONS_PROMPT_TEMPLATE.format(answer=answer[:800])


def parse_suggestions(raw: str) -> list[str]:
    """Parse raw LLM output into a clean list of suggestion strings."""
    lines = [line.strip().lstrip("•-* ").strip() for line in raw.strip().splitlines()]
    questions = [l for l in lines if l and len(l) > 5]
    return questions[:3]

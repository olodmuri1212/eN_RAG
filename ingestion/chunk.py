"""Header-aware text chunker for EnlightCloud docs.

Splits cleaned markdown text into overlapping chunks that respect H1/H2/H3
section boundaries. Each chunk carries metadata extracted from the source file.
"""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


@dataclass
class Chunk:
    """A single text chunk ready for embedding."""

    chunk_id: str
    text: str
    source_url: str
    title: str
    section: str
    breadcrumbs: str
    heading_path: str
    word_count: int
    char_count: int
    indexed_at: str
    file_path: str


# Markdown heading pattern: captures level (# count) and heading text
_HEADING_RE = re.compile(r"^(#{1,3})\s+(.+)$", re.MULTILINE)

# Approximate chars-per-token for English text
_CHARS_PER_TOKEN: float = 4.5

TARGET_TOKENS = 600
MAX_TOKENS = 800
OVERLAP_TOKENS = 100

TARGET_CHARS = int(TARGET_TOKENS * _CHARS_PER_TOKEN)
MAX_CHARS = int(MAX_TOKENS * _CHARS_PER_TOKEN)
OVERLAP_CHARS = int(OVERLAP_TOKENS * _CHARS_PER_TOKEN)
MIN_CHUNK_CHARS = 100  # discard chunks shorter than this


def _derive_section(file_name: str) -> str:
    """Infer top-level section from the filename convention ``latest__<Section>__*.md``."""
    parts = file_name.replace(".md", "").split("__")
    if len(parts) >= 2:
        return parts[1]
    return "General"


def _parse_frontmatter_field(raw_text: str, field_name: str) -> str:
    """Extract a field value from YAML frontmatter (before cleaning)."""
    pattern = re.compile(rf'^{field_name}:\s*["\']?([^"\'\n]+)["\']?', re.MULTILINE)
    m = pattern.search(raw_text)
    return m.group(1).strip() if m else ""


def _split_by_headings(text: str) -> list[tuple[str, str]]:
    """Split text into (heading_path, content) pairs at H1/H2/H3 boundaries.

    Each returned block contains the heading line itself plus all content
    following it until the next heading of equal or higher level. The
    heading_path reflects the full ancestor chain (e.g. "VM > VM Create").
    """
    # Find all heading positions and their levels
    heading_matches = list(_HEADING_RE.finditer(text))

    if not heading_matches:
        return [("", text)]

    segments: list[tuple[str, str]] = []
    heading_stack: list[tuple[int, str]] = []  # (level, text)

    for i, m in enumerate(heading_matches):
        level = len(m.group(1))
        h_text = m.group(2).strip()

        # Trim stack to ancestors only
        heading_stack = [(l, t) for l, t in heading_stack if l < level]
        heading_stack.append((level, h_text))
        current_path = " > ".join(t for _, t in heading_stack)

        # Content spans from this heading to the next heading
        block_start = m.start()
        block_end = heading_matches[i + 1].start() if i + 1 < len(heading_matches) else len(text)
        block_text = text[block_start:block_end].strip()

        if block_text:
            segments.append((current_path, block_text))

    # Prepend any content before the first heading
    first_heading_pos = heading_matches[0].start()
    if first_heading_pos > 0:
        preamble = text[:first_heading_pos].strip()
        if preamble:
            segments.insert(0, ("", preamble))

    return segments


def _chunk_segment(heading_path: str, text: str) -> list[tuple[str, str]]:
    """Split a single heading-section into MAX_CHARS-sized chunks with overlap.

    Returns list of (heading_path, chunk_text) pairs.
    """
    if len(text) <= MAX_CHARS:
        return [(heading_path, text)]

    chunks: list[tuple[str, str]] = []
    start = 0

    while start < len(text):
        end = start + TARGET_CHARS
        if end >= len(text):
            chunks.append((heading_path, text[start:].strip()))
            break

        # Prefer paragraph boundary near target
        para_break = text.rfind("\n\n", start + OVERLAP_CHARS, end + 200)
        if para_break > start + OVERLAP_CHARS:
            end = para_break
        else:
            # Fall back to sentence boundary
            sent_break = max(
                text.rfind(". ", start + OVERLAP_CHARS, end + 100),
                text.rfind(".\n", start + OVERLAP_CHARS, end + 100),
            )
            if sent_break > start + OVERLAP_CHARS:
                end = sent_break + 1

        chunk_text = text[start:end].strip()
        if chunk_text:
            chunks.append((heading_path, chunk_text))

        # Advance with overlap
        start = end - OVERLAP_CHARS
        if start <= 0:
            break

    return chunks


def chunk_document(
    cleaned_text: str,
    source_url: str,
    title: str,
    file_name: str,
    raw_text: Optional[str] = None,
) -> list[Chunk]:
    """Chunk a cleaned document into Chunk objects.

    Args:
        cleaned_text: Output of clean.clean_document().
        source_url: Canonical URL for this page.
        title: Page title (from frontmatter or manifest).
        file_name: Basename of the source file (used to derive section).
        raw_text: Optional raw text to extract breadcrumbs from frontmatter.
    """
    if not cleaned_text.strip():
        return []

    section = _derive_section(file_name)
    breadcrumbs_fm = _parse_frontmatter_field(raw_text or "", "breadcrumbs") if raw_text else ""
    breadcrumbs = breadcrumbs_fm or section
    now = datetime.now(timezone.utc).isoformat()

    segments = _split_by_headings(cleaned_text)

    chunks: list[Chunk] = []
    for heading_path, seg_text in segments:
        if not seg_text.strip():
            continue
        for hp, chunk_text in _chunk_segment(heading_path, seg_text):
            chunk_text = chunk_text.strip()
            if len(chunk_text) < MIN_CHUNK_CHARS:
                continue
            chunks.append(
                Chunk(
                    chunk_id=str(uuid.uuid4()),
                    text=chunk_text,
                    source_url=source_url,
                    title=title,
                    section=section,
                    breadcrumbs=breadcrumbs,
                    heading_path=hp,
                    word_count=len(chunk_text.split()),
                    char_count=len(chunk_text),
                    indexed_at=now,
                    file_path=file_name,
                )
            )

    return chunks


def chunk_file(
    path: Path,
    cleaned_text: str,
    source_url: str,
    title: str,
) -> list[Chunk]:
    """Convenience wrapper: chunk a file given its cleaned text and metadata."""
    raw_text = path.read_text(encoding="utf-8", errors="replace")
    return chunk_document(
        cleaned_text=cleaned_text,
        source_url=source_url,
        title=title,
        file_name=path.name,
        raw_text=raw_text,
    )

"""Clean markdown corpus files.

Fixes encoding artifacts from HTML-to-Markdown conversion, strips boilerplate
image links, and normalises whitespace. Returns clean plain text with YAML
frontmatter removed.
"""

from __future__ import annotations

import re
from pathlib import Path


# ---------------------------------------------------------------------------
# Encoding artifact map — covers the mojibake patterns in the corpus
# ---------------------------------------------------------------------------
_ENCODING_FIXES: list[tuple[re.Pattern[str], str]] = [
    # Â¶  →  (paragraph sign, strip it — it's a section anchor artefact)
    (re.compile(r"Â¶"), ""),
    # Smart quotes / dashes — byte-sequence form (e.g. â\x80\x99)
    (re.compile(r"â\x80\x99"), "'"),   # right single quote
    (re.compile(r"â\x80\x98"), "'"),   # left single quote
    (re.compile(r"â\x80\x9c"), '"'),   # left double quote
    (re.compile(r"â\x80\x9d"), '"'),   # right double quote
    (re.compile(r"â\x80\x94"), "\u2014"),  # em dash
    (re.compile(r"â\x80\x93"), "\u2013"),  # en dash
    (re.compile(r"â\x80\xa2"), "\u2022"),  # bullet
    (re.compile(r"â\x82\xac"), "\u20ac"),  # euro sign
    # Smart quotes / dashes — escaped form (e.g. â€™)
    (re.compile(r"â€™"), "'"),
    (re.compile(r"â€œ"), '"'),
    (re.compile(r'â€\x9d'), '"'),
    (re.compile(r"â€\x94"), "\u2014"),
    (re.compile(r"â€\x93"), "\u2013"),
    # arrow / bullet artefacts
    (re.compile(r"â¢"), "\u2022"),
    (re.compile(r"â†'"), "\u2192"),
    (re.compile(r"â†\x90"), "\u2190"),
    # Degree / middle dot
    (re.compile(r"Â°"), "\u00b0"),
    (re.compile(r"Â·"), "\u00b7"),
    # Accented characters
    (re.compile(r"Ã©"), "\u00e9"),  # é
    (re.compile(r"Ã¨"), "\u00e8"),  # è
    (re.compile(r"Ã "), "\u00e0"),  # à
    (re.compile(r"Ã¢"), "\u00e2"),  # â
    # Â followed by space — non-breaking space remnant
    (re.compile(r"Â\s"), " "),
    (re.compile(r"Â$", re.MULTILINE), ""),
    # Catch-all: remaining Â before a character that is not a real accent
    (re.compile(r"Â([^\u00C0-\u00FF])"), r"\1"),
    # Generic: any lone Â that wasn't caught above
    (re.compile(r"Â"), ""),
    # â followed by non-printable bytes (catch remaining garbage)
    (re.compile(r"â[^\w\s\u00C0-\u024F]"), ""),
]

# Markdown image links — strip entirely (they reference remote PNGs)
_IMAGE_RE = re.compile(r"!\[.*?\]\(https?://[^\)]+\)")

# Bare HTTP(S) URLs on a line by themselves — low value for RAG
_BARE_URL_RE = re.compile(r"^\s*https?://\S+\s*$", re.MULTILINE)

# YAML frontmatter block (between leading --- delimiters)
_FRONTMATTER_RE = re.compile(r"^---\s*\n.*?\n---\s*\n", re.DOTALL)

# Repeated blank lines → single blank line
_MULTI_BLANK_RE = re.compile(r"\n{3,}")


def fix_encoding(text: str) -> str:
    """Apply all encoding-artifact substitutions to *text*."""
    for pattern, replacement in _ENCODING_FIXES:
        text = pattern.sub(replacement, text)
    return text


# Alias used by pipeline to clean metadata fields (title, breadcrumbs, etc.)
clean_encoding_artifacts = fix_encoding


def strip_frontmatter(text: str) -> str:
    """Remove YAML frontmatter block from the top of *text*."""
    return _FRONTMATTER_RE.sub("", text, count=1)


def strip_images(text: str) -> str:
    """Remove markdown image links (they reference remote assets)."""
    return _IMAGE_RE.sub("", text)


def strip_bare_urls(text: str) -> str:
    """Remove lines that contain only a bare URL."""
    return _BARE_URL_RE.sub("", text)


def normalise_whitespace(text: str) -> str:
    """Collapse excessive blank lines and strip trailing whitespace."""
    # Trailing whitespace on each line
    lines = [line.rstrip() for line in text.splitlines()]
    text = "\n".join(lines)
    # Collapse 3+ blank lines → 2
    text = _MULTI_BLANK_RE.sub("\n\n", text)
    return text.strip()


def clean_document(raw_text: str) -> str:
    """Full cleaning pipeline for one document.

    Returns clean plain text with frontmatter removed.
    """
    text = strip_frontmatter(raw_text)
    text = fix_encoding(text)
    text = strip_images(text)
    text = strip_bare_urls(text)
    text = normalise_whitespace(text)
    return text


def clean_file(path: Path) -> str:
    """Read *path* and return cleaned text."""
    raw = path.read_text(encoding="utf-8", errors="replace")
    return clean_document(raw)

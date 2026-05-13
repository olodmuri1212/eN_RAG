"""Tests for ingestion/chunk.py."""

from __future__ import annotations

import pytest

from ingestion.chunk import (
    Chunk,
    _chunk_segment,
    _derive_section,
    _split_by_headings,
    chunk_document,
)


class TestDeriveSection:
    def test_two_part_filename(self) -> None:
        assert _derive_section("latest__Cloud__VM.md") == "Cloud"

    def test_api_section(self) -> None:
        assert _derive_section("latest__api__Authentication.md") == "api"

    def test_single_part_filename(self) -> None:
        assert _derive_section("index.md") == "General"

    def test_patch_management(self) -> None:
        assert _derive_section("latest__Patch_Management__Agents.md") == "Patch_Management"


class TestSplitByHeadings:
    def test_no_headings(self) -> None:
        text = "Plain text with no headings."
        result = _split_by_headings(text)
        assert len(result) == 1
        assert result[0][1] == text

    def test_single_heading(self) -> None:
        text = "# Title\n\nSome content here."
        result = _split_by_headings(text)
        # Should have at least one segment with the heading
        all_text = " ".join(t for _, t in result)
        assert "Title" in all_text
        assert "content here" in all_text

    def test_multiple_headings_produce_segments(self) -> None:
        text = "# H1\n\ncontent1\n\n## H2\n\ncontent2\n\n### H3\n\ncontent3"
        result = _split_by_headings(text)
        assert len(result) >= 2

    def test_heading_path_contains_hierarchy(self) -> None:
        text = "# Parent\n\n## Child\n\ncontent"
        result = _split_by_headings(text)
        # At least one segment should have a heading_path containing both levels
        paths = [hp for hp, _ in result]
        assert any("Parent" in p and "Child" in p for p in paths)


class TestChunkSegment:
    def test_short_text_single_chunk(self) -> None:
        text = "Short text that fits in one chunk."
        result = _chunk_segment("path", text)
        assert len(result) == 1
        assert result[0][1] == text

    def test_long_text_multiple_chunks(self) -> None:
        # Create text longer than MAX_CHARS (3600)
        text = ("This is a sentence that will be repeated many times. " * 100).strip()
        result = _chunk_segment("path", text)
        assert len(result) > 1

    def test_chunks_overlap(self) -> None:
        # Long text: verify the start of the second chunk begins before the end of the first chunk
        # i.e. the second chunk's start position is less than the first chunk's end position
        text = " ".join(f"word{i}" for i in range(2000))
        chunks = _chunk_segment("path", text)
        if len(chunks) > 1:
            # The second chunk should start somewhere before the first chunk ends
            # We verify overlap by checking that first chunk ends after second chunk starts
            first_end_idx = text.find(chunks[0][1][-50:])
            second_start_idx = text.find(chunks[1][1][:50])
            assert second_start_idx < first_end_idx + len(chunks[0][1][-50:])


class TestChunkDocument:
    def test_returns_list_of_chunks(self) -> None:
        text = "# Section\n\nThis is some meaningful content about virtual machines in the eNlight 360 cloud platform. Configure flavors, storage, and networking for optimal performance."
        chunks = chunk_document(
            cleaned_text=text,
            source_url="https://docs.enlightcloud.com/latest/Cloud/VM/",
            title="VM",
            file_name="latest__Cloud__VM.md",
        )
        assert isinstance(chunks, list)
        assert len(chunks) > 0
        assert all(isinstance(c, Chunk) for c in chunks)

    def test_chunk_metadata_populated(self) -> None:
        text = "# VM\n\nCreate virtual machines with eNlight 360 cloud platform. Configure flavors, networking, and storage for each VM."
        chunks = chunk_document(
            cleaned_text=text,
            source_url="https://docs.enlightcloud.com/latest/Cloud/VM/",
            title="VM Management",
            file_name="latest__Cloud__VM.md",
        )
        c = chunks[0]
        assert c.source_url == "https://docs.enlightcloud.com/latest/Cloud/VM/"
        assert c.title == "VM Management"
        assert c.section == "Cloud"
        assert c.chunk_id  # non-empty UUID
        assert c.word_count > 0
        assert c.char_count > 0
        assert c.indexed_at  # ISO timestamp

    def test_too_short_content_skipped(self) -> None:
        # A document with only a heading and a tiny bit of text
        text = "# H\n\nHi."
        chunks = chunk_document(
            cleaned_text=text,
            source_url="https://x.com/",
            title="T",
            file_name="latest__Cloud__x.md",
        )
        # Very short content (< 50 chars) should be skipped
        for c in chunks:
            assert len(c.text.strip()) >= 50

    def test_empty_text_returns_empty_list(self) -> None:
        chunks = chunk_document(
            cleaned_text="",
            source_url="https://x.com/",
            title="T",
            file_name="latest__Cloud__x.md",
        )
        assert chunks == []

    def test_large_document_produces_multiple_chunks(self) -> None:
        # Simulate a large document
        section_text = "\n\n".join(f"This is paragraph {i} with enough content to matter for indexing." for i in range(100))
        text = f"# Main Section\n\n{section_text}"
        chunks = chunk_document(
            cleaned_text=text,
            source_url="https://docs.enlightcloud.com/latest/Cloud/VM/",
            title="VM",
            file_name="latest__Cloud__VM.md",
        )
        assert len(chunks) > 1

    def test_each_chunk_has_unique_id(self) -> None:
        section_text = " ".join(f"word{i}" for i in range(2000))
        text = f"# Section\n\n{section_text}"
        chunks = chunk_document(
            cleaned_text=text,
            source_url="https://docs.enlightcloud.com/",
            title="T",
            file_name="latest__Cloud__x.md",
        )
        ids = [c.chunk_id for c in chunks]
        assert len(ids) == len(set(ids))  # all unique

    def test_section_derived_from_filename(self) -> None:
        text = "# Patch Management\n\nDeploy patches to VMs using the patch manager."
        chunks = chunk_document(
            cleaned_text=text,
            source_url="https://docs.enlightcloud.com/latest/Patch_Management/",
            title="Patch",
            file_name="latest__Patch_Management__Agents.md",
        )
        assert all(c.section == "Patch_Management" for c in chunks)

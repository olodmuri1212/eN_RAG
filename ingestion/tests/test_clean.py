"""Tests for ingestion/clean.py."""

from __future__ import annotations

import pytest

from ingestion.clean import (
    clean_document,
    fix_encoding,
    normalise_whitespace,
    strip_bare_urls,
    strip_frontmatter,
    strip_images,
)


class TestStripFrontmatter:
    def test_removes_yaml_block(self) -> None:
        text = '---\nsource_url: "http://example.com"\ntitle: "Test"\n---\n\n# Hello'
        result = strip_frontmatter(text)
        assert "---" not in result
        assert "# Hello" in result

    def test_no_frontmatter_unchanged(self) -> None:
        text = "# Hello\n\nSome content"
        assert strip_frontmatter(text) == text

    def test_partial_frontmatter_unchanged(self) -> None:
        text = "---\nno closing delimiter\n# heading"
        result = strip_frontmatter(text)
        # No complete frontmatter block, so unchanged
        assert "# heading" in result


class TestFixEncoding:
    def test_removes_paragraph_anchor(self) -> None:
        assert fix_encoding("VM CreateÂ¶") == "VM Create"

    def test_fixes_bullet_artifact(self) -> None:
        assert "•" in fix_encoding("â¢ item")

    def test_fixes_degree_sign(self) -> None:
        assert "\u00b0" in fix_encoding("eNlight 360\u00c2\u00b0")

    def test_no_artifacts_unchanged(self) -> None:
        text = "Normal text with no artifacts."
        assert fix_encoding(text) == text

    def test_multiple_artifacts(self) -> None:
        # Use raw bytes to represent the mojibake patterns
        text = "Enlight 360\u00c2\u00b0\u00c2\u00b6 features include \u00e2\u00a2 auto-scaling"
        result = fix_encoding(text)
        assert "\u00c2\u00b6" not in result
        assert "\u00c2\u00b0" not in result
        assert "\u00e2\u00a2" not in result


class TestStripImages:
    def test_removes_markdown_image(self) -> None:
        text = "Text before\n![alt text](https://example.com/image.png)\nText after"
        result = strip_images(text)
        assert "![" not in result
        assert "Text before" in result
        assert "Text after" in result

    def test_removes_linked_image(self) -> None:
        text = "[![alt](https://docs.enlightcloud.com/img.png)](https://docs.enlightcloud.com/img.png)"
        result = strip_images(text)
        # The inner ![] should be stripped
        assert "![" not in result

    def test_no_images_unchanged(self) -> None:
        text = "No images here, just text."
        assert strip_images(text) == text


class TestStripBareUrls:
    def test_removes_bare_url_line(self) -> None:
        text = "Some text\nhttps://docs.enlightcloud.com/latest/\nMore text"
        result = strip_bare_urls(text)
        assert "https://" not in result
        assert "Some text" in result
        assert "More text" in result

    def test_keeps_inline_url(self) -> None:
        # URL embedded in text should not be removed
        text = "Visit https://docs.enlightcloud.com for more info."
        result = strip_bare_urls(text)
        assert "Visit" in result

    def test_no_urls_unchanged(self) -> None:
        text = "No URLs here."
        assert strip_bare_urls(text) == text


class TestNormaliseWhitespace:
    def test_collapses_multiple_blank_lines(self) -> None:
        text = "Para 1\n\n\n\nPara 2"
        result = normalise_whitespace(text)
        assert "\n\n\n" not in result
        assert "Para 1" in result
        assert "Para 2" in result

    def test_strips_trailing_spaces(self) -> None:
        text = "Line with trailing spaces   \nNext line"
        result = normalise_whitespace(text)
        assert "   " not in result

    def test_strips_leading_and_trailing_newlines(self) -> None:
        text = "\n\n\nContent\n\n\n"
        result = normalise_whitespace(text)
        assert result.startswith("Content")
        assert result.endswith("Content")


class TestCleanDocument:
    def test_full_pipeline(self) -> None:
        raw = (
            '---\nsource_url: "http://x.com"\ntitle: "T"\n---\n\n'
            "# VM CreateÂ¶\n\n"
            "â¢ Create a VM\n\n"
            "![img](https://docs.enlightcloud.com/img.png)\n\n"
            "https://docs.enlightcloud.com/\n\n"
            "Some   \ncontent here."
        )
        result = clean_document(raw)
        assert "---" not in result
        assert "Â¶" not in result
        assert "â¢" not in result
        assert "![" not in result
        assert "content here" in result

    def test_preserves_heading_structure(self) -> None:
        raw = "---\ntitle: t\n---\n\n# Main\n\n## Sub\n\nContent"
        result = clean_document(raw)
        assert "# Main" in result
        assert "## Sub" in result
        assert "Content" in result

    def test_empty_after_stripping_returns_empty(self) -> None:
        raw = "---\ntitle: t\n---\n\n![img](https://x.com/img.png)\n\nhttps://x.com/"
        result = clean_document(raw)
        # Should be empty or only whitespace after stripping everything
        assert result.strip() == ""

"""
Tests for ytkit
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from ytkit.seo import extract_keywords, generate_tags, score_title, format_description
from ytkit.script import (
    word_count, sentence_count, flesch_kincaid_grade,
    extract_sections, pacing_analysis, analyze_script,
)
from ytkit.duration import (
    estimate_duration, format_duration, duration_to_seconds,
    words_needed_for_duration,
)
from ytkit.chapters import generate_chapters, format_chapters_for_description
from ytkit.thumbnail import suggest_thumbnail_text

# ── Sample script for testing ────────────────────────────────────────────────

SAMPLE_SCRIPT = """
# Introduction
Welcome to this video about ancient history.
Today we will explore the mystery of the lost city.

# The Ancient Civilization
Thousands of years ago, a powerful civilization existed.
They built massive structures that still stand today.
Their knowledge of astronomy was incredibly advanced.
Many secrets remain hidden beneath the desert sands.

# The Mystery Deepens
Archaeologists discovered strange artifacts in 2019.
These ancient objects suggest a forgotten technology.
Scientists are still debating what these symbols mean.

# Conclusion
The truth about this ancient civilization may never be known.
But the evidence suggests they were far more advanced than we imagined.
Subscribe to learn more incredible history secrets.
"""

# ── SEO tests ────────────────────────────────────────────────────────────────

class TestExtractKeywords:
    def test_returns_list_of_tuples(self):
        result = extract_keywords(SAMPLE_SCRIPT, top_n=5)
        assert isinstance(result, list)
        assert len(result) <= 5
        assert all(isinstance(item, tuple) and len(item) == 2 for item in result)

    def test_filters_stop_words(self):
        result = extract_keywords("the cat sat on the mat", top_n=10)
        keywords = [kw for kw, _ in result]
        for stop_word in ("the", "on"):
            assert stop_word not in keywords

    def test_top_n_respected(self):
        result = extract_keywords(SAMPLE_SCRIPT, top_n=3)
        assert len(result) <= 3

    def test_empty_text(self):
        result = extract_keywords("", top_n=5)
        assert result == []


class TestGenerateTags:
    def test_returns_list(self):
        tags = generate_tags(SAMPLE_SCRIPT)
        assert isinstance(tags, list)
        assert len(tags) > 0

    def test_topic_appears_first(self):
        tags = generate_tags(SAMPLE_SCRIPT, topic="Ancient Egypt")
        assert tags[0] == "Ancient Egypt"

    def test_max_tags_respected(self):
        tags = generate_tags(SAMPLE_SCRIPT, max_tags=10)
        assert len(tags) <= 10

    def test_no_duplicates(self):
        tags = generate_tags(SAMPLE_SCRIPT)
        lower_tags = [t.lower() for t in tags]
        assert len(lower_tags) == len(set(lower_tags))


class TestScoreTitle:
    def test_returns_dict_with_required_keys(self):
        result = score_title("5 Ancient Secrets Nobody Talks About")
        assert "score" in result
        assert "grade" in result
        assert "feedback" in result
        assert "char_count" in result

    def test_score_in_range(self):
        result = score_title("Some title here")
        assert 0 <= result["score"] <= 100

    def test_power_words_detected(self):
        result = score_title("The Secret Truth About Ancient History")
        assert len(result["power_words_found"]) > 0

    def test_short_title_gets_feedback(self):
        result = score_title("Hi")
        assert any("short" in f.lower() or "aim" in f.lower() for f in result["feedback"])

    def test_grade_is_valid(self):
        result = score_title("Top 5 Hidden Secrets of Ancient Egypt Revealed")
        assert result["grade"] in ("A+", "A", "B", "C", "D", "F")


class TestFormatDescription:
    def test_includes_summary(self):
        desc = format_description("This video explores ancient mysteries.")
        assert "This video explores ancient mysteries." in desc

    def test_includes_chapters(self):
        chapters = [{"time": "0:00", "title": "Intro"}, {"time": "2:00", "title": "History"}]
        desc = format_description("Summary", chapters=chapters)
        assert "0:00" in desc
        assert "Intro" in desc

    def test_includes_hashtags(self):
        desc = format_description("Summary", hashtags=["history", "ancient"])
        assert "#history" in desc
        assert "#ancient" in desc


# ── Script tests ─────────────────────────────────────────────────────────────

class TestWordCount:
    def test_basic(self):
        assert word_count("hello world") == 2

    def test_empty(self):
        assert word_count("") == 0

    def test_multiline(self):
        assert word_count("line one\nline two") == 4


class TestSentenceCount:
    def test_basic(self):
        assert sentence_count("Hello. World.") == 2

    def test_exclamation(self):
        assert sentence_count("Wow! Amazing! Really?") == 3


class TestFleschKincaid:
    def test_returns_float(self):
        result = flesch_kincaid_grade("The cat sat on the mat.")
        assert isinstance(result, float)

    def test_non_negative(self):
        result = flesch_kincaid_grade(SAMPLE_SCRIPT)
        assert result >= 0.0


class TestExtractSections:
    def test_detects_markdown_headings(self):
        sections = extract_sections(SAMPLE_SCRIPT)
        headings = [s["heading"] for s in sections]
        assert "Introduction" in headings
        assert "Conclusion" in headings

    def test_each_section_has_content(self):
        sections = extract_sections(SAMPLE_SCRIPT)
        for s in sections:
            assert "content" in s


class TestAnalyzeScript:
    def test_returns_complete_report(self):
        report = analyze_script(SAMPLE_SCRIPT)
        required_keys = [
            "word_count", "sentence_count", "section_count",
            "flesch_kincaid_grade", "readability",
            "estimated_duration_seconds", "estimated_duration_formatted",
            "pacing",
        ]
        for key in required_keys:
            assert key in report, f"Missing key: {key}"

    def test_word_count_positive(self):
        report = analyze_script(SAMPLE_SCRIPT)
        assert report["word_count"] > 0

    def test_duration_formatted_contains_colon(self):
        report = analyze_script(SAMPLE_SCRIPT)
        assert ":" in report["estimated_duration_formatted"]


# ── Duration tests ───────────────────────────────────────────────────────────

class TestEstimateDuration:
    def test_basic(self):
        result = estimate_duration(1300, wpm=130)
        # 1300 / 130 * 60 * 1.15 ≈ 690
        assert 650 < result < 750

    def test_zero_words(self):
        assert estimate_duration(0) == 0

    def test_invalid_wpm(self):
        with pytest.raises(ValueError):
            estimate_duration(100, wpm=0)


class TestFormatDuration:
    def test_minutes_and_seconds(self):
        assert format_duration(754) == "12:34"

    def test_hours(self):
        assert format_duration(3725) == "1:02:05"

    def test_zero(self):
        assert format_duration(0) == "0:00"


class TestDurationToSeconds:
    def test_mm_ss(self):
        assert duration_to_seconds("12:34") == 754

    def test_h_mm_ss(self):
        assert duration_to_seconds("1:02:05") == 3725

    def test_invalid(self):
        with pytest.raises(ValueError):
            duration_to_seconds("invalid")


class TestWordsNeededForDuration:
    def test_returns_tuple(self):
        result = words_needed_for_duration(10)
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_min_less_than_max(self):
        lo, hi = words_needed_for_duration(10)
        assert lo < hi


# ── Chapters tests ───────────────────────────────────────────────────────────

class TestGenerateChapters:
    def test_starts_at_zero(self):
        chapters = generate_chapters(SAMPLE_SCRIPT)
        assert chapters[0]["time"] == "0:00"

    def test_returns_list_of_dicts(self):
        chapters = generate_chapters(SAMPLE_SCRIPT)
        assert isinstance(chapters, list)
        assert all(isinstance(ch, dict) for ch in chapters)

    def test_has_time_and_title(self):
        chapters = generate_chapters(SAMPLE_SCRIPT)
        for ch in chapters:
            assert "time" in ch
            assert "title" in ch


class TestFormatChaptersForDescription:
    def test_output_is_string(self):
        chapters = [{"time": "0:00", "title": "Intro"}, {"time": "3:00", "title": "Main"}]
        result = format_chapters_for_description(chapters)
        assert isinstance(result, str)
        assert "0:00 Intro" in result


# ── Thumbnail tests ──────────────────────────────────────────────────────────

class TestSuggestThumbnailText:
    def test_returns_list(self):
        result = suggest_thumbnail_text("5 Secrets of Ancient India")
        assert isinstance(result, list)
        assert len(result) > 0

    def test_each_suggestion_has_text(self):
        result = suggest_thumbnail_text("Ancient Mysteries Revealed")
        for s in result:
            assert "text" in s
            assert "style" in s
            assert "tip" in s

    def test_respects_max_chars(self):
        result = suggest_thumbnail_text("Some Title", max_chars=10)
        for s in result:
            assert len(s["text"]) <= 10

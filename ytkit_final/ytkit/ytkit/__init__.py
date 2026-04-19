"""
ytkit
~~~~~
A YouTube content creator toolkit for script analysis, SEO optimisation,
chapter generation, duration estimation, and thumbnail planning.

Basic usage::

    from ytkit import analyze_script, extract_keywords, generate_chapters

    script = open("my_script.txt").read()

    report   = analyze_script(script)
    keywords = extract_keywords(script, top_n=10)
    chapters = generate_chapters(script)

    print(report['estimated_duration_formatted'])   # e.g. "12:34"
    print(report['readability'])                     # e.g. "Moderate"

:license: MIT, see LICENSE for details.
"""

__version__ = "0.1.0"
__author__ = "ytkit contributors"
__license__ = "MIT"

# ── Script analysis ──────────────────────────────────────────────────────────
from ytkit.script import (
    analyze_script,
    word_count,
    sentence_count,
    flesch_kincaid_grade,
    extract_sections,
    pacing_analysis,
)

# ── SEO ───────────────────────────────────────────────────────────────────────
from ytkit.seo import (
    extract_keywords,
    generate_tags,
    score_title,
    format_description,
)

# ── Chapters ──────────────────────────────────────────────────────────────────
from ytkit.chapters import (
    generate_chapters,
    format_chapters_for_description,
)

# ── Duration ──────────────────────────────────────────────────────────────────
from ytkit.duration import (
    estimate_duration,
    format_duration,
    duration_to_seconds,
    words_needed_for_duration,
    WPM_SLOW,
    WPM_NORMAL,
    WPM_FAST,
    WPM_CONVERSATIONAL,
)

# ── Thumbnail ─────────────────────────────────────────────────────────────────
from ytkit.thumbnail import (
    suggest_thumbnail_text,
    thumbnail_text_guidelines,
)

__all__ = [
    # Script
    "analyze_script",
    "word_count",
    "sentence_count",
    "flesch_kincaid_grade",
    "extract_sections",
    "pacing_analysis",
    # SEO
    "extract_keywords",
    "generate_tags",
    "score_title",
    "format_description",
    # Chapters
    "generate_chapters",
    "format_chapters_for_description",
    # Duration
    "estimate_duration",
    "format_duration",
    "duration_to_seconds",
    "words_needed_for_duration",
    "WPM_SLOW",
    "WPM_NORMAL",
    "WPM_FAST",
    "WPM_CONVERSATIONAL",
    # Thumbnail
    "suggest_thumbnail_text",
    "thumbnail_text_guidelines",
]

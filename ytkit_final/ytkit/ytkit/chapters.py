"""
ytkit.chapters
~~~~~~~~~~~~~~
Auto-generate YouTube chapter markers from a video script.
"""

import re
import math
from typing import List, Dict, Optional


def generate_chapters(
    text: str,
    total_duration_seconds: Optional[int] = None,
    wpm: int = 130,
) -> List[Dict[str, str]]:
    """
    Auto-generate YouTube chapter markers from a script.

    Extracts section headings from the script and distributes them
    across the estimated (or given) total video duration.

    Args:
        text:                    Full script text with section headings.
        total_duration_seconds:  Known video duration in seconds. If None,
                                 it's estimated from word count.
        wpm:                     Narration speed in words per minute.

    Returns:
        List of dicts with keys ``time`` (e.g. ``"2:34"``) and ``title``.

    Example::

        >>> from ytkit.chapters import generate_chapters
        >>> chapters = generate_chapters(script_text)
        >>> for ch in chapters:
        ...     print(ch['time'], ch['title'])
        0:00 Introduction
        1:45 The Mystery Begins
        4:20 Ancient Evidence
    """
    from ytkit.script import extract_sections, word_count
    from ytkit.duration import estimate_duration, format_duration

    sections = extract_sections(text)

    if not sections:
        return [{"time": "0:00", "title": "Introduction"}]

    # Calculate cumulative word counts to estimate timestamps
    cumulative_words = []
    running_total = 0

    for section in sections:
        cumulative_words.append(running_total)
        running_total += word_count(section.get("content", ""))

    total_words = running_total or 1

    # Determine total duration
    if total_duration_seconds is None:
        total_duration_seconds = estimate_duration(word_count(text), wpm=wpm)

    chapters = []
    for i, section in enumerate(sections):
        fraction = cumulative_words[i] / total_words
        timestamp_secs = int(fraction * total_duration_seconds)
        chapters.append({
            "time": format_duration(timestamp_secs),
            "title": section["heading"],
            "seconds": timestamp_secs,
        })

    # Always start at 0:00
    if chapters:
        chapters[0]["time"] = "0:00"
        chapters[0]["seconds"] = 0

    return chapters


def format_chapters_for_description(chapters: List[Dict[str, str]]) -> str:
    """
    Format a list of chapter dicts into YouTube description text.

    YouTube renders clickable chapter links when the description
    contains timestamps in ``M:SS`` or ``H:MM:SS`` format starting from ``0:00``.

    Args:
        chapters: List of dicts from :func:`generate_chapters`.

    Returns:
        Formatted string ready to paste into the YouTube description.

    Example::

        >>> text = format_chapters_for_description(chapters)
        >>> print(text)
        0:00 Introduction
        1:45 The Mystery Begins
        4:20 Ancient Evidence
    """
    return "\n".join(f"{ch['time']} {ch['title']}" for ch in chapters)

"""
ytkit.script
~~~~~~~~~~~~
Script analysis utilities: word count, estimated reading level,
section extraction, and pacing insights.
"""

import re
import math
from typing import List, Dict, Optional, Tuple


def word_count(text: str) -> int:
    """Return the number of words in the text."""
    return len(re.findall(r"\S+", text))


def sentence_count(text: str) -> int:
    """Return an approximate sentence count."""
    # Split on ., !, ? followed by whitespace or end of string
    sentences = re.split(r"[.!?]+(?:\s|$)", text.strip())
    return max(1, len([s for s in sentences if s.strip()]))


def syllable_count(word: str) -> int:
    """
    Estimate the number of syllables in an English word.
    Uses a heuristic approach — accurate for most common words.
    """
    word = word.lower().strip(".,!?;:")
    if not word:
        return 0
    # Remove silent trailing 'e'
    if word.endswith("e") and len(word) > 2:
        word = word[:-1]
    # Count vowel groups
    vowels = re.findall(r"[aeiou]+", word)
    count = len(vowels)
    return max(1, count)


def flesch_kincaid_grade(text: str) -> float:
    """
    Calculate the Flesch-Kincaid Grade Level for the given text.

    Lower = easier to understand. YouTube narration ideally targets
    a grade level of 6–9 for broad audience appeal.

    Args:
        text: Input text.

    Returns:
        Grade level as a float (e.g., 8.2 = 8th grade reading level).
    """
    words = re.findall(r"[a-zA-Z']+", text)
    sentences = sentence_count(text)
    if not words or sentences == 0:
        return 0.0

    total_syllables = sum(syllable_count(w) for w in words)
    wps = len(words) / sentences  # words per sentence
    spw = total_syllables / len(words)  # syllables per word

    grade = 0.39 * wps + 11.8 * spw - 15.59
    return round(max(0.0, grade), 1)


def extract_sections(text: str) -> List[Dict[str, str]]:
    """
    Extract sections from a script based on common heading patterns.

    Detects:
    - Markdown headings (# Heading, ## Heading)
    - ALL CAPS lines (common in scripts)
    - Bracketed labels ([INTRO], [OUTRO], [HOOK])
    - Numbered sections (1. Title, 2. Title)

    Args:
        text: Script text.

    Returns:
        List of dicts with keys ``heading`` and ``content``.

    Example::

        >>> from ytkit.script import extract_sections
        >>> sections = extract_sections("# Introduction\\nWelcome...\\n# Part 1\\nIn 3000 BC...")
        >>> sections[0]['heading']
        'Introduction'
    """
    # Patterns to detect headings
    heading_patterns = [
        r"^#{1,3}\s+(.+)$",               # Markdown headings
        r"^\[([A-Z][A-Z\s]+)\]$",          # [BRACKETED] labels
        r"^(\d+[\.\)]\s+[A-Z].{3,60})$",  # Numbered sections
        r"^([A-Z][A-Z\s]{4,60})$",         # ALL CAPS lines
    ]
    combined_pattern = "|".join(heading_patterns)

    lines = text.split("\n")
    sections = []
    current_heading = "Untitled Section"
    current_content = []

    for line in lines:
        match = re.match(combined_pattern, line.strip())
        if match:
            # Save previous section
            if current_content:
                sections.append({
                    "heading": current_heading,
                    "content": "\n".join(current_content).strip(),
                })
            # Get matched group (first non-None)
            current_heading = next(g for g in match.groups() if g is not None).strip()
            current_content = []
        else:
            if line.strip():
                current_content.append(line)

    # Flush final section
    if current_content:
        sections.append({
            "heading": current_heading,
            "content": "\n".join(current_content).strip(),
        })

    return sections


def pacing_analysis(text: str) -> Dict[str, object]:
    """
    Analyse the pacing of a video script.

    Provides sentence length distribution, average sentence length,
    and a pacing verdict to help optimize narration flow.

    Args:
        text: Script text.

    Returns:
        Dict with pacing metrics and a human-readable verdict.
    """
    sentences = re.split(r"[.!?]+(?:\s|$)", text.strip())
    sentences = [s.strip() for s in sentences if s.strip()]

    if not sentences:
        return {"error": "No sentences found in text."}

    lengths = [len(re.findall(r"\S+", s)) for s in sentences]
    avg_len = sum(lengths) / len(lengths)
    short = sum(1 for l in lengths if l <= 8)
    medium = sum(1 for l in lengths if 9 <= l <= 20)
    long_ = sum(1 for l in lengths if l > 20)

    if avg_len < 8:
        verdict = "Very fast-paced. Good for hooks and action sequences. May feel choppy in explanatory sections."
    elif avg_len < 14:
        verdict = "Well-balanced pacing. Good mix of short punches and explanatory sentences."
    elif avg_len < 20:
        verdict = "Moderate pace. Consider breaking up longer sentences for easier narration."
    else:
        verdict = "Slow-paced. Long sentences may be hard to narrate naturally. Try splitting them."

    return {
        "total_sentences": len(sentences),
        "avg_sentence_length_words": round(avg_len, 1),
        "short_sentences": short,
        "medium_sentences": medium,
        "long_sentences": long_,
        "verdict": verdict,
    }


def analyze_script(text: str) -> Dict[str, object]:
    """
    Run a full analysis on a video script.

    Combines word count, duration estimate, readability, section
    extraction, and pacing into a single summary report.

    Args:
        text: Full script text.

    Returns:
        A dict containing all analysis results.

    Example::

        >>> from ytkit.script import analyze_script
        >>> report = analyze_script(open("my_script.txt").read())
        >>> print(report['estimated_duration_minutes'])
        8.3
    """
    from ytkit.duration import estimate_duration, format_duration

    wc = word_count(text)
    sc = sentence_count(text)
    fk = flesch_kincaid_grade(text)
    duration_secs = estimate_duration(wc)
    sections = extract_sections(text)
    pacing = pacing_analysis(text)

    # Readability label
    if fk <= 6:
        readability = "Easy (great for broad audiences)"
    elif fk <= 9:
        readability = "Moderate (suitable for most YouTube viewers)"
    elif fk <= 12:
        readability = "Intermediate (works for educated audiences)"
    else:
        readability = "Advanced (consider simplifying for better retention)"

    return {
        "word_count": wc,
        "sentence_count": sc,
        "section_count": len(sections),
        "sections": [s["heading"] for s in sections],
        "flesch_kincaid_grade": fk,
        "readability": readability,
        "estimated_duration_seconds": duration_secs,
        "estimated_duration_formatted": format_duration(duration_secs),
        "pacing": pacing,
    }

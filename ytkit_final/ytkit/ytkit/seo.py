"""
ytkit.seo
~~~~~~~~~
SEO utilities for YouTube videos: keyword extraction, tag generation,
title scoring, and description formatting.
"""

import re
import math
from collections import Counter
from typing import List, Dict, Tuple, Optional

# Common English stop words (lightweight, no NLTK dependency)
_STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "is", "was", "are", "were", "be", "been",
    "being", "have", "has", "had", "do", "does", "did", "will", "would",
    "could", "should", "may", "might", "shall", "can", "this", "that",
    "these", "those", "i", "you", "he", "she", "it", "we", "they", "me",
    "him", "her", "us", "them", "my", "your", "his", "its", "our", "their",
    "what", "which", "who", "whom", "when", "where", "why", "how", "all",
    "each", "every", "both", "few", "more", "most", "other", "some", "such",
    "no", "not", "only", "same", "so", "than", "too", "very", "just", "also",
    "as", "if", "then", "about", "into", "through", "after", "before",
    "between", "out", "up", "down", "over", "under", "again", "there",
    "here", "while", "during", "without", "within", "along", "following",
    "across", "behind", "beyond", "plus", "except", "until", "around",
    "near", "however", "although", "though", "since", "because", "while",
}

# Power words that improve CTR in YouTube titles
_POWER_WORDS = {
    "secret", "ultimate", "proven", "incredible", "shocking", "amazing",
    "powerful", "exclusive", "hidden", "revealed", "truth", "complete",
    "essential", "master", "guide", "best", "worst", "never", "always",
    "easy", "simple", "fast", "quick", "free", "new", "top", "real",
    "rare", "ancient", "lost", "forgotten", "unknown", "untold", "inside",
    "behind", "mystery", "myth", "fact", "surprising", "unexpected",
}

# Ideal YouTube title length range
_TITLE_MIN_LEN = 40
_TITLE_MAX_LEN = 70


def extract_keywords(
    text: str,
    top_n: int = 10,
    min_word_len: int = 4,
    include_bigrams: bool = True,
) -> List[Tuple[str, int]]:
    """
    Extract the most relevant keywords from a body of text.

    Uses TF-style frequency analysis after filtering stop words.
    Optionally includes two-word phrases (bigrams) for richer results.

    Args:
        text:            Input text (script, description, etc.)
        top_n:           Number of keywords to return.
        min_word_len:    Minimum character length for a word to qualify.
        include_bigrams: Whether to include two-word phrases.

    Returns:
        List of (keyword, frequency) tuples, sorted by frequency desc.

    Example::

        >>> from ytkit.seo import extract_keywords
        >>> extract_keywords("Ancient Egypt was a powerful civilization...", top_n=5)
        [('ancient egypt', 3), ('civilization', 2), ('powerful', 2), ...]
    """
    text_lower = text.lower()
    words = re.findall(r"[a-z']+", text_lower)

    # Filter stop words and short words
    filtered = [
        w for w in words
        if w not in _STOP_WORDS and len(w) >= min_word_len
    ]

    counts: Counter = Counter(filtered)

    if include_bigrams:
        # Generate bigrams from the filtered word list
        bigrams = [
            f"{filtered[i]} {filtered[i+1]}"
            for i in range(len(filtered) - 1)
        ]
        bigram_counts = Counter(bigrams)
        # Only include bigrams that appear more than once
        counts.update({k: v for k, v in bigram_counts.items() if v > 1})

    return counts.most_common(top_n)


def generate_tags(
    text: str,
    topic: Optional[str] = None,
    max_tags: int = 30,
    max_tag_words: int = 4,
) -> List[str]:
    """
    Generate a list of YouTube tags from script or description text.

    YouTube allows up to 500 characters total for tags. This function
    returns clean, deduplicated tags sorted by relevance.

    Args:
        text:          Source text to extract tags from.
        topic:         Optional explicit topic string to prioritize.
        max_tags:      Maximum number of tags to return.
        max_tag_words: Maximum words per tag phrase.

    Returns:
        List of tag strings.

    Example::

        >>> from ytkit.seo import generate_tags
        >>> tags = generate_tags("History of the Roman Empire...", topic="Roman Empire")
        >>> print(tags[:5])
        ['Roman Empire', 'roman history', 'ancient rome', ...]
    """
    tags = []

    # Add the explicit topic first (highest priority)
    if topic:
        tags.append(topic.strip())
        # Add individual words from the topic too
        topic_words = [w for w in topic.lower().split() if w not in _STOP_WORDS]
        tags.extend(topic_words)

    keywords = extract_keywords(text, top_n=50, include_bigrams=True)

    for kw, _ in keywords:
        word_count = len(kw.split())
        if word_count <= max_tag_words:
            # Title-case single words, keep phrases lowercase
            tag = kw.title() if word_count == 1 else kw
            if tag.lower() not in [t.lower() for t in tags]:
                tags.append(tag)

    # Deduplicate while preserving order
    seen = set()
    unique_tags = []
    for tag in tags:
        key = tag.lower()
        if key not in seen:
            seen.add(key)
            unique_tags.append(tag)

    return unique_tags[:max_tags]


def score_title(title: str) -> Dict[str, object]:
    """
    Score a YouTube video title for SEO and click-through potential.

    Evaluates: length, power words, numbers, question hooks,
    and emotional triggers.

    Args:
        title: The video title string to evaluate.

    Returns:
        Dict with keys: ``score`` (0–100), ``grade`` (A–F),
        ``feedback`` (list of strings), ``char_count`` (int).

    Example::

        >>> from ytkit.seo import score_title
        >>> result = score_title("5 Secrets of the Lost City of Mohenjo-Daro")
        >>> print(result['score'], result['grade'])
        82 B
    """
    score = 0
    feedback = []

    char_count = len(title)
    words = title.lower().split()

    # Length check (ideal: 40–70 chars)
    if _TITLE_MIN_LEN <= char_count <= _TITLE_MAX_LEN:
        score += 25
    elif char_count < _TITLE_MIN_LEN:
        score += 10
        feedback.append(f"Title is short ({char_count} chars). Aim for {_TITLE_MIN_LEN}–{_TITLE_MAX_LEN}.")
    else:
        score += 15
        feedback.append(f"Title is long ({char_count} chars). Consider trimming to {_TITLE_MAX_LEN} chars.")

    # Power words
    power_hits = [w for w in words if w.strip("?!.,") in _POWER_WORDS]
    if power_hits:
        score += min(20, len(power_hits) * 10)
    else:
        feedback.append("No power words detected. Add words like 'secret', 'hidden', 'truth', 'revealed'.")

    # Numbers (e.g., "7 Reasons", "Top 10")
    if re.search(r'\b\d+\b', title):
        score += 15
    else:
        feedback.append("Consider adding a number (e.g., '5 Facts', 'Top 3').")

    # Question hook
    if title.strip().endswith("?"):
        score += 10

    # Emotional / curiosity gap
    curiosity_hooks = ["why", "how", "what", "who", "when", "did you know", "ever wonder"]
    if any(hook in title.lower() for hook in curiosity_hooks):
        score += 10

    # Word count (3–9 words is ideal)
    if 3 <= len(words) <= 10:
        score += 20
    else:
        feedback.append(f"Word count ({len(words)}) is outside ideal range (3–10 words).")

    score = min(score, 100)

    grade_map = [(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D"), (0, "F")]
    grade = next(g for threshold, g in grade_map if score >= threshold)

    if not feedback:
        feedback.append("Great title! Well-optimised for search and clicks.")

    return {
        "score": score,
        "grade": grade,
        "feedback": feedback,
        "char_count": char_count,
        "word_count": len(words),
        "power_words_found": power_hits,
    }


def format_description(
    summary: str,
    chapters: Optional[List[Dict]] = None,
    links: Optional[Dict[str, str]] = None,
    hashtags: Optional[List[str]] = None,
    subscribe_cta: bool = True,
) -> str:
    """
    Generate a structured, SEO-friendly YouTube description.

    Args:
        summary:       2–3 sentence description of the video content.
        chapters:      List of dicts with keys ``time`` (str) and ``title`` (str).
        links:         Dict mapping label to URL (e.g. ``{"Website": "https://..."}``).
        hashtags:      List of hashtag strings (with or without ``#`` prefix).
        subscribe_cta: Whether to append a subscribe call-to-action.

    Returns:
        Formatted description string ready to paste into YouTube Studio.

    Example::

        >>> from ytkit.seo import format_description
        >>> desc = format_description(
        ...     summary="In this video we explore...",
        ...     chapters=[{"time": "0:00", "title": "Introduction"}],
        ...     hashtags=["history", "mystery"],
        ... )
    """
    parts = []

    # Opening hook — first 150 chars matter most for search snippets
    parts.append(summary.strip())
    parts.append("")

    # Chapters
    if chapters:
        parts.append("⏱️ CHAPTERS")
        for ch in chapters:
            parts.append(f"{ch['time']} — {ch['title']}")
        parts.append("")

    # Subscribe CTA
    if subscribe_cta:
        parts.append("🔔 Subscribe and hit the bell to never miss a video!")
        parts.append("")

    # Links
    if links:
        parts.append("🔗 LINKS")
        for label, url in links.items():
            parts.append(f"  {label}: {url}")
        parts.append("")

    # Hashtags (YouTube picks first 3 to display above title)
    if hashtags:
        formatted_tags = [
            f"#{h.lstrip('#').replace(' ', '')}" for h in hashtags
        ]
        parts.append(" ".join(formatted_tags))

    return "\n".join(parts)

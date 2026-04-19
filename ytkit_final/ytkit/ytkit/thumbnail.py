"""
ytkit.thumbnail
~~~~~~~~~~~~~~~
Thumbnail text suggestions and A/B variant generation.
"""

import re
from typing import List, Dict, Optional


# Emotional trigger categories for thumbnail text
_CURIOSITY = ["YOU WON'T BELIEVE", "THEY HID THIS", "THE TRUTH ABOUT", "NOBODY TALKS ABOUT"]
_NUMBERS = ["TOP {n}", "{n} FACTS", "{n} SECRETS", "{n} MYSTERIES"]
_CONTRAST = ["BEFORE vs AFTER", "MYTH vs REALITY", "THEN vs NOW"]
_REACTION = ["SHOCKING!", "MIND-BLOWING", "UNBELIEVABLE", "I WAS WRONG"]


def suggest_thumbnail_text(
    title: str,
    keywords: Optional[List[str]] = None,
    style: str = "curiosity",
    max_chars: int = 25,
) -> List[Dict[str, str]]:
    """
    Suggest short, high-impact text for YouTube thumbnail overlays.

    Thumbnail text should be 3–5 words max, high contrast, and
    complement (not repeat) the video title.

    Args:
        title:     The video title.
        keywords:  Optional list of topic keywords to draw from.
        style:     One of ``"curiosity"``, ``"number"``, ``"contrast"``,
                   ``"reaction"``, or ``"auto"``.
        max_chars: Maximum characters for the overlay text.

    Returns:
        List of suggestion dicts with keys ``text``, ``style``, and ``tip``.

    Example::

        >>> from ytkit.thumbnail import suggest_thumbnail_text
        >>> suggestions = suggest_thumbnail_text(
        ...     "The Lost City of Dwarka - India's Atlantis",
        ...     style="curiosity"
        ... )
        >>> suggestions[0]['text']
        'THEY HID THIS'
    """
    suggestions = []

    # Extract a strong noun from title (first non-stop-word capitalized word)
    title_words = re.findall(r"[A-Z][a-z]+", title)
    strong_noun = title_words[0] if title_words else "THIS"

    # Extract any number from title
    numbers = re.findall(r"\b(\d+)\b", title)
    n = numbers[0] if numbers else "5"

    def _trim(text: str) -> str:
        return text[:max_chars].strip()

    if style in ("curiosity", "auto"):
        for template in _CURIOSITY[:3]:
            text = _trim(template)
            suggestions.append({
                "text": text,
                "style": "curiosity",
                "tip": "Creates a knowledge gap. Works best for history/mystery content.",
            })

    if style in ("number", "auto"):
        for template in _NUMBERS[:2]:
            text = _trim(template.replace("{n}", n))
            suggestions.append({
                "text": text,
                "style": "number",
                "tip": "Numbers increase CTR by ~20% on average. Use with a close-up face.",
            })

    if style in ("contrast", "auto"):
        for template in _CONTRAST[:2]:
            suggestions.append({
                "text": _trim(template),
                "style": "contrast",
                "tip": "Contrast thumbnails work well for educational and before/after content.",
            })

    if style in ("reaction", "auto"):
        for template in _REACTION[:2]:
            suggestions.append({
                "text": _trim(template),
                "style": "reaction",
                "tip": "Reaction text pairs best with a surprised or shocked face image.",
            })

    # Add keyword-based suggestion if keywords provided
    if keywords:
        keyword_text = keywords[0].upper()[:max_chars]
        suggestions.insert(0, {
            "text": keyword_text,
            "style": "keyword",
            "tip": f"Direct keyword '{keywords[0]}' improves search-match recognition.",
        })

    return suggestions


def thumbnail_text_guidelines() -> str:
    """
    Return a printable cheat sheet of YouTube thumbnail text best practices.
    """
    return """
╔══════════════════════════════════════════════════════════╗
║           YOUTUBE THUMBNAIL TEXT BEST PRACTICES          ║
╠══════════════════════════════════════════════════════════╣
║  ✅ Keep it to 3–5 words maximum                         ║
║  ✅ Use ALL CAPS for punch                               ║
║  ✅ High contrast (white/yellow on dark, or vice versa)  ║
║  ✅ Font size readable at 120×90px (mobile thumbnail)    ║
║  ✅ Complement the title — don't repeat it               ║
║  ✅ Create a curiosity gap or promise a benefit          ║
║                                                          ║
║  ❌ Avoid full sentences                                 ║
║  ❌ Avoid thin/script fonts                              ║
║  ❌ Don't cover faces in the thumbnail image             ║
║  ❌ Avoid colour clashing with the title bar             ║
╚══════════════════════════════════════════════════════════╝
""".strip()

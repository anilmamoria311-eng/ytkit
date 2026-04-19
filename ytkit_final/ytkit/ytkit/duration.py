"""
ytkit.duration
~~~~~~~~~~~~~~
Estimate video duration from script word count.
"""

import math
from typing import Tuple


# Typical narration speeds (words per minute)
WPM_SLOW = 110       # Slow, deliberate (documentaries, meditation)
WPM_NORMAL = 130     # Standard narration
WPM_FAST = 160       # Fast-paced, energetic delivery
WPM_CONVERSATIONAL = 150  # Casual talking-head style


def estimate_duration(
    word_count: int,
    wpm: int = WPM_NORMAL,
    pause_factor: float = 1.15,
) -> int:
    """
    Estimate video duration in seconds from a word count.

    Adds a configurable pause factor to account for breaths,
    B-roll pauses, and natural pacing gaps in narration.

    Args:
        word_count:    Number of words in the script.
        wpm:           Narration speed in words per minute.
        pause_factor:  Multiplier to account for pauses (default 1.15 = +15%).

    Returns:
        Estimated duration in seconds (integer).

    Example::

        >>> from ytkit.duration import estimate_duration, format_duration
        >>> secs = estimate_duration(1500)
        >>> print(format_duration(secs))
        '13:21'
    """
    if wpm <= 0:
        raise ValueError("wpm must be a positive integer.")
    raw_seconds = (word_count / wpm) * 60
    return int(raw_seconds * pause_factor)


def format_duration(seconds: int) -> str:
    """
    Format seconds into a human-readable MM:SS or H:MM:SS string.

    Args:
        seconds: Duration in seconds.

    Returns:
        Formatted duration string.

    Example::

        >>> format_duration(754)
        '12:34'
        >>> format_duration(3725)
        '1:02:05'
    """
    seconds = max(0, int(seconds))
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def duration_to_seconds(duration_str: str) -> int:
    """
    Parse a duration string (``MM:SS`` or ``H:MM:SS``) into seconds.

    Args:
        duration_str: Duration string like ``"12:34"`` or ``"1:02:05"``.

    Returns:
        Total seconds as an integer.

    Example::

        >>> duration_to_seconds("12:34")
        754
    """
    parts = duration_str.strip().split(":")
    parts = [int(p) for p in parts]

    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    elif len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    else:
        raise ValueError(f"Invalid duration format: '{duration_str}'")


def words_needed_for_duration(
    target_minutes: float,
    wpm: int = WPM_NORMAL,
    pause_factor: float = 1.15,
) -> Tuple[int, int]:
    """
    Calculate how many words are needed to fill a target duration.

    Useful for planning script length before writing.

    Args:
        target_minutes: Desired video length in minutes.
        wpm:            Narration speed.
        pause_factor:   Pause factor applied during recording.

    Returns:
        Tuple of ``(min_words, max_words)`` representing a ±10% range.

    Example::

        >>> words_needed_for_duration(10)
        (1017, 1242)
    """
    raw_words = (target_minutes * wpm) / pause_factor
    return (int(raw_words * 0.90), int(raw_words * 1.10))

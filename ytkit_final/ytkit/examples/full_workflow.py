"""
examples/full_workflow.py
~~~~~~~~~~~~~~~~~~~~~~~~~
Demonstrates the complete ytkit workflow for a YouTube video.

Run with:
    python examples/full_workflow.py
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import ytkit

# ── Sample script ─────────────────────────────────────────────────────────────

SCRIPT = """
# Introduction
Five thousand years ago, a civilisation vanished without a trace.
They left behind cities, art, and a script no one has ever decoded.
This is the story of the Indus Valley Civilisation — and the mystery that haunts it.

# The Lost Cities
Mohenjo-Daro and Harappa were among the most advanced ancient cities on Earth.
They had running water, sewage systems, and standardised weights and measures.
Yet we still cannot read a single word they wrote.

# The Undeciphered Script
Over four thousand symbols have been discovered on seals, pottery, and tablets.
Scholars have attempted to decode them for over a century — all have failed.
Some believe the script represents a lost Dravidian language.
Others think it may be a system of counting or trade notation, not a language at all.

# Why It Matters
If we could decode the Indus script, it would rewrite the history of human civilisation.
It might reveal what these people believed, how they governed, and why they disappeared.
The script remains one of the greatest unsolved puzzles in archaeology.

# Conclusion
The Indus Valley Script is waiting to be decoded.
Perhaps you will be the one to unlock its secrets.
If this video sparked your curiosity, subscribe for more ancient mysteries.
"""

TITLE = "The Undeciphered Script That Could Rewrite History"
TOPIC = "Indus Valley Civilisation"


def divider(label):
    print(f"\n{'─' * 50}")
    print(f"  {label}")
    print('─' * 50)


# ── 1. Full Script Analysis ───────────────────────────────────────────────────

divider("📄 SCRIPT ANALYSIS")
report = ytkit.analyze_script(SCRIPT)

print(f"  Words            : {report['word_count']:,}")
print(f"  Sentences        : {report['sentence_count']}")
print(f"  Sections         : {report['section_count']}")
print(f"  Est. Duration    : {report['estimated_duration_formatted']}")
print(f"  Reading Level    : Grade {report['flesch_kincaid_grade']} — {report['readability']}")
print(f"  Pacing           : {report['pacing']['verdict'][:60]}...")

# ── 2. Title Scoring ──────────────────────────────────────────────────────────

divider("🏆 TITLE SCORE")
score_result = ytkit.score_title(TITLE)
print(f"  Title   : \"{TITLE}\"")
print(f"  Score   : {score_result['score']}/100  [{score_result['grade']}]")
print(f"  Length  : {score_result['char_count']} chars")
for tip in score_result['feedback']:
    print(f"  💡 {tip}")

# ── 3. Keyword Extraction ─────────────────────────────────────────────────────

divider("🔍 TOP KEYWORDS")
keywords = ytkit.extract_keywords(SCRIPT, top_n=8)
for kw, freq in keywords:
    bar = "█" * min(freq * 2, 30)
    print(f"  {kw:<30} {bar} ({freq})")

# ── 4. Tag Generation ─────────────────────────────────────────────────────────

divider("🏷️  YOUTUBE TAGS")
tags = ytkit.generate_tags(SCRIPT, topic=TOPIC, max_tags=20)
print(f"  {', '.join(tags)}")
print(f"\n  Total: {len(tags)} tags")

# ── 5. Auto Chapter Markers ───────────────────────────────────────────────────

divider("⏱️  CHAPTER MARKERS")
chapters = ytkit.generate_chapters(SCRIPT)
print(ytkit.format_chapters_for_description(chapters))

# ── 6. Duration Planning ──────────────────────────────────────────────────────

divider("🕐 DURATION PLANNING")
for target in [8, 10, 15]:
    lo, hi = ytkit.words_needed_for_duration(target)
    print(f"  {target:2d}-min video → {lo:,}–{hi:,} words needed")

# ── 7. Thumbnail Text Suggestions ────────────────────────────────────────────

divider("🖼️  THUMBNAIL TEXT IDEAS")
suggestions = ytkit.suggest_thumbnail_text(TITLE, style="auto")
for s in suggestions[:5]:
    print(f"  [{s['style']:<10}] \"{s['text']}\"")
    print(f"             ↳ {s['tip']}")

# ── 8. Full Description ───────────────────────────────────────────────────────

divider("📝 GENERATED DESCRIPTION")
description = ytkit.format_description(
    summary=(
        "Five thousand years ago, a civilisation vanished — leaving behind a script "
        "no one has ever decoded. In this video, we explore the mystery of the Indus "
        "Valley Script: what it might say, why it matters, and why it remains unsolved."
    ),
    chapters=chapters,
    hashtags=[TOPIC.replace(" ", ""), "ancienthistory", "mystery", "archaeology"],
    subscribe_cta=True,
)
print(description)

print("\n" + "═" * 50)
print("  ✅ ytkit workflow complete.")
print("═" * 50 + "\n")

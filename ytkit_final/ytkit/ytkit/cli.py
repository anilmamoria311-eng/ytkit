"""
ytkit.cli
~~~~~~~~~
Command-line interface for ytkit.

Usage::

    ytkit analyze my_script.txt
    ytkit score-title "5 Secrets of Ancient India Nobody Talks About"
    ytkit duration 1500
    ytkit tags my_script.txt --topic "Ancient India"
"""

import sys
import json
import argparse


def cmd_analyze(args):
    """Run full script analysis."""
    from ytkit import analyze_script, generate_chapters, format_chapters_for_description

    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.", file=sys.stderr)
        sys.exit(1)

    report = analyze_script(text)

    print("\n── SCRIPT ANALYSIS ─────────────────────────────")
    print(f"  Word count          : {report['word_count']:,}")
    print(f"  Sentence count      : {report['sentence_count']:,}")
    print(f"  Sections found      : {report['section_count']}")
    print(f"  Est. duration       : {report['estimated_duration_formatted']}")
    print(f"  Reading level       : Grade {report['flesch_kincaid_grade']} — {report['readability']}")
    print(f"  Pacing verdict      : {report['pacing']['verdict']}")

    if report['sections']:
        print(f"\n── SECTIONS ────────────────────────────────────")
        for s in report['sections']:
            print(f"  • {s}")

    chapters = generate_chapters(text)
    if len(chapters) > 1:
        print(f"\n── AUTO CHAPTERS ───────────────────────────────")
        print(format_chapters_for_description(chapters))

    print()


def cmd_score_title(args):
    """Score a YouTube title."""
    from ytkit import score_title

    result = score_title(args.title)
    print(f"\n── TITLE SCORE ─────────────────────────────────")
    print(f"  Title     : {args.title}")
    print(f"  Score     : {result['score']}/100  [{result['grade']}]")
    print(f"  Length    : {result['char_count']} chars, {result['word_count']} words")
    if result['power_words_found']:
        print(f"  Power words : {', '.join(result['power_words_found'])}")
    print(f"\n── FEEDBACK ────────────────────────────────────")
    for tip in result['feedback']:
        print(f"  💡 {tip}")
    print()


def cmd_duration(args):
    """Estimate video duration from word count."""
    from ytkit import estimate_duration, format_duration, words_needed_for_duration

    wc = int(args.words)
    secs = estimate_duration(wc, wpm=args.wpm)
    print(f"\n── DURATION ESTIMATE ───────────────────────────")
    print(f"  Words          : {wc:,}")
    print(f"  Speed          : {args.wpm} wpm")
    print(f"  Est. duration  : {format_duration(secs)}")

    print(f"\n── REVERSE LOOKUP ──────────────────────────────")
    for mins in [5, 8, 10, 15, 20]:
        lo, hi = words_needed_for_duration(mins, wpm=args.wpm)
        print(f"  {mins:2d} min video → {lo:,}–{hi:,} words")
    print()


def cmd_tags(args):
    """Generate YouTube tags from a script file."""
    from ytkit import generate_tags, extract_keywords

    try:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.", file=sys.stderr)
        sys.exit(1)

    tags = generate_tags(text, topic=args.topic, max_tags=30)
    print(f"\n── GENERATED TAGS ({len(tags)}) ──────────────────────")
    print(", ".join(tags))

    keywords = extract_keywords(text, top_n=10)
    print(f"\n── TOP KEYWORDS ────────────────────────────────")
    for kw, freq in keywords:
        bar = "█" * min(freq, 20)
        print(f"  {kw:<25} {bar} ({freq})")
    print()


def main():
    parser = argparse.ArgumentParser(
        prog="ytkit",
        description="YouTube content creator toolkit",
    )
    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")

    # analyze
    p_analyze = subparsers.add_parser("analyze", help="Full script analysis")
    p_analyze.add_argument("file", help="Path to script text file")

    # score-title
    p_score = subparsers.add_parser("score-title", help="Score a YouTube title")
    p_score.add_argument("title", help="The YouTube title to score")

    # duration
    p_dur = subparsers.add_parser("duration", help="Estimate video duration")
    p_dur.add_argument("words", help="Word count of your script")
    p_dur.add_argument("--wpm", type=int, default=130, help="Narration speed (default: 130)")

    # tags
    p_tags = subparsers.add_parser("tags", help="Generate YouTube tags from script")
    p_tags.add_argument("file", help="Path to script text file")
    p_tags.add_argument("--topic", default=None, help="Optional topic to prioritize in tags")

    args = parser.parse_args()

    if args.command == "analyze":
        cmd_analyze(args)
    elif args.command == "score-title":
        cmd_score_title(args)
    elif args.command == "duration":
        cmd_duration(args)
    elif args.command == "tags":
        cmd_tags(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

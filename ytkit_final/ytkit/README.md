# ytkit 🎬

**A YouTube content creator toolkit for Python.**  
Script analysis · SEO optimisation · Auto chapter markers · Duration estimation · Thumbnail planning

[![PyPI version](https://img.shields.io/pypi/v/ytkit.svg)](https://pypi.org/project/ytkit/)
[![Python Versions](https://img.shields.io/pypi/pyversions/ytkit.svg)](https://pypi.org/project/ytkit/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://img.shields.io/badge/tests-46%20passed-brightgreen.svg)](https://github.com/anilmamoria311-eng/ytkit/actions)

---

**ytkit** is a zero-dependency Python library that helps YouTube creators produce better content faster. Paste in your script and get back keyword insights, SEO-optimised tags, chapter markers, duration estimates, and thumbnail text ideas — all from pure Python with no API keys or internet connection required.

Built for:
- Documentary and educational channels
- Faceless narration channels (history, mystery, science)
- Developers building creator automation tools
- Anyone writing YouTube scripts who wants data-driven feedback

---

## Features

| Module | What it does |
|--------|-------------|
| `ytkit.seo` | Keyword extraction, tag generation, title scoring, description formatter |
| `ytkit.script` | Word count, readability grade, section detection, pacing analysis |
| `ytkit.chapters` | Auto chapter markers from script headings |
| `ytkit.duration` | Duration estimation, word-count planning |
| `ytkit.thumbnail` | Thumbnail text suggestions by style |
| `ytkit.cli` | Command-line interface for all features |

---

## Installation

```bash
pip install ytkit
```

**Zero external dependencies.** Uses Python standard library only (Python 3.8+).

---

## Quick Start

```python
import ytkit

script = open("my_script.txt").read()

# Full script analysis
report = ytkit.analyze_script(script)
print(report['estimated_duration_formatted'])  # "12:34"
print(report['readability'])                    # "Moderate (suitable for most YouTube viewers)"

# Score your title
result = ytkit.score_title("5 Ancient Secrets Nobody Talks About")
print(result['score'], result['grade'])         # 82 B

# Generate YouTube tags
tags = ytkit.generate_tags(script, topic="Ancient Egypt")
print(tags[:5])  # ['Ancient Egypt', 'ancient', 'egypt', 'history', ...]

# Auto chapter markers
chapters = ytkit.generate_chapters(script)
print(ytkit.format_chapters_for_description(chapters))
# 0:00 Introduction
# 2:14 The Mystery Begins
# 5:40 Ancient Evidence
# 9:12 Conclusion

# Thumbnail text ideas
ideas = ytkit.suggest_thumbnail_text("The Lost City of Dwarka", style="curiosity")
print(ideas[0]['text'])  # "THEY HID THIS"
```

---

## CLI Usage

ytkit ships with a command-line tool:

```bash
# Analyse a script file
ytkit analyze my_script.txt

# Score a YouTube title
ytkit score-title "5 Secrets of the Lost City of Mohenjo-Daro"

# Estimate duration from word count
ytkit duration 1500

# Generate tags from a script
ytkit tags my_script.txt --topic "Indus Valley"
```

### Example CLI output

```
── SCRIPT ANALYSIS ─────────────────────────────
  Word count          : 1,842
  Sentence count      : 127
  Sections found      : 6
  Est. duration       : 16:18
  Reading level       : Grade 7.8 — Moderate (suitable for most YouTube viewers)
  Pacing verdict      : Well-balanced pacing.

── AUTO CHAPTERS ───────────────────────────────
0:00 Introduction
2:14 The Mystery Begins
5:40 Ancient Evidence
9:12 The Debate
13:30 What It Means
15:50 Conclusion
```

---

## Module Reference

### `ytkit.seo`

#### `extract_keywords(text, top_n=10, min_word_len=4, include_bigrams=True)`

Extract the most relevant keywords from a body of text using frequency analysis with stop-word filtering.

```python
from ytkit.seo import extract_keywords

keywords = extract_keywords("Ancient Egypt was a powerful civilisation...", top_n=5)
# [('ancient egypt', 3), ('civilisation', 2), ('powerful', 2), ...]
```

#### `generate_tags(text, topic=None, max_tags=30)`

Generate YouTube tags from script text. Prioritises the explicit topic, then adds frequency-ranked keywords and bigrams.

```python
tags = generate_tags(script, topic="Roman Empire", max_tags=25)
```

#### `score_title(title) → dict`

Score a YouTube title for SEO and click-through potential. Returns score (0–100), grade (A–F), and actionable feedback.

```python
result = score_title("The Untold Truth About Ancient Rome")
# {'score': 78, 'grade': 'B', 'feedback': [...], 'power_words_found': ['untold', 'truth']}
```

#### `format_description(summary, chapters=None, links=None, hashtags=None, subscribe_cta=True)`

Generate a structured, SEO-friendly YouTube description ready to paste into YouTube Studio.

---

### `ytkit.script`

#### `analyze_script(text) → dict`

Run a complete script analysis. Returns word count, estimated duration, reading grade, sections, and pacing.

#### `flesch_kincaid_grade(text) → float`

Calculate the Flesch-Kincaid Grade Level. YouTube narration ideally targets grade 6–9.

#### `extract_sections(text) → list`

Detect sections from Markdown headings (`# Heading`), `[BRACKETED]` labels, ALL CAPS lines, or numbered sections.

#### `pacing_analysis(text) → dict`

Analyse sentence length distribution and return a pacing verdict.

---

### `ytkit.duration`

#### `estimate_duration(word_count, wpm=130, pause_factor=1.15) → int`

Estimate video duration in seconds. Includes a pause factor for natural recording pauses.

```python
from ytkit.duration import estimate_duration, format_duration

secs = estimate_duration(1500)
print(format_duration(secs))  # "13:21"
```

#### `words_needed_for_duration(target_minutes, wpm=130) → tuple`

Plan your script length before writing.

```python
lo, hi = words_needed_for_duration(10)  # (1017, 1243)
```

Predefined speed constants: `WPM_SLOW` (110), `WPM_NORMAL` (130), `WPM_FAST` (160), `WPM_CONVERSATIONAL` (150).

---

### `ytkit.chapters`

#### `generate_chapters(text, total_duration_seconds=None, wpm=130) → list`

Auto-generate chapter markers by distributing detected section headings across the estimated video duration.

#### `format_chapters_for_description(chapters) → str`

Format chapter list into YouTube-clickable description text (requires starting at `0:00`).

---

### `ytkit.thumbnail`

#### `suggest_thumbnail_text(title, keywords=None, style="curiosity", max_chars=25) → list`

Suggest short, high-impact thumbnail overlay text. Styles: `curiosity`, `number`, `contrast`, `reaction`, `auto`.

```python
suggestions = suggest_thumbnail_text(
    "The Mystery of the Bermuda Triangle",
    style="auto"
)
for s in suggestions:
    print(s['text'], '—', s['tip'])
```

---

## Full Workflow Example

See [`examples/full_workflow.py`](examples/full_workflow.py) for a complete end-to-end example including script analysis, title scoring, keyword extraction, chapter generation, duration planning, thumbnail ideas, and description formatting.

```bash
python examples/full_workflow.py
```

---

## Running Tests

```bash
pip install pytest
pytest tests/ -v
```

46 tests across all modules. Zero external dependencies required.

---

## Design Principles

- **Zero dependencies** — pure Python stdlib only. `pip install ytkit` and go.
- **Works offline** — no API keys, no internet, no rate limits.
- **Composable** — use individual functions or the full pipeline.
- **Well-documented** — every function has a docstring with type hints and examples.

---

## Contributing

Contributions are welcome! Please:

1. Fork the repo
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Add tests for any new functionality
4. Run `pytest tests/` to confirm all tests pass
5. Submit a pull request

Ideas for contributions:
- Hindi/multilingual keyword extraction support
- YouTube API integration (optional, behind a flag)
- Thumbnail A/B testing score comparison
- Shorts duration mode (60-second scripts)
- Export to JSON / Markdown report

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

*Built by creators, for creators.*

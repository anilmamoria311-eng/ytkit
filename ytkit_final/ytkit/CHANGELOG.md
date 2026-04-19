# Changelog

All notable changes to ytkit will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.1.0] — 2026-04-19

### Added
- `ytkit.seo` — keyword extraction, tag generation, title scoring, description formatter
- `ytkit.script` — word count, sentence count, Flesch-Kincaid grade, section detection, pacing analysis
- `ytkit.chapters` — auto chapter marker generation from script headings
- `ytkit.duration` — duration estimation, format utilities, word-count planning
- `ytkit.thumbnail` — thumbnail text suggestions with style modes
- `ytkit.cli` — command-line interface (`ytkit analyze`, `ytkit score-title`, `ytkit duration`, `ytkit tags`)
- 46 unit tests covering all modules
- Zero external dependencies — pure Python 3.8+ stdlib only
- Full example: `examples/full_workflow.py`

---

## Planned for [0.2.0]

- Hindi / multilingual stop-word support
- YouTube Shorts mode (60-second script optimisation)
- A/B title comparison scoring
- JSON and Markdown report export
- Optional YouTube Data API integration (search volume, competitor tags)

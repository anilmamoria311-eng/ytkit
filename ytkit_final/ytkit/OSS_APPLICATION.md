# Claude for OSS — Application Text
# Fill this into the form at: https://claude.com/contact-sales/claude-for-oss

---

## Project / Repository URL
https://github.com/anilmamoria311-eng/ytkit

---

## Describe your project and your role

ytkit is an open-source Python library for YouTube content creators. It provides
script analysis, SEO keyword extraction, tag generation, title scoring, auto
chapter marker generation, duration estimation, and thumbnail text planning —
all with zero external dependencies (pure Python stdlib, works offline).

I am the creator and primary maintainer of the project. I built ytkit to solve
a real problem I encountered while running my own YouTube channel, Kaal Darpan
(काल दर्पण), a Hindi-language documentary channel covering Indian and world
history, mystery, and ancient civilisations.

When producing video scripts I found myself doing the same manual tasks
repeatedly: estimating how long a script would run, extracting keywords for
tags, figuring out where to place chapter markers, scoring titles for CTR
potential. ytkit automates all of this from a single pip install with no
API keys or internet connection needed.

---

## Why it matters to the ecosystem

There are millions of independent YouTube creators globally, and a large
proportion of them — particularly in non-English markets like India — do not
have access to expensive SEO tools. ytkit is the only Python library focused
specifically on the offline, script-first part of the YouTube content workflow.

It is also intentionally designed to be extended: the multilingual keyword
extraction gap (Hindi, Urdu, Tamil, and other Indic languages) is called out
explicitly in CONTRIBUTING.md as a priority area, and the project is structured
to accept community contributions easily.

---

## How I use Claude in my work

I use Claude extensively across two areas:

1. **ytkit development**: Iterating on the library — adding new features,
   writing documentation, designing the CLI interface, and ensuring the
   codebase stays clean and well-tested.

2. **Kaal Darpan production**: Writing research-heavy Hindi narration scripts
   for documentary-style videos on topics like the Indus Valley Script, the
   Mahabharata war timeline, and ancient Indian astronomy. Claude helps me
   research, structure, and refine scripts that are typically 1,500–2,500 words.

Claude Max would allow me to run longer, more complex sessions without hitting
usage limits — particularly for large script drafts and extended coding sessions
where context continuity matters a lot.

---

## Contribution activity (last 3 months)

- Initial project creation: April 2026
- Modules shipped: seo, script, chapters, duration, thumbnail, cli
- Tests: 46 unit tests, all passing, CI via GitHub Actions
- Python version support: 3.8 – 3.12
- Dependencies: zero

Active development. Roadmap items for v0.2.0 include Hindi multilingual support,
YouTube Shorts mode, and optional YouTube Data API integration.

---

## Note to reviewer

I acknowledge that ytkit is a new project and does not yet have 5,000 GitHub
stars. I am applying via the "don't quite fit the criteria" pathway mentioned
on the application page.

The project fills a genuine gap — there is no comparable offline Python toolkit
for YouTube script-to-metadata workflows — and I am committed to maintaining
and growing it actively. I use it myself on every video I produce.

Thank you for considering my application.

# Contributing to ytkit

Thank you for considering a contribution! ytkit is a small, focused library
and we welcome improvements of any kind — bug fixes, new features, documentation,
or language support.

## Getting Started

1. **Fork** the repository on GitHub
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/anilmamoria311-eng/ytkit.git
   cd ytkit
   ```
3. **Install dev dependencies:**
   ```bash
   pip install pytest pytest-cov
   ```
4. **Run the tests** to confirm everything works:
   ```bash
   pytest tests/ -v
   ```

## Making Changes

- Create a new branch for your change:
  ```bash
  git checkout -b feature/your-feature-name
  ```
- Write your code with docstrings and type hints
- Add or update tests in `tests/test_ytkit.py`
- Confirm all 46+ tests still pass before submitting

## Pull Request Guidelines

- Keep PRs focused — one feature or fix per PR
- Update the README if your change adds or modifies a public function
- Add your change to the `__all__` list in `ytkit/__init__.py` if it's a new public function

## Ideas for Contributions

Here are areas where contributions would be especially welcome:

- **Multilingual support** — Hindi/Hinglish keyword extraction, stop-word lists for other languages
- **YouTube Shorts mode** — analysis tuned for 60-second vertical scripts
- **A/B title comparison** — compare two title variants side-by-side
- **Export formats** — JSON report, Markdown report, CSV tag export
- **Optional YouTube Data API integration** — fetch real search volume (behind a flag, not a hard dependency)
- **Thumbnail colour contrast checker** — ensure text is readable on background

## Code Style

- Follow PEP 8
- Use descriptive variable names
- Every public function needs a docstring with an `Example::` block

## Reporting Issues

Please use [GitHub Issues](https://github.com/anilmamoria311-eng/ytkit/issues) to report bugs or request features.
Include a minimal reproducible example wherever possible.

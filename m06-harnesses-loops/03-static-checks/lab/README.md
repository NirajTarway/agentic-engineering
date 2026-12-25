# Lab: let the tools find what tests and eyes miss

`src/tally/stats.py` is a quick first version. Its four tests pass. You will add a linter (ruff), a type checker (mypy) and one command that runs everything, then fix what they find, **without** loosening the tools.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python -m mypy --strict src
python check.py
```

**What you should see:** `pytest` shows `23 passed`; mypy reports `Found 6 errors in 1 file`; `check.py` ends with `4/15 checks passed`.

## Steps

1. **You:** run `python -m ruff check src tests` (default settings) and `python -m mypy --strict src`. Read every message. For two of them, say in a sentence what bug it points at (`stats.py` has real bugs the tests do not touch; start with the docstrings).
2. **You:** add configuration to `pyproject.toml`:
   - `[tool.ruff]` with `line-length = 110` (the given code has some long lines; up to 120 is allowed) and `[tool.ruff.lint]` with `select = ["E", "F", "I", "B", "UP"]`;
   - `[tool.mypy]` with `strict = true` and `files = ["src"]`.
3. **Agent:** give it the findings and the docstrings. Prompt: fix the **code** in `src/tally/stats.py` so ruff and mypy are clean; do not edit tests; do not add `# noqa`, `# type: ignore` or ignore rules; the docstrings say what each function should do. Plan first.
4. **You:** review the diff (M04-04). Some fixes **change behaviour** (a function that returned `None` now returns `0`): decide that each is right, using the docstring.
5. **You or Agent:** create `checks.py` that runs `ruff check src tests`, `mypy src` and `pytest -q`, shows each result, and **exits non-zero if any fails**. Use `sys.executable -m ...` so it uses your virtual environment.
6. **You:** try it. Add an unused import, run `python checks.py` and see it fail; then add a type error and see it fail; remove both.
7. **You:** `python check.py`.
   *What you should see:* every line ✔, `15/15 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ The given tests are untouched | you edited a test; fix the code |
| ✘ ruff selects ... / ✘ mypy runs in strict mode | the config in `pyproject.toml` is missing or incomplete |
| ✘ The configuration was not loosened | you ignored rules, excluded files, or added a mypy override; fix the code instead |
| ✘ No `# noqa` or `# type: ignore` | silence is not a fix |
| ✘ ruff / mypy finds nothing | run that command and read the message |
| ✘ average_cents ... / spend_by_payer ... / describe_top ... | a real bug the tools pointed at is still there |
| ✘ checks.py ... | it must exist, pass on clean code, and fail when a lint or type error is added |

> **Risk note.** `ruff --fix` edits files automatically. Commit first, and read the diff afterwards.

# Lab: tame a messy package

`src/qualitylab/` works (its 6 tests pass) but is full of problems: unused imports, unsorted imports, a shared default list, shadowed built-ins, old typing names, an old `.format`, odd formatting, a missing annotation, and a possible `None` passed to `round()`. You configure the tools, fix everything **without silencing anything**, and write one command that runs it all.

## Setup

```bash
uv venv
uv pip install -r requirements.txt
# fallback: python -m venv .venv ; activate ; pip install -r requirements.txt
source .venv/bin/activate       # Windows PowerShell: .venv\Scripts\Activate.ps1
```

**Before you change anything**, copy the whole folder to `original/` outside the lab (or `git init` and commit): you need the *original* findings for step 3.

## Steps

1. **You:** run `python -m pytest -q` (**what you should see:** `6 passed`), then `python -m ruff check src tests` and `python -m mypy src` with *no configuration*. **What you should see:** ruff reports about ten findings (the exact number depends on your ruff version); mypy reports 2 errors; `python -m ruff format --check src tests` says a file would be reformatted.
2. **You:** add to `pyproject.toml`: `[tool.ruff]` (`line-length = 88`, `target-version = "py311"`), `[tool.ruff.lint]` with `select = ["E", "F", "I", "B", "UP", "A"]`, and `[tool.mypy]` with `strict = true`. Run ruff again: `A002` now appears too.
3. **You: decide before fixing.** Copy `DECISIONS.template.md` to `DECISIONS.md` and write, for each rule code you see (include `F401`, `I001`, `B006`, `A002` and at least one `UP` rule), what it means and your decision: fix, ignore with a reason, or change the rule.
4. **Agent (optional):** ask an agent to fix the findings, with these rules: *no `# type: ignore`; no `# noqa` unless one named rule with a reason; no blanket `ignore` in the config; keep the tests unchanged; explain each fix.* **You:** read the diff. Did it change behaviour (the `seen=[]` fix, the renamed parameters: are callers updated)? Did `--fix` remove something that was needed? No agent? Use `python -m ruff check --fix src tests`, `python -m ruff format src tests`, and fix the rest by hand.
5. **You:** run the three tools and the tests until all are clean.
6. **You:** write `checks.py`: one script that runs `ruff check src tests`, `ruff format --check src tests`, `mypy src` and `pytest -q` and **exits non-zero if any of them fails**. Call the tools as `[sys.executable, "-m", "ruff", ...]` so it works inside any environment.
7. **You: prove it can fail.** Paste `import os` at the top of `stats.py`, run `python checks.py`, watch it go red, and remove the line.
8. **You:** answer the second section of `DECISIONS.md`.
9. **You:** run `python check.py`.

**What you should see:** `14/14 checks passed`. Before you start it shows `4/14`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| ruff is configured ... E, F, I, B, UP, A | one family is missing from `select` |
| no blanket ignore | the `ignore` list (or a per-file ignore) names a whole family or `ALL` |
| no silencing | a `type: ignore`, a `# ruff: noqa`, a `# noqa` with no code, or more than one `# noqa: CODE` |
| ruff check / ruff format / mypy / tests | run that command yourself; the last line of its output is shown |
| checks.py exists... | it fails: run `python checks.py` and read the last command it ran |
| checks.py can fail | it ignores the exit code of a tool; use `subprocess.run(...).returncode` |
| DECISIONS.md | a required code is missing, or the section is too short |

# Lab: build your own toolbox, then use it

Three things you build once and reuse: a **review prompt**, a **hook** that runs the linter after edits, and a small library of **working examples**. Then you give the agent a task and point it at your examples.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python -m ruff check .
python check.py
```

**What you should see:** `pytest` shows `2 failed, 19 passed` (the `total` command does not exist yet), `ruff` says `All checks passed!`, and `check.py` ends with `Score: 2/8`.

> **Risk note.** A **hook** runs a command automatically, on every matching event, **without asking you each time**. It is powerful and easy to get wrong: a hook that runs a destructive command, or `--fix` on files you did not expect, can change your work silently. Keep hooks small, read-only where possible, and commit before you turn one on. The one you write here only runs `ruff`.

## Steps

1. **You:** read `REVIEW_CHECKLIST_SOURCE.md`: the course's checks so far. Copy `prompts/review-checklist.template.md` to `prompts/review-checklist.md` and turn the source into a reusable prompt with **When to use**, a **Checklist** (short, checkable items; at least six) and an **Output format** for the answer. If your editor has a native skill or command feature, put a copy there too (see "In your tool").
2. **You:** add a **hook that runs `ruff` after each edit** (your editor's hook feature), or, if your editor has none, the portable fallback: a git pre-commit hook in `.githooks/pre-commit` that runs `python -m ruff check .` (and `git config core.hooksPath .githooks` to switch it on). Test it: introduce an unused import on purpose, trigger the hook, see it complain, then remove the import.
3. **You:** start `EXAMPLES/` with **two working examples** that show *your* project's patterns: `EXAMPLES/money_cents.py` (integer cents, no floats; include the negative-number trap) and `EXAMPLES/cli_subcommand.py` (how a CLI subcommand is added and tested). You may ask the agent to draft them from your description. Each file must **run** (`python EXAMPLES/money_cents.py`), print something, and pass `ruff`. Copy `EXAMPLES/README.template.md` to `EXAMPLES/README.md` and say, in one line each, what the example shows and when to point an agent at it.
4. **Agent:** give it `TASK.md` (the `total` subcommand), in a fresh session, with a prompt that **points at your examples** instead of re-explaining the patterns. Plan first; do not let it edit tests.
5. **You:** review the diff (M04-04). Did it follow the examples? Did your hook run?
6. **You:** copy `USED.template.md` to `USED.md`: the prompt you gave, what changed because of the examples, and what you would add to your library next.
7. **You:** `pytest`, `python -m ruff check .`, then `python check.py`.
   *What you should see:* every line ✔, `Score: 16/16`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ all tests pass | the `total` command is missing or wrong: read the first failure |
| ✘ ruff finds nothing to fix | run `python -m ruff check .` and fix the findings (your examples count too) |
| ✘ review checklist | needs the three sections and at least six real items |
| ✘ a hook that runs ruff | the hook file must exist **and** mention `ruff`; for JSON hook files the structure must match your editor's format |
| ✘ EXAMPLES/... runs | the file must exit cleanly and print something; fix the error shown in the hint |
| ✘ EXAMPLES/README.md | each example file named, with a line on what it shows and when to use it |
| ✘ USED.md | the prompt must name the example files |

`check.py` runs your example files (10-second limit). Read them first.

# Lab: one bug, three amounts of context

Same bug, same agent, three runs that differ **only in what you put in front of the agent**. You will save each result as a patch, compare, keep the best fix and write a hand-off note. Read `BUG_REPORT.md`: its wording is fixed.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main
git add -A
git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `2 failed, 21 passed` (the bug: negative amounts in the report), and `check.py` ends with `Score: 1/7`.

> **Risk note.** The agent edits code. Keep it on ask-before-edits and ask-before-commands. Between runs you reset with `git restore .`; commit first so you cannot lose anything you care about.

## Steps

1. **You:** run `pytest` and read the two failures. Open `src/tally/report.py` and `src/tally/cli.py`. Do you understand the bug before the agent does? (Try to say in one sentence what is wrong.)
2. **Agent, Run A: no context.** Fresh session. Paste **only** the sentence from `BUG_REPORT.md`. Do not mention files or tests. Let it work; approve its steps; note how it finds the code. Save its change: `git diff --output=runs/a.patch`. Then reset: `git restore .` (and delete any new file by name).
3. **Agent, Run B: too much context.** Fresh session. Give it the bug report **and** everything: the whole `src/`, `tests/` and `docs/` folders (paste or attach them all). Note whether it reads `docs/OLD_DESIGN.md` and what it does with it. Save `runs/b.patch`, reset.
4. **Agent, Run C: focused context.** Fresh session. Give it: the bug report, the **failing test output** (copy it from step 1), the **two files** `report.py` and `cli.py`, and **one line**: *"Money is whole cents (integers); negative amounts print with a leading minus."* Save `runs/c.patch`, reset.
5. **You:** apply the fix you want to keep (`git apply runs/c.patch`, or whichever run you judge best) and run `pytest`.
6. **You:** copy `CONTEXT.template.md` to `CONTEXT.md` and fill the table **from what actually happened** (the row labels are fixed). Then write **Differences** (why did the runs differ?) and **What I would do next time**.
7. **You:** copy `HANDOFF.template.md` to `HANDOFF.md`: the note you would give a *fresh* session that has to continue this project tomorrow. Under 25 lines.
8. **You:** `pytest`, then `python check.py`.
   *What you should see:* every line ✔ (`Score: 19/19`).

## If the check fails

| Line | Meaning |
|---|---|
| ✘ tests pass | the fix is not applied in the working tree |
| ✘ runs/x.patch saved | you reset before saving: redo that run, or save from the agent's last diff |
| ✘ 'Files changed' matches your patches | count `diff --git` lines in each patch |
| ✘ row ... filled | every run needs a value in every row |
| ✘ 'Tests pass first try' | start each cell with `yes` or `no` |
| ✘ HANDOFF.md ... | it needs *Done*, *Next* and *Gotchas*, and must stay short |

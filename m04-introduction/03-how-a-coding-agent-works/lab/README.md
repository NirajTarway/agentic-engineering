# Lab: the same request, four times

You will give the same short request to your agent in four separate sessions, save each result, and compare. Three runs are clean. In the fourth you first fill the agent's context with a long unrelated file. The agent writes the code; **you** observe, compare and decide what to keep.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` stops with `No module named 'tally.amounts'` (collection error), and `check.py` ends with `Score: 1/7`.

> **Risk note.** The agent writes code and `check.py` later **runs** it. Read each run's file before you run `check.py` (it executes the files in `runs/` in a separate process with a 10-second limit). Keep your agent on ask-before-edits and ask-before-commands.

## Steps

1. **You:** read `REQUEST.md`. The prompt is one sentence. Do not improve it: the missing detail is the experiment.
2. **Agent, run 1:** start a **fresh session** (no history). Paste the request as your first prompt. Let it write `src/tally/amounts.py` (and anything else it wants; note that).
   *What you should see:* an `amounts.py` that defines `parse_amount`.
3. **You:** read the file, do not run it blindly. Copy it to `runs/run1.py`. Write down: how big it is, which approach it took (Decimal? float? regex?), whether it added tests or comments you did not ask for.
4. **You:** reset. `git status` shows what the agent created. Delete each new file **by name** (for example `del src\tally\amounts.py`, or `rm src/tally/amounts.py`), and `git restore` anything it edited. Do not use a recursive or wildcard delete.
5. **Agent, runs 2 and 3:** repeat steps 2 to 4 in two more fresh sessions with the same words. Save `runs/run2.py` and `runs/run3.py`.
6. **Agent, overloaded run:** start another fresh session. **First** give it `noise/legacy_report.txt` (paste it, or ask it to read the file), say nothing about it, and then send the same request. Save the result as `runs/run4_overloaded.py`. Reset as before.
   *What you should see:* maybe a perfectly good function, maybe not. Both are findings: record what happened.
7. **You:** run `python check.py` once to see the comparison table at the bottom (what each run returns for inputs the tests do not cover).
8. **You:** copy `OBSERVATIONS.template.md` to `OBSERVATIONS.md` and write each section, concretely (names, inputs, outputs): what each run did, **what varied**, **what stayed the same**, and which version you keep and why. If the runs disagreed on a meaning (for example, what `12,50` means), say which meaning you would choose and why: that is a decision for the spec, not the agent.
9. **You:** copy the version you keep to `src/tally/amounts.py`. Run `pytest` and `python check.py`.
   *What you should see:* every line ✔, `Score: 13/13`, then the table.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ tests pass | no `src/tally/amounts.py`, or the kept version fails a clear case; `pytest` shows which |
| ✘ runs/runN.py saved or loads | copy the file in; it must import without errors and define `parse_amount` |
| ✘ OBSERVATIONS.md section | write concrete sentences; the check says how many words it expects |
| ✘ existing code and tests unchanged | restore with `git restore <file>` |

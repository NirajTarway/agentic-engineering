# Lab: the tests are green; now use the program

Tally's 19 tests all pass. You will use it like a real person, find what the tests never covered, and turn each finding into a regression test and a fix.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` shows `19 passed`, and `check.py` ends with `5/16 checks passed` (the normal case and two error cases already work).

> **Risk note.** Run your experiments in a **scratch folder** (for example `mkdir scratch && cd scratch`) with `--file` pointing inside it, so a bug cannot damage anything that matters. If you ask an agent to drive the program, tell it to stay in that folder and not to run anything but `python -m tally.cli`.

## Decisions already made (so the fixes are not up for debate here)

- An amount with **more than 2 decimal places** (`12.345`) is an **error** (exit code 2); nothing is saved.
- `inf`, `nan` and other non-numbers are errors, with a **one-line** message starting `error:` and **no traceback**.
- An **empty** data file means "no expenses yet".
- A **missing folder** or a **corrupt** data file is an error (exit code 2, one-line message). A failed `add` must **never overwrite** a file it could not read.

## Steps

1. **You (or Agent as the driver):** work in a scratch folder. Run `python -m tally.cli --file t.json add Asha Pizza 12.50`, then `list`. Then try to break it: odd amounts, an empty data file, a broken data file, a folder that does not exist. If an agent drives, ask it to **run commands and paste the real output**, not describe what it expects. At least **5 scenarios**.
2. **You:** copy `SCENARIOS.template.md` to `SCENARIOS.md` and record each scenario: the exact command, what you expected, what really happened, and a verdict (`ok` or `BUG`). You need at least 5 rows, at least 3 of them `BUG`.
3. **You:** for each bug, **write a regression test first** in `tests/test_manual_findings.py` (at least 3 tests, and they must **fail** on the current code: that is how `check.py` knows they are real).
4. **Agent:** give it `SCENARIOS.md` and the tests. Prompt: fix the bugs so the new tests pass; do not edit any existing test; keep the changes small. Plan first.
5. **You:** review the diff (M04-04), then **repeat your manual scenarios** with your own hands. Do not trust the agent's "it works".
6. **You:** `pytest`, then `python check.py`.
   *What you should see:* every line ✔, `16/16 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ Existing tests are untouched | you edited a given test file; new tests go in `tests/test_manual_findings.py` |
| ✘ SCENARIOS.md ... | fewer than 5 filled rows, fewer than 3 `BUG` verdicts, or a row with no observed output |
| ✘ Your new tests catch the original bugs | `check.py` runs your new tests against the **original** code in the `original/` folder; at least 3 must fail there |
| ✘ Real use: ... | `check.py` ran that scenario for real and the behaviour is wrong; run it by hand to see the output |

The `original/` folder is only for the checker. Do not edit it and do not copy from it.

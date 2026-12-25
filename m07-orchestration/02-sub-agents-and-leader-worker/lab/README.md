# Lab: lead three workers, and judge what they hand back

Tally needs a plain-text report (`REPORT_SPEC.md`). You are the **leader**: you write three short briefs and judge the results. The workers can be sub-agents, three separate sessions of your agent, or (if your tool has none of that) you playing each role in turn with a fresh start each time. What matters is the briefs and the independence of the tests.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` shows `19 passed`, and `check.py` ends with `1/23 checks passed`.

## Steps

1. **You:** read `REPORT_SPEC.md`. It is the contract all three workers share. Find the places where a careless reader could go wrong (ties, empty input, ordering).
2. **You:** copy `BRIEFS.template.md` to `BRIEFS.md` and write **three briefs**, each under 200 words with **Goal, Inputs, Done when, Return**:
   - **A (code):** writes `src/tally/report.py` from the spec. Must not touch tests.
   - **B (tests):** writes `tests/test_report_spec.py` from the spec **only**. It must **not** be given the implementation, and must not see `report.py`. Run B **before or without** looking at A's code, so the tests are independent evidence.
   - **C (review):** reads the spec, the code and the tests and reports findings (where, what, severity). It changes nothing.
3. **Agent:** run workers A and B, each in a **fresh** session or sub-agent with only its brief. Do **not** copy this folder's `mutants/` to any worker.
4. **You:** read what came back. Run `python -m pytest`. Fix problems **through the brief**, not by editing by hand: if a worker misread a rule, improve the brief and re-run it, or note it for the "brief fell short" section.
5. **Agent:** run worker C with its brief.
6. **You:** do your own review (M06-07), independent of C's. Copy `VERDICT.template.md` to `VERDICT.md` and fill it in: what C found, what you checked yourself, where a brief fell short, and your verdict.
7. **You:** `python check.py`.
   *What you should see:* every line ✔, `23/23 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ Brief X: all four fields filled / short and narrow | a field is missing or empty, or the brief is over 200 words |
| ✘ Brief A: gets the spec, and is told not to touch tests | name the spec in Inputs, and say the worker must not edit tests |
| ✘ Brief B: gets the spec only | B's Inputs mention `report.py` or `src/`; tests must come from the spec alone |
| ✘ Brief C ... | give the reviewer the spec, and ask for findings with severity or `file:line` |
| ✘ The implementation matches the spec on inputs the tests never use | a rule (ties, ordering, empty) is wrong in the code |
| ✘ Worker B's tests catch the buggy version ... | your tests pass on a wrong implementation: improve brief B |
| ✘ Verdict ... | a section is short or missing |

`check.py` tries three buggy versions (in `mutants/`) against the tests in a temporary copy; your project is not changed.

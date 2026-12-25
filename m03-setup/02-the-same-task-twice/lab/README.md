# Lab: the same task, twice

You will add one feature to Tally, **split an expense by shares**, two ways, then compare. A share is a whole number: with shares `{"Asha": 1, "Ben": 2}`, Ben pays twice what Asha pays.

The only fixed part is the interface, so both rounds can be tested the same way:

```python
# src/tally/shares.py
def split_by_shares(amount_cents: int, shares: dict[str, int]) -> dict[str, int]: ...
```

Everything else (what happens with odd cents, zero shares, bad input) is **yours to decide in round 2**.

## Setup

First copy this `lab/` folder somewhere outside the course repository (you are about to run `git init` in it).

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init && git add -A && git commit -m "baseline"
pytest
```

**What you should see:** `pytest` stops with `1 error during collection`: `ModuleNotFoundError: No module named 'tally.shares'` in `tests/test_shares_basic.py`. That red start is on purpose. (`pytest --ignore=tests/test_shares_basic.py` shows the 12 older tests pass.)

> **Risk note.** Keep your agent on "ask before edits and commands" (M03-01). Both rounds edit code. You will read the diff in each.

## The hidden tests

`edge-tests/test_edge_cases.py` holds 23 tests for the awkward cases. **The agent must not see them during a round**: a test you can see is a test you can tune the code to. So:

1. **You:** move the folder out of the project, next to it:
   ```bash
   mv edge-tests ../tally-holdout                       # macOS/Linux/Git Bash
   Move-Item edge-tests ..\tally-holdout                # Windows PowerShell
   git add -A && git commit -m "hide edge tests"
   ```
2. **You:** at the **end** of each round only, copy `../tally-holdout/test_edge_cases.py` into `tests/`, run `pytest`, write down how many edge tests passed, then delete that copy from `tests/` before you switch rounds.

Do not open the file before you finish round 1. (Reading it during round 2's spec writing would also spoil the point: you are meant to *think of* the edge cases.)

## Round 1: vibe (about 5 minutes)

3. **You:** `git switch -c vibe`.
4. **Agent:** give it one loose prompt, for example: *"Add splitting an expense by shares to Tally, in src/tally/shares.py, as split_by_shares(amount_cents, shares)."* Accept whatever it does. Approve the edits, do not review the diff. Stop the clock.
   *What you should see:* `tests/test_shares_basic.py` goes green.
5. **You:** `git add -A && git commit -m "vibe round"`. Then copy the edge tests into `tests/`, run `pytest`, and write down: edge tests passed (n of 23), files changed, and the diff size (`git diff --stat main`). Also write down how sure you felt **before** you ran the edge tests (1 to 5).
6. **You:** delete `tests/test_edge_cases.py`, then `git switch main`.

## Round 2: engineered (about 20 to 30 minutes)

7. **You:** `git switch -c engineered`. Copy `SPEC.template.md` to `SPEC.md`. Write the goal and **at least three acceptance criteria**, each one something a test could check. Think about: what if the money does not divide evenly? A person with zero shares? Nobody with any shares? Very large amounts? Money is in whole cents. Write an "out of scope" line.
8. **Agent:** give it `SPEC.md` and ask for a **plan only**: no edits yet. Ask it to list the questions it has and the cases it will test.
   *What you should see:* a plan and perhaps questions. Answer them in `SPEC.md`.
9. **You:** read the plan. Remove or change anything you disagree with. Say "go".
10. **Agent:** implement it, with tests for each criterion in a *new* file (for example `tests/test_shares_spec.py`). It may not edit existing tests.
11. **You:** **review the diff** line by line. Does every criterion have a test? Is any test too easy? Any floats in money maths? Run `pytest`. Then commit.
12. **You:** copy the edge tests into `tests/`, run `pytest`. If some fail, add the missing criterion to `SPEC.md`, and have the agent fix it. Write down edge tests passed, files changed, diff size, minutes and your confidence (1 to 5, with a reason).

## Compare and check

13. **You:** copy `COMPARE.template.md` to `COMPARE.md`, fill both columns, and write what you learned in your own words. Be honest: if round 1 passed everything, say so, and say how you would have known without the hidden tests.
14. **You:** with the edge tests in `tests/` and your files in place on the `engineered` branch (copy `COMPARE.md` over if you made it on another branch):
    ```bash
    pytest
    python check.py
    ```
    *What you should see:* every line ✔ and `Score: 16/16`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ all tests pass | read the first failure. If it names an edge test, your spec missed a case: add it to `SPEC.md` first, then fix the code |
| ✘ existing code and tests present and unchanged | an agent edited or deleted a protected file. `git restore <file>`. If `tests/test_edge_cases.py` is missing, copy it from `../tally-holdout` |
| ✘ shares.py exists | the function must live in `src/tally/shares.py` |
| ✘ SPEC.md / COMPARE.md lines | fill in the template; criteria need 5+ words each |

At the start the check shows `Score: 0/5` (nothing exists yet): that is expected.

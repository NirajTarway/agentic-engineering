# Lab: one task, three ways, and what it really cost

You will do the **same small Tally task three times** in three different ways, record what each cost (tokens if your tool shows them, otherwise attempts and minutes, **and your own review time**), and recommend one. The task is in `TASK.md`: add a `stats` command. No prices are used: compare **relative** usage.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
python check.py
```

**What you should see:** `check.py` ends with `1/12 checks passed`, and says `3 failed, 19 passed` for the pytest line (the 19 existing tests pass; the 3 acceptance tests for `stats` fail).

## The three approaches

1. **One long session.** Give the agent the whole task in a single conversation and keep going, with corrections, until it passes.
2. **Focused small sessions.** Split the task into small steps (for example: the numbers; the output format; the empty case), each in a **fresh** session with only the context it needs, and stop each session when its step is done.
3. **Parallel workers.** Two or three agents at once (for example in separate worktrees, M07-05), each given one part; you merge the results. If you cannot run agents in parallel, **estimate** this row from what you learned in M07-01 and mark its Source `estimated`.

Before each approach: `git switch -c <name>` from the baseline commit, so each starts from the same code. Before the first: **write your prediction** in `COST.md`.

## Steps

1. **You:** read `TASK.md`. Run `python usage_model.py --turns 30` and `python usage_model.py --turns 10 --sessions 3`. Why are the numbers so different?
2. **You:** copy `COST.template.md` to `COST.md` and write your **Prediction** (before measuring).
3. **You (and Agent):** do approach 1, 2 and 3 on the same task. For each record: usage (the tool's own figure; `n/a` if it shows none), **attempts** until `pytest tests acceptance` passed, **agent minutes** (wall-clock), and **review minutes** (your time reading the diff and the tests, and merging). Total = agent + review.
4. **You:** in the final state, keep your own tests in a **new** file `tests/test_stats.py`; `pytest tests acceptance` must pass.
5. **You:** fill in the **Model check** line, **What surprised me** and **Recommendation** (cite your own numbers).
6. **You:** `python check.py`.
   *What you should see:* every line ✔, `12/12 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ the stats task is done | acceptance tests fail: read TASK.md for the exact output format |
| ✘ at least two rows are measured | you may estimate one row at most |
| ✘ Total min = Agent min + Review min | check the arithmetic |
| ✘ the Model check numbers | `long=` and `focused=` must be the numbers `usage_model.py` printed |
| ✘ the Recommendation ... cites a number | quote a figure from your own table |
| ✘ no prices | compare tokens, attempts and minutes only |

## Honest limits

One task run once per approach is **an anecdote, not a benchmark**: results vary from run to run. `usage_model.py` is a simplified model (it ignores caching, and real tools may summarise old context), so use it to understand the *shape* of the cost, not to predict a bill.

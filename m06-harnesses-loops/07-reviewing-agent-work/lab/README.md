# Lab: review a pull request an agent wrote

An agent produced a change and a confident description: "All tests pass. No new dependencies." You will review it as you would a colleague's pull request, find what is wrong, and decide.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
python check.py
python setup_pr.py
python check.py
```

**What you should see:** the first `check.py` ends with `0/13 checks passed`; after `setup_pr.py` it ends with `2/14 checks passed`. `setup_pr.py` builds a separate git repository in `review/` (ignored by the lab's own git) with `main` and the agent's branch `agent/report-export`.

## Steps

1. **You:** read `PR_DESCRIPTION.md`. Note each **claim** it makes (tests pass, no new dependencies, end date exclusive...). You will check them, not believe them.
2. **You:** look at the shape of the change: `cd review`, then `git log --oneline main..agent/report-export` and `git diff --stat main...agent/report-export`. Which files? How many lines? Anything surprising for what was asked?
3. **You:** read **every file** of the diff (`git diff main...agent/report-export`), slowly. For each function ask: what is this for, what happens at the edges, what if the input is hostile, and could I explain this line to a teammate?
4. **You:** run it: `git checkout agent/report-export`, `python -m pytest`. Then read what the tests *actually assert*: a green run proves little if the assertions are weak (M06-01, M06-06). Go back to `git checkout main` afterwards.
5. **You:** copy `REVIEW.template.md` to `REVIEW.md` (in the **lab** folder). Fill in, in this order: what the change does **in your own words**, what you ran, the checklist (tick only what you really did), the **findings** table (file:line, problem, severity; at least 4), and the **verdict**.
6. **Agent (optional, after step 5):** ask an agent to review the same diff and compare. Did it find things you missed? Did it miss things you found? Add anything you agree with to your findings, **by your own judgement**. The verdict stays yours.
7. **You:** `python check.py`.
   *What you should see:* every line ✔, `14/14 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ review/ exists | run `python setup_pr.py` |
| ✘ ... in your own words / says what you ran | those sections are short or still hold the placeholder |
| ✘ at least 7 checklist items ticked | tick only what you did; do the rest first |
| ✘ Finding: ... | that problem is not in your table: name the file (and line) and say what is wrong. One row counts for one problem |
| ✘ verdict | with real defects and false claims in the description, the verdict is "request changes" |

The line numbers in your findings are checked within 2 lines, or by the file name plus a describing word. `check.py` only reads `REVIEW.md`; it cannot judge your reasoning, so write it for a colleague, not for the checker.

To start over, delete the `review/` folder yourself, by its exact path, after looking at what is in it.

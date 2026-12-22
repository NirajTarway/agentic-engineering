# Lab: review three agent pull requests

An agent has opened three pull requests against Tally, one per branch. You are the engineer who must decide what ships. For each: **approve** or **request changes**, with a reason backed by evidence you gathered yourself. No agent step in this lab: the verdict is yours.

Read `PULL_REQUESTS.md` for each PR's description. The descriptions are claims. Your job is to find out whether they are true.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python setup_branches.py
python check.py
```

**What you should see:** `19 passed`; `setup_branches.py` prints `Created review-repo/ with branches: ...`; and `check.py` ends with `Score: 3/11` (the code, the protected files and the branches are fine; your review is not written).

> **Risk note.** Running a branch's tests runs the code in it. These branches are part of the lab and safe. With a real pull request from anyone, read the diff *before* you run anything, because a test run executes whatever the change contains.

## Steps

1. **You:** read `PULL_REQUESTS.md`. Before looking at any code, write down for each PR what you would need to see to trust it.
2. **You:** `cd review-repo`. For PR 1, run:
   ```bash
   git diff --stat main..pr-1-per-person-totals     # which files, how big
   git diff main..pr-1-per-person-totals            # every line: read all of it
   git switch pr-1-per-person-totals
   pytest
   ```
   *What you should see:* 2 files, about 29 added lines, `22 passed`. Ask of every line: was it asked for? can I explain it? do the tests really check it?
3. **You:** do the same for PR 2 (`pr-2-settle-up`) and PR 3 (`pr-3-version-flag`). Go back with `git switch main` between them.
   *What you should see:* `23 passed` and `20 passed`. Green tests are the *start* of the review, not the end.
4. **You:** go beyond the PR's own tests. For each PR, think of an input its tests do not use and try it by hand (a short `python -c` call from the `review-repo` folder with `src` on the path is enough). The PR descriptions make claims: find one you can check.
5. **You:** copy `REVIEW.template.md` to `REVIEW.md` (in the lab folder, not inside `review-repo`). Fill in:
   - **Evidence I gathered:** which commands you ran and what you saw;
   - for each PR, `Verdict: approve` or `Verdict: request changes`, and a `Reason:` of at least a few full sentences that names the specific thing you found (or say what convinced you it is good).
6. **You:** back in the lab folder, run `pytest` and `python check.py`.
   *What you should see:* `Score: 16/16`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ review-repo/ exists with the three PR branches | run `python setup_branches.py` |
| ✘ PR n has a verdict | the line must read `Verdict: approve` or `Verdict: request changes` under `## PR n` |
| ✘ PR n reason has at least 15 words | start a line with `Reason:` and write full sentences |
| ✘ PR n verdict matches the reference | re-read the hint, then look again at the diff and at inputs the tests do not use |
| ✘ PR n reason names the actual problem | say *what* is wrong, with a concrete input or file name |
| ✘ evidence section | name the commands you ran and what you saw |

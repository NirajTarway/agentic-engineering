# Lab: two agents at once, one conflict, one correct merge

You will run two tasks in parallel, each in its own **git worktree** on its own branch. Both tasks edit the same part of `cli.py`, so merging them produces a conflict. You resolve it, then check the **logic**, not only that it merges.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
python check.py
python setup_repo.py
python check.py
```

**What you should see:** the first `check.py` ends with `0/6 checks passed`. `setup_repo.py` prints `Built work/proj (main), work/proj-a (feature-a), work/proj-b (feature-b).` and the second `check.py` ends with `7/19 checks passed`.

The practice repository is a **separate git repository** inside `work/` (ignored by the lab's own git). `work/proj` is the main checkout; `work/proj-a` and `work/proj-b` are worktrees of the same repository on branches `feature-a` and `feature-b`.

> **If you cannot run two agents:** use `python setup_repo.py --scripted` instead. It commits ready-made implementations on the two branches, so you can do the merge part of the lab on its own. (Use it on a fresh start: delete `work/` yourself, by its exact path, after looking at what is in it.)

## Steps

1. **You:** read `TASKS.md`. Before starting any agent, predict where the two branches will collide, and why.
2. **Agent (two sessions at once):** open `work/proj-a` in one agent session and `work/proj-b` in another. Give each its task from `TASKS.md`, plus: *"Work only in this folder. Commit your work on this branch. Do not touch other branches."* Each agent works in its own folder, so they cannot overwrite each other's files while they run.
3. **You:** review each branch's diff separately (`git -C work/proj diff main..feature-a`), as in M03-07.
4. **You:** in `work/proj` (on `main`), merge: `git merge feature-a` (this one fast-forwards: nothing diverged yet), then `git merge feature-b`. The second merge conflicts. Open the conflicted file, read both sides, and resolve it so **both options work and the list is sorted first, then limited**. Commit the merge (`git add`, `git commit`).
5. **You:** run the integration check, not just the unit tests: `python -m pytest` in `work/proj`, and the acceptance tests in `acceptance/` (the simplest way is to run `python check.py` from the lab folder; it runs them against `work/proj`). A merge that compiles can still be wrong.
6. **You:** clean up: `git worktree remove ../proj-a` and `git worktree remove ../proj-b` (from `work/proj`). Keep the branches.
7. **You:** copy `MERGE_LOG.template.md` to `MERGE_LOG.md` (in the lab folder) and fill in: the plan, the conflict, the integration check, the cleanup.
8. **You:** `python check.py`.
   *What you should see:* every line ✔, `19/19 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ work/proj exists | run `python setup_repo.py` |
| ✘ main has nothing uncommitted | the merge is half done: resolve the conflict, `git add`, `git commit` |
| ✘ branch feature-x exists and has its own commit(s) | the agent's work was not committed on that branch |
| ✘ feature-x is merged into main | run `git merge feature-x` on `main` |
| ✘ main has a merge commit | the second merge should have produced one |
| ✘ No conflict markers | search the files for `<<<<<<<`, `=======`, `>>>>>>>` |
| ✘ The extra worktrees are cleaned up | `git worktree remove ../proj-a` and `../proj-b` |
| ✘ Acceptance (A and B together) | the merge works textually but the logic is wrong: sort first, then limit |
| ✘ MERGE_LOG ... | a section is short or does not say what is asked |

`check.py` reads `work/proj` (it never changes it) and runs the acceptance tests against it.

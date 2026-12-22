# Lab: an over-eager "tidy up"

An agent has been asked to *"tidy up Tally"*. It does what over-eager agents do: along with harmless re-formatting, it quietly changes behaviour nobody asked it to change. You will catch it with git, keep the good part, undo the bad part, and leave a history someone can read.

To keep the lab tool-neutral and repeatable, the "agent" here is a script (`scripts/apply_bad_change.py`) that makes the same change every time. In Exercise 5 you can try it with your real agent.

## Setup

Copy this `lab/` folder somewhere **outside** the course repository (you will run `git init` in it).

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

**What you should see:** `12 passed`, and from `check.py` `Score: 6/16`. The six passing lines are the tests, the protected files, the two "reverted" lines (nothing has been changed yet), and the two git lines about a clean tree and an empty stash. Everything about your branch, your notes and your review is still to do.

> **Risk note.** Two git commands in this lesson can destroy work that is not committed: `git restore` (on a file) and `git reset --hard`. That is why you commit checkpoints and stash your own work first. The lab never needs `reset --hard`; do not use it here.

## Steps

1. **You:** write your own notes. Copy `NOTES.template.md` to `NOTES.md`, delete the placeholder line and write a line or two about what you would like to do next in Tally. **Do not commit it.** It stands for work you care about that is not committed yet.
2. **You:** make a branch for the task: `git switch -c tidy-up`.
   *What you should see:* `git branch` shows `* tidy-up`.
3. **You:** protect your uncommitted work: `git stash -u` (`-u` includes new, untracked files like `NOTES.md`).
   *What you should see:* `NOTES.md` has disappeared, and `git stash list` shows one entry.
4. **Agent (scripted):** run the "tidy-up": `python scripts/apply_bad_change.py`.
   *What you should see:* `changed src/tally/expenses.py` and `changed src/tally/cli.py`.
5. **You:** do **not** trust it. Run `pytest`, then `git status` and `git diff`.
   *What you should see:* **2 failed, 10 passed** (`test_rejects_non_positive_amount` and `test_bad_amount_exits_2`), and a diff over two files. Read every changed line. Sort each into: formatting only, or behaviour.
6. **You:** save the agent's work as a **checkpoint** before undoing anything: `git add -A` then `git commit -m "agent: tidy up (raw)"`. Your history now holds the agent's exact output, whatever you do next.
7. **You:** undo the **behaviour** changes only. Edit the two lines by hand (or use your editor's "revert this change" button on those lines): `amount_cents < 0` back to `amount_cents <= 0`, and `return 1` back to `return 2`. Keep the two wrapped lines.
   *What you should see:* `pytest` reports `12 passed`. `git diff HEAD~1` shows only the wrapping.
8. **You:** commit the fix: `git add -A` then `git commit -m "keep formatting, revert behaviour changes"`.
9. **You:** bring your notes back: `git stash pop`. Then commit them: `git add NOTES.md`, `git commit -m "add my notes"`.
   *What you should see:* `NOTES.md` is back, `git stash list` is empty.
10. **You:** copy `REVIEW.template.md` to `REVIEW.md`. Fill in **Kept** (what, and why it is safe), **Reverted** (what, and why it had to go) and **How I know** (the evidence: which tests, which diff). Commit it.
11. **You:** run `pytest` and `python check.py`.
    *What you should see:* `Score: 16/16`.

Look at your history with `git log --oneline`: baseline on `main`, then your checkpoints on `tidy-up`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ tests pass | a behaviour change is still there; `pytest` shows which |
| ✘ kept ... wrapped | you removed the formatting too. Re-apply that one hunk by hand |
| ✘ reverted ... | the behaviour line is still the agent's version |
| ✘ task branch / 2 commits / checkpoint | you worked on `main`, or did not commit the raw change in step 6. Start again from a fresh copy |
| ✘ clean working tree | something is not committed: `git status` |
| ✘ stash | you have not run `git stash pop` |
| ✘ NOTES.md | write it in step 1, before the agent step; at least a dozen words |
| ✘ REVIEW.md | each section needs full sentences |

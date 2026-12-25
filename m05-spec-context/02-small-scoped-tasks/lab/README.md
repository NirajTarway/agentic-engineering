# Lab: slice a feature, then do the first two slices

Feature: **multi-currency expenses** (read `FEATURE.md`). You will plan it as small task cards, then let your agent do **the first two cards only**, one commit each. The check looks at your git history to see whether each commit stayed inside the files its card named.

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

**What you should see:** `19 passed`, and `check.py` ends with `Score: 2/13` (tests pass and existing tests are unchanged; nothing else exists yet).

> **Risk note.** The agent edits code. Keep it on ask-before-edits and ask-before-commands. Make the commits yourself (or approve each commit command), so the history is what you intend.

## Steps

1. **You:** read `FEATURE.md`. Sketch the pieces in your own words: what has to change in the data, the logic, the command line? What depends on what?
2. **You:** copy `TASKS.template.md` to `TASKS.md` and write **4 to 7 task cards** in dependency order. Each card has: a **goal** (one outcome), **depends on**, **files likely touched** (list the files, in backticks, including a test file), **done when** (checkable), **out of scope**. A card should fit in one small diff you can review in a few minutes.
3. **You:** commit the plan on its own: `git add TASKS.md`, then `git commit -m "Plan: task cards"`.
4. **Agent, task 1:** give the agent **only card 1** (paste it; do not give it the other cards). Ask for a plan, then implementation, with a test. Tell it which files it may touch.
   *What you should see:* a small diff. Read it. Is every changed file listed on the card?
5. **You:** run `pytest`. Then commit: `git add -A`, then `git commit -m "Task 1: <what it did>"`. One card, one commit.
6. **Agent, task 2:** a **fresh session** (M04-03), only card 2. Same routine. Commit as `Task 2: ...`.
7. **You:** if a diff touched a file the card did not list, decide: was the **agent** drifting (revert that part), or was the **card** incomplete (fix the card in a separate commit)? Do not hide it.
8. **You:** `pytest`, then `python check.py`.
   *What you should see:* every line ✔ and `Score: 14/14` (your number of cards does not change the count).

Stop after task 2. The other cards stay as a plan.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ 4 to 7 task cards | cards must start `### Task N: title` and there must be 4 to 7 |
| ✘ every card has a ... | each card needs the field with enough words (goal and done-when: 5+; out of scope: 3+) |
| ✘ dependency order | a card depends on a later card: reorder |
| ✘ exactly one commit ... 'Task N' | the message must start `Task N`; and only one commit per card |
| ✘ commit stays inside its card's files | the hint names the files outside the card: revert them or fix the card |
| ✘ commit includes a test | each task ships with a test under `tests/` |
| ✘ existing tests unchanged | add new test files; never edit existing ones |

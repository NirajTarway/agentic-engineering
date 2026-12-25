# Lab: teach the project to the agent, then prove it

The agent starts this project knowing nothing about it. You will run one request **before** any instructions, write `AGENTS.md`, reset, and run the **same request again**. Then you compare. Read `REQUEST.md` first: it lists the three mistakes to watch for.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main
git add -A
git commit -m "baseline"
python tasks.py test
python check.py
```

**What you should see:** `python tasks.py test` fails with `No module named 'tally.money'`, and `check.py` ends with `Score: 2/7`.

> **Risk note.** The agent runs commands and edits files. Keep it on ask-before-edits and ask-before-commands. This lab includes a generated file the agent should *not* edit: watch for it in the diff.

## Steps

1. **You:** read `tasks.py` and `data/currencies.csv`. Note the project's real test command, where the money rule matters, and what is generated.
2. **Agent, "before":** in a **fresh session**, with **no instruction file** in the project, give the request in `REQUEST.md` exactly. Approve its steps one at a time and **watch**: which test command does it run? How does it handle the cents? Which file does it use to add JPY?
3. **You:** record what you saw. Then save its result if you want to compare (`git diff --output=before.patch`), and reset: `git restore .` and delete any new file by name (`git status` shows them).
4. **You:** write **`AGENTS.md`** in the lab folder with three sections: `## Commands`, `## Rules`, `## Never`. Prevent the mistakes you saw, plus the ones you can predict, in **specific, checkable** words. Keep it under 80 lines. If your editor does not read `AGENTS.md` (see the lesson's "In your tool"), add its thin tool-specific file that **points to** `AGENTS.md`; do not copy the rules into it.
5. **Agent, "after":** a **fresh session**, same request, same words. Watch the same three things.
6. **You:** review the diff against your `AGENTS.md`. Did the agent follow each rule? If it broke one, is the rule unclear, or missing, or ignored? Fix the *rule's wording* and rerun if needed.
7. **You:** copy `RERUN.template.md` to `RERUN.md` and write the three sections from what you actually saw (names, commands, files). If your agent made none of the mistakes before, say so, and say which rule you think is still worth having and why.
8. **You:** run `python tasks.py test` and `python check.py`.
   *What you should see:* every line ✔ (`Score: 19/19`, fewer or more lines if you add a tool file).

## If the check fails

| Line | Meaning |
|---|---|
| ✘ tests pass | read the first failure; the huge-amount test fails if money touched a float |
| ✘ money is integer arithmetic only | the hint names the line in `money.py` that uses `/`, `float()`, `round()` or a float literal |
| ✘ generated file matches the CSV | the generated file was edited by hand: `git restore src/tally/_generated/`, change the CSV, run `python tasks.py gen` |
| ✘ JPY was added in the CSV | add `JPY,¥,0` to `data/currencies.csv` and regenerate |
| ✘ AGENTS.md ... | each section needs specific words; the check also wants the exact commands and that every backticked path exists |
| ✘ every file path in AGENTS.md exists | a stale path: instruction files that lie are worse than none |

# Lab: vibe or engineer?

Ten tasks, ten decisions, each with a reason. There is no code to write. The skill is judgment, and it is **yours**: no agent step in this lab.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python check.py
```

**What you should see:** `4 passed` (they test the check script's own parsing), and `Score: 1/13`: only the "tests pass" line is green, because you have not written anything yet.

## Steps

1. **You:** read the lesson's "Deciding per task" table first.
2. **You:** open `TASKS.md`. For each task, ask: *who is hurt if this is wrong? how long will it live? who else depends on it? can I tell by looking whether it works?*
3. **You:** copy `DECISIONS.template.md` to `DECISIONS.md`. Delete the two example lines and write ten lines, exactly in this shape:
   ```text
   T1: vibe — <your reason in a full sentence>
   T2: engineer — <your reason in a full sentence>
   ```
   Where a task leaves something open, say what you assumed in the reason ("assuming the data is not personal...").
4. **You:** fill in the last section, **"The one factor that decides it for me"**: the single question you found yourself asking most, and why it outweighs the others.
5. **You:** run `python check.py`.
   *What you should see:* `Score: 19/19`. Six tasks have a clear answer and are compared with a reference. The other four are debatable: either answer passes if your reason is real (six or more words). The solutions discuss all ten.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ Tn answered with a reason | the line is missing, is not shaped like `Tn: vibe — ...`, or the reason is under six words |
| ✘ Tn matches the reference | one of the six clear-cut cases: ask "what happens if this is wrong, and who pays?" |
| ✘ "The one factor..." | write at least 15 words |

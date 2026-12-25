# Lab: three sessions, no memory, one feature

You will build a small feature in **three separate agent sessions**, each starting with a fresh context. The only thing that carries over from one session to the next is what you wrote down: `PLAN.md`, `PROGRESS.md`, and the code in git.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` shows `19 passed`, and `check.py` ends with `2/17 checks passed`.

## Steps

1. **You:** read `STEPS.md` (three dependent steps S1, S2, S3) and the acceptance tests in `acceptance/`. Decide **D1**: what label should an expense with no matching category get?
2. **You:** copy `PLAN.template.md` to `PLAN.md` and fill it in: goal, the three tasks, decision D1 (the label in quotes, and why), and the **rules every session follows** (at minimum: first read `PLAN.md` and `PROGRESS.md`; last, update both and commit with the task id).
3. **You:** copy `PROGRESS.template.md` to `PROGRESS.md` (keep the Session 1 template; you will fill it in at the end of the first session).
4. **Session 1 (Agent):** start a **fresh** session. Prompt: *"Read PLAN.md and PROGRESS.md and follow the rules in PLAN.md. Do the next unticked task."* Nothing else; do not explain the project yourself. The agent does S1, ticks it, writes the Session 1 entry, and commits with `S1` in the message.
5. **You:** review the diff and the two files. Is the entry accurate and the **Next** line concrete? Fix the notes yourself if not (they are your memory). Then run `python -m pytest acceptance/step1_test.py`.
6. **Session 2 (Agent):** close the session, open a **new** one, and use **exactly the same prompt**. It must find its way from the files alone. Review as in step 5 (`S2`).
7. **Session 3 (Agent):** again a fresh session, the same prompt (`S3`). Review.
8. **You:** `python check.py`.
   *What you should see:* every line ✔, `17/17 checks passed`.

If a session goes wrong because something was missing from the notes, **fix the notes** (and say so in the entry), then re-run the session. That is the point of the lab.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ PLAN.md ... | a section is missing or empty, a task is not ticked, D1 has no quoted label, or the rules do not mention both files |
| ✘ PROGRESS.md has at least 3 session entries | use the headings `### Session 1`, `### Session 2`, `### Session 3` |
| ✘ Sessions 1 to 3 each have ... | a field is empty (write "none" if nothing applies) |
| ✘ Next in session 1 points to S2 ... | a hand-off must name the next task by its id |
| ✘ git history | commit at the end of each session with `S1`, `S2`, `S3` in the message |
| ✘ Acceptance test for S_n | the code for that step is missing or wrong |
| ✘ The code uses the label recorded in decision D1 | the decision in `PLAN.md` and the code disagree |

`check.py` cannot tell whether your sessions were really fresh; it checks the evidence they should have left. Be honest with yourself.

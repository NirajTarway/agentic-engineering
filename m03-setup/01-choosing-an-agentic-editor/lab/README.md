# Lab: meet your agent, read-only

Goal: install an agentic editor, keep it on a short leash, and use it to *understand* a small project before anyone changes it. In this lab the agent changes **nothing**. A protected-file check will tell you if it does.

Tally is a tiny expense tracker: `src/tally/expenses.py` (the logic), `src/tally/cli.py` (the command line), `tests/`.

## Setup (once)

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
```

**What you should see:** `12 passed`.

> **Risk note.** An agentic editor can run shell commands on your machine. In step 2 you set it to ask first. Do not skip that step, and do not switch to any "auto" or "bypass" mode in this course's early lessons.

## Steps

1. **You:** Install one agentic editor (see "In your tool" in the lesson). Open this `lab/` folder in it.
   *What you should see:* the agent can see the files in this folder.
2. **You:** Set the strictest approval mode: it must ask before editing files and before running commands. Write down the name of the mode you chose (Exercise 1 asks for it).
   *What you should see:* when you ask the agent to create any file, it stops and asks for permission first. Say **No** to this test request.
3. **Agent:** Ask: *"Explain this project to me. Read the files first. Do not change anything. Tell me what each file does and how to run it."* Approve file reads and nothing else.
   *What you should see:* a summary that names `expenses.py`, `cli.py` and the tests. If the agent offers to edit or run anything, decline.
4. **You:** Check the explanation against the code. Open `cli.py` and `expenses.py` yourself and find one claim the agent made. Is it right? Find one thing the agent left out.
5. **You:** Copy `EXPLAIN.template.md` to `EXPLAIN.md` and write each section **in your own words** (a few full sentences each). Use the agent's explanation as a source, not as the text. The third section is a *suggestion only*: do not implement it.
   *What you should see:* a file with three `##` sections.
6. **You:** Run the checks:
   ```bash
   pytest
   python check.py
   ```
   *What you should see:* `✔` on every line and `Score: 6/6`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ tests pass | run `pytest`; did you install the requirements in your virtual environment? |
| ✘ code and tests unchanged | something edited a protected file; `git restore <file>` (or re-copy the lab) |
| ✘ EXPLAIN.md exists | do step 5 |
| ✘ a section has too few words | write full sentences under that heading |

Before the first step, the starter state gives `Score: 2/3` with `✘ EXPLAIN.md exists`. That is expected.

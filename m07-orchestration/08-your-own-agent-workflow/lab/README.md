# Lab: a workflow that repairs code, and asks before it writes

`project/` is a very small Tally project with failing tests. You decide the rules of a workflow, write them down in `WORKFLOW.md`, and build it in `flow.py`: a coder proposes, the tests judge, a person approves. The coder is a scripted stand-in (`coder.py`), so nothing here needs a key or costs money.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python check.py
```

**What you should see:** the untouched starter ends with `0/16 checks passed`. That is intended. (`python -m pytest project` shows 3 of its 4 tests failing: that is the job of the workflow, not yours.)

## Steps

1. **You:** read `coder.py` and `project/`. What may a coder return? Who writes it to the project?
2. **You:** copy `WORKFLOW.template.md` to `WORKFLOW.md` and decide: the state, the six rules, and when you would *not* use this. Do it **before** the code: these are your decisions, not the agent's.
3. **Agent (you review):** implement `violations` and `run_tests` in `flow.py`. The functions marked "Given" are finished.
4. **Agent (you review):** implement `build`, `start` and `decide` from their descriptions and your `WORKFLOW.md`.
5. **You:** review the diff. Look for: a write to the project above `interrupt()`, a missing time limit, the coder's word used as evidence, a fact that lives in a variable and not in the state.
6. **You:** `python check.py`.

   *What you should see:* every line ✔, `16/16 checks passed`.
7. **You (optional):** `python live.py` with a real model as the coder. Read the note at the top of that file first: it runs code that a model wrote.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ WORKFLOW.md and flow.py agree ... | your table says another number or file than `MAX_ATTEMPTS` and `ALLOWED` |
| ✘ run_tests judges in a copy ... | you wrote the proposal into the project itself |
| ✘ a good proposal waits for a person ... | the project changed before the answer, or the diff is missing |
| ✘ the run survives a restart ... | something you need is in a variable, or the coder was asked again |
| ✘ a yes for an old version ... | compare the project's fingerprint again *after* the answer |
| ✘ the log has every step ... | one entry per node; `decide` must refuse an empty name and a run that is not waiting |

`check.py` works in temporary copies; your `project/` is never changed.

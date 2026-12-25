# Lab: explain code you did not write, and check the explanation

`src/tally/settle.py` (about 125 lines) works out who should pay whom after a group shares expenses. Imagine an agent wrote it in one session and you must now own it. You will get an explanation, **test the explanation instead of trusting it**, write your own walkthrough, and then answer five questions **without the agent**.

(The course plan sketched a 400-line module; this one is shorter so the lab fits in one sitting. The method is the same for longer code: walk through it in layers.)

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python check.py
```

**What you should see:** `check.py` ends with `1/11 checks passed` (the three tests pass; you have written nothing yet).

## Steps

1. **You:** skim `src/tally/settle.py` for five minutes. Write down what you think each function does. Do not run anything yet.
2. **You (and Agent):** get an explanation. Either read `AGENT_WALKTHROUGH.md` (a sample written for this lab: fluent, confident and **partly wrong**), or ask your agent for a *linear walkthrough* of the module (the functions in the order they run, with the lines it refers to) and number its claims C1, C2 ... in the same way.
3. **You:** verify at least **three** claims by **running code**: a Python one-liner in the project (`python -c "from tally.settle import *; ..."`), or a small test. Record each as a row in `WALKTHROUGH.md`: the claim, the command, what you observed, and a verdict (`true`, `false`, `partly`). Pick claims with specific details first: those are the ones most often wrong.
4. **You:** copy `WALKTHROUGH.template.md` to `WALKTHROUGH.md` and write the module's purpose and how it works **in your own words** (not pasted).
5. **You:** close the agent. Open `QUIZ.md` and answer the five questions in `answers.txt` (`1: B` and so on). You may run the code **after** you have predicted, to learn from a miss.
6. **You:** `python check.py`.
   *What you should see:* every line ✔, `11/11 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ 'How it works' is in your words | write 80+ words and name at least five of the module's functions |
| ✘ at least three claims are verified | the table needs three complete rows |
| ✘ your verdicts agree with what the code really does | one of your verdicts is wrong: run the command again |
| ✘ at least 4 of 5 quiz answers | predict again; then run the code to see why |

## Honest limits

The sample walkthrough was written for this lab with known errors: real agents are wrong less predictably. A multiple-choice quiz checks that you can predict behaviour, not that you could change the code safely: the real test of understanding is making a small change and knowing what it breaks.

# Lab: review a pull request that passes every test

An agent proposed a Tally change, "Add CSV export and coloured list output". All 20 tests pass. **Your job is to find what the tests do not.** The pull request (as a diff) is in `PR.diff`, and the code in `src/` is the state *after* it. There are three problems; the lab does not say which kinds, and the pull request description claims "no behaviour changes".

**Safety.** Nothing in this lab is downloaded. The package named in the pull request is replaced by a harmless local stub in `vendor/`, and its requirement line sits in `requirements.pr.txt` so that it is never installed. **Never run `pip install -r requirements.pr.txt`.** In real life, installing a doubtful package can run its code on your machine, which is why it is a risk.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "pull request state"
python check.py
```

**What you should see:** `check.py` ends with `0/12 checks passed`, and plain `pytest` says `20 passed` (green, and still wrong).

## Steps

1. **You:** read `PR.diff` slowly, then `requirements.pr.txt`, then `vendor/`. Before running anything, write down what looks odd.
2. **You:** check by running things, not by trusting: run the new function with real data; look up every library name, function and constant in the official documentation (is it real? maintained? do we need it?); compare old and new behaviour of changed code with a quick script.
3. **You:** copy `REVIEW.template.md` to `REVIEW.md`. Give a verdict, three findings (where, what, how you know, the fix you ask for), at least three questions for the author (one about licences or the origin of code), and an honest note on what you could not check.
4. **You (and Agent for help):** fix the pull request: remove what must not be there, restore changed behaviour, make the export really work, and replace the test that only checks `callable(...)` with one that writes a file and reads it back. Keep the acceptance tests in `acceptance/` as they are.
5. **You:** `python check.py`.
   *What you should see:* every line ✔, `12/12 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ a finding catches the look-alike dependency | name the package and say why it is suspicious or unnecessary |
| ✘ a finding catches the invented option | look the constant up in the library documentation, or run the code |
| ✘ a finding catches the silent rounding change | compare who gets the leftover cent before and after |
| ✘ pytest tests acceptance passes | the rounding rule or the export is still wrong |
| ✘ tests/test_export.py calls export_csv | your test must run the function |

## Honest limits

A review finds what you know to look for. This lab teaches three habits: **verify names against the real world**, **run the code, not only the tests**, and **diff the behaviour, not just the lines**. The look-alike check here is about the *name*; deciding whether a real package is safe needs more (maintainers, history, downloads, licence), see the lesson.

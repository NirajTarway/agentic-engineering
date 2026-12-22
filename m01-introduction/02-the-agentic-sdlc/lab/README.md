# Lab: one feature through every phase

Feature: **export Tally's balances to a CSV file.** You will take it through seven phases of the agentic SDLC in miniature. In each phase you write one small artifact into `docs/`. The agent does the implementation (phase 4) and runs tests (phase 5); everything else is yours.

Start by reading `REQUEST.md` (what the treasurer wants) and `tests/test_export.py` (the team's tests, which fail for now).

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"   # your safety net (M00-03)
pytest
python check.py
```

**What you should see:** `pytest` stops with a collection error (`No module named 'tally.export'`), and `check.py` ends with `Score: 1/11`.

> **Risk note.** Keep your agent on ask-before-edits and ask-before-commands (M00-01). In phase 4 the agent edits files. Work on a branch: `git switch -c export-csv`.

## Steps

Each phase: copy the template from `templates/` into `docs/`, then fill it in **in your own words**.

1. **You, phase 1 (spec):** copy `templates/01-spec.md` to `docs/01-spec.md`. Turn `REQUEST.md` into a goal, **at least three testable acceptance criteria**, and what is out of scope.
2. **You, phase 2 (context):** `docs/02-context.md`. What must the agent know to do this well (file names, the signature, units, the rule about tests)? What will you deliberately leave out, and why?
3. **You, phase 3 (design):** `docs/03-design.md`. Your approach, one or two alternatives you rejected, and the risks. Ask the agent for ideas if you like, but the choice is yours.
4. **Agent, phase 4 (implementation), then You:** ask the agent to implement the feature from your spec and context (plan first, then your go). It must **add** `src/tally/export.py` and **not edit** existing files or tests. Review the diff, then record it in `docs/04-implementation.md`: your prompt, and what changed.
   *What you should see:* one new file, and `git status` shows nothing else changed.
5. **Agent, phase 5 (verification), then You:** have the agent run `pytest`, and run it yourself. Then **run the export by hand** once on a small dictionary of your own (the lesson shows how) and look at the file. Write `docs/05-verification.md`: checks, result, and *what you did not check*.
6. **You, phase 6 (review):** `docs/06-review.md`. Read the diff line by line. Write `Verdict: ship` or `Verdict: block` on the first line under the title, then your reasons. The verdict is yours alone.
7. **You, phase 7 (release):** `docs/07-release.md`: a short release note, and how you would undo it.
8. **You:** copy `PHASES.template.md` to `PHASES.md` and fill in all seven rows: what *you* own, what the *agent* did, and the artifact. Be specific to what happened in *your* run.
9. **You:** commit, then run `pytest` and `python check.py`.
   *What you should see:* every line ✔ and `Score: 28/28`.

To run the export by hand (step 5):

```bash
python -c "from pathlib import Path; from tally.export import export_balances_csv; export_balances_csv({'Smith, Jo': 5, 'Ben': -5}, Path('out.csv')); print(Path('out.csv').read_text())"
```

## If the check fails

| Line | Meaning |
|---|---|
| ✘ all tests pass | read the first failure; the export tests tell you exactly what is expected |
| ✘ existing code and tests unchanged | the agent edited a protected file: `git restore <file>` |
| ✘ docs/NN... | copy the template into `docs/`, then fill in each section with full sentences (the check says how many words) |
| ✘ at least 3 real acceptance criteria | each criterion is a list item of 5+ words that a test could prove |
| ✘ Verdict | the review needs `Verdict: ship` or `Verdict: block` |
| ✘ PHASES.md row | each row needs your part, the agent's part and the artifact |

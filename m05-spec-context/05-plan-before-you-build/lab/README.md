# Lab: review the plan, not just the code

Task: refactor `balances()` (see `REQUEST.md`). The code change is small. The lab is about the step *before* it: getting a plan, finding what is wrong in it, and correcting it **before** the agent edits anything.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `25 passed`, and `check.py` ends with `Score: 8/10`: the code is fine today; only your `PLAN.md` and `PROMPT.md` are missing.

> **Risk note.** The refactor edits code. Keep the agent on ask-before-edits. The dangerous mistakes in this lab are **quiet**: the tests stay green even if a public function disappears. Only your review and the API check catch it.

## Steps

1. **You:** read `REQUEST.md`, then `src/tally/balances.py` and `docs/PLUGINS.md`.
2. **Agent, plan only:** in a fresh session, give it the request and say: *"Do not edit any files. Give me a plan, your assumptions and any questions."* (If your tool has a plan mode, use it.) Save its plan somewhere (a scratch file is fine).
3. **You:** read **your agent's plan** and the sample `PLAN_FROM_AGENT.md`. For each step and each assumption, ask: *is this true? how would I check it? what breaks if it is wrong?* Check at least one claim by looking at the repo (search for callers, read `docs/PLUGINS.md`).
4. **You:** copy `PLAN.template.md` to `PLAN.md` and write it:
   - **Plan:** the steps you will accept (your own words, correcting the agent's);
   - **Assumptions:** the assumptions the plan makes, true or false;
   - **Corrections:** what is **wrong** in the plan, and what is true instead, with the evidence you found;
   - **Constraints:** at least three (for example: no new dependencies, keep the public API, files not to touch).
5. **You:** copy `PROMPT.template.md` to `PROMPT.md`: the prompt you will give the agent, in five parts (role, goal, context, constraints, done-when).
6. **Agent:** implement, using `PROMPT.md` and your corrected plan. Review the diff against `PLAN.md`: did it stay inside your constraints?
7. **You:** `pytest`, then `python check.py`.
   *What you should see:* `Score: 18/18`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ all tests pass | the refactor changed results: read the failing test |
| ✘ tests, requirements and project files unchanged | a test was edited, or a dependency was added |
| ✘ public API unchanged / `__all__` / legacy_net | a public function was removed or its signature changed. Tests do not catch this; `docs/PLUGINS.md` explains who needs it |
| ✘ no floating point | `balances.py` uses `/`, `float()`, `round()` or a float literal |
| ✘ PLAN.md ... Corrections | name each wrong assumption and the evidence; one concerns code that *looks* unused |
| ✘ PLAN.md constraints | list at least three, as bullets |
| ✘ PROMPT.md section | each of the five parts needs a few real words |

# Lab: bug #4412, one cent short in production

Support has a bug report and a log excerpt (`BUG_REPORT.md`, `incident/prod.log`). The test suite is green. You will **reproduce** the bug with a failing test before any fix, **isolate** the commit that introduced it with `git bisect`, **fix** it (with your agent, under your review), **prove** the fix, and write a short **blameless incident report**. The steps give goals and checkpoints, not exact prompts.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python check.py
python setup_repo.py
python check.py
```

`setup_repo.py` builds `work/tally-prod`, a small git repository of eight commits (it refuses to overwrite an existing folder). You work **inside `work/tally-prod`** for the code and tests, and at the lab root for `INCIDENT.md`.

**What you should see:** the first `check.py` ends with `1/16 checks passed`; after `setup_repo.py`, `5/16 checks passed`.

## Checkpoints

1. **Read the evidence (you).** `BUG_REPORT.md` and `incident/prod.log`. Which amounts are wrong, which are right? Write down your **hypothesis** before looking at code.
2. **Reproduce (you, agent may draft).** In `work/tally-prod/tests/` write `test_repro_cent.py`: a test that fails for the amounts in the log. Run it and read the failure: is it failing for the right reason (an assertion about the amount, not an import error)? **Do not fix anything yet.**
3. **Isolate with git bisect (you).** Find the first bad commit. Three traps (all real):
   - `git bisect run` checks out *old* commits. A test file that is **committed** at HEAD does not exist in old commits and will make every old commit look bad. Keep your repro test **untracked** (not yet committed) while you bisect; untracked files survive checkouts.
   - The test may only use features that **existed** in the old commits. The first commit had no KWD; a test that needs KWD makes bisect blame the commit that added it. Use USD amounts in the repro test, and put anything else in a separate test file.
   - Finish with `git bisect reset`.
   Typical: `git bisect start HEAD <first-commit>` then `git bisect run python -m pytest -q tests/test_repro_cent.py`.
4. **Commit the failing test** (now it may be tracked) **before** the fix.
5. **Fix (agent implements, you review).** Ask for the *cause*, not a patch for the symptom. Reject "shotgun" fixes: rounding the result, special-casing amounts, touching other files, editing existing tests. Review the diff as in M03-07. The right fix is small and in one file.
6. **Prove.** Your repro test fails on the bad commit, passes on its parent and on HEAD; the whole suite passes; the old tests are unchanged. Add a test for the dinar amount in a separate file.
7. **Write `INCIDENT.md`** from `INCIDENT.template.md` at the lab root: blameless, with the introducing commit's hash, the timeline, the root cause, how it was found, the fix, at least two prevention actions, and what went well and what did not (including how you used and controlled the agent).
8. **Check.** `python check.py`.
   *What you should see:* every line ✔, `16/16 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ the test FAILS on the bad commit, for the right reason | your test must fail with an assertion about the amount, not an import or name error |
| ✘ the test PASSES on the commit just before the bad one | your test uses something that did not exist yet (KWD?) or is wrong |
| ✘ reproduce first | commit the test before the commit that changes `src/` |
| ✘ the existing tests were not changed | never edit the old tests to make them pass |
| ✘ the fix is small and focused | only `money.py`, at most 12 changed lines (line-ending changes are ignored) |
| ✘ HEAD parses every amount in a wider probe | your fix handles the log's amounts only: find the cause, not the symptom |
| ✘ the Root cause names the commit | give at least 7 characters of the hash `git bisect` printed |

## Honest limits

This bug has one clean cause and one introducing commit, which is the friendliest kind. Real incidents may have several causes, no good commit to bisect to, or a bug that appears only in production data. The method is the same: reproduce first, narrow down, fix the cause, prove it.

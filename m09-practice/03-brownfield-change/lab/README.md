# Lab: a feature in Ledgerly, an old codebase nobody understands

**Ledgerly** is a small personal ledger written in 2019 by someone who has left. It has global state, no tests, mixed styles and a few odd behaviours (about 200 lines here; the course plan sketched 600, but the method is the same and 200 fits the lesson). Dave's feature request is in `FEATURE_REQUEST.md`. **You may not break anything**, and "anything" includes the odd parts.

The steps give goals and checkpoints, not exact prompts. Nothing here needs a network.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "Ledgerly as found"
python check.py
```

`original/` is an untouched copy of the code for the checks: **never edit it**. All your work goes in `ledgerly/`, `tests/` and the documents.

**What you should see:** `check.py` ends with `2/12 checks passed`.

## Checkpoints (commit at each)

1. **Read before you ask.** Skim every file in `ledgerly/` yourself for 15 minutes and write down what you think the program does. Only then ask your agent for a **map** of the codebase (entry points, data flow, global state, odd behaviour): you will **check** it.
2. **Map (you).** Copy `CODEBASE_MAP.template.md` to `CODEBASE_MAP.md`. Fill in entry points, data flow and global state, and list **at least five quirks**, each with the real line of the original (`file.py:LINE`) and the name of the test that pins it. Anything the agent told you that you could not confirm by reading or running goes under "What I could not work out".
3. **Characterisation tests (you, agent drafts).** In `tests/test_characterisation.py` write at least ten tests that pin what the code does **today**: run it, see what it returns, write that down as the expectation, even when it looks wrong. They must **pass on the original code**. Use `data/sample.csv` and call `core.reset()` between tests (global state!). The check later tries eight deliberate changes to the original behaviour and expects your tests to notice at least seven.
4. **Commit the tests** before you touch the code.
5. **Feature (agent implements, you review).** Make the smallest safe change that satisfies `FEATURE_REQUEST.md` and the acceptance tests in `acceptance/` (do not edit them). Add new code next to the old; do not rewrite the old. Review the diff as in M06-07 and M08-03: did it touch anything it should not have?
6. **Prove nothing else changed.** Run your characterisation tests on the changed code: they must still pass. (`check.py` also runs them on `original/`.)
7. **Leave it a little better.** A docstring or a comment that explains a quirk you learned. Do not fix oddities you were not asked to fix.
8. **Write `CHANGES.md`** from `CHANGES.template.md`: what you changed and why, what you left alone on purpose, how you know nothing else changed, what you improved.
9. **Check.** `python check.py`.
   *What you should see:* every line ✔, `12/12 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ the feature's acceptance tests pass | read the failing test's name; the contract is in `FEATURE_REQUEST.md` |
| ✘ your characterisation tests also pass on the ORIGINAL code | a test describes behaviour the original did not have: you may have written what you *wished* it did |
| ✘ your tests notice N of 8 deliberate changes | the hint names the unpinned behaviours: add a test for each |
| ✘ 5+ quirks ... | each needs `file.py:LINE` in the original, in range, and `Verified by: test_name` naming a test that exists |
| ✘ the smallest safe change | you altered or deleted more than 12 original lines: add instead of rewrite |

## Honest limits

Eight mutants are a sample, not proof that your tests catch every change. The point is the habit: **map, pin, change small, prove**. The check cannot tell whether your map is *true* beyond the lines you cite and the tests you name.

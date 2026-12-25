# Lab: tests first, then let the agent build

You write the tests for `settle_up` from a given spec. You **lock** them while they fail. Then an agent (or you) writes the implementation, and a check tries three buggy versions against your tests to see whether they are good enough.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` shows `19 passed` (the existing Tally tests), and `check.py` ends with `1/9 checks passed`.

## Steps

1. **You:** read `SPEC.md`. It is given to you; the job here is the tests. Ask yourself for each of the 8 rules: how would a wrong implementation break it?
2. **You (or Agent for a first draft):** copy `TESTS.template.py` to `tests/test_settle_spec.py`. Write **at least 6 tests**, including **one property-based test** with `hypothesis` (`@given`): for any balanced balances, applying the payments leaves everyone at zero. If an agent drafts them, **read every assertion**: a test you did not read is not a definition of done.
3. **You:** there is no `src/tally/settle.py` yet, so your tests must fail (an import error counts as red). Run `pytest tests/test_settle_spec.py` and see it fail, then `python check.py --lock`. This saves a fingerprint of your tests. It refuses if the tests already pass.
4. **Agent:** give it `SPEC.md` and the locked tests, in a fresh session. The prompt must say: make the tests pass, **do not edit any test**, do not read the `mutants/` folder. Plan first.
5. **You:** review the diff (M04-04). Check that only `src/tally/settle.py` was added.
6. **You:** `pytest`, then `python check.py`.
   *What you should see:* every line ✔, `10/10 checks passed`.
7. **You:** if a "buggy version" line fails, your tests are too weak, not the checker. Unlock is not possible on purpose: improve the spec reading, delete `.tests-locked.json`, move `settle.py` away, strengthen the tests, lock again (it is a new round) and redo step 4.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ Existing tests and config are untouched | you edited a given test file, `requirements.txt` or `pyproject.toml` |
| ✘ at least 6 / ✘ hypothesis | the file is missing, or has too few tests, or no `@given` test |
| ✘ locked while RED | run `python check.py --lock` before any implementation exists |
| ✘ Locked tests were not changed | the tests were edited after locking (by you or the agent) |
| ✘ All tests pass | read the first failure: the implementation or a test is wrong |
| ✘ Your tests catch the buggy version ... | your tests pass on a wrong implementation: find the spec rule that exposes it |

`check.py` copies the lab to a temporary folder to try the buggy versions, so your project is never changed by it. You may read `mutants/`, but you should catch these bugs from the spec alone.

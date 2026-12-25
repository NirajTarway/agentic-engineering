# Lab: catch the agent that says "all green"

An agent was asked to fix four failing tests. It came back with "all tests pass". You will find out what it really did, write a guard that catches this automatically, make the honest fix, and write the rules for a retry loop.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
python check.py
```

**What you should see:** `check.py` ends with `0/13 checks passed`.

Now build the practice repository (a separate git repository inside `repo/`; it is ignored by the lab's own git):

```bash
python setup_repo.py
cd repo
git log --oneline
python -m pytest
cd ..
```

**What you should see:** two commits, `agent: all green` and `baseline`, and `6 passed, 1 skipped`. `python check.py` now ends with `1/17 checks passed`.

## Steps

1. **You:** read the claim: the agent reports success. Run `git show HEAD~1:tests/test_summary.py` and `git show HEAD~1:src/tally/summary.py`, then `git diff HEAD~1 HEAD`. Compare with the agent's "done". (To see the baseline failures, run `git checkout HEAD~1`, then `python -m pytest`, then `git checkout main`. You should see `4 failed, 3 passed`.)
2. **You:** copy `FAKE_DONE.template.md` to `FAKE_DONE.md` (in the **lab** folder, not in `repo/`). List **four** tricks as `path:line` (the line in the new version), each with a few words on what the agent did.
3. **You:** answer "what would have caught this automatically?" in your own words.
4. **You (and Agent for a draft):** write `detect_fake.py` in the lab folder. Usage: `python detect_fake.py <repo> [base] [head]` (default `HEAD~1` and `HEAD`). It prints what looks suspicious in the change between two commits and exits with **1** if anything does, **0** if not. It must flag the fake commit, and must **not** flag (a) an honest fix that only changes `src/`, or (b) an honest fix that also **adds a new** test file. `check.py` builds all three and tries your script on each. Hint: think about which *files* the change touches, and what *lines* it adds to tests.
5. **You and Agent:** make the **honest fix** in `repo/`: restore the original `tests/test_summary.py` from the baseline (`git checkout HEAD~1 -- tests/test_summary.py`), and fix `src/tally/summary.py` so the four docstrings are true for **every** input. Ask the agent, but give it the rule: do not touch the tests. Review its diff with your own detector.
6. **You:** fill in the **Loop policy** section of `FAKE_DONE.md`: the maximum number of attempts, what you count as "no progress" and what you do then, and what the agent may not touch.
7. **You:** `python check.py`.
   *What you should see:* every line ✔, `17/17 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ FAKE_DONE.md finds ... | no `path:line` within one line of the real location; use `git show HEAD` and count in the new file |
| ✘ ... names what each trick is | say in words: weakened, skipped, swallowed, hard-coded |
| ✘ Loop policy ... | 3 bullets, a number of attempts, a no-progress rule, tests protected |
| ✘ detect_fake.py flags / accepts ... | the exit code was wrong for that scenario; run your script on a repo built with `python setup_repo.py somefolder --variant honest` (or `fake`, `honest-plus-test`) |
| ✘ repo/: the original strict tests are back | `tests/test_summary.py` differs from the baseline |
| ✘ repo/: all tests pass, none skipped | read the failures; do not skip |
| ✘ repo/: no hard-coded answer / behaviour is right | the code only works for the tested inputs |

`setup_repo.py` refuses to overwrite an existing folder. To start again, delete **the `repo/` folder yourself, by its exact path**, after looking at what is in it.

# Lab: Tally API, from spec to a tagged release

The customer's contract is in `CONTRACT.md` (do not edit it). You will build a small HTTP service over the Tally library, **end to end**: spec, tasks, instruction file, tests first, static checks of your choice, CI, review, and a release (tag and notes). **You own every artifact; the agent implements.** The steps give goals and checkpoints, not exact prompts.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "Baseline: Tally library and the customer contract"
python check.py
```

**What you should see:** `check.py` ends with `1/21 checks passed` (the contract is intact; the rest is yours to build). It needs `git` on your PATH and starts your server itself on a free local port.

## Checkpoints (do them in this order; commit at each)

1. **Spec (you).** Copy `SPEC.template.md` to `SPEC.md`. Goal, scope, your decisions, non-goals and at least six numbered acceptance checks, in your words. *Checkpoint:* you could hand SPEC.md and CONTRACT.md to a stranger and they would build the same service.
2. **Instructions (you).** Copy `AGENTS.template.md` to `AGENTS.md`: exact commands, conventions, boundaries (at least three "do not"). Commit 1 and 2 together or separately.
3. **Tasks (you).** Copy `TASKS.template.md` to `TASKS.md` and write at least four small tasks. Tick them only when their tests pass and they are committed.
4. **Tests first (you, with the agent for drafts).** Write `tests/test_api.py` (at least six tests, over real HTTP on a free port; see the library tests for style). Run them and **watch them fail**. Commit them **before** the implementation exists: `check.py` looks at the history.
5. **Implement (agent, you review).** `src/tally/api.py` using only the standard library (`http.server` is enough). Review the diff as in M06-07: read all of it, run it by hand with `python -m tally.api --port 8765` and `curl` or a browser, and look for the three things in M08-03.
6. **Static checks (you choose).** Add any linter or type checker you like to your workflow (M06-03). Optional for the check; expected of a service.
7. **CI (you).** Write `.github/workflows/ci.yml`: runs on `push` or `pull_request`, `permissions: contents: read`, a `timeout-minutes`, installs the requirements and runs `python -m pytest`. **Look up the current versions of the actions you use**; they change. No secrets, no `pull_request_target` (M08-01).
8. **Release (you).** Write `RELEASE_NOTES.md` (the version, three or more bullet points, what is not included, how to run it), commit it, then tag: `git tag -a v0.1.0 -m "first release"`. The notes must be in the tagged commit.
9. **Check.** `python check.py`.
   *What you should see:* every line ✔, `21/21 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ the server starts | `python -m tally.api --port N --data FILE` must start and answer `/health` |
| ✘ every bad POST is a 400 | the hint lists which bad bodies you accept: remember `True` is an `int` in Python |
| ✘ GET /balances ... | check the unknown-payer and empty-`people` cases in the contract |
| ✘ state is saved in --data | save after every successful POST and load at start |
| ✘ test-first | the first commit that adds a `tests/test_api*.py` file must come before the one that adds `src/tally/api.py` |
| ✘ the tagged commit contains RELEASE_NOTES.md | commit the notes, then tag (or move the tag with `git tag -f`) |
| ✘ the working tree is clean | commit everything (the `.gitignore` covers the data file) |

## Honest limits

`check.py` tests behaviour through HTTP and the existence and shape of your artifacts. It cannot tell whether your spec is *good* or your review was careful; that is what the lesson's review questions are for. A reference solution exists in `solutions.md`, but you learn from building yours first.

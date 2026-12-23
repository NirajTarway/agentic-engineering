# Lab: a gate that cannot be argued with

You will write a GitHub Actions workflow that runs the same checks you built in M03-03 (ruff, mypy, pytest), then prove it works by breaking things on purpose. You can do all of this **without a GitHub account**: `ci_local.py` rehearses your workflow's commands on your own machine.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` shows `23 passed`, and `check.py` ends with `2/20 checks passed`.

## Steps

1. **You:** read the lesson's workflow anatomy. Look up the **current** major versions of `actions/checkout` and `actions/setup-python` in each action's README (do not trust a version number from memory, or from this lab).
2. **You (or Agent for a draft):** create `.github/workflows/ci.yml`. It must:
   - run on `push` and `pull_request`;
   - use a Linux runner, check out the code, set up Python 3.11 or newer;
   - run `pip install -r requirements.txt`, then `ruff check src tests`, `mypy src` and `pytest -q` as separate steps;
   - have **no way for a failing step to pass anyway** (no `continue-on-error`, no `|| true`, no `exit 0`).
3. **You:** read the workflow line by line. An agent's draft often adds extras (caching, deploy steps, secrets). Understand every line, and delete what you do not need.
4. **You:** run `python ci_local.py`. *What you should see:* three ✔ lines and `CI would pass`.
5. **You:** break something three ways, one at a time, running `python ci_local.py` after each and then **undoing** the break: (a) a lint error (an unused import), (b) a type error, (c) a failing test (change the logic of `average_cents`). Copy `CI_LOG.template.md` to `CI_LOG.md` and record each: what you broke, which command failed, the message, how you fixed it.
6. **You:** fill in the two prose sections of `CI_LOG.md`: how branch protection makes the gate mandatory, and what a green run does **not** prove.
7. **Optional, needs a GitHub repository:** push, open the Actions tab, and see the run. Then open a pull request with a deliberate failure and look at the red check. Do not put real secrets anywhere near it.
8. **You:** `python check.py`.
   *What you should see:* every line ✔, `20/20 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ A workflow file exists | it must be under `.github/workflows/` and end in `.yml` or `.yaml` |
| ✘ It runs on push and pull_request | the `on:` block is missing one, or uses `pull_request_target` |
| ✘ checkout / setup-python | the `uses:` lines need a version like `@v7` (look up the current one) |
| ✘ It runs pytest / ruff / mypy | a `run:` step for that tool is missing |
| ✘ No way for a failing step to pass anyway | you added `continue-on-error`, `\|\| true` or `exit 0` |
| ✘ Rehearsal: ... | your workflow does not fail when that kind of error is added: the step is missing or wrong |
| ✘ CI_LOG.md ... | fewer than 3 filled rows, or the prose sections are short |

`check.py` does the rehearsal on a **temporary copy** of the lab; your files are never touched. The rehearsal runs your `run:` commands with your virtual environment's Python on the path; it does not run the `uses:` steps or the install step.

> **Risk note.** Workflows run with repository permissions. Keep secrets out of them, do not use `pull_request_target` on untrusted code, and treat third-party actions as code you are choosing to run.

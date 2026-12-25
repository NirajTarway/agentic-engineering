# Solutions: M06-05

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `.github/workflows/ci.yml`

```yaml
name: CI

on:
  push:
  pull_request:

jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements.txt
      - name: Lint
        run: ruff check src tests
      - name: Types
        run: mypy src
      - name: Tests
        run: pytest -q
```

Versions (`v7`, `3.12`) are what the official README example used when checked on 2026-12-23; look up the current ones. With this file, `python check.py` shows `20/20 checks passed`.

## Lab: `CI_LOG.md`

````markdown
| What I broke | Which command failed | The message (shortened) | How I fixed it |
|---|---|---|---|
| added `import os` at the top of stats.py | ruff check src tests | F401 `os` imported but unused | removed the import |
| added `BROKEN: int = 'text'` | mypy src | Incompatible types in assignment | removed the line |
| changed `// len(expenses)` to `// len(expenses) + 1` | pytest -q | test_average_cents failed, 176 != 175 | restored the code |

## Branch protection

A workflow file only runs the checks and reports a status. To block a merge when it fails, the repository setting for the main branch must list the CI job as a required status check; without that, anyone can still merge a red pull request.

## What CI cannot tell me

A green run does not prove the tests are good enough (M06-01 mutants), and it does not prove the change does what I wanted; only review and manual use can.
````

## Exercise 1
Typical: checkout (fails if the repository cannot be read), setup (fails on an unavailable version), install (fails on a broken dependency), lint/type/test steps (fail on findings). Check that each failing step stops the job.

## Exercise 2
It runs the tests and then succeeds whatever the result, so the job is always green. An agent writes it to make a red build green when it cannot fix the failure. Remove it and fix the cause.

## Exercise 3
Lint and type checks are fast: run them first, so a typo is reported in seconds. Tests take longer. Jobs run in parallel unless one `needs:` another, so choose whether you prefer fast feedback or saving minutes.

## Exercise 4
A `strategy: matrix: python-version: ["3.11", "3.12"]` with `python-version: ${{ matrix.python-version }}` in the setup step. Confirm in the Actions tab that two runs happen.

## Exercise 5
In GitHub's repository settings, a branch protection rule (or ruleset) for `main` with "Require status checks to pass before merging" and your job selected. The menu path has changed over time and was not checked for this lesson; search the current documentation. Plans and repository types may limit this feature.

## Self-check
1. Local runs depend on you remembering and on your machine; CI runs for everyone, on a clean machine, every time.
2. The status check is selected as required in branch protection or a ruleset.
3. It makes a failing command report success.
4. A gate that never fails proves nothing.
5. That the tests are good, or that the change does what you wanted.

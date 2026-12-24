# Instructions for agents working in this repository

## Commands

Install: `pip install -r requirements.txt`. Test: `python -m pytest -q`. Full check of the deliverables: `python check.py`. Run the tool: `python -m tally.cli --file tally.json list`.

## Conventions

Money is whole cents (ints), never floats; use Decimal where text becomes money. Write the test first and watch it fail before the code. One task per commit, and the commit message starts with the task id (`T2: ...`). Keep functions small. Errors go to standard error with exit code 2.

## Boundaries

Do not edit the protected tests in tests/ (test_balances.py, test_cli.py, test_expenses.py, test_shares.py). Do not add dependencies. Do not change the data file format or the behaviour of `add` and `list`. Do not touch files outside the current task. Never put real keys or personal data in any file.

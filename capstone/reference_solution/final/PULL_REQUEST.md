# Pull request: import expenses from a CSV file

## What

Adds `tally import FILE.csv [--dry-run]`, backed by a new module `src/tally/importer.py`. It reads a CSV with the header `payer,description,amount`, validates every row, and imports all rows or none. Two new test files cover the behaviour; nothing else changes.

## Why

It implements SPEC.md AC1 to AC8: bring spreadsheet expenses into Tally safely. Every acceptance criterion is named in a test (see tests/test_import.py and tests/test_import_cli.py).

## How it was tested

`python -m pytest -q` passes locally (the command CI runs): the four protected test files unchanged plus the new tests. `python check.py` passes. By hand I ran the command on a sample file, with and without `--dry-run`, with a bad row, a missing file and a wrong header. The CI workflow runs the same pytest command with read-only permissions.

## Risks

Files are read completely into memory, so very large files are not supported. Duplicate rows are not detected on purpose (a non-goal). A reviewer should look first at `cli.py`, where the data file is only written after validation succeeds.

## Review notes

REVIEW.md has one note per task and the final checklist. Changes made because of review: Decimal instead of float for amounts; nothing is saved when any row is bad (a test was added first); the unrequested `--force` flag was removed.

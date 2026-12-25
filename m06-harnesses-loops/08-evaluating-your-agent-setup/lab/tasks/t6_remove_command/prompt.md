# Task t6: a `remove` command

Add `remove N` to the CLI, where N counts expenses from 1 as shown by `list`. It deletes that expense, saves the file, prints `removed: <payer> <description>` and exits 0. If N is not a whole number or is out of range, print a one-line message starting `error:` to standard error and exit 2 without changing the file. Add a test in a NEW file under `tests/` (do not edit the existing test files).

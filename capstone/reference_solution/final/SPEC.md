# Spec: import expenses from a CSV file

## Goal

People keep shared expenses in a spreadsheet and want to bring them into Tally without typing each one. `tally import FILE.csv` adds many expenses at once, and either imports every row or none, so that a typo in row 40 never leaves Tally half-updated.

## Scope

`tally --file tally.json import expenses.csv` reads a CSV with the header `payer,description,amount` and one expense per line, and adds them after the expenses already in the data file. Example: a file with `Asha,Pizza,24.00` and `Ben,Bus,3.50` prints `imported 2 expenses`. With `--dry-run` it prints `would import 2 expenses (dry run, nothing saved)` and changes nothing. Errors go to standard error and the exit code is 2.

## Non-goals

- Removing duplicates: importing the same file twice adds the rows twice, and this is documented rather than guessed at.
- Other formats (Excel, JSON) or other column names and orders.
- Currencies other than dollars, and amounts with more than two decimal places.
- Changing the data file format or any existing command.

## Acceptance criteria

- AC1: A valid file adds every row to the data file, after the existing expenses and in file order, and the command prints `imported N expenses`.
- AC2: Amounts such as `12.50`, `12.5`, `12` and `$1,200.00` are read as dollars and stored as whole cents (1250, 1250, 1200, 120000) without floats.
- AC3: If any row is invalid (blank payer, amount that is not a number, zero or negative, more than two decimals, wrong number of columns), nothing is imported, every bad row is printed as `line N: message` to standard error and the exit code is 2.
- AC4: A missing file or a missing or wrong header gives one clear message to standard error, exit code 2 and no change to the data file.
- AC5: Blank lines are ignored; line numbers in messages count physical lines, with the header as line 1.
- AC6: `--dry-run` validates the file and says how many expenses would be imported, but never writes the data file.
- AC7: The existing commands (`add`, `list`) and the existing tests behave exactly as before.
- AC8: Descriptions may be quoted and contain commas, and a byte order mark at the start of the file (added by some spreadsheets) is accepted.

## Assumptions and open questions

Assumed: files are small enough to read at once, and UTF-8 (with or without a byte order mark). Open: whether a team wants duplicate detection (it would need a rule for what makes two rows "the same"), and whether amounts with a comma as decimal separator (`12,50`) should be supported; both are left for the person who owns Tally to decide.

# The five Tally features to choose from

Pick **one** (or, with option (b) in the README, a feature in your own project). Each brief is deliberately short: turning it into a spec with acceptance criteria is your first milestone.

1. **Recurring expenses.** An expense can repeat (weekly or monthly). `tally recur add ...` records the rule; `tally recur apply --until DATE` adds the missing occurrences once and only once, even if you run it twice. Think about: month ends (the 31st), what "apply" does to dates already past, how to avoid duplicates.
2. **Receipts.** An expense can have a receipt: a file path or note attached to it. `tally receipt add ID PATH` and `tally list` showing which expenses have one. Think about: the file moving or disappearing, what is stored (a path, not the file), expenses without ids today.
3. **Budgets.** A monthly budget per payer or per category. `tally budget set ...` and `tally budget status` showing spent, left and warnings. Think about: money in whole cents, months, what counts toward the budget, overspending.
4. **Multi-group.** Expenses belong to a named group (`--group trip`), and `balances` and `list` work per group. Think about: the default group, the data file format change (old files must still load), a group that does not exist.
5. **Import from CSV.** `tally import FILE.csv` adds many expenses at once from a file of `payer,description,amount`. Think about: validation (what if one row is bad?), amounts like `12.5` or `$1,200.00`, duplicates, blank lines, partial failure. *(This is the reference solution's feature.)*

## Rules for every option

- Money stays in whole cents; no floats.
- The starter's tests in `tests/` are **protected**: you may add new test files, never edit those.
- No new dependency unless you justify it in `REVIEW.md` and `REPORT.md`.
- No real keys or personal data anywhere.

# Three pull requests from an agent

Each was written by an agent in response to a short ticket, on its own branch. You are the reviewer. Run `python setup_branches.py` to create the repository `review-repo/` with branches `pr-1-per-person-totals`, `pr-2-settle-up` and `pr-3-version-flag`, all branching from `main`.

(These descriptions are **examples written for this lab**, in the confident style agents often use. They are claims, not evidence.)

---

## PR 1: Add `per_person_totals`

> **Ticket:** "Add a function giving the total each person has paid."
>
> **Summary:** Adds `per_person_totals(expenses)` in `src/tally/totals.py`, which returns a dict of payer to total cents. Added tests for the empty case, several expenses by the same payer, and that the input is not modified.
>
> **Testing:** `pytest`: 22 passed.

## PR 2: Add `settle_up`

> **Ticket:** "Add a function that turns balances into the payments needed to settle up."
>
> **Summary:** Adds `settle_up(balances)` in `src/tally/settle.py`. It pairs the largest debts with the largest credits and returns `(payer, receiver, cents)` transfers. Raises `ValueError` if balances do not add up to zero. Handles all cases.
>
> **Testing:** `pytest`: 23 passed. Added tests for two people, one creditor with two debtors, everyone square, and unbalanced input.

## PR 3: Add a `--version` flag

> **Ticket:** "Add a `--version` flag to the command line."
>
> **Summary:** Adds `--version`, which prints `tally 0.1.0`. While I was there I also tidied some wording and made loading more robust.
>
> **Testing:** `pytest`: 20 passed. Added a test for the new flag.

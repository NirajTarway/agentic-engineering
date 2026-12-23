# The feature: multi-currency expenses

> "Group trips cross borders. Let people record an expense in the currency they paid in (say EUR or GBP), and show balances in one base currency (USD)."

That is a *medium* feature: too big for one prompt. You will break it into small tasks, then let your agent do the first two.

## What exists today (the Tally snapshot)

- `src/tally/expenses.py`: `Expense(payer, description, amount_cents)`, with `add_expense`, `load`, `save` (JSON file).
- `src/tally/balances.py`: `balances(expenses, people)` turns expenses into net cents per person.
- `src/tally/cli.py`: `add` and `list` commands.
- 19 tests in `tests/`, all passing.

## Facts you may rely on

- Money is whole cents (integers), never floats.
- Existing data files have no currency; they must keep loading and mean USD.
- Exchange rates are a fixed table for this feature (no network calls): 1 EUR = 1.10 USD, 1 GBP = 1.25 USD, 1 USD = 1 USD. Store rates as integers (for example, "per mille": EUR 1100, GBP 1250, USD 1000) to avoid floats.

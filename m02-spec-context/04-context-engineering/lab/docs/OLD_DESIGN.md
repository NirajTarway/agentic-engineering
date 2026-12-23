# Old design notes (2025)

> **Status: out of date.** Kept for history. (Nobody has updated it since the first version.)

## Money formatting

`cents_to_dollars` in `cli.py` is written for **non-negative** amounts only. Callers that need to
show a negative amount are expected to format `abs(cents)` themselves and add the minus sign.
Do not change `cents_to_dollars`: other code relies on its current behaviour.

## Storage

Expenses are stored in a SQLite database (`tally.db`). (This changed: they are now in a JSON file.)

## Rounding

Amounts are rounded half-up to the nearest cent using floats. (This changed: money is integer cents.)

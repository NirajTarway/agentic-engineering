# Spec: the report

```python
# src/tally/report.py
def build_report(expenses: list[Expense]) -> str: ...
```

`Expense` is `tally.expenses.Expense` (`payer`, `description`, `amount_cents`). Money is shown in dollars with two decimals (use `cents_to_dollars` from `tally.cli`).

## Output format
Exactly these lines, joined by `\n`, with no trailing newline:

```
Tally report
Expenses: 3
Total: 40.00
Biggest: Pizza (Asha, 24.00)
By payer:
  Asha: 29.00
  Ben: 11.00
```

## Rules
1. `Expenses:` is the number of expenses; `Total:` is the sum of all amounts.
2. `Biggest:` is the expense with the largest amount, written `<description> (<payer>, <amount>)`. If two are equal, the **one added first** wins.
3. `By payer:` is followed by one line per payer, two spaces of indent, `<payer>: <amount>`: the sum of what that payer paid. Order: **largest sum first**; payers with equal sums are ordered by **name** (alphabetical).
4. No expenses: the lines are `Tally report`, `Expenses: 0`, `Total: 0.00`, `Biggest: none` and `By payer:` (and nothing after it).
5. The input list is not changed.

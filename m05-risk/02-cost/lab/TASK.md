# The task (the same for all three approaches)

Add a `stats` command to the Tally CLI. `python -m tally.cli --file tally.json stats` prints exactly four lines:

```
count    3
total    12.50
average  4.16
largest  8.00  Dinner
```

- `count`: the number of expenses.
- `total`: the sum, in dollars with two decimals (as `list` shows it).
- `average`: total cents divided by count, **rounded down** to a whole cent (12.50 / 3 = 4.1666... -> 4.16).
- `largest`: the biggest amount and its description (two spaces between). If two are equal, the **first** one.
- With no expenses: `count    0`, `total    0.00`, `average  0.00`, `largest  none`.

Your own tests go in a **new** file `tests/test_stats.py`. Done means `pytest tests acceptance` passes.

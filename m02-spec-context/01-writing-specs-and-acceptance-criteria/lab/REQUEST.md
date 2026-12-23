# The request (as it arrived)

> "Let people settle up with as few payments as possible."

That is all the product owner wrote. The function you will get built:

```python
# src/tally/settle.py
def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]: ...
```

`balances` is what `tally.balances.balances()` returns: whole cents per person, positive = the group owes them, negative = they owe the group, all adding up to zero. The return value is a list of `(payer, receiver, cents)` payments.

Everything else (what counts as "few", what to do with bad input, tie-breaking...) is **not decided**. Deciding it is your job, in `SPEC.md`.

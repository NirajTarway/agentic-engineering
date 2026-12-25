# Spec: settle_up (given to you: your job is the tests)

```python
# src/tally/settle.py
def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]: ...
```

## Goal
Given everyone's balance in whole cents (positive = the group owes them, negative = they owe the group), return the payments that settle everyone up.

## Rules
1. A payment is `(payer, receiver, cents)`. Only people with a **negative** balance pay; only people with a **positive** balance receive.
2. Every payment is **greater than zero** cents, and nobody pays themselves.
3. After applying every payment (payer's balance rises by `cents`, receiver's falls by `cents`) **every balance is exactly zero**.
4. There are **at most (people with a non-zero balance) - 1** payments.
5. An empty dictionary, or one where everyone is at zero, gives `[]`.
6. Balances that do **not add up to zero** raise `ValueError`.
7. The input dictionary is **not changed**.
8. The answer does not depend on the **order** the people are listed in.

## Out of scope
Finding the true minimum number of payments; the command line; saving anything.

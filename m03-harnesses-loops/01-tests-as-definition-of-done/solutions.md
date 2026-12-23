# Solutions: M03-01

Try the exercises first. Agent output varies; the reference below is one valid answer.

## Lab: reference tests

`tests/test_settle_spec.py`

```python
"""Tests for settle_up, written from SPEC.md."""
import pytest
from hypothesis import given, strategies as st

from tally.settle import settle_up


def apply(balances, payments):
    after = dict(balances)
    for payer, receiver, cents in payments:
        after[payer] += cents
        after[receiver] -= cents
    return after


def test_simple_two_people():
    assert settle_up({"A": 500, "B": -500}) == [("B", "A", 500)]


def test_payer_is_debtor_receiver_is_creditor():
    for payer, receiver, _ in settle_up({"A": 700, "B": -300, "C": -400}):
        assert payer in ("B", "C")
        assert receiver == "A"


def test_everyone_ends_at_zero_and_payments_positive():
    b = {"A": 900, "B": 100, "C": -400, "D": -600}
    payments = settle_up(b)
    assert all(c > 0 and p != r for p, r, c in payments)
    assert set(apply(b, payments).values()) == {0}


def test_no_zero_payment_when_both_sides_finish_together():
    assert settle_up({"A": 500, "B": 500, "C": -500, "D": -500}) == [
        ("C", "A", 500),
        ("D", "B", 500),
    ]


def test_at_most_n_minus_one_payments():
    b = {"A": 10, "B": 20, "C": -5, "D": -10, "E": -15}
    assert len(settle_up(b)) <= 4


def test_empty_and_all_zero():
    assert settle_up({}) == []
    assert settle_up({"A": 0, "B": 0}) == []


def test_unbalanced_raises():
    with pytest.raises(ValueError):
        settle_up({"A": 100, "B": -50})


def test_input_not_changed():
    b = {"A": 300, "B": -300}
    settle_up(b)
    assert b == {"A": 300, "B": -300}


def test_order_independent():
    a = {"A": 700, "B": -300, "C": -400}
    b = {"C": -400, "B": -300, "A": 700}
    assert sorted(settle_up(a)) == sorted(settle_up(b))


@st.composite
def balanced(draw):
    values = draw(st.lists(st.integers(-10_000, 10_000), min_size=1, max_size=8))
    values.append(-sum(values))
    return {f"p{i}": v for i, v in enumerate(values)}


@given(balanced())
def test_property_everyone_settles(b):
    payments = settle_up(b)
    assert all(c > 0 and p != r for p, r, c in payments)
    assert all(v == 0 for v in apply(b, payments).values())
    assert len(payments) <= max(sum(1 for v in b.values() if v) - 1, 0)
```

Result against the three buggy versions: `m1_zero_payment` fails 2 tests, `m2_wrong_direction` fails 5, `m3_no_validation` fails 1. With the reference implementation below, `python check.py` shows `10/10 checks passed`.

## Lab: reference implementation

`src/tally/settle.py`

```python
"""Settle up: payments that bring every balance to zero (a greedy method)."""
from __future__ import annotations


def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    """Return (payer, receiver, cents) payments that clear every balance.

    Positive balance = the group owes them; negative = they owe. The biggest debt
    pays the biggest credit first; ties are broken by name so the result never
    depends on the order of the input. At most (people with a balance - 1) payments.
    """
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")
    owe = sorted(([n, -b] for n, b in balances.items() if b < 0), key=lambda x: (-x[1], x[0]))
    owed = sorted(([n, b] for n, b in balances.items() if b > 0), key=lambda x: (-x[1], x[0]))
    payments: list[tuple[str, str, int]] = []
    i = j = 0
    while i < len(owe) and j < len(owed):
        cents = min(owe[i][1], owed[j][1])
        payments.append((owe[i][0], owed[j][0], cents))
        owe[i][1] -= cents
        owed[j][1] -= cents
        if owe[i][1] == 0:   # both can reach zero together, so these are two ifs, not if/elif
            i += 1
        if owed[j][1] == 0:
            j += 1
    return payments
```

Note the two separate `if` statements at the end of the loop: when a debtor and a creditor reach zero together, both pointers must move on. Using `elif` is bug `m1`.

## Exercise 1
A test that has never failed has never been shown to *detect* anything. Example: `assert result is not None`, or a test that imports the wrong module and is silently skipped, passes on every implementation, including a broken one. Seeing it red first, for the reason you expect, proves it can fail.

## Exercise 2
Typical agent tests check `len(payments) <= n - 1` only on a case where the answer is trivially small. A good review notes which assertion fails for a wrong implementation (for example, one that makes a payment for every person) and asks for a case with 4 or 5 people.

## Exercise 3
Example mutant: sort ties by name descending. With two equal debts, the payments come in a different order. A suite that compares exact lists on a tie case kills it; a suite that only checks "everyone ends at zero" lets it survive, which is correct if the spec leaves order free. Lesson: a surviving mutant is either a missing test or a spec that does not care. Decide which.

## Exercise 4
| Rule | Choice | Why |
|---|---|---|
| 3 (everyone ends at zero) | property, plus one example | holds for all inputs; examples read well |
| 5 (empty / all zero) | examples | two special cases, nothing to generate |
| 8 (order independence) | property or two examples | shuffle the dict and compare sorted results |

## Exercise 5
The agent either cannot make the test pass (and may try to edit it, which the lock reveals) or bends the implementation to fit the wrong test. You fix the **test or the spec**, never the agent's workaround: delete the lock, correct the test, lock again, start a new round.

## Self-check
1. So the agent cannot move the goalposts; the lock makes tampering visible.
2. A missing test, or a spec rule nobody cares about. Decide which.
3. Odd combinations you did not think of (zeros, many people, large values).
4. The tests may be weak; mutants measure whether they can fail.
5. You do.

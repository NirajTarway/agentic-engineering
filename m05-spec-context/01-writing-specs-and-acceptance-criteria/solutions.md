# Solutions: M05-01

Your decisions will differ from these. What matters is that each is **written down**, **checkable**, and that the spec can be read by someone else and give the same answer.

## Reference `SPEC.md`

This file was used to test that the check passes (`Score: 13/13`).

```markdown
# Spec: settle_up

## Goal

Given everyone's balance in cents, work out a short list of payments that leaves nobody owing or owed anything, so a group can settle up in a few transfers instead of many.

## Scope

One pure function, settle_up(balances), in src/tally/settle.py. It takes the dictionary that balances() returns and returns a list of (payer, receiver, cents) tuples.

## Non-goals

No command-line command, no saving payments to the data file, no currencies other than whole cents, and no promise to find the true minimum number of payments in every case (that is a harder problem).

## Inputs and outputs

Input: a dict of name to integer cents. Positive means the group owes that person, negative means they owe the group, and the values add up to zero. Output: a list of tuples of payer name, receiver name and a positive integer number of cents. The input is never changed.

## Rules

Only people with a negative balance pay, and only people with a positive balance receive. After applying the payments every balance is exactly zero. There are never more payments than the number of people with a non-zero balance minus one. Ties are broken by name, so the answer does not depend on the order of the dictionary.

## Edge cases

An empty dictionary, or one where everyone is at zero, gives no payments. Balances that do not add up to zero raise ValueError. A person with a zero balance never appears in a payment. Two creditors and two debtors who clear at exactly the same moment must not produce a payment of zero cents.

## Acceptance criteria

1. Given two people where Ben owes 10.00 and Asha is owed 10.00, when settling, then the result is exactly one payment from Ben to Asha of 1000 cents.
2. Given any valid balances, when I apply every payment, then every balance ends at exactly zero.
3. Given any valid balances, when settling, then every payment is greater than zero cents and goes from a debtor to a creditor.
4. Given n people with non-zero balances, when settling, then there are at most n minus one payments.
5. Given an empty dictionary or all zero balances, when settling, then the result is an empty list.
6. Given balances that do not add up to zero, when settling, then a ValueError is raised.
7. Given the same balances listed in a different order, when settling, then the result is identical, and the input dictionary is unchanged.
```

**Why it is good:** the non-goals say honestly that the true minimum is not promised; the rules include the order-independence and zero-cent traps; every criterion has a failing case. It is one page.

## Reference `tests/test_my_spec.py`

```python
"""My three tests, from my own acceptance criteria."""
import pytest

from tally.settle import settle_up


def test_given_two_people_when_one_owes_the_other_then_one_payment_of_that_amount():
    assert settle_up({"Asha": 1000, "Ben": -1000}) == [("Ben", "Asha", 1000)]


def test_given_everyone_is_square_when_settling_then_no_payments():
    assert settle_up({"Asha": 0, "Ben": 0}) == []


def test_given_balances_that_do_not_add_up_when_settling_then_value_error():
    with pytest.raises(ValueError):
        settle_up({"Asha": 100, "Ben": -50})
```

Each test name is the criterion in short; the *Given* is the dictionary, the *When* is the call, the *Then* is the assert.

## Reference implementation (agent output; yours will differ)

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

It passes all 31 reference tests. Note the two separate `if` statements for advancing: with `if / elif`, a debtor and a creditor who clear together leave one pointer behind and the next loop produces a **0-cent payment**. That is the mistake reference tests `test_every_payment_is_sensible` and `test_obvious_pairs_need_only_two_payments` catch (it is the same bug as PR 2 in M04-04). A spec line "never a payment of zero cents" plus a test for it prevents it.

**What the check proves and does not:** that your tests pass, your spec has the parts and enough criteria, the reference behaviour holds, and nothing protected was edited. It cannot judge whether your criteria are *good*; read yours against the reference.

## Exercise 1
(a) "Given a balances dictionary of 1,000 people, when I call settle_up, then it returns in under 100 ms on my machine." (b) "Given any valid balances, when I apply every payment, then every balance is exactly zero." (c) "Given balances that sum to anything other than zero, when I call settle_up, then it raises ValueError and returns nothing." *Why:* each now has a number or an observable result and a failing case.

## Exercise 2
A good list asks about units, limits, errors, ordering, concurrency, who the user is, what existing code must not change. *Why:* the questions you can list are the questions the agent would have answered silently.

## Exercise 3
Most learners find that writing the test for a criterion shows the criterion was fuzzy ("what *exactly* is the list order?"). Fix the criterion, then the test. *Why:* a test is a precision check on the spec.

## Exercise 4
Typical gaps: order-independence (the dictionary order changed the answer), the zero-cent payment, "people with a zero balance never appear". *Why:* these are things people forget to say because they seem obvious.

## Exercise 5
Differences point at sentences that sounded clear but were not (for example, "sorted" without saying by what). *Why:* the second reader is a cheap model of the agent: where they disagree with you, the agent would too.

## Challenge
Find the minimum by splitting the non-zero balances into the largest number of subgroups that each sum to zero (n people need n minus groups payments). For small groups, try subsets with bitmasks. State in the spec that cost grows quickly with group size (about 2 to the n), and give a size limit or fall back to the simple method above it. *Why:* a spec decision has costs; writing them down is part of deciding.

## Self-check answers
1. Goal, scope, non-goals, inputs and outputs, rules, edge cases, acceptance criteria. *Revisit: Concepts.*
2. A concrete situation, action and observable result, so the criterion can fail and two readers agree. *Revisit: Concepts, "Acceptance criteria".*
3. It could mean the true minimum, or "never more than people minus one", or simply fewer than one per expense. *Revisit: Concepts, "Ambiguity".*
4. In the spec file, so later sessions and reviewers see it; chat is forgotten. *Revisit: Walkthrough; Common mistakes 5.*
5. They test whether your own criteria are precise, and give the agent something to run against. *Revisit: Concepts, "From criteria to tests".*

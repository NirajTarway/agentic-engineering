# Solutions: M00-02

Your wording and numbers will differ. What matters is the **evidence** and the **reasoning**.

## Reference spec (`SPEC.md`)

This file was used to test that the check passes.

```markdown
# Spec: split an expense by shares

## Goal

Add `split_by_shares(amount_cents, shares)` in `src/tally/shares.py`. It divides one expense between people in proportion to the whole-number shares each person holds, and returns how many cents each person owes.

## Acceptance criteria

1. The returned amounts always add up to exactly the original amount in cents, even when it does not divide evenly (100 cents between three equal shares gives 34, 33 and 33).
2. Each person's amount is within one cent of their exact proportional share, and the leftover cents go to whoever lost the most in rounding down.
3. A person with zero shares owes 0 and still appears in the result.
4. An empty dictionary, all-zero shares, a negative share, or an amount of zero or less raises ValueError.
5. All maths uses integers, so huge amounts stay exact and results are ints, not floats.
6. The same input gives the same answer however the people are listed, and the input dictionary is not changed.

## Out of scope

Currencies other than whole cents, a command-line command for splitting, saving splits to the data file, and settling up between people.
```

**Why it is good:** every criterion is true or false when tested; criteria 1 to 5 each target something round 1 missed; criterion 6 came from the plan's tie-break question.

## Reference implementation (`src/tally/shares.py`)

An example of what the agent could produce from that spec. Your agent's code will look different and may be as good.

```python
"""Splitting an amount by shares, in whole cents.

Largest-remainder method: everyone gets the rounded-down exact share; the
leftover cents go, one each, to the people whose exact share lost the most
when rounded down. Ties are broken by name so the answer never depends on
the order people were listed in.
"""
from __future__ import annotations


def split_by_shares(amount_cents: int, shares: dict[str, int]) -> dict[str, int]:
    if amount_cents <= 0:
        raise ValueError("amount must be positive")
    if any(s < 0 for s in shares.values()):
        raise ValueError("shares must not be negative")
    total = sum(shares.values())
    if total == 0:  # also covers an empty dict
        raise ValueError("at least one person needs a share")

    # Integer maths only: floats lose whole cents on large amounts.
    parts = {name: amount_cents * s // total for name, s in shares.items()}
    leftover = amount_cents - sum(parts.values())
    by_loss = sorted(shares, key=lambda n: (-(amount_cents * shares[n] % total), n))
    for name in by_loss[:leftover]:
        parts[name] += 1
    return parts
```

## Reference `COMPARE.md`

The numbers are an example. The "13 of 23" is what a plain `round()`-each-share implementation really scores on the hidden tests; your round 1 may score differently, and might pass all 23.

```markdown
# Vibe vs engineered

| | Round 1: vibe | Round 2: engineered |
|---|---|---|
| Prompt (one line) | "Add splitting an expense by shares to Tally." | "Implement SPEC.md; plan first; integer maths only." |
| Files changed | 1 (shares.py) | 2 (shares.py, test_shares_spec.py) |
| Diff size (`git diff --stat main`) | 14 lines | 71 lines |
| Edge tests passed | 13 of 23 | 23 of 23 |
| Minutes spent | 5 | 25 |
| How sure am I that it works (1-5), and why | 4 before the edge tests, which was wrong; 2 after | 5: every criterion has a test, I read the diff, edge tests pass |

## What I learned

The quick version looked right and passed both visible tests. It used round() on each share, so 100 cents between three people added up to 99. I only found out because the hidden tests were run. The engineered round took five times as long, but I knew why it worked, because each criterion had a test.
```

**What good evidence looks like:** counts instead of adjectives; a confidence score with a reason; an admission that confidence and correctness were different in round 1.

## Exercise 1
(a) "The parts always add up to the exact amount in cents." (b) "An empty dictionary, all-zero shares, a negative share, or a non-positive amount raises ValueError." (c) "Splitting 1,000 people takes under 100 ms on my machine (measured with `time.perf_counter`)." *Why:* each can be turned into an assertion; "OK" and "fast" cannot until you give a number.

## Exercise 2
Typical questions: Why `round()` and not integer maths? What if `total` is 0? Is a negative share handled? Does it mutate the input? Which of those the hidden tests caught. *Why:* you can only review for problems you know to look for. The criteria list is your review checklist.

## Exercise 3
Examples: a share of `True` (bool is an int in Python, so `True` counts as 1); a float share like `1.5` (should it be rejected or accepted?); a name that is an empty string. A good answer states the decision first, then the test. *Why:* the tests cannot tell you what you *want*; that is the spec.

## Exercise 4
First-listed-gets-the-cent makes the answer depend on dictionary order and breaks criterion 6. Either keep "by name" or drop criterion 6, and write down that you chose to. *Why:* every rule has a consequence for another rule; writing the criteria down is how you notice.

## Exercise 5
Code-derived tests mostly confirm what the code already does, including its mistakes: if the code rounds each share, the test written from it will accept 99. Spec-derived tests can disagree with the code, and that disagreement is the point. *Why:* a check is only useful if it can fail for a reason independent of the thing it checks.

## Challenge
Look for: a holdout written before round 1, a measured difference, and an honest line about when the quick round was enough. A "conclusion" that is only "engineering is better" has missed the point.

## Self-check answers
1. A sentence that is true or false under test. "Works well" cannot be run. *Revisit: Concepts.*
2. So you learn whether the agent solved the problem or fitted the visible examples. *Revisit: Concepts, "Hidden tests".*
3. 100. Each part is 33.33 and rounds to 33, giving 99, so a cent vanishes. *Revisit: Walkthrough and deep dive.*
4. You do: it is a design decision, written into the spec (here: by name). The agent can ask. *Revisit: Walkthrough, "Her decisions".*
5. Any two of: whether it adds up exactly, how it handles zero or empty input, bad input, huge amounts, whether it changes its input. *Revisit: Intuition, Concepts "Edge case".*

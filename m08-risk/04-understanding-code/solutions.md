# Solutions: M08-04

Your wording will differ. Compare what you verified and how.

## The five claims in `AGENT_WALKTHROUGH.md`

| Id | Claim | Truth |
|---|---|---|
| C1 | leftover cents go to the first participant in the list | **false**: they follow largest remainder, ties by name, so the alphabetically first name gets it and list order does not matter (`Payment('Zed',100,('Zed','Ann','Bob'))` gives Ann -34, Bob -33, Zed +67) |
| C2 | `settle_up` returns the minimum number of transfers | **false**: it is greedy; for `{'x':5,'y':3,'z':3,'p':-6,'q':-5}` it makes 4 transfers, while q->x, p->y, p->z makes 3 |
| C3 | people at zero never appear in transfers | true |
| C4 | a payment of zero or less raises ValueError | true (via `validate`) |
| C5 | the balances always add up to zero | true (each payment credits and debits the same total) |

## Reference `WALKTHROUGH.md`
````markdown
# Walkthrough of settle.py, in my own words

## What the module is for

After a group has paid for things in turns, it works out a short list of "A pays B" transfers that leaves nobody owing anything. All amounts are whole cents.

## How it works

A Payment says who paid, how much, and who shared it. validate rejects a payment with an empty payer, an amount of zero or less, or nobody to share it with. share_out then splits the amount equally among the distinct participants using split_by_shares from shares.py, so the leftover cents are handed out by largest remainder with ties broken by name. compute_balances calls share_out for every payment, credits the payer with the full amount and debits each participant with their share, and drops people who end at zero. settle_up checks that the balances add to zero, then repeatedly makes the biggest debtor pay the biggest creditor as much as possible until everybody is square. apply_transfers replays the transfers on the balances and verify_plan checks that nothing is left and that no transfer is empty or to oneself. format_plan prints each transfer in dollars and settle_payments runs the whole chain, raising if the plan does not verify.

## Claims I verified

| Id | Claim | Command | Observed | Verdict |
|---|---|---|---|---|
| C1 | leftover cents go to the first participant in the list | python -c "from tally.settle import *; print(compute_balances([Payment('Zed',100,('Zed','Ann','Bob'))]))" | {'Ann': -34, 'Bob': -33, 'Zed': 67}: Ann (first alphabetically, not first listed) pays the extra cent | false |
| C2 | settle_up returns the minimum number of transfers | python -c "from tally.settle import *; print(len(settle_up({'x':5,'y':3,'z':3,'p':-6,'q':-5})))" | 4 transfers, but q->x 5, p->y 3, p->z 3 does it in 3 | false |
| C3 | people at zero never appear in transfers | python -c "from tally.settle import *; print(compute_balances([Payment('Ann',100,('Ann',))]))" | {} (Ann paid for herself and ends at zero, so she is left out) | true |

## What I still do not understand

Why settle_up is greedy and whether a minimal plan is worth the extra complexity for groups of the size we have.
````

## Quiz answers

1: C, 2: D, 3: A, 4: A, 5: C.

- Q1: shares of 100 among three: Ann 34 (first by name takes the extra cent), Ben 33, Cy 33; so Ann's balance is -34.
- Q2: Dee is credited with 90 and is not a participant, so nothing is debited: +90.
- Q3: the repeated name counts once, so two people share 100: Ben owes 50.
- Q4: the greedy plan has 4 transfers (the best has 3).
- Q5: the balances do not add up to zero, so `settle_up` raises `ValueError`.

## Exercise 1
One sentence helps you decide whether this is the module you need. The teammate version names the parts, the data and the order, and is what you put in a README. Line by line helps when you change or debug it. Each level answers a different question; ask for the one you need.

## Exercise 2
"`settle_up` is greedy: the biggest debtor pays the biggest creditor first. It always settles everyone, but it does not always use the fewest transfers (for `{'x':5,'y':3,'z':3,'p':-6,'q':-5}` it uses 4 where 3 are enough)."

## Exercise 3
With debtors who owe the same amount, the order of the lines in the plan flips (Cy would pay before Ben), so `test_simple_dinner`, which checks the exact text, should fail, while the balances, the number of transfers and `verify_plan` do not change; quiz Q4 stays 4. Predict, run, and note where you were wrong. (A test that breaks on harmless ordering is itself a finding: it pins more than the behaviour that matters.)

## Exercise 4
Comprehension debt is the gap between the code that exists and what the team understands. It grows quietly because the code works and passes review, so nobody feels the gap until a bug or change needs understanding. Measure by asking people to explain a module they did not write, without tools. A habit: explain each merged change in your own words in the pull request.

## Exercise 5
Layers: entry points (what calls this?), data shapes (the types passed around), the main flow in order, then edge cases and errors. Claims to verify: a specific number or limit, an ordering or tie rule, and an error case.

## Self-check
1. The gap between what the agent wrote and what anyone on the team understands; it grows because working code gives no signal.
2. Explanations are fluent whether or not they are right; running code is evidence.
3. Specific details: numbers, orderings, "always" and "never", "the minimum".
4. Otherwise you test the agent's memory, not your understanding.
5. Explaining is reading; changing safely needs knowing what depends on what, and what the tests do not cover.

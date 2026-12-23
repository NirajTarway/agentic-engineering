# Exercises: M02-01

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): rewrite a vague criterion
Make each of these checkable (Given/When/Then, with numbers): (a) "The export should be fast." (b) "Balances should be accurate." (c) "Bad input is handled." **Evidence:** `EX1.md`, three criteria.

## Exercise 2 (easy): find the ambiguity
Pick a ticket from a project you know (or invent one in one sentence). List five questions an implementer would have to guess at. **Evidence:** `EX2.md`: the ticket, the five questions, and your decision for each.

## Exercise 3 (medium): criterion to test
Take two of your spec's criteria you did **not** turn into tests in the lab. Write them as tests in `tests/test_more_spec.py`. **Evidence:** the file and a passing `pytest` (or, if a test exposes a bug, the failing output and the fix).

## Exercise 4 (medium): find your spec's gap
Which reference test(s) failed first time (or would have, if your spec was weaker)? For each, write the missing sentence or criterion. If none failed, say which edge case you caught early and how. **Evidence:** `EX4.md`.

## Exercise 5 (hard): two readers
Give your `SPEC.md` (without the code) to another person or, if you have none, a fresh agent session. Ask them to list what the function returns for three inputs you choose, **without running anything**. **Evidence:** their answers vs the real outputs, and every place they differed from the real behaviour with the sentence in the spec that failed to prevent it.

## Challenge
Make `settle_up` return the **true minimum** number of payments. Copy `holdout/test_stretch_minimal.py` into `tests/`. Update your spec first (what is the rule now, and what is the cost for large groups?), then have the agent implement it. **Evidence:** the updated spec section, the passing stretch test, and a note on how large a group your method can handle in a second.

## Self-check (5 questions)
1. Name the seven parts of a spec.
2. What does "Given / When / Then" give you that "it should work" does not?
3. Why is "as few payments as possible" ambiguous? Give two readings.
4. The agent asks you a question in the chat. Where should your answer end up, and why?
5. Why write some tests yourself before the agent writes code?

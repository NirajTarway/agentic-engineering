# Exercises: M09-04

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): why was everything green?
List the amounts used in the old tests and say why each parses correctly even with `float`. Which amounts would a property test have found?

## Exercise 2 (medium): a shotgun fix
An agent suggests `return int(round(float(text) * 10**exp))`. Does it fix the log's amounts? Find an amount for which it still fails (hint: try an amount with sixteen significant digits, or compare with the Decimal result over many random amounts). Why is a plausible fix that passes your repro test still dangerous?

## Exercise 3 (medium): bisect without a good test
Suppose you cannot write a test but can recognise the bug by eye in the output. How could you still use `git bisect` (`git bisect good` / `bad` by hand)? What would you record for the report?

## Exercise 4 (medium): a better write-up
Rewrite one sentence of a blamed report ("Alex carelessly removed Decimal") into blameless form that is still precise about the cause and the process gap.

## Exercise 5 (hard): a property test
Write a test that compares `parse_amount` with a pure-Decimal reference for 500 random amounts in each currency. What does it find on the bad commit, and how long does it take?

## Self-check
1. Why must the failing test come before the fix?
2. What does `git bisect` need from you?
3. What is a shotgun fix?
4. What makes an incident report blameless?
5. What prevention actions would have caught this class of bug?

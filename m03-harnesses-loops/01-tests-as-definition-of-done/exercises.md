# Exercises: M03-01

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): red first
Why must a test be seen failing before the implementation exists? Describe a concrete way a test that was never red could be worthless. **Evidence:** 3 to 5 sentences in `EX1.md`.

## Exercise 2 (easy): read the agent's tests
Ask an agent to write tests for `SPEC.md` rule 4 (at most n-1 payments). Read what it wrote. **Evidence:** the tests, and a note on whether each assertion could fail for a wrong implementation.

## Exercise 3 (medium): your own mutant
Write a fourth buggy `settle_up` (for example: it pays in the wrong order only when two debts are equal). Does your test suite catch it? **Evidence:** the mutant file and the pytest output against it. If it survives, add the test that kills it.

## Exercise 4 (medium): property or example?
For rules 3, 5 and 8 of the spec, say whether you would test them with an example, a property, or both, and why. **Evidence:** a three-row table.

## Exercise 5 (hard): when the test is wrong
Deliberately lock a test that contradicts the spec (say it expects 3 payments where the rule allows at most 2). Let an agent implement. What happens, and what should you do? **Evidence:** the transcript summary and your decision (fix the test, redo the round, or change the spec), with the reason.

## Challenge
Take a real function in a project of yours with no tests. Write the spec, tests and a mutant first, then have an agent implement or change it. **Evidence:** the three artefacts and what the mutant taught you.

## Self-check (5 questions)
1. Why lock the tests before the agent starts?
2. What does a surviving mutant tell you?
3. What can a property-based test find that examples miss?
4. Why is "all tests pass" not enough on its own?
5. Who decides that the tests are good enough: the agent or you?

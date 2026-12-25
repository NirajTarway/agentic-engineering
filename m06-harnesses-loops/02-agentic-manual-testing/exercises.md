# Exercises: M06-02

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): why were the tests green?
For two of the bugs you found, say why the existing tests did not catch them. **Evidence:** 2 sentences each, in `EX1.md`.

## Exercise 2 (easy): the claim versus the output
An agent says "I tested the empty-file case and it works". What do you ask to see before you believe it? **Evidence:** the exact request you would make.

## Exercise 3 (medium): five more scenarios
Find five more things worth trying (think: unicode names, a very long description, two `add`s at once, a read-only file). Run them. **Evidence:** extra rows in `SCENARIOS.md` with real output.

## Exercise 4 (medium): a bug that needs a decision
`1e3` is accepted as 1000.00. Is that a bug? **Evidence:** your decision, the reason, and either a test that pins the behaviour or a fix.

## Exercise 5 (hard): script it
Turn four of your manual scenarios into one `scenarios.sh` or `scenarios.py` that runs them and prints pass or fail. **Evidence:** the script, its output, and a note on what a script cannot judge that you can (for example, whether an error message is helpful).

## Challenge
Pick a small tool you use at work. Spend 30 minutes on manual testing only, then write down every surprise. **Evidence:** the scenario table and the bugs it found.

## Self-check (5 questions)
1. Why can all tests pass while the program is broken?
2. What makes a scenario useful rather than a repeat of the happy path?
3. Why write the regression test before the fix?
4. What should you ask an agent that says it tested something?
5. What can a human notice that a script cannot?

# Exercises: M09-03

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): predict the output
Before running, predict `cats`, `balance 2026-03-15` and `tax 10` on the sample data. Run them. What surprised you, and which quirk caused it?

## Exercise 2 (medium): find a bug you did not fix
Find one behaviour in Ledgerly that looks like a bug (for example how `cents_report` converts floats). Write a characterisation test that pins it, write a note for the owner, and leave the code alone. When *would* you fix it?

## Exercise 3 (medium): check the agent's map
Ask an agent for a map of the codebase without telling it about the quirks. List every claim and mark each *confirmed*, *wrong* or *could not tell*. What kinds of claim were most often wrong?

## Exercise 4 (medium): a second change
Add a command `statement --month YYYY-MM` that prints only that month's rows and its own balance line. Do it with the same discipline: tests first, smallest change, nothing else changes.

## Exercise 5 (hard): a safer seam
Global state makes testing awkward. Without changing behaviour, design (do not necessarily build) a small seam, such as a function that returns the current list instead of touching `DATA` directly. How would your characterisation tests protect you while you build it?

## Self-check
1. Why write characterisation tests before changing code?
2. What is the difference between a bug and an odd behaviour someone relies on?
3. Why must your tests pass on the original code?
4. Why add new code next to the old?
5. What should you do with an oddity you find but were not asked to fix?

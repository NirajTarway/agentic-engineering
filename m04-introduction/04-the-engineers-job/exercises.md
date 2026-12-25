# Exercises: M04-04

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): sort claims from evidence
List five statements from the three PR descriptions or from an agent's "I'm done" message. Mark each *claim* or *evidence*, and for each claim say what evidence would back it. **Evidence:** `EX1.md`, a table.

## Exercise 2 (easy): write the fix request
For PR 2, write the message you would send to the agent (or author) asking for the fix: what is wrong, how to reproduce it, and what test to add. **Evidence:** `EX2.md`, under 120 words, with the exact input.

## Exercise 3 (medium): the test that would catch it
On the `pr-2-settle-up` branch, write a test that **fails** because of the bug and would pass after a correct fix. Do not fix the code. **Evidence:** the test file, the failing `pytest` output, and a note on why this test is about the *bug*, not about the implementation.

## Exercise 4 (medium): save the good half of PR 3
Split PR 3 in two with git: one branch with only the `--version` flag and its test, one with only the unrelated changes. **Evidence:** the two branch names, `git diff --stat main..<branch>` for each, and `pytest` on both.

## Exercise 5 (hard): review your own agent's work
Ask your real agent for a small feature in Tally (for example, a function that lists the person who paid the most). Review its diff with the four suspicion points. **Evidence:** `EX5.md` with a verdict, the reason, and at least one input the agent's tests did not use (with the result).

## Challenge
Write a one-page **PR review checklist** for agent-made changes, with at most ten items, each checkable in under a minute, and each linked to a failure you saw in this lab or in M03-03. **Evidence:** `REVIEW-CHECKLIST.md` (you will reuse it in M06-07).

## Self-check (5 questions)
1. Name the three duties of an engineer who owns the outer loop.
2. Give two kinds of evidence that are stronger than "the agent said it works".
3. A PR's tests all pass. Name two reasons you might still request changes.
4. Why is it a problem when an agent's own tests share its blind spots?
5. What makes a "request changes" review useful to the author?

# Exercises: M02-04

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): build the briefing
For this bug: *"`split_by_shares` raises `ZeroDivisionError` for `{}`."* List exactly what you would put in front of the agent: files, output, the one rule. **Evidence:** `EX1.md`, a list with one reason for each item and one item you deliberately left out.

## Exercise 2 (easy): audit the docs
List every document in a project of yours that an agent might read. Mark each *current*, *stale* or *unknown*. **Evidence:** `EX2.md`, a table; for each stale one, what you will do (update, delete, mark obsolete).

## Exercise 3 (medium): remove the trap
Mark `docs/OLD_DESIGN.md` as obsolete (or delete it, by exact path). Rerun **Run B** and compare with your first Run B. **Evidence:** the new patch and a paragraph: did removing one stale file change the result?

## Exercise 4 (medium): a fresh session test
Do Run C, then continue the **same** session with three unrelated small requests, then ask it to redo something from the first request. Compare with a fresh session given your `HANDOFF.md`. **Evidence:** `EX4.md`: what the long session forgot or confused, and whether the hand-off note was enough.

## Exercise 5 (hard): shrink to the minimum
Find the **smallest** context that still gets the right fix in a fresh session (try removing one thing at a time from Run C). **Evidence:** a table of contexts tried and results, and the minimum set you found.

## Challenge
Write a one-page **context checklist** for you: what to include for a bug, for a new feature and for a refactor. Apply it to a real task and record the result. **Evidence:** `CONTEXT-CHECKLIST.md` and the before/after of the task.

## Self-check (5 questions)
1. Why is the context window described as a budget?
2. Name three kinds of thing worth giving the agent for a bug fix.
3. Why is a *stale* document worse than *no* document?
4. When should you start a fresh session instead of continuing?
5. What belongs in a hand-off note, and what belongs in `AGENTS.md` instead?

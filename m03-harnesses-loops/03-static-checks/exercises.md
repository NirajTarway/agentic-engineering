# Exercises: M03-03

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): which tool found what
For each of ruff's and mypy's findings in `stats.py`, say whether it pointed at a **real bug**, a **style issue**, or a **possible future bug**. **Evidence:** a table in `EX1.md`.

## Exercise 2 (easy): the tempting shortcut
An agent proposes `# type: ignore` on the line that returns `None`. Explain why that is the wrong fix here and what to do. **Evidence:** 3 sentences.

## Exercise 3 (medium): one more rule
Add the ruff rule set `SIM` (simplifications) or `C4` (comprehensions) to your `select`. Fix what it finds, or justify one ignore with a comment. **Evidence:** the diff and your decision.

## Exercise 4 (medium): a hook or pre-commit
Wire `python checks.py` into a git pre-commit hook (see M02-06). Test that a commit with a lint error is refused. **Evidence:** the hook file and the refusal output.

## Exercise 5 (hard): type the CLI
Extend mypy's strict mode to `tests` as well, or find out why that is harder. **Evidence:** the config change and the errors you got.

## Challenge
Add the same checks to a real project of yours, starting with the **strictest settings that pass today** and tightening them one rule at a time. **Evidence:** the config history in git.

## Self-check (5 questions)
1. What can a type checker find that tests did not?
2. Why is adding `# noqa` to make a check pass dangerous with agents?
3. Why run all checks with one command?
4. Why must `checks.py` be tested by breaking something?
5. When is ignoring one rule acceptable?

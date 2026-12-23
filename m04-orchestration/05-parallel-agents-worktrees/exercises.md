# Exercises: M04-05

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): why a worktree?
Explain in 3 sentences what a worktree gives you that two agents in the same folder would not. **Evidence:** your explanation, and the output of `git worktree list`.

## Exercise 2 (easy): pick tasks
Which of these pairs are good candidates for parallel agents, and which are not: (a) a new `export` module and a new `import` module; (b) two different changes to `parse_args`; (c) a README rewrite and a bug fix in `shares.py`? **Evidence:** a table with a reason for each.

## Exercise 3 (medium): resolve the other way
Redo the merge but wrongly: keep the sort and the limit in the wrong order (limit, then sort). Which test catches it? **Evidence:** the failing test output.

## Exercise 4 (medium): a conflict you did not expect
Create two branches that change **different** lines of the same file, merge them (no conflict), and then make a **semantic** clash: one branch renames a function that the other calls. What happens, and what catches it? **Evidence:** the steps and the failure.

## Exercise 5 (hard): rebase instead
Redo the lab with `git rebase` of `feature-b` onto `main` (after `feature-a` is merged) instead of a merge. Compare the history, and the conflict you resolve. **Evidence:** both `git log --graph` outputs, and when you would prefer each.

## Challenge
Run three agents in parallel on a real project for an hour (M04-01's break-even permitting), with three worktrees and tasks chosen to touch different files. **Evidence:** your merge log, time spent on merging and review, and whether parallel paid off.

## Self-check (5 questions)
1. What is a git worktree?
2. Why one branch per agent?
3. What makes two tasks good candidates for parallel work?
4. Why run integration tests after a clean merge?
5. Why remove worktrees when you are done?

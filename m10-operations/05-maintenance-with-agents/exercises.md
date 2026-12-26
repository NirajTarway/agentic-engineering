# Exercises: M10-05

Do the [lab](lab/README.md) first. Work in your own copy.

## Exercise 1 (easy): your own pile
List the outdated dependencies of a project of yours (`python -m pip list --outdated` in its environment) and sort five of them with the policy. Evidence: the table with a reason for each.

## Exercise 2 (easy): stale instructions
Run `stale_references` on the instruction file of a real project. Evidence: the output, and for each hit: stale, or a wrong alarm?

## Exercise 3 (medium): commands, too
Extend the check to commands: every `python -m <module>` in the instruction file must be importable. Evidence: code and two tests.

## Exercise 4 (medium): an update with an agent
Take one minor update of a real or practice project. Let the agent read the change notes, list the affected calls and adapt them on a branch. Do not let it change tests. Evidence: the diff, your review with a verdict, and what the agent said it could not verify.

## Exercise 5 (hard): the policy on trial
Take the last 20 updates of an open project from its history and apply your policy after the fact. How many would have merged alone, and did any of those cause a fix soon afterwards? Evidence: the table and what you would change.

## Challenge
Delete something: a feature, a flag, a document, a rule in your instruction file. Write down how you made sure that nobody needs it, and how to bring it back.

## Self-check
1. Why is `0.7` to `0.8` treated as a major update?
2. Why wait with a brand-new version, and when not?
3. Why must the agent not change the tests during an update?
4. What in an agent's setup can go stale?
5. What three things does every task in the calendar need?

Answers are in [solutions.md](solutions.md). Try first.

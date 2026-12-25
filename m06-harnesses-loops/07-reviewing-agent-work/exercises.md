# Exercises: M06-07

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): claims versus evidence
List every claim in `PR_DESCRIPTION.md` and the evidence for or against each. **Evidence:** a table in `EX1.md`.

## Exercise 2 (easy): severity
Order your findings from most to least serious and explain the order in one sentence each. **Evidence:** the list. Which would you fix first, and which could wait?

## Exercise 3 (medium): write the review comment
For the shell-command finding, write the comment you would leave on the pull request: what is wrong, why it matters, a concrete suggestion. Keep it kind and specific. **Evidence:** the comment (5 sentences at most).

## Exercise 4 (medium): review the other way
Ask an agent to review the diff, with **no hints**. Score it against your findings: found, missed, false alarms. **Evidence:** a small table and one lesson about when you would trust such a review.

## Exercise 5 (hard): a small PR
Ask an agent for a small change in a project of yours, **and review it before you open a pull request**. **Evidence:** your completed checklist, the problems you found (or why you found none), and the diff size.

## Challenge
Write your own review checklist for a language or project you work in (10 items at most), test it on a past pull request, and refine it. **Evidence:** the checklist and what it caught.

## Self-check (5 questions)
1. Why read the diff before the description?
2. What does "answerability" mean for code an agent wrote?
3. Name three things a green test run does not prove.
4. When is it fine to approve with comments, and when must you request changes?
5. Why should you never open a pull request you have not reviewed yourself?

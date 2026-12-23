# Exercises: M04-02

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): a bad brief
Rewrite this brief so a worker could succeed: "Add reporting to Tally. Make it good." **Evidence:** your rewrite with the four fields.

## Exercise 2 (easy): why two roles
Why should the tests worker not see the code, and the reviewer not be the author? **Evidence:** 3 to 4 sentences.

## Exercise 3 (medium): break your own brief
Remove one field from brief A (say Done when) and run the worker again. What changed in what it returned? **Evidence:** the two results compared.

## Exercise 4 (medium): the reviewer's blind spot
Plant a defect that matches the spec but is wrong in practice (for example, a payer name with trailing spaces). Does worker C find it? Do you? **Evidence:** the defect, and who found it.

## Exercise 5 (hard): a leader that delegates
Use your tool's sub-agent feature (or three sessions) so that one leader session writes the briefs from the spec and launches the workers. What did you still have to do by hand? **Evidence:** a short log and the manual steps.

## Challenge
Define a reusable "reviewer" sub-agent or saved prompt for your project, with read-only tools, and use it on three pull requests. **Evidence:** the definition, three findings lists, and how many were useful.

## Self-check (5 questions)
1. What are the four parts of a good brief?
2. Why give workers narrow context?
3. Why must you still review when a reviewer agent said "no findings"?
4. Why write the tests from the spec rather than the code?
5. What do you do when a worker returns something wrong: edit it, or fix the brief? Why?

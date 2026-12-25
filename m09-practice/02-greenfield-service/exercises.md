# Exercises: M09-02

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): trace a requirement
Pick three rows of CONTRACT.md. For each, list the line in SPEC.md, the test in `tests/`, the task in TASKS.md and the commit that implemented it. Where is the chain weakest?

## Exercise 2 (medium): break your own service
Write five inputs your service has not been tested with (a huge amount, Unicode names, a very long description, a body that is not UTF-8, two requests at once). Run them. Which found a bug? Add a test for each bug before fixing.

## Exercise 3 (medium): review as a stranger
Swap your repository with another learner (or reread yours after a day) and review it against the checklist from M06-07 and M08-03. Write your findings the way you would in a pull request.

## Exercise 4 (medium): a second release
Add `DELETE /expenses/<index>` (a contract change). Update the spec first, then tasks, tests, code, notes, and tag `v0.2.0`. What did the spec-first order save you?

## Exercise 5 (hard): handover
Write a one-page "how this service works and how to change it" for a new teammate. Then ask someone to make a small change using only that page and your AGENTS.md. What was missing?

## Self-check
1. Why write the tests before the implementation?
2. What goes in AGENTS.md and what must stay in SPEC.md?
3. Why should the CI workflow have narrow permissions?
4. Why must the release notes be in the tagged commit?
5. Which artifacts must you own, and which can the agent draft?

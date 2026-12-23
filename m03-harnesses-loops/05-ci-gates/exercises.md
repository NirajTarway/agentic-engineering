# Exercises: M03-05

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): read someone else's workflow
Find a workflow in a public repository you know. For each step, say what it checks and what would make it fail. **Evidence:** a short table.

## Exercise 2 (easy): the leaky gate
Here is a step: `run: pytest || true`. What does it do, and why would an agent write it? **Evidence:** 3 sentences.

## Exercise 3 (medium): a fast and a slow job
Split your workflow into a fast `lint` job and a slower `test` job. Decide what runs where and why. **Evidence:** the file and a note on the order of feedback.

## Exercise 4 (medium): a matrix
Run the tests on two Python versions (3.11 and 3.12) with a build matrix. Look up the syntax in the official documentation. **Evidence:** the workflow and what you checked.

## Exercise 5 (hard): protect the main branch
In a repository you own, require your CI job to pass before merging. Then open a pull request that fails and try to merge it. **Evidence:** screenshots or descriptions, plus the exact setting you used. If you cannot do this (account, plan or repository type), say what blocked you.

## Challenge
Add a **CI check on the tests themselves**: a step that fails if a pull request deletes or edits files under `tests/` without a label or a note. Describe how an agent could still get around it. **Evidence:** the workflow and the gap.

## Self-check (5 questions)
1. Why run checks in CI when you run them locally?
2. What makes a gate "required"?
3. Why is `|| true` in a CI step a red flag?
4. Why must you break something to test your workflow?
5. What does a green CI run still not prove?

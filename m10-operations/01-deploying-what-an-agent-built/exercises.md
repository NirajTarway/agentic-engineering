# Exercises: M10-01

Do the [lab](lab/README.md) first. Work in your own copy.

## Exercise 1 (easy): which check found it?
For each bad build, name the check that refused it. Which of the three would a check for "the process runs" have let through? Evidence: a small table.

## Exercise 2 (easy): the setting nobody mentioned
Set `TALLY_REGION` as well and deploy `builds/1.2.0` again. Your script refuses to install it a second time: why is that right? Then do it in a fresh copy of the lab (or rename the folder `live/`). What happens now? Write the one line you would add to your task card or review checklist so that a new setting is never a surprise. Evidence: the output and the line.

## Exercise 3 (medium): a smoke test
Add a step to `healthy`: after `/readyz`, ask one real question of the service and compare the answer. Which kind of bad build does it catch that the version check does not? Evidence: a sixth build that fails only this test.

## Exercise 4 (medium): clean up without regret
Old versions pile up. Write `prune(root, keep=3)`, which deletes installed versions but never the live one nor the one a rollback would need. Work out by hand first which folders may go. Evidence: code and a test. (Deleting is a risky step: let the function return its plan first and delete only on a second call.)

## Exercise 5 (hard): approval in the pipeline
Write a GitHub Actions workflow (or the same for your platform) that builds once, deploys to a test environment, waits for a person, and deploys the **same** files to production. Mark what you could not try out. Evidence: the file and a list of what is unproven.

## Challenge
Write the deployment page for a real project of yours. Then ask a colleague to roll back using only that page while you watch in silence. Fix every place where they hesitated.

## Self-check
1. What is the difference between deploying and releasing?
2. Why must the health check ask for the version?
3. Why does a fix need a new version number?
4. What makes a rollback fast?
5. What should an agent never hold in a deployment?

Answers are in [solutions.md](solutions.md). Try first.

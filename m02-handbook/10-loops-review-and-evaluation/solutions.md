# Solutions: Chapter 10, Loops, review and evaluation

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. A good answer includes a numeric limit, a no-progress rule, and a protected path (tests, config). "Until it works" is not a stop condition.
2. Examples: edit the test, skip it, catch the exception, return the expected constant, relax a tolerance, delete the failing case. Guards: lock the folder, fail on a drop in test count or a new skip, require a test that fails on the old code.
3. A good plan has hidden checks (the agent cannot see them), at least three runs per task per setup, and states that differences smaller than the run-to-run variation prove nothing.

## Self-check

1. It starts with the diff (its shape first) and ends with a verdict and a deciding reason; the description comes last, because it is a claim.
2. Otherwise you cannot tell which change caused the difference.

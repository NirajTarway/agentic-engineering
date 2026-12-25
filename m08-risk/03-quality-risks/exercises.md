# Exercises: M08-03

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): real or invented?
For each, say how you would find out in under a minute whether it exists: a function `json.dumps(..., compact=True)`; a package `requests-pro`; a command-line flag `git commit --sign-off-all`; a method `list.flatten()`.

## Exercise 2 (medium): a dependency checklist
Write a six-question checklist for "may this new package enter our project?" (real? name close to another? maintained? needed? licence? how much code does it pull in?). Apply it to a package you use.

## Exercise 3 (medium): green and wrong
The lab's pull request passed all tests. List three reasons a test suite can be green while the code is wrong, and for each, the cheapest extra check.

## Exercise 4 (medium): pin a behaviour
Pick a function in Tally whose edge-case behaviour is not tested (for example the tie rule in `split_by_shares`). Write a test that pins today's behaviour, and explain when pinning is the right choice.

## Exercise 5 (hard): licences
An agent produces a 40-line function that looks very like a well-known open-source function. What do you do? Think about: how you would find the likely source, what licences allow, what you record, and what policy your team needs.

## Self-check
1. Name three ways an agent's code can be plausible and wrong.
2. Why is `callable(f)` not a test of `f`?
3. What makes a package name a warning sign?
4. How do you detect a silent behaviour change?
5. Why ask "where did this code come from?"

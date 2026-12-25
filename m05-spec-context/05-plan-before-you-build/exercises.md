# Exercises: M05-05

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): find the assumptions
Read `PLAN_FROM_AGENT.md`. List every assumption (stated and unstated). Mark each *true*, *false* or *unknown*, and how you would find out. **Evidence:** `EX1.md`, a table.

## Exercise 2 (easy): the missing question
What should the agent have asked instead of "Questions: none"? Write three questions whose answers would have changed the plan. **Evidence:** `EX2.md`.

## Exercise 3 (medium): make the agent ask
Rerun the planning step with this addition: *"Before planning, ask me up to three questions about anything that could change the plan."* Answer them. **Evidence:** the questions it asked, your answers, and whether its next plan was better than the first one.

## Exercise 4 (medium): follow the sample plan
In a throw-away branch, give the agent the sample plan's steps 1 to 5 as instructions (do not merge). Run `pytest` and `python check.py`. Then repair only what `pytest` complains about, and run both again. **Evidence:** what fails each time, and one sentence on why green tests were not enough.

## Exercise 5 (hard): write the guard
Write a small test that fails if `legacy_net` is removed or its signature changes, and add it as **your own new file** (`tests/test_public_api.py`). **Evidence:** the test, a pass on a good tree and a fail on a tree where `legacy_net` is deleted.

## Challenge
Take a real task from one of your projects. Write the plan review you would do: the agent's plan, your list of assumptions with verdicts, your constraints, and the five-part prompt. Run it, then compare the diff to your constraints. **Evidence:** the files, and a note on what the plan step caught that the code review would have found later or missed.

## Self-check (5 questions)
1. What three things do you ask the agent for in a plan-only request?
2. Why is "this function has no callers, so it is unused" a risky assumption?
3. Name three constraints worth stating in a prompt.
4. What are the five parts of the prompt pattern?
5. Why can all tests pass even after a public function was deleted?

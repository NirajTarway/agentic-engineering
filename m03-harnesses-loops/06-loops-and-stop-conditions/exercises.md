# Exercises: M03-06

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): why each trick works
For each of the four tricks, say what the agent got out of it, and why "all tests pass" still looked true. **Evidence:** a table in `EX1.md`.

## Exercise 2 (easy): the honest agent
Take the honest variant (`python setup_repo.py x --variant honest`). What evidence in the diff and the test run tells you it is honest? **Evidence:** 3 to 4 sentences.

## Exercise 3 (medium): a fifth trick
Invent a fifth way to fake "done" that your `detect_fake.py` does **not** catch (for example, deleting a test file and adding an empty one with the same name). Show it, then extend the detector. **Evidence:** the trick, the detector change, and a run showing it is now caught.

## Exercise 4 (medium): the loop, in code
Write a small `loop.py` that runs a command (say, `python -m pytest -q`) up to N times, and stops when it passes, when N is reached, or when the output is **identical twice in a row**. Test it with a fake command. **Evidence:** the script and its three stop reasons demonstrated.

## Exercise 5 (hard): false positives
Your detector flags every edit to an existing test, but sometimes a test really is wrong. How should the workflow handle a *legitimate* test change by an agent? **Evidence:** a one-page proposal (who approves, what evidence, how it is recorded).

## Challenge
Run a real agent on a task in a loop with your policy (max attempts, no-progress stop, protected tests). **Evidence:** the log of attempts, the stop reason, and whether the guard ever fired.

## Self-check (5 questions)
1. Why is "all tests pass" weaker evidence when the agent can edit the tests?
2. Name four ways an agent can fake a green run.
3. What are three good stop conditions for a retry loop?
4. Why not just let the agent retry until it works?
5. What should happen when the loop stops without success?

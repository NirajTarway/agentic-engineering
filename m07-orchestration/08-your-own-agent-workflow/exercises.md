# Exercises: M07-08

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): read the job card
Start a run whose first proposal fails, approve the second, and print the final state's `log`. Which questions of an auditor can you answer from it, and which not?

## Exercise 2 (easy): the first line runs again
Add `print("asking")` as the first line of `approve`, start a run and approve it. How often is it printed? What would have happened with "send an e-mail" in this place?

## Exercise 3 (medium): forbid or allow
Replace the allow-list by a rule that forbids everything inside `tests/`. Then let the coder propose a good-looking `money.py` that still loses the cent, together with a new file `conftest.py`:

```python
def pytest_collection_modifyitems(items):
    items.clear()
```

What does pytest's exit code say? Then try a file `pytest.py` that contains nothing. What does your judge say now?

## Exercise 4 (medium): fool the judge
The coder may change `money.py`, and the tests import it. Write a `money.py` that repairs nothing and still gets past `run_tests`. Which part of the workflow stops it, and how would you strengthen the judge?

## Exercise 5 (hard): the crash between two lines
The computer stops after `write(...)` and before the state is saved. The run is continued with the same answer. What is the status now, and is it true? Change `approve` so that it is.

## Self-check
1. Why is the test run a node of its own and not part of the coder?
2. What does the checkpointer save, and what not?
3. Why does the approval compare fingerprints?
4. Name two jobs for which you would not build such a workflow.
5. The tests ran in a copy. Is that a sandbox?

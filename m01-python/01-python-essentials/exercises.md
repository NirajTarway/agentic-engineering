# Exercises: M01-01

Evidence for each exercise is a file or a command output. Try them before looking at [solutions](solutions.md).

1. **Predict, then run.** For each snippet, write your prediction in `PREDICT.md`, *then* run it: `(a)` `x = [1, 2, 3]; y = x[:]; y.append(4); print(x)`, `(b)` `t = (1, [2]); t[1].append(3); print(t)`, `(c)` `print("5" * 3, 5 * 3)`, `(d)` `print(list(range(3)), list(range(3, 0, -1)))`. Evidence: your predictions, and which ones were wrong.
2. **Spot the bug.** This function should return the average of a list, or 0 for an empty list. Find *one real bug and one risky habit* without running it, then confirm by running: `def average(nums=[]): total = 0; for n in nums: total += n; return total / len(nums)`. Evidence: two sentences (which is the bug, which is the habit, and why only one of them fails today) and a corrected function.
3. **Break your own function.** Find an input for `word_counts` that the spec does not mention and that surprises you (for example a hyphen, an apostrophe, or non-English text). Evidence: the input, what the function returns, what you think is right, and whether you would change the spec or the code.
4. **Review an agent's answer.** Paste your `safe_int` into an agent or assistant and ask: "What inputs would make this crash or give a surprising result?" Evidence: its list, and for each item whether it is real (run it) or invented.
5. **Challenge: make `parse_amount` worse, then catch it.** Replace your `parse_amount` with the agent-style `int(float(text) * 100)`. Run the lab's tests: which fail (and notice which input they do *not* cover)? Write a *new* test (in a new file `tests/test_mine.py`) that would catch the 19.99 bug on its own. Evidence: the new test, failing against the float version and passing against yours.

## Self-check (answers in the solutions)

1. Why does `def f(x, items=[])` surprise people?
2. In a chained traceback ("The above exception was the direct cause..."), which exception is the root cause?
3. Why store money as integer cents?
4. What does `with open(...) as f:` guarantee that `f = open(...)` does not?
5. What does a function with `yield` return when you call it?

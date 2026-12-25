# Exercises: M01-04

1. **Read the checker.** Put `-> str` on `largest`, run mypy, and read the message. Evidence: the message and a sentence saying what it caught. Put the right hint back.
2. **A hint that lies.** Write a function `def first_word(text: str) -> str:` that returns `None` for an empty string. Evidence: mypy's message. Then give two different fixes (change the hint, or change the behaviour) and say which you would choose and why.
3. **True but loose.** Find a hint in your own code that mypy accepts but that says less than it could (for example `-> int | float`, `dict[str, object]`, or `Sequence` where you only ever return a list). Evidence: the hint, what the tighter one is, and whether the tighter one would break any caller.
4. **Review an agent's types.** Ask an agent: "Add type hints to this function" with a function of your own (4 to 10 lines). Evidence: its answer; every hint marked *true*, *loose* or *wrong*; and whether it used `Any` or `cast` (if so, ask it for a version without).
5. **Challenge: make illegal states unrepresentable.** `Entry(name="", kind=Kind.EXPENSE, cents=-5)` is currently allowed. Use `__post_init__` to reject an empty name and non-positive cents with `ValueError`, add tests in a new file `tests/test_entry_rules.py`, and keep `python check.py` at 17/17. Evidence: the code, the tests, and the output.

## Self-check

1. What does a type hint do at run time, and what does a type checker do?
2. Why is `-> Entry | None` better than `-> Entry` for `find`?
3. Give an example of a hint that the checker accepts but that is still wrong in spirit.
4. Why is adding `# type: ignore` to pass the checker a warning sign?
5. Why use `Enum` instead of the strings `"expense"` and `"payment"`?

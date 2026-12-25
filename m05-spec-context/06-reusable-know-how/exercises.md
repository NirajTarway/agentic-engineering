# Exercises: M05-06

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): choose the tool
For each, say hook, skill or saved prompt, instruction line, or example, and why: (a) "run the formatter after every edit"; (b) "how to write a database migration (two pages)"; (c) "money is whole cents"; (d) "never touch the `tests/` folder"; (e) "review this diff with our checklist". **Evidence:** `EX1.md`.

## Exercise 2 (easy): break your hook on purpose
Introduce a lint error and make your hook fire. Then fix it. **Evidence:** the hook output (pasted) and the commit that fixes it.

## Exercise 3 (medium): a third example
Add `EXAMPLES/tmp_path_test.py`: a working example of a pytest test that uses `tmp_path` and `capsys`. It must run and be lint-clean. **Evidence:** the file, its README line, and `python check.py` still at 16/16 or more.

## Exercise 4 (medium): measure the saving
Do a task twice in fresh sessions: once explaining the pattern in the prompt, once pointing at the example. **Evidence:** a small table: prompt length (words), diff size, number of corrections you had to make.

## Exercise 5 (hard): a blocking hook
Write a hook (or, in a tool without hooks, a pre-commit script) that **refuses** any change to files under `tests/` that already exist. Test it by trying to edit one. **Evidence:** the config or script, and the refusal message. Say what it does **not** protect against (for example, new test files, or an agent that edits through another route).

## Challenge
Start a **personal library** repository: at least five examples, three saved prompts and one hook, each with a one-line "when to use". Use it on a real task and add one example from what you explained twice. **Evidence:** the repository, and a short note on what you used and what you pruned.

## Self-check (5 questions)
1. What is the difference between a skill and a hook?
2. When is a hook better than a line in `AGENTS.md`?
3. Why must an example in your library actually run?
4. Why start with a portable `prompts/` folder and a pre-commit hook?
5. Name two things that make a hook safe to leave on.

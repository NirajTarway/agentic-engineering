# Exercises: M01-09

1. **Break the good one.** Copy `samples/good` to a scratch folder and plant one defect for each of five different doctor items (for example: an email in `pyproject.toml`, an unannotated function, `import unittest` in a test, a fake key in a file, a deleted `AGENTS.md`). Run `doctor.py` after each. Evidence: a table of defect, item that went red, and the hint it gave. Which hint was clearest, and which would you reword?
2. **Fool the doctor.** Make `samples/good` score 20/20 while being a worse project (for example: three tests that assert nothing, or `AGENTS.md` with 40 words of nonsense that mentions pytest). Evidence: what you did, and one new check that would catch it.
3. **Write the agent's instructions.** Write the `AGENTS.md` for your own project: how to run the tests and tools, the rules of the codebase, what the agent must never do. Then give an agent a small task and see whether it follows the file. Evidence: your `AGENTS.md`, the task, and one rule the agent followed and one it did not.
4. **Review an agent's scaffold.** Ask an agent for a project scaffold *without* giving it the course rules ("create a Python project for a CLI tool"). Run `doctor.py` on the result. Evidence: the score, the failed items, and what each reveals about the agent's defaults (old layout? no types? no tests?).
5. **Challenge: add a 21st check.** Copy `doctor.py` to `doctor2.py` and add a check of your own (for example: tests contain at least one `pytest.raises`; `pyproject.toml` pins no tool to an exact version; `README.md` mentions the Python version). Evidence: the code, a project that fails it, and one that passes.

## Self-check

1. Why is a health checklist useful when an agent scaffolds the project?
2. Which two doctor items do you treat as non-negotiable, and why?
3. What does a score of 20/20 *not* tell you?
4. Why does `AGENTS.md` list the exact commands for tests and tools?
5. Why does the lab protect `doctor.py` with a hash, and what would go wrong if you could edit it?

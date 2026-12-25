# Exercises: Chapter 9, Harnesses

These exercises check that you can *use* the ideas, not just recognise them. Write short answers (a few sentences each).

1. List the harness parts your current project has. For each, write how you would *prove* it can fail. Which of them have you never seen fail?
2. Pick one check that you could silence (a `noqa`, a skipped test, a loosened config). Write the rule that should stop an agent doing it, and the automatic guard that enforces it.
3. For five actions an agent might want (run tests, install a package, delete a file, push, read `.env`), assign allow, ask or deny with a reason.

## Self-check

1. Why must tests be written before the agent implements?
2. What is the difference between a sandbox and a permission rule?

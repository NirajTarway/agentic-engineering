# Exercises: M01-02

1. **Look inside.** In your `.venv`, find three things: the file that says which Python it came from, the program you run to start Python, and the folder where packages live. Evidence: three paths in `NOTES.md`.
2. **Throw it away.** Delete `.venv` (the folder only: check the path first) and rebuild it with one command. Evidence: the command, and `check.py` still passing. What does this tell you about what is *valuable* in the project?
3. **Which Python?** With the environment *not* activated, run `python -c "import sys; print(sys.prefix)"`, then `.venv/bin/python -c "..."` (same code). Evidence: both outputs, and a sentence on why they differ.
4. **Read an agent's setup.** Ask an agent: "Write the commands to set up this project on a new laptop." Compare with your steps 6 to 8. Evidence: a list of differences, and for each whether the agent's version is safe (installs into `.venv`? declares? locks?) or has a legacy pattern.
5. **Challenge: a name you did not choose.** Ask an agent to add a "money parsing library" to Tally. It will suggest a package. Before installing: find its page on pypi.org, and write down who publishes it, when it was first released, and how many releases it has. Would you add it? Evidence: your decision and reasons, in four sentences. (Do not install anything you have not checked.)

## Self-check

1. What is a virtual environment, in one sentence?
2. Why is `pip freeze > requirements.txt` a poor record of what you *chose*?
3. What does a lock file give you that `"requests>=2.31"` does not?
4. What is the real test that a project's setup is complete?
5. Why can `uv add some-plausible-name` be risky when an agent does it?

# Exercises: M01-03

1. **Make it break.** In `project/`, change the entry point to `tally = "tally:main"` (wrong module). Reinstall and run `tally`. Evidence: the exact error, and the line of the traceback that tells you which module Python looked for. Then fix it.
2. **Find the floor.** Your `requires-python` says `>=3.11`. Find *one* feature in the code that would justify a higher floor, or conclude none does. Evidence: a sentence.
3. **Add a command.** Add a second command `tally-version` that prints the version from the installed metadata (`importlib.metadata.version("tally")`). Evidence: the `[project.scripts]` line, the function, and the output after reinstalling.
4. **Review a scaffold.** Run `uv init --package scratch` in an empty folder (or ask an agent to scaffold a package). Evidence: a list of every line of the generated `pyproject.toml` you would change, and why (look at `authors`, `requires-python`, `description`, `build-system`).
5. **Challenge: prove the flat layout's trap.** In a copy of your project, make the layout flat (move `src/tally` up to `tally/`). Show a case where a test passes against the working copy but the *built wheel* lacks a file (hint: add a data file such as `tally/rates.json` and leave it out of the build configuration). Evidence: the test passing in the flat layout, the missing file in the installed copy, and one sentence on what the `src` layout would have done. (Building wheels is taught in M01-08; you may use `uv build` and unzip the wheel.)

## Self-check

1. What bug does the `src` layout prevent?
2. What does `[project.scripts] tally = "tally.cli:main"` create?
3. What is an editable install, and why must the project be installed to `import tally` in the `src` layout?
4. Name two things a scaffold may put in `pyproject.toml` that you should review.
5. Why is `setup.py` considered legacy?

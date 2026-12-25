# Exercises: M01-08

1. **Read the wheel's own description.** Unzip (or list) the wheel from the lab and print `METADATA`, `entry_points.txt` and `RECORD` (`python -m zipfile -e dist/<wheel> some_empty_folder`). Evidence: the three outputs, and which line of `METADATA` came from which line of `pyproject.toml`.
2. **The stale version.** In a scratch copy of the project with an editable install, change `version` in `pyproject.toml` and run `tally --version` *before* reinstalling, then again after. Evidence: both outputs and an explanation of why the first is stale.
3. **Is the name free?** Pick a distinctive name for a project of your own, and check whether it exists by opening `https://pypi.org/project/<name>/` in a browser (reading only; do not register or upload anything). Evidence: the name, what you found, and what you would do if it were taken. Why is a name like `tally` unlikely to be free?
4. **Review an agent's publish workflow.** Ask an agent: "Write a GitHub Actions workflow that publishes this package to PyPI when I push a version tag." **Do not run it or commit it with real credentials.** Evidence: the file, then a list of everything it can *do* (triggers, permissions, secrets, which actions it uses), and your verdict. A workflow using *trusted publishing* needs no stored token: did it?
5. **Challenge: package data.** Add `src/tally/currency.txt` (the text `USD`) and read it from `cli.py` with `importlib.resources.files("tally").joinpath("currency.txt").read_text()`. Build, and look inside the wheel and the sdist. Evidence: is the file there, in which, and what exactly did you add to make it so?

## Self-check

1. What is the difference between a wheel and an sdist, and why does a release ship both?
2. Why keep the version in one place only?
3. Why test the wheel in a clean environment, from another folder, rather than just running the tests?
4. What does TestPyPI give you that a real upload does not?
5. A bad release is already on PyPI. Can you replace version 0.2.0 with a fixed file? What do you do instead?

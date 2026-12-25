# Solutions: M01-03

## A reference `pyproject.toml`

```toml
[project]
name = "tally"
version = "0.1.0"
description = "Split an expense between people, in whole cents."
readme = "README.md"
requires-python = ">=3.11"
dependencies = []

[project.scripts]
tally = "tally.cli:main"

[dependency-groups]
dev = ["pytest>=8"]

[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

Files: `src/tally/__init__.py` (a docstring), `src/tally/money.py` (unchanged), `src/tally/cli.py` (`flat/tally.py` with `from tally.money import split_cents`), `src/tally/__main__.py` (`from tally.cli import main` then `raise SystemExit(main())`), `tests/test_tally.py` (the same three tests, imports changed, no `sys.path` line), `README.md`, `.gitignore`.

Tested: this layout passes `python check.py` 17/17 (in a fresh venv, installing with `pip install -e`), the `tally` command and `python -m tally` both print `Asha 334`, `Ben 333`, `Cy 333` from another folder, and the three tests pass. The untouched starter shows 1/17. A flat copy of `tally.py` placed in `project/` makes `import tally` succeed without installing, so the check flags it.

## Reference `LAYOUT_NOTES.md`

> **Why the src layout.** In the flat layout, running Python from the project folder imports the loose files sitting next to you, so tests pass against the working copy even if the installed package would be broken or missing files. With src, nothing is importable until the project is installed, so the tests exercise the installed package and an accidental import cannot hide a packaging mistake.
>
> **What pyproject.toml replaced.** The old setup.py ran code to declare the name and modules. The pyproject.toml declares the same facts as plain data, and also holds the Python requirement, the entry point command, the build backend and the tool settings, none of which had a standard place before.

## Exercise answers

1. Tested on Windows with pip: `ImportError: cannot import name 'main' from 'tally'`. The line that matters is in the generated command wrapper (`...\Scripts\tally.exe\__main__.py`, line 2; on macOS and Linux the script `.venv/bin/tally`): `from tally import main`. That is Python reading your entry point. Lesson: an entry point is only checked when you run the command.
2. Nothing in this code needs more than 3.11 (f-strings, `divmod`, dict comprehensions). A higher floor would only be justified by a feature such as `tomllib` (3.11), `match` (3.10) or `typing.Self` (3.11). Keep the floor as low as you actually test.
3. `tally-version = "tally.cli:version"` with `def version(): print(importlib.metadata.version("tally")); return 0`. After reinstalling, `tally-version` prints `0.1.0`. (The entry point needs a reinstall, even in editable mode, because the command wrapper is created at install time.)
4. Typical: `authors` (your name and email), `requires-python` (set to your interpreter), `description = "Add your description here"`, the default `uv_build` backend (fine, but know it), `readme` pointing at a stub. Each is either a privacy issue or a placeholder that would be published.
5. In the flat layout a data file next to the module is found when tests run from the project folder, so tests pass. If the build configuration does not list it, the wheel omits it, and an installed copy raises `FileNotFoundError`. With `src`, the tests run against the *installed* package, so they fail early, in your environment, instead of for your users. (Your exact steps will differ by build backend; the result you need is the contrast.)

## Self-check

1. Importing the working copy by accident instead of the installed package, which hides packaging mistakes.
2. A command named `tally` that calls `main()` from `tally/cli.py` when the project is installed.
3. An install that points at your source, so edits are live. In the `src` layout the package is not on the import path until it is installed, so the project must be installed first.
4. Any two of: `authors` (name and email), `requires-python`, the description placeholder, the build backend, the entry point target.
5. It stores project facts in executable code, so tools must run it to read them; `pyproject.toml` is plain data with a standard schema.

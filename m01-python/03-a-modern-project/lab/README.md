# Lab: from a pile of scripts to a project

`flat/` is a working little Tally: `tally.py` (the command line), `money.py` (the splitting), a test file with a `sys.path` hack, and a `setup.py`. You will build the modern version in a new folder `project/`, next to `flat/`. **Do not edit `flat/`.**

Try the old one first: `cd flat`, `pip install pytest` (inside a venv), `pytest`, `python tally.py split 1000 Asha Ben Cy`. **What you should see:** `3 passed` and three lines, `Asha 334`, `Ben 333`, `Cy 333`.

## Target layout

```text
project/
  pyproject.toml
  README.md
  .gitignore
  src/tally/__init__.py
  src/tally/__main__.py
  src/tally/cli.py          (was flat/tally.py)
  src/tally/money.py        (was flat/money.py)
  tests/test_tally.py       (was flat/test_tally.py, without the sys.path hack)
```

## Steps

1. **You:** read the four files in `flat/`. Write down what `setup.py` declares (it is two facts).
2. **You:** write a short brief for the agent: the target layout above, "keep behaviour identical", "tests import `tally.cli` and `tally.money`", "no sys.path hacks", "no personal details in pyproject.toml", "show me the plan and pyproject.toml before writing files". (No agent? Do steps 3 to 4 by hand: it is the better practice for this lesson.)
3. **Agent (optional):** let it draft `project/`. If you use `uv init --package`, look at what it wrote before you edit anything.
4. **You: review it against this checklist** before you run anything:
   - Is the package under `src/tally/`, with nothing importable at the top of `project/`?
   - `[project]`: name `tally`, a version, a real description, `requires-python = ">=3.11"` (not just "the agent's Python")?
   - Does `[project.scripts]` name a module and function that **exist** (`tally.cli:main`)?
   - Is there a `[build-system]` table?
   - Any `authors` with a real name or email? (Remove them.)
   - Any `setup.py`, `setup.cfg`, `MANIFEST.in`? Any `sys.path`?
   - Does `.gitignore` list `.venv/`, `__pycache__/`, `*.egg-info/`, `dist/`, `build/`?
5. **You:** in `project/`, create the environment and install: `uv venv`, then `uv pip install -e . pytest` (fallback: `python -m venv .venv`, activate, `pip install -e . pytest`).
6. **You:** prove it three ways, from `project/`: `pytest -q` (**what you should see:** `3 passed`); `tally split 1000 Asha Ben Cy` (the command, three lines); `python -m tally split 1000 Asha Ben Cy` (the same three lines). Then run the command **from another folder** (`cd ..`): it must still work.
7. **You:** prove the layout is doing its job. In a plain Python (outside any venv with your project installed), from `project/` run `python -c "import tally"`. **What you should see:** `ModuleNotFoundError`. Now copy `flat/tally.py` into `project/` and run it again: it "works". That accident is exactly what the `src` layout prevents. Delete the copy.
8. **You:** copy `LAYOUT_NOTES.template.md` to `LAYOUT_NOTES.md` and fill the sections.
9. **You:** from the lab folder (not `project/`) run `python check.py`. It builds a temporary venv and installs your project, so it needs network access and takes about 20 seconds.

**What you should see:** `17/17 checks passed`. Before you start, the same command shows `1/17`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| layout | a missing `__init__.py` or `__main__.py`, or tests not named `test_*.py` |
| no legacy files | `tally.py`, `money.py` or `setup.py` copied into the top of `project/` |
| metadata complete | description under 3 words, `requires-python` missing, no `[build-system]`, or `readme` points to a file that does not exist |
| `tally` command declared | `[project.scripts]` missing |
| no email address | a generated `authors` line: delete it |
| `import tally` fails without installing | a `tally.py` or `tally/` folder at the top of `project/` |
| pip install -e works | a typo in `pyproject.toml` (the message is shown), or no network access |
| the `tally` command prints the right split | the entry point names the wrong module or function |

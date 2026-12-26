# M01-03 A modern project: pyproject.toml and the src layout

| | |
|---|---|
| **Objectives** | read and write a `pyproject.toml`; explain the `src` layout and the bug it prevents; declare a command-line entry point; run a package with `python -m`; install a project in editable mode; review the project an agent scaffolds, including what it writes about you |
| **Prerequisites** | [M01-02](../02-environments-and-dependencies/README.md) (environments, `uv` or `venv`) |
| **Time** | about 2 hours |
| **Tools** | Python 3.11+, uv (or `venv` + `pip`); a network connection (the check builds and installs your project once) |

## Why it matters

A scattering of scripts works until you want to test it, share it, install it, or hand it to an agent. Then you need a **shape** that every tool and every agent recognises. Agents are strongly shaped by what they see in your repository: a project with the standard layout gets standard, correct changes; a pile of files gets guesses. This lesson gives you the shape.

## Intuition

A kitchen with labelled drawers (cutlery here, pans there) lets a stranger cook in it. A kitchen where everything is on the counter works for the person who put it there. `pyproject.toml` is the label on the drawer front: *what this project is, what it needs, what commands it provides, and how to build it*, in one standard file.

### The picture

Tests import the installed package, not the files that happen to lie next to them.

```mermaid
flowchart LR
  T["pyproject.toml"] --> I["pip install -e ."]
  S["src/tally/"] --> I
  I --> K["Installed package: tally"]
  X["tests/"] -->|"import tally"| K
  C["tally on the command line"] --> K
```

## Concepts

**`pyproject.toml`.** One file, in [TOML](https://toml.io/) format, at the project root. Its parts:

| Table | Holds |
|---|---|
| `[project]` | the project's identity: `name`, `version`, `description`, `readme`, `requires-python`, `dependencies`, and more |
| `[project.scripts]` | **entry points**: command names that run a Python function once the project is installed |
| `[build-system]` | which tool builds the project (`requires`, `build-backend`); always include it |
| `[tool.NAME]` | settings for one tool (`[tool.pytest.ini_options]`, later `[tool.ruff]`, `[tool.mypy]`) |
| `[dependency-groups]` | dependencies for development only (such as `pytest`), not needed by users |

**The `src` layout.** The importable package lives in `src/tally/`, not next to `pyproject.toml`. Python puts the current folder first in its search path, so in a *flat* layout, `import tally` run from the project folder finds your loose files, whether or not the project is installed. Your tests then pass against the working copy, and you find out only later that the installed package is broken or missing files. With `src`, nothing is importable until you install the project (an editable install is one command), so tests always exercise what users will get. The Python Packaging User Guide gives this reason first (checked 2026-12-25).

**Package and module.** A folder with an `__init__.py` is a *package*. A `.py` file is a *module*. `src/tally/cli.py` is the module `tally.cli`.

**Entry point.** `tally = "tally.cli:main"` under `[project.scripts]` means: when installed, create a command `tally` that calls `main()` in module `tally.cli`. This replaces "run `python path/to/script.py`".

**`python -m tally`.** Runs the package's `__main__.py`. It works from any folder once the package is installed, and it is how you run a package without a script entry.

**Editable install.** `uv sync` (or `pip install -e .`) installs your project so that the installed copy *points at* your source. Edit a file and the change is live; no reinstall. The project must be installed before `import tally` works in the `src` layout.

**README, licence, `.gitignore`.** A README (what, how to run, how to test), a licence, and a `.gitignore` for `.venv/`, `__pycache__/`, `*.egg-info/`, `dist/` and `build/`. The packaging guide now wants the licence as an SPDX string, such as `license = "MIT"`; older build tools reject that (setuptools needs a recent version, 77 or newer).

**What a scaffold writes about you.** `uv init` fills `authors` with your name and email from your git settings (tested with uv 0.14.0), and sets `requires-python` to the Python you happen to run. Both end up in a public file if you publish. Review generated files for personal details and for the right Python floor.

## Walkthrough (an example; agent output varies from run to run)

Priya has `flat/`: `tally.py`, `money.py`, a test file with a `sys.path` hack, and a `setup.py`.

> **Prompt (You → Agent):** Convert this flat project into a modern Python project in `project/`: src layout, pyproject.toml with a `tally` command, tests in `tests/` without sys.path hacks, a README and a .gitignore. Keep behaviour identical. Do not run anything yet; show the file list and the pyproject.toml first.

> **Example agent output (abridged):** a tree (`src/tally/__init__.py`, `cli.py`, `money.py`, `__main__.py`, `tests/test_tally.py`), and a `pyproject.toml` that contains `authors = [{ name = "...", email = "..." }]`, `requires-python = ">=3.14"`, and `[project.scripts] tally = "tally:main"`.

Priya reads the draft against the checklist in the lab. Three findings:

1. The `authors` line has a real name and email taken from her git settings. She removes it (she did not ask for it to be published).
2. `requires-python = ">=3.14"` is just the Python on the agent's machine. The code needs only 3.11, so she sets `>=3.11`. A higher floor needlessly shuts people out.
3. The entry point says `tally:main`, but `main` lives in `tally.cli`. It would install and then crash with `ImportError`. She fixes it to `tally.cli:main` and proves it by installing and running `tally split 1000 Asha Ben Cy`.

None of these shows up as a test failure. They show up when you **read the file** and **run the installed command**. The decision was hers.

## In your tool

| | |
|---|---|
| Scaffold | `uv init --package NAME` creates `src/NAME/`, a `pyproject.toml` and a README (tested with uv 0.14.0; it also created `uv_build` as the build backend). The lab uses `setuptools` so it needs nothing special; either works. |
| Install your project | `uv sync` (installs the project and its dev group) or `pip install -e .` |
| Run | `uv run tally ...`, `uv run python -m tally ...`, or the venv's `tally` command |
| Agent tip | give the agent an `AGENTS.md` that states the layout and the commands (M05-03 teaches this), so it does not recreate flat files |

Checked on 2026-12-25 against the Python Packaging User Guide pages [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) and [src layout vs flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/), and by running `uv init --package` with uv 0.14.0 on Windows.

## Spot the legacy

| Legacy | Why it is a problem | Modern |
|---|---|---|
| `setup.py` (with `setup.cfg`, `MANIFEST.in`) | project facts live in executable code; tools must run it to learn anything | `pyproject.toml` (plain data) |
| `sys.path.insert(0, ...)` in tests or scripts | hides import mistakes and breaks when the folder moves | install the project (editable) |
| `requirements.txt` as the project definition | no name, no version, no entry points | `[project]` + `uv.lock` |
| `license = {file = "LICENSE"}` / `license = {text = "MIT"}` (the table forms) | deprecated in the packaging guide | `license = "MIT"` (a string) |
| `python tally.py` run from the repo root | only works from that folder | `tally` command or `python -m tally` |

## Common mistakes

- **Flat files plus a `src/` folder.** Leaving `tally.py` in the root makes `import tally` work by accident, which defeats the layout.
- **An entry point pointing at the wrong module.** It installs fine and fails at run time. Always run the command once.
- **Forgetting `[build-system]`.** Tools then guess a default; be explicit.
- **Committing generated folders** (`*.egg-info/`, `dist/`).
- **Publishing personal details** from `authors` (or the git email) without noticing.

<details>
<summary>Optional deep dive: what "editable" means</summary>

An editable install does not copy your code into `site-packages`. It adds a small pointer file there (a `.pth` file or an import hook, depending on the build tool) that tells Python to look in your `src/` folder. So `import tally` loads your working files, and `pip list` still shows `tally` as installed. Remove it with `uv pip uninstall tally` (or `pip uninstall tally`).
</details>

## Summary

- `pyproject.toml` is the project's identity card: metadata, entry points, build system, tool settings.
- Use the `src` layout so tests run against the installed package, not accidental files.
- Install the project (editable), then run it by command or `python -m`.
- Read what an agent or scaffold writes: personal details, the Python floor and the entry point are the usual faults.

## Lab

[`lab/`](lab/README.md): convert a flat project (`flat/`) into a modern one (`project/`), with a short written reflection. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) (Python Packaging User Guide).
- [src layout vs flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) (Python Packaging User Guide).
- [Entry points specification](https://packaging.python.org/en/latest/specifications/entry-points/) (Python Packaging User Guide).
- [uv: working on projects](https://docs.astral.sh/uv/guides/projects/) (uv documentation; not re-read for this lesson).

**See also:** AI Odyssey [From notebook to project](https://github.com/NirajTarway/ai-odyssey/tree/main/06-production/20-mlops/01-notebook-to-project) ([being written; read this until then](../../WHILE_YOU_WAIT.md#from-notebook-to-project)) approaches project layout from a data-science notebook.

Previous: [M01-02 Environments and dependencies](../02-environments-and-dependencies/README.md) · Module: [M01](../README.md) · Next: [M01-04 Typed, readable Python](../04-typed-readable-python/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

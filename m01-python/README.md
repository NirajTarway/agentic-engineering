# M01 Modern Python for Agentic Engineers

The Python you need to **read, run, check and start** projects that agents write: the modern way, with `uv`, `pyproject.toml`, the `src` layout, type hints, pytest, ruff, mypy, Git and packaging. Older patterns appear only in a "Spot the legacy" box.

**How the labs work.** Each step is "Agent (optional), then You verify". Every lab works with no agent at all, and `python check.py` tests *results*, not which tool you used. `uv` is the main path (fast, one tool); every lab also works with `python -m venv` and `pip`.

**Already comfortable with Python?** M01-01 ends with a 12-question skip-test: 11 or more right and you can move on to M01-02.

| Lesson | Status |
|---|---|
| [M01-01 Python essentials for reading agent code](01-python-essentials/README.md) | done (awaiting review) |
| [M01-02 Environments and dependencies](02-environments-and-dependencies/README.md) | done (awaiting review) |
| [M01-03 A modern project: pyproject.toml and the src layout](03-a-modern-project/README.md) | done (awaiting review) |
| [M01-04 Typed, readable Python](04-typed-readable-python/README.md) | done (awaiting review) |
| [M01-05 Testing with pytest](05-testing-with-pytest/README.md) | done (awaiting review) |
| [M01-06 Code quality: ruff and mypy](06-code-quality-ruff-and-mypy/README.md) | done (awaiting review) |
| [M01-07 Git and GitHub for projects](07-git-and-github-for-projects/README.md) | done (awaiting review) |
| [M01-08 Packaging and distribution](08-packaging-and-distribution/README.md) | done (awaiting review) |
| [M01-09 Start a project the agentic way](09-start-a-project-the-agentic-way/README.md) | done (awaiting review) |

**Tested with** (on Windows, 2026-12-25): Python 3.14.3, uv 0.14.0, pytest 9.2.0, ruff 0.17.8, mypy 2.5.0, build 1.6.1, git 2.50.1. The labs need Python 3.11 or newer. The commands in the lessons were run on Windows; the course workflow also checks that every lab's starter behaves as documented on Linux. Nothing was run on macOS.

**What the module does not teach:** the whole of Python (see the official tutorial), web frameworks, data science libraries, async, or how agents work inside (see M04-03).

Previous: [course map](../README.md) · Next: [M02 Concept Handbook](../m02-handbook/README.md), then [M03 Setup](../m03-setup/README.md)

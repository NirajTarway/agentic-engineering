# Solutions: M01-08

## The expected end state

`pyproject.toml` (changes only):

```toml
[project]
name = "tally"
version = "0.2.0"
description = "Split an expense between people, in whole cents."
readme = "README.md"
license = "MIT"
license-files = ["LICENSE"]
requires-python = ">=3.11"
authors = [{ name = "Tally contributors" }]
dependencies = []

[project.urls]
Homepage = "https://example.com/tally"
Changelog = "https://example.com/tally/changelog"
```

(`[project.urls]` must come *after* the plain keys such as `dependencies`: a table header ends the previous table, so a key placed below it would belong to `urls`.)

`src/tally/__init__.py`:

```python
"""Tally: split expenses in whole cents."""

from importlib.metadata import version

__version__ = version("tally")
```

`CHANGELOG.md`:

```markdown
# Changelog

## 0.2.0
### Added
- `tally --version` prints the installed version.
- MIT licence file and project links in the package metadata.

## 0.1.0
- First version: `tally split AMOUNT_CENTS NAME...` in whole cents.
```

`MANIFEST.in` (one line): `include CHANGELOG.md`. `.gitignore`: `.venv/`, `__pycache__/`, `.pytest_cache/`, `*.egg-info/`, `build/`, `dist/`. `LICENSE`: the MIT text with a line such as `Copyright (c) 2026 Tally contributors`.

Build with `uv build` or `python -m build`. Tested: both produce `tally-0.2.0.tar.gz` and `tally-0.2.0-py3-none-any.whl`, the wheel has 10 files (four modules, plus metadata, `entry_points.txt` and the licence), and `python check.py` shows `15/15`. The untouched starter shows `1/15`.

**The release surprise (tested with setuptools):** without `MANIFEST.in`, the sdist contains `LICENSE`, `README.md` and the source but **not** `CHANGELOG.md`; the build still succeeds and says nothing. That is why step 5 says to *open* the built files.

## Reference `RELEASE_CHECKLIST.md`

```markdown
# Release checklist

## Before the release
- [ ] All tests, ruff and mypy pass on a clean checkout
- [ ] Version bumped in pyproject.toml (the only place)
- [ ] CHANGELOG.md has an entry for this version
- [ ] README and licence are included and correct
- [ ] Build wheel and sdist, then open them and check the contents
- [ ] Install the wheel in a clean environment and run it from another folder
- [ ] Upload to TestPyPI first and install from there

## After the release
Create a git tag for the version and push it. Install the published version in a clean environment and run it. If the release is bad, yank it (never reuse a version number) and publish a fixed one; the next release gets a new number.
```

## Exercise answers

1. `Version: 0.2.0`, `Name: tally`, `Requires-Python: >=3.11`, `License-Expression: MIT` and the description come from the `[project]` table; `Project-URL:` lines from `[project.urls]`; the README text is the body of `METADATA`. `entry_points.txt` holds `[console_scripts]` and `tally = tally.cli:main` (from `[project.scripts]`). `RECORD` lists every file with a hash and size.
2. Before reinstalling it prints `tally 0.2.0` (tested: the number from when the project was installed); after `uv pip install -e .` it prints the new number. An editable install records metadata at install time, and `version("tally")` reads that record. Lesson: after changing the version, reinstall (`uv sync` or `pip install -e .`).
3. Any honest answer works. Names are first come, first served, and short common words such as `tally` are almost certainly taken, which is why a project should pick a distinctive name early and why an agent should never be allowed to "just upload". If it is taken you choose another name; the *import name* (`tally`) can stay different from the *distribution name* on PyPI.
4. A safe workflow: triggers on a pushed tag only, `permissions: id-token: write` for the publishing job and `contents: read` otherwise, uses the official `pypa/gh-action-pypi-publish` action with trusted publishing (no stored token), builds in one job and publishes in another, with an *environment* that needs your approval. Red flags: a `PYPI_TOKEN` secret, a trigger on every push, `permissions: write-all`, actions pinned to nothing, publishing without running tests. (The workflow details are from general knowledge and were not re-checked against the current documentation; check them before using.)
5. Tested with setuptools: a plain `currency.txt` next to the modules is in **neither** the wheel nor the sdist; the build succeeds, and a program that reads the file after installation would fail with `FileNotFoundError` (that last step was not run). Adding `[tool.setuptools.package-data]` with `tally = ["currency.txt"]` puts it in the wheel (`tally/currency.txt`) and in the sdist. Lesson: build, then open the result.

## Self-check

1. A wheel is a ready-to-unpack archive that installers use directly (fast, no build step). An sdist is the source plus build instructions, which lets anyone build for their own platform and lets other tools repackage it. Ship both.
2. Two copies can disagree, and a release with `0.2.0` in the metadata and `0.1.0` in the code is confusing to debug.
3. Tests run against your working folder, with your tools installed. A clean environment shows what a *user* gets: missing files, missing dependencies, a broken command.
4. A rehearsal on a separate index: you see how the page looks and whether the install works, and the version number is not burned on the real index.
5. No. A version number on PyPI can never be reused. You *yank* the bad release (installers skip it unless pinned) and publish a new version, such as 0.2.1.

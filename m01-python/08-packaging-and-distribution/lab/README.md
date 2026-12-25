# Lab: release tally 0.2.0 (without publishing it)

`tally/` is the project from [M01-03](../../03-a-modern-project/README.md) at version 0.1.0, with a new `--version` flag. It has no licence, a placeholder author with an email address, no changelog, an empty `.gitignore`, and a version number written in two places. You turn it into a release: build it, **open the built files and check what is inside**, install the wheel in a clean environment and run it from another folder. **Nothing is uploaded anywhere.**

## Setup

```bash
uv venv
uv pip install -r requirements.txt
# fallback: python -m venv .venv ; activate ; pip install -r requirements.txt
source .venv/bin/activate       # Windows PowerShell: .venv\Scripts\Activate.ps1
cd tally
uv pip install -e .             # (or: pip install -e .) so you can run the tests
python -m pytest -q             # 3 passed
cd ..
python check.py                 # starter: 1/15
```

## Steps

1. **You:** read `tally/pyproject.toml`. List what is missing or wrong for a release (licence, author, links, version in two places, the `.gitignore`).
2. **Agent (optional):** ask an agent to fix the metadata. Give it the rules: version `0.2.0`; `license = "MIT"` as an SPDX string (not the deprecated table form), `license-files = ["LICENSE"]`; authors with a project name and **no email**; a `[project.urls]` table with placeholder `https://example.com/...` links; do not touch `money.py`, `cli.py` or the tests. **You:** read the diff.
3. **You:** in `src/tally/__init__.py` replace the hard-coded `__version__ = "0.1.0"` with `from importlib.metadata import version` and `__version__ = version("tally")`, so the version lives in `pyproject.toml` only. Add a `LICENSE` file (the MIT text; see Further reading in the lesson; use a project name, not your own, in the copyright line). Add `CHANGELOG.md` with a `## 0.2.0` entry (what is new) above a `## 0.1.0` entry. Fill in `tally/.gitignore` (`dist/`, `build/`, `*.egg-info/`, `.venv/`, `__pycache__/`).
4. **You:** build: `uv build` (or `python -m build`). You get two files in `tally/dist/`: a wheel (`.whl`) and a source distribution (`.tar.gz`).
5. **You: open them.** A wheel is a zip file: `python -m zipfile -l dist/tally-0.2.0-py3-none-any.whl`. An sdist is a tarball: `python -m tarfile -l dist/tally-0.2.0.tar.gz`. Check: the four modules are in the wheel, the tests are not, `LICENSE` is in both, and the changelog is in the sdist. **Is it?** (If not, find out why and fix it; the lab README of a real project would call this "the release surprise".)
6. **You:** reinstall the project (`uv pip install -e .`) so the installed metadata shows the new version, and run the tests again.
7. **You:** prove the wheel works for someone else: create a throwaway environment elsewhere, install only the wheel, and run `tally --version` from a different folder. (`check.py` does the same automatically.)
8. **You:** copy `RELEASE_CHECKLIST.template.md` (in the lab folder) to `RELEASE_CHECKLIST.md` and write the checklist you would follow for every release. **Do not publish anything.**
9. **You:** run `python check.py` from the lab folder.

**What you should see:** `15/15 checks passed`. Before you start it shows `1/15`.

## If the check fails

| ✘ | Likely cause |
|---|---|
| code and tests unchanged | you edited `money.py`, `cli.py` or the tests; restore them |
| licence | `license = "MIT"` must be a plain string; `license-files = ["LICENSE"]`; and the file must hold the full MIT text |
| authors | no `email` key, and the name must not stay "Your Name" |
| version in ONE place | `__version__` must be computed (`version("tally")`), not a string literal |
| CHANGELOG | the headings must read `## 0.2.0` and `## 0.1.0`; the 0.2.0 entry needs a few words |
| dist/ holds exactly one wheel and one sdist | old files from an earlier build are still in `dist/`; delete those two by name, then rebuild |
| wheel is up to date | you changed `src/` after building; build again |
| the sdist contains ... CHANGELOG | setuptools leaves `CHANGELOG.md` out of the sdist by default. Add a file `MANIFEST.in` with the line `include CHANGELOG.md` and rebuild |
| clean environment | read the hint line: it is the last line pip printed |
| RELEASE_CHECKLIST | six or more `- [ ]` items under "Before the release", and an "After the release" section that mentions the tag, TestPyPI, a clean install and `yank` |

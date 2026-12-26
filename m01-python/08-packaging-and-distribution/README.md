# M01-08 Packaging and distribution

| | |
|---|---|
| **Objectives** | explain what a wheel and an sdist are; complete a project's release metadata (version, SPDX licence, authors, URLs); keep the version in one place; build with `uv build` or `python -m build`; open the built files and check what is inside; install the wheel in a clean environment; write a release checklist; know what TestPyPI, tags, trusted publishing and yanking are, without publishing anything |
| **Prerequisites** | [M01-03](../03-a-modern-project/README.md) (a src-layout project with `pyproject.toml`); [M01-07](../07-git-and-github-for-projects/README.md) (tags and `.gitignore`) |
| **Time** | about 2 hours |
| **Tools** | Python 3.11+, uv (or `build` from pip), setuptools 77+ (installed automatically by the build) |

## Why it matters

"It works on my machine" is the oldest bug. Packaging is how a project becomes something *another* machine, or another person, or another agent can install and run. Agents are good at writing the metadata and bad at noticing what is missing from the result: the build succeeds even when the changelog, a data file or the licence did not make it in. This lesson is about **building, then opening what you built**.

## Intuition

A project folder is your kitchen. A package is the meal in a box that you hand to somebody: the box must contain the food (the code), the label (the metadata: name, version, licence), the instructions (the README and entry point), and not your dirty dishes (tests, caches, secrets). Before you ship a box you open it.

### The picture

Build once, test the built thing in a clean place, then publish exactly that file.

```mermaid
flowchart LR
  S["Source"] --> B["Build"] --> W["Wheel: one file"]
  W --> C["Clean environment: install and try"]
  C -->|"works"| P["Publish this same file"]
  C -->|"missing file or dependency"| S
```

## Concepts

**Distribution.** The thing you hand over. Two kinds matter:

- **Wheel** (`.whl`): a ready-to-install zip. Installers unpack it: no build step, fast. Its name encodes the version and compatibility: `tally-0.2.0-py3-none-any.whl` means "pure Python, any platform".
- **Source distribution, sdist** (`.tar.gz`): the source plus what is needed to build it. It lets others build for their platform and lets distributions repackage your project. Release both.

**Build.** `uv build` (or `python -m build`) reads `pyproject.toml`, calls the build backend (here setuptools, named in `[build-system]`), and writes both files to `dist/`.

**Metadata** (from `[project]`): `name`, `version`, `description`, `readme`, `requires-python`, `authors`, `license`, `license-files`, `urls`, `dependencies`. Use the **SPDX** form for the licence: `license = "MIT"` plus `license-files = ["LICENSE"]`. The old table forms (`license = {text = "MIT"}`) and `License ::` classifiers are deprecated.

**One version, one place.** Write the version in `pyproject.toml` only. Code that needs it reads it from the installed metadata: `importlib.metadata.version("tally")`. Two copies of a number will eventually disagree. Note: an editable install records the version when you install, so after you change it, reinstall.

**Changelog.** A human-readable list of what changed in each version (newest first). It is how users decide whether to upgrade. Keep it short, in words a user understands.

**Version numbers.** `MAJOR.MINOR.PATCH` (semantic versioning): a patch fixes bugs, a minor adds features without breaking users, a major may break them. A version number once uploaded to PyPI can **never be reused**.

**Tag.** A Git label on the exact commit you released (`git tag v0.2.0`), so you can always get the source back.

**Where releases go.** PyPI is the public index. **TestPyPI** is a separate rehearsal index. Uploads can be done with `twine` or `uv publish`, and CI can publish with **trusted publishing** (the index trusts your repository's workflow, so no long-lived token is stored). This lesson explains these and does not use them: you do not publish anything.

**Yank.** You cannot delete-and-replace a release. You *yank* it (installers skip it unless it is pinned) and publish a new version.

**Check the result.** Open the wheel and the sdist (`python -m zipfile -l`, `python -m tarfile -l`). Install the wheel in a fresh environment and run it from another folder. *Tests passing* tells you the source works, not that the package does.

## Walkthrough (an example; agent output varies from run to run)

Lena asks an agent: "Prepare version 0.2.0 for release." It bumps the version, adds a licence line, writes a changelog and runs `uv build`: "Done." She does not take the word for it.

She lists the wheel: the four modules, the metadata, the licence. Good, and no tests. She lists the sdist: the source and the licence, but no `CHANGELOG.md`; setuptools does not include it unless told. She adds `include CHANGELOG.md` to `MANIFEST.in` and rebuilds. Then she creates a throwaway environment, installs only the wheel, and from her home folder runs `tally --version`. It prints `tally 0.1.0`: the agent had left a second hard-coded version in `__init__.py`. She makes the code read the version from the metadata, rebuilds, and checks again: `tally 0.2.0`.

The agent made the changes. Lena found the two problems by opening the box.

## In your tool

Packaging is plain commands, the same in every editor.

| | |
|---|---|
| Build (uv) | `uv build` |
| Build (pip) | `python -m build` |
| List a wheel | `python -m zipfile -l dist/<name>.whl` |
| List an sdist | `python -m tarfile -l dist/<name>.tar.gz` |
| Install into a clean env | `uv venv /tmp/t`, then `uv pip install -p /tmp/t dist/<name>.whl` (or `python -m venv` and `pip install`) |
| Tag a release | `git tag v0.2.0` |

Checked on 2026-12-25 by running uv 0.14.0, `build` 1.6.1 and setuptools 77 or newer on Windows. PyPI, TestPyPI, trusted publishing and `uv publish` are described from general knowledge and the packaging guide's description; **no upload was made and those services were not exercised**. Read the [Python Packaging User Guide](https://packaging.python.org/en/latest/) before your first real release.

## Spot the legacy

| Legacy | Why | Modern |
|---|---|---|
| `python setup.py sdist bdist_wheel` | runs arbitrary code; deprecated as a command | `uv build` or `python -m build` |
| `license = {text = "MIT"}` and `License :: OSI Approved` | deprecated forms | `license = "MIT"` (SPDX) and `license-files` |
| `twine upload` with a saved token in CI | a long-lived secret | trusted publishing |
| `__version__ = "0.2.0"` copied by hand | two sources of truth | read it from the metadata |
| shipping from your working folder | whatever is lying around goes in | build clean, open the result, install it fresh |

## Common mistakes

- **Not opening the build.** The build succeeds even when files are missing (a changelog, a data file).
- **Two versions.** Metadata says one thing, the code another.
- **Tests and secrets in the package.** Check the wheel's file list.
- **Reusing a version number.** It cannot be done on PyPI; bump it.
- **Letting an agent publish.** Uploading is outward-facing and cannot be undone; it is always your decision and your credentials.
- **Your email in the metadata.** `uv init` copies it from Git; remove it unless you mean to publish it.

<details>
<summary>Optional deep dive: why does the sdist miss files?</summary>

The sdist contains what the build backend decides: the package sources, `pyproject.toml`, the README and licence files it knows about, and anything matched by `MANIFEST.in` (setuptools). Other backends choose differently; some include everything Git tracks. Which files go in is a backend setting, not a Python rule, so always look at the actual list.
</details>

## Summary

- A release is two files: a wheel and an sdist. Build them, then open them.
- Keep the version in one place; use SPDX for the licence; leave your email out.
- Test the wheel in a clean environment from another folder.
- Publishing is irreversible: rehearse on TestPyPI, tag the release, never reuse a version, yank instead of replacing.
- You write the release checklist; an agent can follow it, but you sign off.

## Lab

[`lab/`](lab/README.md): release tally 0.2.0 without publishing: fix the metadata, add the licence and changelog, build, open the wheel and sdist (one file is missing), install the wheel in a clean environment, and write your release checklist. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [Python Packaging User Guide](https://packaging.python.org/en/latest/) (official).
- [Writing your `pyproject.toml`](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) (official).
- [Packaging Python projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) (official; includes TestPyPI).
- [uv: building and publishing](https://docs.astral.sh/uv/guides/package/) (official).
- [Semantic Versioning](https://semver.org/) and [Keep a Changelog](https://keepachangelog.com/).
- [Choose a licence: MIT](https://choosealicense.com/licenses/mit/) (the text to copy for the lab).

Previous: [M01-07 Git and GitHub for projects](../07-git-and-github-for-projects/README.md) · Module: [M01](../README.md) · Next: [M01-09 Start a project the agentic way](../09-start-a-project-the-agentic-way/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

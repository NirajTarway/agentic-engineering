---
marp: true
theme: default
paginate: true
---

# M01 Modern Python for Agentic Engineers

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- An agent hands you a Python project: can you tell in five minutes whether it is healthy, or are you trusting it?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- read the Python an agent writes, and a traceback, without guessing
- create an environment, declare dependencies and install a project with `uv` (or `venv` and `pip`)
- lay out a project with `pyproject.toml` and the `src` layout
- write typed, tested code and run ruff and mypy without silencing them

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M01-01: Python essentials for reading agent code

- **Idea:** You do not need all of Python; you need to read functions, classes, exceptions and tracebacks well enough to check an agent.
- **Watch for:** Chained exceptions (`raise ... from`) and the `float` money trap (`int(19.99*100)` is 1998).

<!-- Say: Read the traceback from the bottom: the last line says what, the line above says where. Demonstrate: Run one of the lab's broken scripts and read the traceback aloud, bottom up. -->

---

## M01-02: Environments and dependencies

- **Idea:** A project's dependencies live in its own environment, declared in a file, not in the global Python.
- **Watch for:** Activating the venv on Windows (PowerShell policy); forgetting which Python is running.

<!-- Say: Show `uv venv` and `uv pip install`; say that `venv` and `pip` do the same job. Demonstrate: Install the wrong version of a library globally, show the damage, then redo it in a venv. -->

---

## M01-03: A modern project: pyproject.toml and the src layout

- **Idea:** One file declares the project; `src/` stops you importing the working copy by accident.
- **Watch for:** Entry point names (`tally.cli:main`) and forgetting to reinstall after changing them.

<!-- Say: Say why the flat layout hides packaging mistakes. Demonstrate: Run the same test from the flat layout with and without the package installed. -->

---

## M01-04: Typed, readable Python

- **Idea:** Type hints are checked documentation: they let a tool find a class of bugs and let you read an agent's code faster.
- **Watch for:** `Optional`/`| None` and the instinct to add `Any` or `type: ignore` to make errors vanish.

<!-- Say: Show one mypy error that a test would not have caught. Demonstrate: Add a hint, run `mypy`, read the message together. -->

---

## M01-05: Testing with pytest

- **Idea:** A suite is only as good as its ability to fail: break the code on purpose.
- **Watch for:** Writing tests that repeat the implementation's formula; no `pytest.raises` test.

<!-- Say: Run the learners' suite against a mutant; if it passes, say 'you found a hole'. Demonstrate: Add one `parametrize` case that kills a surviving mutant. -->

---

## M01-06: Code quality: ruff and mypy

- **Idea:** Configure the tools deliberately, fix the cause, and prove your check command can fail.
- **Watch for:** `--fix` changing behaviour; tempting `# noqa`; a `checks.py` that ignores exit codes.

<!-- Say: Contrast 'make the warning go away' with 'fix the problem'. Demonstrate: Plant `import os` and watch `checks.py` go red. -->

---

## M01-07: Git and GitHub for projects

- **Idea:** History is permanent: decide what goes in first; a leaked key is rotated, not deleted.
- **Watch for:** Thinking the later commit that deletes `.env` removes it; `git add .` before `git status`.

<!-- Say: Show `git log --all -S` finding a 'deleted' secret. Demonstrate: Run `reset --soft` to the first commit and re-commit in three steps. -->

---

## M01-08: Packaging and distribution

- **Idea:** Build, then open what you built: success of the build proves little.
- **Watch for:** Version in two places; reusing a version number; assuming the sdist contains everything.

<!-- Say: Say what a wheel and an sdist are in one sentence each. Demonstrate: List the sdist and show `CHANGELOG.md` missing until `MANIFEST.in` has `include CHANGELOG.md`. -->

---

## M01-09: Start a project the agentic way

- **Idea:** Spec first, scaffold with rules, then check with a script you did not edit.
- **Watch for:** Editing the doctor to raise the score; accepting 'done' from the agent; a 20/20 treated as proof of quality.

<!-- Say: Show the doctor's 20 items on the messy sample (0/20). Demonstrate: Run the doctor on a learner's scaffold live and read the first three failures. -->

---

## Discuss

- What would you check first in an agent's Python project, and why?
- When is `# type: ignore` or `# noqa` acceptable?
- What does a passing test suite not tell you?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: specific checks (layout, tests that can fail, secrets) rather than 'read the code'; narrow, named, justified; not as a way to get green; tests agree with the author's imagination; mutants and real use find the rest -->

---

## Live demo

- Open the M01-05 lab with the single weak test and run `python -m pytest -q`: one passing test.
- Copy the `m2_all_zero_allowed.py` mutant over the real file in a scratch copy and run the test again: still green.
- Ask the room what test would fail on this mutant. Take two suggestions.
- Write the `pytest.raises(ValueError)` test live and run it against the mutant: red.

<!-- If it goes wrong: If the agent or the editor misbehaves, switch to the terminal and do it by hand; the point is the mutant, not the tool. If the test passes on the mutant when it should not, you have found a real hole in your example: say so and fix it with the group. -->

---

## Your turn: the lab

- Each learner has a working environment, a src-layout project that installs, typed code that passes strict mypy, a test suite that kills the five mutants, clean ruff and mypy, a repository without a secret in its history, a built wheel, and a health score for their own project.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- Environment, `pyproject.toml`, `src` layout: one declared, repeatable project.
- Types, tests and linters are only worth what they can catch: prove they can fail.
- Git history is permanent; secrets get rotated.
- Open what you build; score what you start.

<!-- Ask each person to say one takeaway aloud. End on time. -->

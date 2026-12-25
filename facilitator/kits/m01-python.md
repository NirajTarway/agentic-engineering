# Kit: M01 Modern Python for Agentic Engineers

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M01](../../m01-python/README.md) · **Slides:** [m01-python.md](../slides/m01-python.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- read the Python an agent writes, and a traceback, without guessing
- create an environment, declare dependencies and install a project with `uv` (or `venv` and `pip`)
- lay out a project with `pyproject.toml` and the `src` layout
- write typed, tested code and run ruff and mypy without silencing them
- keep a repository clean (`.gitignore`, small commits, no secrets) and build a wheel and sdist
- score any project with a health checklist and say what the score does not prove

## Before the session (your preparation)

- Run each lab's starter yourself once (a few minutes each) so that you know what the failing check looks like.
- Check that learners can run `python --version` (3.11 or newer) and `git --version`; the readiness script in the guide does this.
- Decide `uv` or `venv` and `pip` for the room; both work, and `check.py` does not care which.
- Skip-test: M01-01 has a 12-question test; learners with 11 or more correct may skip to M01-02.

## Session plan

### Session A: Python you can read and an environment you can trust (M01-01 to M01-03) (about 95 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening problem: a project that 'works on my machine' | learners (pairs) |
| 15 | Concept talk: traceback reading, environments, `pyproject.toml`, `src` layout | facilitator |
| 10 | Live demo: break an environment on purpose, then fix it | facilitator then learners predict |
| 45 | Labs: M01-01 functions and traceback table, M01-02 environment, M01-03 convert a flat project | learners |
| 15 | Debrief: what did the check tell you that you did not expect | learners |

### Session B: typed, tested, checked (M01-04 to M01-06) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: an agent's tests all pass; how would you know they can fail? | learners |
| 15 | Concept talk: types, pytest, mutants, ruff, mypy | facilitator |
| 10 | Live demo: kill a mutant by adding one test | facilitator then learners |
| 50 | Labs: M01-04, M01-05, M01-06 | learners |
| 15 | Debrief: which tool found what | learners |

### Session C: git, packaging and the health check (M01-07 to M01-09) (about 110 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: a key is in the history; what now? | learners |
| 15 | Concept talk: small commits, `.gitignore`, rotate-not-delete, wheel and sdist, AGENTS.md | facilitator |
| 10 | Live demo: open a wheel and find what is missing | facilitator then learners |
| 60 | Labs: M01-07, M01-08, M01-09 | learners |
| 15 | Debrief: the health report | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M01-01 Python essentials for reading agent code

[Lesson](../../m01-python/01-python-essentials/README.md)

- **The one idea to land:** You do not need all of Python; you need to read functions, classes, exceptions and tracebacks well enough to check an agent.
- **What to say:** Read the traceback from the bottom: the last line says what, the line above says where.
- **What to demonstrate:** Run one of the lab's broken scripts and read the traceback aloud, bottom up.
- **Where learners usually get stuck:** Chained exceptions (`raise ... from`) and the `float` money trap (`int(19.99*100)` is 1998).
- **What a good answer looks like:** A TRACEBACKS table whose rows match the live runs: file, error, line, function.

### M01-02 Environments and dependencies

[Lesson](../../m01-python/02-environments-and-dependencies/README.md)

- **The one idea to land:** A project's dependencies live in its own environment, declared in a file, not in the global Python.
- **What to say:** Show `uv venv` and `uv pip install`; say that `venv` and `pip` do the same job.
- **What to demonstrate:** Install the wrong version of a library globally, show the damage, then redo it in a venv.
- **Where learners usually get stuck:** Activating the venv on Windows (PowerShell policy); forgetting which Python is running.
- **What a good answer looks like:** `tallyfmt` declared in `pyproject.toml`, environment present, global Python untouched.

### M01-03 A modern project: pyproject.toml and the src layout

[Lesson](../../m01-python/03-a-modern-project/README.md)

- **The one idea to land:** One file declares the project; `src/` stops you importing the working copy by accident.
- **What to say:** Say why the flat layout hides packaging mistakes.
- **What to demonstrate:** Run the same test from the flat layout with and without the package installed.
- **Where learners usually get stuck:** Entry point names (`tally.cli:main`) and forgetting to reinstall after changing them.
- **What a good answer looks like:** A project that installs, runs `tally` from another folder, and has no email in `pyproject.toml`.

### M01-04 Typed, readable Python

[Lesson](../../m01-python/04-typed-readable-python/README.md)

- **The one idea to land:** Type hints are checked documentation: they let a tool find a class of bugs and let you read an agent's code faster.
- **What to say:** Show one mypy error that a test would not have caught.
- **What to demonstrate:** Add a hint, run `mypy`, read the message together.
- **Where learners usually get stuck:** `Optional`/`| None` and the instinct to add `Any` or `type: ignore` to make errors vanish.
- **What a good answer looks like:** Strict mypy passes without `Any`, `cast` or `type: ignore`.

### M01-05 Testing with pytest

[Lesson](../../m01-python/05-testing-with-pytest/README.md)

- **The one idea to land:** A suite is only as good as its ability to fail: break the code on purpose.
- **What to say:** Run the learners' suite against a mutant; if it passes, say 'you found a hole'.
- **What to demonstrate:** Add one `parametrize` case that kills a surviving mutant.
- **Where learners usually get stuck:** Writing tests that repeat the implementation's formula; no `pytest.raises` test.
- **What a good answer looks like:** All five mutants killed; at least one fixed expected value instead of a recomputed one.

### M01-06 Code quality: ruff and mypy

[Lesson](../../m01-python/06-code-quality-ruff-and-mypy/README.md)

- **The one idea to land:** Configure the tools deliberately, fix the cause, and prove your check command can fail.
- **What to say:** Contrast 'make the warning go away' with 'fix the problem'.
- **What to demonstrate:** Plant `import os` and watch `checks.py` go red.
- **Where learners usually get stuck:** `--fix` changing behaviour; tempting `# noqa`; a `checks.py` that ignores exit codes.
- **What a good answer looks like:** Ruff, format check and strict mypy clean; `checks.py` exits non-zero on a planted defect.

### M01-07 Git and GitHub for projects

[Lesson](../../m01-python/07-git-and-github-for-projects/README.md)

- **The one idea to land:** History is permanent: decide what goes in first; a leaked key is rotated, not deleted.
- **What to say:** Show `git log --all -S` finding a 'deleted' secret.
- **What to demonstrate:** Run `reset --soft` to the first commit and re-commit in three steps.
- **Where learners usually get stuck:** Thinking the later commit that deletes `.env` removes it; `git add .` before `git status`.
- **What a good answer looks like:** No fake key in any commit; three small specific commits; a note that says rotate first.

### M01-08 Packaging and distribution

[Lesson](../../m01-python/08-packaging-and-distribution/README.md)

- **The one idea to land:** Build, then open what you built: success of the build proves little.
- **What to say:** Say what a wheel and an sdist are in one sentence each.
- **What to demonstrate:** List the sdist and show `CHANGELOG.md` missing until `MANIFEST.in` has `include CHANGELOG.md`.
- **Where learners usually get stuck:** Version in two places; reusing a version number; assuming the sdist contains everything.
- **What a good answer looks like:** Wheel installs in a clean environment and prints `tally 0.2.0` from another folder; nothing was published.

### M01-09 Start a project the agentic way

[Lesson](../../m01-python/09-start-a-project-the-agentic-way/README.md)

- **The one idea to land:** Spec first, scaffold with rules, then check with a script you did not edit.
- **What to say:** Show the doctor's 20 items on the messy sample (0/20).
- **What to demonstrate:** Run the doctor on a learner's scaffold live and read the first three failures.
- **Where learners usually get stuck:** Editing the doctor to raise the score; accepting 'done' from the agent; a 20/20 treated as proof of quality.
- **What a good answer looks like:** 18 of 20 or better with tests passing and no secrets, and a HEALTH.md that names what the score cannot see.

## Discussion questions

1. **What would you check first in an agent's Python project, and why?**
   *Listen for:* specific checks (layout, tests that can fail, secrets) rather than 'read the code'

2. **When is `# type: ignore` or `# noqa` acceptable?**
   *Listen for:* narrow, named, justified; not as a way to get green

3. **What does a passing test suite not tell you?**
   *Listen for:* tests agree with the author's imagination; mutants and real use find the rest

4. **A key was committed and pushed. List your first three actions in order.**
   *Listen for:* rotate first; then clean history; then prevention

5. **What would a 20/20 health score still miss?**
   *Listen for:* design, usefulness, tests that mean something

## Live-demo script

Goal: show that 'green' can be false, using only tools the learners already installed. About 10 minutes.

1. Open the M01-05 lab with the single weak test and run `python -m pytest -q`: one passing test.
2. Copy the `m2_all_zero_allowed.py` mutant over the real file in a scratch copy and run the test again: still green.
3. Ask the room what test would fail on this mutant. Take two suggestions.
4. Write the `pytest.raises(ValueError)` test live and run it against the mutant: red.
5. Restore the real file: green. Say: 'a test you have never seen fail is a hope.'

**When the demo goes wrong, use it:** If the agent or the editor misbehaves, switch to the terminal and do it by hand; the point is the mutant, not the tool. If the test passes on the mutant when it should not, you have found a real hole in your example: say so and fix it with the group.

## Checkpoint

Each learner has a working environment, a src-layout project that installs, typed code that passes strict mypy, a test suite that kills the five mutants, clean ruff and mypy, a repository without a secret in its history, a built wheel, and a health score for their own project.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M01-01 | 4/16 | 16/16 |
| M01-02 | 3/14 | 14/14 |
| M01-03 | 1/17 | 17/17 |
| M01-04 | 1/17 | 17/17 |
| M01-05 | 2/16 | 16/16 |
| M01-06 | 4/14 | 14/14 |
| M01-07 | 0/2 (8/17 after `setup_repo.py`) | 17/17 |
| M01-08 | 1/15 | 15/15 |
| M01-09 | 3/8 | 8/8 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

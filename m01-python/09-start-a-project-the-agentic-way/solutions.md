# Solutions: M01-09

## What the lab should look like at the end

- `python doctor.py samples/messy` → `0/20`. `python doctor.py samples/good` → `19/20` (only the Git item fails: the sample is not its own repository). The same sample copied to a temporary folder, put under Git with two commits, scores `20/20` (this is what `check.py` does).
- Your `my_project/` scores 18/20 or more with the tests and the secrets item passing. The first score of an agent's scaffold varies from run to run (not measured here). Likely misses are: an email address copied from Git into `pyproject.toml`, no `AGENTS.md`, `ruff format --check` failing, and only one commit.
- A reference run (tested): a project derived from the good sample, renamed, with two commits and a `HEALTH.md`, passes `check.py` 8/8. At the start the lab shows 3/8.

## Reference `HEALTH.md`

```markdown
# Project health

## What I fixed or decided
Score 20/20. The agent's first scaffold scored 17/20: it had left an email address in pyproject.toml, no AGENTS.md and a formatting problem. I removed the email, wrote AGENTS.md myself so it says how to run the tests, and ran ruff format. I decided to keep mypy strict.

## What the doctor cannot tell me
It cannot tell whether the tests check anything useful, whether the tool does what a user needs, or whether the design is sensible. A project can score 20/20 and still be wrong.
```

(The 17/20 is an illustrative story, not a measurement: write your own real numbers.)

## Exercise answers

1. Tested on the good sample (the Git item is red throughout, because the sample is not a repository, so ignore it):
   - an email address in `pyproject.toml` → "no email address in pyproject.toml";
   - removing the annotation from `count_words` → "every function in src/ is fully type-annotated" **and** "mypy is configured and passes" (two items for one defect: that is useful);
   - `import unittest` added to a test → "no unittest, os.path or typing.List/Optional" and also the ruff item (unused import);
   - a file with `sk-FAKE-for-lab-only` → "no secrets in the project folder";
   - deleting `AGENTS.md` → "AGENTS.md tells an agent how to work here".
   Your wording opinions are your own; a good hint says what to do, not only what is wrong.
2. Easy ways: tests such as `def test_a(): assert True` (three of them) satisfy "at least 3 tests" and "tests pass"; an `AGENTS.md` of filler words with the word `pytest`. A check that catches the first: count `assert` statements that involve a call to the code under test, or run the tests against a mutant (M01-05). The second needs a human reader, which is the point.
3. A good file names the exact commands (`python -m pytest -q`, `python -m ruff check src tests`, `python -m mypy src`), the layout (code in `src/`, tests in `tests/`), the rules (type hints everywhere, no secrets, no new dependencies without asking), and the limits (do not edit outside `src/` and `tests/`; do not commit). Whether the agent follows it varies from run to run: note which rule it broke and whether a *check* (not more words) can enforce it.
4. Typical findings: no `AGENTS.md`, no `.gitignore` entry for `.env`, a flat layout or a `setup.py`, `unittest` or `os.path`, no type hints, and a `requirements.txt` instead of `pyproject.toml`. Agents repeat the most common patterns in their training data, not the modern ones; a checklist in the prompt and a check afterwards close that gap.
5. Any reasonable check works. For example, "tests contain at least one `pytest.raises`" is an AST search for a `with pytest.raises(...)` context manager; test it on a project with and without it.

## Self-check

1. It turns "does this look right?" into 20 questions with yes/no answers, and an agent's scaffold usually repeats common (often old) patterns, which the checklist catches.
2. The tests pass (otherwise nothing else matters) and no secrets (the one mistake you cannot undo).
3. Whether the tests are meaningful, whether the code is correct for users, whether the design is good, whether dependencies are safe. It measures hygiene, not quality.
4. An agent that guesses commands wastes time or invents them. Exact commands also make "run the tests" something it can do without asking.
5. Otherwise the way to reach 20/20 is to edit the measurement. A check you can change to pass is not a check.

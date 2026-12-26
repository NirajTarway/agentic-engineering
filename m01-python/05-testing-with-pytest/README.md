# M01-05 Testing with pytest

| | |
|---|---|
| **Objectives** | write tests with `assert`, `parametrize`, fixtures, `tmp_path`, `capsys` and `pytest.raises`; organise a test folder; tell a test that checks *behaviour* from one that mirrors the *implementation*; prove tests can fail by breaking the code on purpose (mutants) |
| **Prerequisites** | [M01-03](../03-a-modern-project/README.md) (a project layout); [M01-01](../01-python-essentials/README.md) (exceptions) |
| **Time** | about 2 hours |
| **Tools** | Python 3.11+, pytest (8 or newer) |

## Why it matters

Tests are what turn "the agent says it works" into "I watched it work". An agent can write a hundred tests in a minute. A hundred tests that cannot fail are worth nothing. This lesson teaches the *mechanics* of pytest, and, more importantly, how to check that a test suite can actually catch a bug. (M06-01 then makes tests the *definition of done* for agent work.)

## Intuition

A smoke alarm that never goes off is not proof of no fire. To trust it you press the test button. A test suite needs a test button too: *deliberately break the code and see whether a test goes red.* If you can break the code and nothing fails, the suite has a hole exactly there.

### The picture

A test has three parts, and it earns trust by failing once.

```mermaid
flowchart LR
  A["Arrange: small input"] --> B["Act: call the function"] --> C["Assert: the exact result"]
  C --> D{"Break the code on purpose: does it fail?"}
  D -->|yes| E["A useful test"]
  D -->|no| A
```

## Concepts

**A test is a function** named `test_...` in a file named `test_*.py`, with plain `assert` statements. pytest finds them and runs each. A failed `assert` prints both sides of the comparison.

**Layout.** `tests/` next to `src/`, mirroring the package: `tests/test_splitter.py` for `splitter.py`. Configure pytest in `pyproject.toml`: `testpaths = ["tests"]` and, if you do not install the project, `pythonpath = ["src"]`.

**Parametrize.** One test, many cases: `@pytest.mark.parametrize("amount, expected", [(300, ...), (100, ...)])`. Each row runs and reports separately. Use it for tables of examples.

**Fixture.** A function marked `@pytest.fixture` that builds something tests need; a test asks for it by naming it as a parameter. Use fixtures for shared setup, not for hiding what the test is about.

**Built-in fixtures.** `tmp_path` (a fresh empty folder for each test, to write real files), `capsys` (captures what the program prints), `monkeypatch` (temporarily change an environment variable or attribute), `caplog` (captures log messages).

**Testing errors.** `with pytest.raises(ValueError): ...` passes only if that error is raised inside the block. Without it, a test that "expects" an error and gets none simply passes silently.

**Behaviour, not implementation.** Test *what the function promises* (parts add up to the total), not *how it does it* (which helper it calls). A test that repeats the code's own arithmetic can only agree with the code. Prefer fixed, hand-checked expected values.

**Boundary values.** Bugs live at the edges: zero, one, empty, negative, huge, exact ties. The middle of the range usually works.

**Mutation checking (by hand).** A *mutant* is a copy of your code with one small deliberate bug (a `<` that became `<=`, a check removed). A good suite **fails** on every mutant. If a mutant survives (all tests still pass), you have found a missing test. The lab ships five mutants; real mutation-testing tools automate this idea.

**What tests cannot tell you.** They prove the cases you thought of, not that the spec is right.

## Walkthrough (an example; agent output varies from run to run)

Priya asks an agent: "Write pytest tests for `split_by_shares`." She gets 14 tests. Before reading them she presses the test button: she runs them against the five mutants.

| Mutant | Real tests |
|---|---|
| m1: leftover cents go to the first names | caught |
| m2: all-zero shares returns zeros | **survives** |
| m3: float division | **survives** |
| m4: ties go to the *last* name | caught |
| m5: negative shares accepted | **survives** |

Three survivors. She reads the agent's tests and finds why: they cover the examples in the docstring and nothing else. No `pytest.raises` anywhere (so m2 and m5 are invisible), and no amount bigger than a few thousand (so floats look exact). She asks for tests of invalid input and huge amounts, reads the new tests, and re-runs the mutants. All five are killed. One of the agent's original tests recomputed the answer with the same formula as the code; she replaces it with a fixed expected value.

The agent wrote the tests. Priya decided which holes mattered, and she knew because she tried to break the code.

## In your tool

pytest is a plain command, so this is the same in every editor. Ask the agent to run `python -m pytest -q` and show the output; do not accept "the tests pass" without it.

| | |
|---|---|
| Run all | `python -m pytest -q` |
| Run one | `python -m pytest -q tests/test_splitter.py -k ties` |
| Stop at first failure | `python -m pytest -x` |
| Show prints | `python -m pytest -s` |

Checked on 2026-12-25 by running pytest 9.2.0 with Python 3.14 (the lab needs `pytest>=8`). Official pytest documentation links are under Further reading (not re-read for this lesson).

## Spot the legacy

| Legacy | Why | Modern |
|---|---|---|
| `class TestX(unittest.TestCase)` with `self.assertEqual` | boilerplate, loses pytest's readable failures | plain functions and `assert` |
| `setUp` / `tearDown` | hidden shared state | fixtures |
| a loop of cases inside one test | the first failure hides the rest | `parametrize` |
| asserting on printed text as the main check | brittle; logic is hidden in the output | return values; `capsys` only for the CLI layer |
| tests that copy the implementation's formula | can only pass | fixed, hand-checked expected values |

## Common mistakes

- **No negative tests.** Every promise of "raises ValueError" needs a `pytest.raises` test.
- **Only the middle.** Add zero, one, empty, huge and ties.
- **Fixtures that hide the point.** If you must open three files to understand a test, simplify.
- **Trusting a green run.** Green means "no test failed", not "no bug". Break the code and see.
- **Changing the code to make a wrong test pass.** If a test and the spec disagree, fix the one that is wrong.

<details>
<summary>Optional deep dive: why `-p no:cacheprovider`?</summary>

pytest keeps a `.pytest_cache` folder with results from the last run (so `--lf` can re-run failures). The check script turns it off so that running your tests against copies of the code leaves nothing behind. Everyday use does not need it; just keep `.pytest_cache/` in `.gitignore`.
</details>

## Summary

- Tests are plain functions with `assert`; use `parametrize` for tables, fixtures for setup, `tmp_path` and `capsys` for files and output, `pytest.raises` for errors.
- Test behaviour with fixed expected values, at the boundaries.
- A suite is only as good as its ability to fail: break the code on purpose and see.
- Agents write many tests quickly; you check which holes remain.

## Lab

[`lab/`](lab/README.md): a share-splitting module with one weak test, and five mutants. You write the tests (by hand or with an agent), prove they kill every mutant, and write notes. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [pytest: Get started](https://docs.pytest.org/en/stable/getting-started.html) (official).
- [pytest: How to parametrize](https://docs.pytest.org/en/stable/how-to/parametrize.html) and [fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) (official).
- [pytest: tmp_path](https://docs.pytest.org/en/stable/how-to/tmp_path.html) (official).
- [Mutation testing](https://en.wikipedia.org/wiki/Mutation_testing) (background on the idea).

**See also:** [M06-01 Tests as the definition of done](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md) uses these mechanics to define "done" for an agent.

Previous: [M01-04 Typed, readable Python](../04-typed-readable-python/README.md) · Module: [M01](../README.md) · Next: [M01-06 Code quality: ruff and mypy](../06-code-quality-ruff-and-mypy/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

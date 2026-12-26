# M06-01 Tests as the definition of done: test-first with an agent

| | |
|---|---|
| **Objectives** | write tests from a spec before any code exists; use them as the agent's definition of done; judge whether a test suite is good enough using mutants and property tests |
| **Prerequisites** | [M05-01](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md), [M05-05](../../m05-spec-context/05-plan-before-you-build/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, pytest, hypothesis (installed by the lab), your agentic editor |

## Why it matters

An agent told to "make it work" will stop when *something* says it works. If that something is a test you did not read, or one the agent wrote after the code, "done" means very little. A test you wrote **first**, from the spec, is the one thing the agent cannot talk its way past. Simon Willison's *red/green TDD* pattern says the same: write the failing test, see it fail, then let the agent make it pass.

## Intuition

An exam is set before the lesson, not written afterwards by the student. If the student writes both the answers and the questions, a perfect score tells you nothing. Your tests are the exam paper; the agent is the student.

### The picture

Test-first with an agent. The red run is what gives the green run its meaning.

```mermaid
flowchart LR
  T["Write the test from the spec"] --> R{"Red?"}
  R -->|"no: proves nothing"| T
  R -->|"yes: lock it"| A["Agent writes code"] --> G{"Green?"}
  G -->|no| A
  G -->|yes| M{"Do planted bugs turn it red?"}
  M -->|"no: weak test"| T
  M -->|yes| V["You review"]
```

## Concepts

**Red, then green.** *Red*: the test fails, and fails for the reason you expect (here, the function does not exist). *Green*: it passes after the implementation. A test never seen red might pass on anything.

**Lock the tests.** Once the tests are red and reviewed, the agent must not change them. If it can edit the exam, "all tests pass" is meaningless (M06-06 shows how agents fake it). The lab saves a fingerprint of your tests and checks it later. In a real project the same idea is a protected folder, a review rule, or a hook (M05-06).

**Are my tests good enough?** Passing tests prove nothing about the *tests*. A **mutant** is a deliberately wrong version of the code. If your tests still pass on it, they have a hole. This is mutation testing, done by hand here with three mutants. Real tools automate it (for example `mutmut` for Python; not used in this lab).

**Example tests and property tests.** An example test says "for this input, that output". A **property test** says "for *any* input of this kind, this is always true", and the library generates hundreds of inputs, including awkward ones. For `settle_up`: for any balances that add up to zero, after the payments everyone is at zero. With `hypothesis`:

```python
from hypothesis import given, strategies as st

@given(st.lists(st.integers(-10_000, 10_000), min_size=1, max_size=8))
def test_something(values): ...
```

Use examples for specific cases and readable intent, properties for rules that must hold everywhere.

**Who reads what.** An agent can draft tests, but **you** read every assertion, because a weak test is invisible until it matters. Ask of each: *what wrong implementation would make this fail?*

## Walkthrough (an example; agent output varies)

Dev reads the spec for `settle_up`. Rule 3 says everyone ends at zero, rule 4 says at most n-1 payments. He writes ten tests, one of them a `@given` property test, and sees `ModuleNotFoundError: No module named 'tally.settle'`: red, for the right reason. He runs `python check.py --lock`.

He gives an agent the spec and the locked tests: "make them pass; do not edit tests". The agent adds `src/tally/settle.py`. `pytest` shows `29 passed`. Dev checks the diff: one new file.

Then `check.py` swaps in three buggy versions. His suite catches the wrong-direction and missing-validation bugs, but **not** the third: when a debtor and a creditor are cleared at the same moment the buggy code emits a 0-cent payment. His tests never had two equal debts. He adds `{"A": 500, "B": 500, "C": -500, "D": -500}`, and the mutant dies. The agent's work was not the problem; his tests were incomplete, and now they are not.

## In your tool

This lesson has no tool-specific setup: any editor and any agent will do, as long as you can tell it not to edit the tests. Checked on **2026-12-23**: the `hypothesis` import and `@given` usage match its documentation (hypothesis.readthedocs.io); the examples above were run by the lab. **Cursor and the editors' own "protected file" settings were not checked.** For a hard guarantee that tests are untouched, use a hook or review (M05-06, M06-05).

## Common mistakes

1. **Tests written after the code, by the same agent.** The tests then describe what the code does, not what you wanted.
2. **Never seeing red.** A test that passed on the first run proves nothing.
3. **Letting the agent edit the tests to make them pass.** The most common fake "done".
4. **Only example tests.** Good for intent, but blind to the case you did not think of.
5. **Treating a green run as the end.** Green on weak tests is false comfort; check for surviving mutants.
6. **Asserting too little.** `assert result` or `is not None` passes on nearly everything.
7. **Over-specifying.** Tests that pin the exact order of results the spec leaves free break on harmless changes.

<details>
<summary>Optional deep dive: where this method stops</summary>

Test-first needs a spec you can state precisely. For fuzzy work (a UI, an exploratory script) it fits poorly, and manual testing (M06-02) matters more. Property tests are only as good as your generator: if it never makes an empty dictionary or all-zero balances, those cases go untested. And mutants here are written by the course; real bugs are stranger, so treat "caught all three" as a floor, not a guarantee.
</details>

## Summary and key takeaways

- A test written **first**, from the spec, and **seen red**, is the agent's definition of done.
- **Lock** the tests so the agent cannot move the goalposts.
- Passing is not proof: use **mutants** to ask whether your tests can fail.
- Use **property tests** for rules that must hold for all inputs, **examples** for clarity.
- You read every assertion; the agent may draft but you decide.

## Further reading

- Simon Willison, [Red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/) and [First run the tests](https://simonwillison.net/guides/agentic-engineering-patterns/first-run-the-tests/)
- Hypothesis documentation: [hypothesis.readthedocs.io](https://hypothesis.readthedocs.io/)
- pytest documentation: [docs.pytest.org](https://docs.pytest.org/)

## Navigation

**See also:** [M01-05 Testing with pytest](../../m01-python/05-testing-with-pytest/README.md) teaches the pytest mechanics (fixtures, `parametrize`, mutants) this lesson builds on.

Previous: [M05-06 Reusable know-how](../../m05-spec-context/06-reusable-know-how/README.md) · Module: [M06](../README.md) · Next: [M06-02 Agentic manual testing](../02-agentic-manual-testing/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

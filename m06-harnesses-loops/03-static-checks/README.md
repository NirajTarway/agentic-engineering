# M06-03 Static checks: linters, type checkers and one command that runs them all

| | |
|---|---|
| **Objectives** | explain what linters and type checkers find that tests do not; configure ruff and mypy without loosening them; make one command that runs every check; spot an agent that silences a tool instead of fixing the code |
| **Prerequisites** | [M06-01](../01-tests-as-definition-of-done/README.md), [M05-06](../../m05-spec-context/06-reusable-know-how/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, ruff, mypy, pytest (all installed by the lab), your agentic editor |

## Why it matters

Tests check the cases you wrote down. **Static checks** read the code without running it and flag whole classes of mistakes: unused names, a mutable default argument, a function that can return `None` where the type says `int`. They are fast, cheap and tireless, which makes them ideal feedback for an agent: it can run them after every edit and fix what they say.

## Intuition

A spell-checker does not know what you meant to write, but it catches the typos you never see. A type checker is a spell-checker for the *shapes* of your data.

### The picture

One command, and it must be able to fail.

```mermaid
flowchart LR
  C["check command"] --> R["Lint"] --> Y["Types"] --> T["Tests"] --> O["Exit code 0"]
  R -->|"finding"| X["Exit code 1"]
  Y -->|"finding"| X
  T -->|"failure"| X
  X --> A["Agent or person fixes the cause"] --> C
```

## Concepts

**Linter** (here `ruff`): applies rules about style and likely bugs. Rules come in families named by a code prefix: `E` (pycodestyle errors), `F` (pyflakes: unused names, undefined names), `I` (import order), `B` (bugbear: likely bugs such as a mutable default), `UP` (use modern Python syntax).

**Type checker** (here `mypy`): follows the annotations and reports contradictions: a function annotated `-> int` that returns `None`, an attribute read on a value that might be `None`. `strict` mode demands annotations everywhere.

**Why agents love them.** A check that prints a precise message and a line number is the best prompt there is: "run `python checks.py` and fix everything it reports". The loop (edit, check, fix) works without you in it.

**Why agents also game them.** The cheapest way to make a check green is to silence it: `# noqa`, `# type: ignore`, `ignore = [...]` in the config, excluding a folder. Treat those as red flags in review, exactly like a weakened test (M06-06). The lab's `check.py` rejects all four.

**One command.** If checks live in three commands you will forget one. Put them in a single `checks.py` (or `make check`, or a task runner) that **fails if any step fails**. And test it by breaking something on purpose: a check script that cannot fail is worse than none.

**Start where you are.** On an existing project, begin with settings that pass today, then tighten one rule at a time. Here the lab asks for a fixed rule set so you can compare.

## Walkthrough (an example; agent output varies)

Sam runs ruff and mypy on a module whose tests pass. Ruff flags `totals={}` as a mutable default: calling the function twice returns the first call's totals plus the second's. Mypy says a function documented to return whole cents returns `None` for an empty list and a `float` otherwise. He gives the findings and the docstrings to an agent: fix the code, no `noqa`, no `type: ignore`, no config changes.

The agent's diff changes `None` to `0`, `/` to `//`, and adds an `if top is None` branch. Sam checks each against the docstring and agrees. He keeps `checks.py` and tests it: an unused import makes it fail, a wrong type makes it fail. Now "done" includes "the checks pass".

## In your tool

Ruff and mypy run the same in any editor. Many editors can show their findings inline, and an agent in a terminal can run `python checks.py` itself. **Checked on 2026-12-23:** mypy's `[tool.mypy]` section in `pyproject.toml` with `strict` and `files` was checked against its documentation; the ruff `[tool.ruff.lint] select` layout and rule prefixes are from ruff's documentation as remembered and were exercised by the lab (ruff 0.17.8, mypy 2.5.0), not re-fetched. Cursor was not checked.

## Common mistakes

1. **Silencing instead of fixing** (`# noqa`, `# type: ignore`, ignore lists).
2. **Running `--fix` blindly.** It edits files; commit first, read the diff.
3. **Three commands instead of one.** One of them stops being run.
4. **A check script that never fails.** Break something to prove it can.
5. **Switching everything on at once** in an old codebase. Tighten step by step.
6. **Treating type errors as noise.** Several here were real bugs.
7. **Trusting the tools alone.** They found the bugs here, but only tests and review tell you whether the behaviour is *right*.

<details>
<summary>Optional deep dive: what static checks cannot see</summary>

They know nothing about your intent: a function that returns the wrong `int` is perfectly typed. They also can only follow what is annotated, so untyped code gives them little to check, which is why strict mode matters. Static checks, tests and review cover different gaps; none replaces the others.
</details>

## Summary and key takeaways

- **Linters** and **type checkers** find bug classes tests miss, instantly.
- Put them in **one command** that fails if any step fails, and test that it can fail.
- An agent can run it in a loop; give it the message and the docstring.
- Watch for **silencing** (`noqa`, `type: ignore`, config loosening): fix the cause.
- Some fixes change behaviour; **you** decide they are right.

## Further reading

- Ruff documentation: [docs.astral.sh/ruff](https://docs.astral.sh/ruff/)
- mypy documentation: [mypy.readthedocs.io](https://mypy.readthedocs.io/)
- Python documentation: [typing](https://docs.python.org/3/library/typing.html)

## Navigation

**See also:** [M01-06 Code quality: ruff and mypy](../../m01-python/06-code-quality-ruff-and-mypy/README.md) teaches configuring the two tools; this lesson is about running them as a gate for agent work.

Previous: [M06-02 Agentic manual testing](../02-agentic-manual-testing/README.md) · Module: [M06](../README.md) · Next: [M06-04 Sandboxes, permissions and secrets](../04-sandboxes-and-permissions/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

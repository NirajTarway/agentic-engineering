# M01-04 Typed, readable Python

| | |
|---|---|
| **Objectives** | read and write type hints (`list[int]`, `X \| None`); model data with a frozen `dataclass` and an `Enum`; use `pathlib`, f-strings, `logging`; run a type checker and read its messages; tell a *true* hint from a *wrong* or *too loose* one |
| **Prerequisites** | [M01-03](../03-a-modern-project/README.md) (a project you can run); [M01-01](../01-python-essentials/README.md) |
| **Time** | about 2 hours |
| **Tools** | Python 3.11+, mypy (tested here with mypy 2.5.0), pytest |

## Why it matters

A type hint is *checkable intent*. "This function takes a list of entries and returns an entry or nothing" is a spec an agent can read and a tool can verify, in milliseconds, without running anything. That makes types one of the cheapest harnesses you have (M06-03 builds on this). They also make agent-written code reviewable: you read the signatures first and know what each function promises.

## Intuition

A label on a box says what is inside. A *true* label saves everyone time. A *wrong* label ("screws" on a box of nails) is worse than none, because people trust it. An agent writes labels quickly and does not always check them. Your job is to read each label and ask: is that true, and is it as precise as it should be?

### The picture

Types catch a whole class of mistakes before anything runs.

```mermaid
flowchart LR
  A["Function with type hints"] --> B["Type checker reads it, nothing runs"]
  B -->|"does not fit"| F["Fix now, in seconds"]
  B -->|"fits"| T["Tests: is the answer right?"]
  F --> A
```

## Concepts

**Type hints.** Annotations that say what a value should be: `def total(entries: list[Entry]) -> int:`. Python does not enforce them when running; a **type checker** (mypy, or pyright) reads them and reports contradictions without running the program.

**Modern hint syntax.** Built-in generics (`list[int]`, `dict[str, int]`), `X | None` for "a value or nothing", `int | str` for either. The older `typing.List`, `Dict`, `Optional[X]`, `Union[X, Y]` still work but are legacy.

**`None` is a real answer.** A function that sometimes finds nothing returns `Entry | None`. The checker then forces every caller to handle `None` before using the result. This removes a whole family of crashes.

**Strict checking.** `mypy --strict` turns on a defined set of extra checks, for example: every function must be annotated, no unparameterised `list`, no returning `Any` from a typed function. The documentation warns that the exact list can change between versions. Start strict on a new project; it is much harder to add later.

**`Any` and `# type: ignore` are escape hatches.** They silence the checker, which is exactly when you most need it. An agent that "fixes" a type error by adding `Any` or `type: ignore` has made the checker stop looking, not made the code correct. Treat each one as a question: why?

**True, loose, wrong.** A hint can be *wrong* (the checker usually catches it: `-> Entry` on a function that can return `None`), *too loose* (the checker is happy but the hint says less than the truth: `-> float` when amounts are whole cents, so `int`), or *true and tight*. Only a human who knows the domain sees "too loose".

**`dataclass`.** A class whose job is to hold data. `@dataclass(frozen=True) class Entry: name: str; kind: Kind; cents: int` gives you `__init__`, equality and a readable `repr` for free, and `frozen=True` makes instances unchangeable, so they can be shared safely. Prefer it to passing dicts around: a typo in a dict key is a runtime surprise; a typo in an attribute is a checker error.

**`Enum`.** A fixed set of named choices: `class Kind(Enum): EXPENSE = "expense"; PAYMENT = "payment"`. `Kind("gift")` raises `ValueError` straight away; a plain string "expnse" would silently never match.

**`pathlib`.** `Path("data") / "ledger.txt"`, `path.exists()`, `path.read_text()`, `path.open()`. Objects instead of string juggling with `os.path`.

**f-strings and `logging`.** `f"{name}: {cents}"` instead of `%` formatting. In library code, `logging.getLogger(__name__).warning("no such file: %s", path)` instead of `print`: callers decide whether, where and how the message appears. (`print` belongs in the command-line layer.)

## Walkthrough (an example; agent output varies from run to run)

Priya asks an agent to "add type hints" to `ledger.py`. It returns:

> **Example agent output (abridged):**
> ```python
> def total(entries: List[Dict[str, Any]]) -> float: ...
> def find(entries: list, name: str) -> Dict[str, Any]: ...   # returns None when not found
> ```

She runs `mypy --strict` and reads seven errors, including `Incompatible return value type (got "None", expected "dict[str, Any]")` and `Missing type arguments for generic type "list"`. The agent's quick fix: change `find`'s return to `Any`. She stops it.

- **`find -> Any`** would make the checker silent, and `None` would crash a caller later. The *true* type is `Entry | None`.
- **`total -> float`** passes the checker (an `int` is acceptable where a `float` is expected). But the lesson of Tally is that money is whole cents. The hint is loose and quietly invites float arithmetic. She makes it `int`.
- **`Dict[str, Any]` for an entry** means "anything goes"; every key lookup is unchecked. She asks for a frozen dataclass and an `Enum` instead, so wrong kinds and mistyped fields become errors.

The checker caught the wrong hint. Only Priya could catch the loose one. That is the division of labour.

## In your tool

| | |
|---|---|
| Type checker | `mypy` (used in this lab; settings in `pyproject.toml` `[tool.mypy]`, `strict = true`). `pyright` is a widely used alternative (it also powers some editors' type hints); it was **not** tested for this lesson. |
| Run | `python -m mypy -p ledgerlab` (the lab sets `mypy_path = "src"`) |
| Agent tip | put the command in your instruction file (M05-03) and tell the agent: "run the type checker after every change and never use `Any` or `type: ignore` to pass" |

Checked on 2026-12-25 against the [mypy configuration file](https://mypy.readthedocs.io/en/stable/config_file.html) and [command line](https://mypy.readthedocs.io/en/stable/command_line.html) documentation pages (the `[tool.mypy]` table in `pyproject.toml`, the `strict` option), and by running mypy 2.5.0 on Windows.

## Spot the legacy

| Legacy | Why | Modern |
|---|---|---|
| `from typing import List, Dict, Optional` | the built-in names work, and `Optional[X]` hides that `None` is a value | `list[int]`, `dict[str, int]`, `X \| None` |
| a dict as a record (`entry["cents"]`) | keys are unchecked strings | `@dataclass(frozen=True)` |
| strings as a closed set (`kind == "expense"`) | typos fail silently | `Enum` |
| `os.path.join`, `open(path)` | string juggling; easy to forget to close | `Path`, `path.open()` |
| `"%s: %d" % (a, b)` | argument/placeholder mismatch is a runtime error | f-strings |
| `print("warning")` in a library | the caller cannot silence or redirect it | `logging` |

## Common mistakes

- **Silencing instead of fixing** (`Any`, `cast`, `# type: ignore`).
- **Bare generics** (`list`, `dict`): "a list of what?"
- **Accepting a hint because the checker is green.** Green means *consistent*, not *true*. `-> float` for cents is consistent.
- **Annotating the signature and leaving the body untyped**: strict mode catches missing annotations, not lazy ones.
- **Types without tests.** Types prove shapes, not behaviour: `total` can have a perfect signature and add the wrong thing.

<details>
<summary>Optional deep dive: gradual typing</summary>

Python's typing is *gradual*: unannotated code is treated as "anything goes" (`Any`) and checked only loosely. That is why strict mode matters on new code, and why `Any` spreads: a value of type `Any` flows through typed code unchecked. Adding types to an old codebase is done module by module, with `[[tool.mypy.overrides]]` to be strict only where it is ready.
</details>

## Summary

- Hints are checkable intent; a checker verifies them without running the code.
- `X | None` makes "not found" visible to every caller.
- A green checker means *consistent*; only you can say *true* and *tight*.
- Frozen dataclasses, Enums, `pathlib`, f-strings and `logging` are the modern building blocks an agent should use.

## Lab

[`lab/`](lab/README.md): an agent-style, half-typed `ledger.py`. You make it modern and truthfully typed so that `mypy --strict` and the tests both pass, and explain three type decisions. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [Type hints cheat sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html) (mypy documentation).
- [mypy configuration file](https://mypy.readthedocs.io/en/stable/config_file.html) (mypy documentation).
- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html) and [`enum`](https://docs.python.org/3/library/enum.html) (Python documentation).
- [`pathlib`](https://docs.python.org/3/library/pathlib.html) (Python documentation).

Previous: [M01-03 A modern project](../03-a-modern-project/README.md) · Module: [M01](../README.md) · Next: [M01-05 Testing with pytest](../05-testing-with-pytest/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

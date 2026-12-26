# M01-01 Python essentials for reading agent code

| | |
|---|---|
| **Objectives** | read and judge the Python an agent writes: built-in types, functions and arguments, classes, comprehensions, exceptions, files and `with`, generators, and tracebacks; spot the classic traps (mutable defaults, floats for money, bare `except`) |
| **Prerequisites** | you have programmed a little in any language (variables, loops, functions). Python 3.11 or newer installed. No agent is needed |
| **Time** | 2 to 3 hours (30 minutes if you pass the skip-test) |
| **Tools** | Python 3.11+, a terminal, a text editor; an agent or chat assistant is optional |

## Why it matters

An agent writes Python faster than you can read it. If you cannot read it, you can only trust it, and "trust" is not a harness. This lesson is **not** a Python course. It is the smallest amount of Python you need to look at agent output and say "this is right", "this is wrong", or "I can't tell, so I'll ask for a test".

## Skip-test

Answer these twelve questions **without running anything**, then check [solutions](solutions.md#skip-test-answers). **11 or 12 right: skip to [M01-02](../02-environments-and-dependencies/README.md)** (you can still do the lab for the habit). Fewer: read on.

1. `[1, 2, 3][-1]` gives what?
2. `"a,b,,c".split(",")` gives what?
3. `{x: len(x) for x in ["aa", "b"]}` gives what?
4. After `def f(x, items=[]): items.append(x); return items`, what do `f(1)` and then `f(2)` return?
5. What are `10 // 3`, `-10 // 3` and `10 % 3`?
6. What are `bool([])` and `bool("0")`?
7. After `a = [1, 2]; b = a; b.append(3)`, what is `a`?
8. What prints? `try: int("x")` / `except ValueError: print("bad", end=" ")` / `else: print("ok", end=" ")` / `finally: print("done")`
9. What are `sorted(["b", "C", "a"])` and `sorted(["b", "C", "a"], key=str.lower)`?
10. Is `0.1 + 0.2 == 0.3` true?
11. What are `None or "default"`, `0 or "default"` and `"" or []`?
12. What are `round(2.5)` and `round(3.5)`?

## Intuition

You review a colleague's pull request in a language you half-know. You do not need to *write* it fluently. You need to follow each line, know which lines are risky, and run it to see. Reading is a smaller skill than writing, and it is the one that matters when someone else (or something else) does the typing.

### The picture

How to read a function you did not write: look for the risky spots first, then run it.

```mermaid
flowchart LR
  S["Signature: names, types, defaults"] --> R["Risky spots: mutable default, bare except, shared list"]
  R --> G["Guess what it returns"] --> X["Run it with a small input"]
  X -->|"guess was right"| N["Next function"]
  X -->|"surprise"| S
```

## Concepts

**Values and types.** Everything has a type: `int`, `float`, `str`, `bool`, `None`, `list`, `tuple`, `dict`, `set`. Types decide what operations work. `"3" + 4` is a `TypeError`, not `7`.

**Mutable and immutable.** `str`, `int` and `tuple` cannot change; `list`, `dict` and `set` can. Two names can point at the *same* list (`b = a`), so changing it through one name changes it for both. This single fact explains many agent bugs.

**Functions.** `def name(arg, other=default): ...`. A *default value is created once, when the function is defined*, not on each call. So a default of `[]` is one list shared by every call. Use `None` and create the list inside.

**Classes and dataclasses.** A class bundles data with the functions that use it. `__init__` sets it up; methods take `self`. Special ("dunder") methods like `__len__` let your class work with built-ins such as `len()`. Next lessons add `@dataclass`.

**Comprehensions.** `[f(x) for x in xs if cond]` builds a list; the same shape with `{k: v ...}` builds a dict. They are compact loops. If one needs more than one `if` or a nested loop, a normal loop is easier to review.

**Exceptions.** `raise ValueError("...")` signals a problem; `try / except ValueError / else / finally` handles it. Catch the **specific** error you expect. A bare `except:` hides bugs, even typos.

**Files and `with`.** `with path.open() as f:` guarantees the file is closed even if an error happens inside. Prefer `pathlib.Path` over string paths (M01-04).

**Generators.** A function with `yield` produces values one at a time, only when asked. `list(gen)` collects them.

**Money is whole cents.** `0.1 + 0.2` is `0.30000000000000004` in floating point. The course stores money as integer cents, as Tally does.

**Tracebacks.** Python prints the call chain, oldest call first, and ends with the exception. **Read from the bottom up:** the last line says what went wrong; the line above it says where; the lines above that say how the program got there. Some tracebacks are *chained*: "The above exception was the direct cause of the following exception" means the **first** exception is the root cause.

## Walkthrough (an example; agent output varies from run to run)

Priya asks an agent for `parse_amount` (the lab's third function).

> **Prompt (You → Agent):** Write `parse_amount(text: str) -> int` that turns "12.50" into 1250 cents. Raise ValueError for bad input.

> **Example agent output:**
> ```python
> def parse_amount(text: str) -> int:
>     return int(float(text) * 100)
> ```

It is short and the first two tests pass, so it *looks* right. Priya reads it with the concepts above in mind.

- `float` appears in a money function. She tries `int(float("19.99") * 100)` in a terminal and gets **1998**, one cent short.
- `float("abc")` raises `ValueError`, good, but `parse_amount("1.234")` quietly returns 123: three decimals should be an error.
- `parse_amount("1e3")` returns 100000: scientific notation is accepted as an amount. And `"inf"` raises `OverflowError`, not the `ValueError` the spec promises.

She does not need to know a better algorithm to *decide*: she asks for one that uses text and integer arithmetic only, and keeps the tests that failed as proof. The fix is in [solutions](solutions.md).

The decision was hers. The agent typed; Priya knew which three things to look at.

## In your tool

Nothing here is tool-specific: the lab runs in any terminal, and "ask an agent" means any assistant you already have. If you have none yet, do the whole lab by hand; that is the better practice for this lesson (see M08-05 on keeping your own skills sharp). Tools and versions were not checked for this lesson because it uses none.

| Task | Any agentic editor or assistant |
|---|---|
| Ask for an explanation of a function | "Explain this function line by line. Then name one input that would break it." |
| Ask for a traceback explanation | paste the whole traceback and the file; ask "which line is the root cause, and why?" |

## Spot the legacy

Agents trained on old code still write these. Recognise them and ask for the modern form.

| Legacy | Why it is a problem | Modern |
|---|---|---|
| `except:` (bare) | catches everything, including typos and Ctrl-C | `except ValueError:` (the specific error) |
| `f = open(p); data = f.read(); f.close()` | never closed if an error occurs between | `with p.open() as f:` or `p.read_text()` |
| `"%s owes %d" % (n, c)` or `.format(...)` | hard to read, easy to mismatch | `f"{n} owes {c}"` |
| `def f(x, items=[])` | the list is shared between calls | `items: list \| None = None` |

## Common mistakes

- **Trusting a passing example.** Two examples pass; the third input breaks it. Ask: what inputs are *not* in the tests?
- **Reading a traceback from the top.** The top is where the program started, not where it failed.
- **Copying code you cannot explain.** The lab asks you to explain each function in words. If you cannot, you do not own it yet.
- **Using floats for money.** Integer cents, always.

<details>
<summary>Optional deep dive: why defaults are created once</summary>

`def f(x, items=[])` runs the expression `[]` when Python executes the `def` line, and stores the result on the function object (`f.__defaults__`). Every call that omits `items` receives that same list. Try `f(1); f(2); print(f.__defaults__)`. Immutable defaults (`None`, numbers, strings, tuples) are safe because they cannot change.
</details>

## Summary

- You can read agent Python if you know types, mutability, defaults, exceptions, `with`, generators and tracebacks.
- Three traps explain most agent bugs here: mutable defaults, floats for money, and over-broad `except`.
- Read a traceback from the bottom; in a chained one the first exception is the cause.
- You own code only when you can explain it in your own words.

## Lab

[`lab/`](lab/README.md): ten small functions to write against tests, explained in your own words (`ESSENTIALS.md`), plus three tracebacks to read (`TRACEBACKS.md`). Finish with `python check.py`. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [The Python Tutorial](https://docs.python.org/3/tutorial/) (official, free): read it later for the language itself.
- [Default argument values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values) (official): the shared-default warning, in the docs' own words.
- [Errors and exceptions](https://docs.python.org/3/tutorial/errors.html) (official), including chained exceptions.
- [Understanding the Python Traceback](https://realpython.com/python-traceback/) (Real Python): a longer walk through reading tracebacks.

**See also:** If you are new to programming, AI Odyssey [Python basics](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/02-python-basics) and [functions, modules, errors and files](https://github.com/NirajTarway/ai-odyssey/tree/main/00-foundations/00-python/03-functions-modules-errors-files) cover the first steps more gently.

Previous: [M01 Modern Python](../README.md) · Next: [M01-02 Environments and dependencies](../02-environments-and-dependencies/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

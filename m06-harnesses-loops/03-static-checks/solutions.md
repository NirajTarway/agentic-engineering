# Solutions: M06-03

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: configuration

```toml
[tool.ruff]
line-length = 110

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]

[tool.mypy]
strict = true
files = ["src"]
```

## Lab: fixed `src/tally/stats.py`

```python
"""Statistics over expenses."""
from tally.expenses import Expense


def spend_by_payer(expenses: list[Expense], totals: dict[str, int] | None = None) -> dict[str, int]:
    """Total cents paid per person (a fresh dictionary each call unless you pass one)."""
    result = {} if totals is None else totals
    for e in expenses:
        result[e.payer] = result.get(e.payer, 0) + e.amount_cents
    return result


def average_cents(expenses: list[Expense]) -> int:
    """Average expense in whole cents (rounded down); 0 when there are none."""
    if not expenses:
        return 0
    return sum(e.amount_cents for e in expenses) // len(expenses)


def find_top(expenses: list[Expense]) -> Expense | None:
    """The biggest single expense, or None when there are none."""
    best: Expense | None = None
    for e in expenses:
        if best is None or e.amount_cents > best.amount_cents:
            best = e
    return best


def describe_top(expenses: list[Expense]) -> str:
    top = find_top(expenses)
    if top is None:
        return "no expenses yet"
    return f"{top.payer} paid the most: {top.amount_cents} cents"
```

What the tools pointed at: a mutable default (`totals={}`) that kept earlier calls; `None` and `float` returned from a function documented to return whole cents; `top.payer` on a possibly missing top expense; a bare `except` that hid every error and returned `None`; `== None`; unused imports and old-style typing.

## Lab: `checks.py`

```python
"""One command for every static check: python checks.py"""
import subprocess
import sys

COMMANDS = [
    [sys.executable, "-m", "ruff", "check", "src", "tests"],
    [sys.executable, "-m", "mypy", "src"],
    [sys.executable, "-m", "pytest", "-q"],
]


def main() -> int:
    failed = 0
    for cmd in COMMANDS:
        print("$", " ".join(cmd[1:]))
        if subprocess.run(cmd).returncode != 0:
            failed += 1
    print("FAILED" if failed else "all checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
```

With these, `python check.py` shows `15/15 checks passed` and pytest shows `23 passed`.

## Exercise 1
| Finding | Kind |
|---|---|
| `B006` mutable default | real bug (state leaks between calls) |
| `E722` bare except | real bug risk (hides every error) |
| mypy `return-value` None / float | real bug (docstring says int) |
| mypy `union-attr` on `top.payer` | real bug on an empty list |
| `E711` `== None` | style, but `is None` is also safer |
| `F401` unused import, `UP006`/`UP035`/`UP045` old typing | style / modernisation |

## Exercise 2
The comment would hide a real contract violation: the function promises an `int` and returns `None`. The right fix is to decide what an empty list should give (the docstring says 0) and change the code. Silencing a tool turns a warning into a bug you no longer see.

## Exercise 3
Any justified answer. `SIM` usually asks for small rewrites (`return` of a condition); accept or fix them, and keep a one-line comment on any rule you ignore.

## Exercise 4
A `.githooks/pre-commit` containing `python checks.py` with `git config core.hooksPath .githooks`. A commit with an unused import is refused, and the output shows ruff's message.

## Exercise 5
Strict mypy on tests needs every test function annotated (`def test_x() -> None:`) and typed fixtures; it can be done but adds noise. Many teams type-check `src` strictly and `tests` more loosely. Both are defensible; choose and write it down.

## Self-check
1. Wrong types, missing cases (`None`), calls with the wrong arguments.
2. The agent makes the check green without fixing the problem; `check.py` looks for exactly this.
3. So nobody forgets one, and the agent has one thing to run.
4. A check that cannot fail gives false comfort.
5. When it is justified in a comment, narrow in scope, and reviewed.

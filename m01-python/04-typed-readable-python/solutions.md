# Solutions: M01-04

## A reference `ledger.py`

```python
import logging
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

logger = logging.getLogger(__name__)


class Kind(Enum):
    EXPENSE = "expense"
    PAYMENT = "payment"


@dataclass(frozen=True)
class Entry:
    name: str
    kind: Kind
    cents: int


def parse_entry(line: str) -> Entry | None:
    line = line.strip()
    if not line or line.startswith("#"):
        return None
    name, kind, amount = (part.strip() for part in line.split(","))
    whole, _, frac = amount.partition(".")
    cents = int(whole) * 100 + int((frac + "00")[:2])
    return Entry(name, Kind(kind), cents)        # Kind("gift") raises ValueError


def load_entries(path: Path) -> list[Entry]:
    if not path.exists():
        logger.warning("no such file: %s", path)
        return []
    entries: list[Entry] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            entry = parse_entry(line)
            if entry is not None:
                entries.append(entry)
    return entries


def total(entries: list[Entry]) -> int:         # cents are whole numbers: int, not float
    return sum(e.cents for e in entries if e.kind is Kind.EXPENSE)


def find(entries: list[Entry], name: str) -> Entry | None:
    for entry in entries:
        if entry.name == name:
            return entry
    return None


def format_entry(entry: Entry) -> str:
    whole, frac = divmod(entry.cents, 100)
    return f"{entry.name}: {entry.kind.value} {whole}.{frac:02d}"


def largest(entries: list[Entry]) -> Entry | None:
    return max(entries, key=lambda e: e.cents, default=None)
```

Tested: with docstrings added, this passes the 8 tests, `mypy --strict` (`Success: no issues found`) and `python check.py` 17/17; the starter shows `1/17`. The starter's seven mypy errors are: two unannotated functions, an unannotated list, a call to an untyped function, a bare `list`, `Any` returned from a typed function, and `None` returned where a dict is expected.

## Reference `TYPES.md`

> **Why find returns Entry | None.** A name may not be in the ledger, and then there is no entry to return. Saying so in the type forces every caller to handle the not-found case before using the result, instead of crashing later with an attribute error on None.
>
> **Why total returns int.** Amounts are whole cents, so the sum is exact. A float would suggest fractions of a cent and invites rounding errors; declaring int tells readers and the checker that no rounding is ever involved.
>
> **Why Kind is an Enum.** Only two kinds are allowed, and an Enum makes any other value an error at once. With plain strings a typo such as expnse would silently never match and the entry would be ignored in the totals.

## Exercise answers

1. Typical: `Incompatible return value type (got "Entry | None", expected "str")`. It caught that `largest` returns an entry, not a string.
2. Message (the wording depends on how you return it): `Incompatible return value type (got "None", expected "str")` for `return None`, or `got "str | None"` for `x if cond else None`. Fix A: `-> str | None`, if "no first word" is a normal case callers can handle. Fix B: raise `ValueError` for empty text, if an empty string is a caller bug. Prefer A when absence is expected (like `find`), B when it signals misuse.
3. Typical finds: `-> int | float` for money (should be `int`), `dict[str, object]` where keys are known (use a dataclass), `Sequence[int]` returned but always a `list`. Tightening a *return* type rarely breaks callers; tightening a *parameter* type can.
4. Typical: agents add hints correctly for simple types, add `Any` for "complicated" ones, and annotate `Optional` incorrectly in about as many places as they get it right. The point is your marking, not a number.
5. A sketch: `def __post_init__(self) -> None: if not self.name: raise ValueError("name must not be empty"); if self.cents <= 0: raise ValueError("cents must be positive")`. Note the existing tests use positive cents and non-empty names, so the 17 checks still pass. Illegal states that cannot be built need no later checking.

## Self-check

1. Nothing: Python ignores hints when running. A checker reads them and reports contradictions without running the program.
2. It tells every caller that "not found" is possible, so the checker forces them to handle it; `-> Entry` would be false and callers would crash on `None`.
3. `total(...) -> float` for whole cents: consistent (an int is a valid float) but it invites float arithmetic and hides that the answer is exact.
4. It silences the checker at the moment it found a real contradiction; the contradiction is still there.
5. A typo becomes an immediate error instead of a silently non-matching string, and your editor can list the allowed values.

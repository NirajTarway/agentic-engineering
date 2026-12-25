# Solutions: M01-01

Your code and wording will differ; what matters is the evidence and the reason.

## Skip-test answers

| # | Answer | Why |
|---|---|---|
| 1 | `3` | negative indexes count from the end |
| 2 | `['a', 'b', '', 'c']` | splitting on a comma keeps empty pieces |
| 3 | `{'aa': 2, 'b': 1}` | a dict comprehension |
| 4 | `[1]`, then `[1, 2]` | the default list is created once and shared. (Both calls return the *same* list object.) |
| 5 | `3`, `-4`, `1` | `//` rounds down (towards minus infinity), so `-10 // 3` is `-4` |
| 6 | `False`, `True` | an empty list is falsy; the string `"0"` is not empty |
| 7 | `[1, 2, 3]` | `b = a` makes two names for one list |
| 8 | `bad done` | the `except` runs, `else` is skipped, `finally` always runs |
| 9 | `['C', 'a', 'b']`, then `['a', 'b', 'C']` | default sorting is by character code: capitals first |
| 10 | no (`False`) | binary floating point cannot store 0.1 exactly |
| 11 | `'default'`, `'default'`, `[]` | `or` returns the first truthy value, or the last one |
| 12 | `2`, `4` | `round` rounds halves to the nearest even number |

**Scoring:** 11 or 12: skip ahead. 8 to 10: do the lab, reading the concepts you missed. Under 8: read the Concepts section slowly and run each snippet in a terminal.

## A reference `src/essentials.py`

One valid answer (yours may differ). The traps it avoids are in the comments.

```python
import re
from collections.abc import Callable, Hashable, Iterable, Iterator
from pathlib import Path
from typing import TypeVar

T = TypeVar("T")


def clean_names(names: list[str]) -> list[str]:
    seen: dict[str, None] = {}                  # a dict keeps insertion order: an ordered set
    for raw in names:
        name = raw.strip().title()
        if name:
            seen.setdefault(name)
    return list(seen)


def word_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for raw in text.lower().split():
        word = raw.strip(".,!?;:")              # strips only at the two ends: "it's" keeps its apostrophe
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]{1,2})?")  # text rules, no floats


def parse_amount(text: str) -> int:
    text = text.strip()
    if not _AMOUNT.fullmatch(text):
        raise ValueError(f"not an amount: {text!r}")
    sign = -1 if text.startswith("-") else 1
    whole, _, frac = text.lstrip("-").partition(".")
    return sign * (int(whole) * 100 + int(frac.ljust(2, "0")))


def format_cents(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    whole, frac = divmod(abs(cents), 100)       # divmod on the absolute value: no negative rounding surprises
    return f"{sign}{whole}.{frac:02d}"


class Ledger:
    def __init__(self) -> None:
        self._entries: list[tuple[str, int]] = []   # made per object, never shared

    def add(self, name: str, cents: int) -> None:
        if not isinstance(cents, int) or cents <= 0:
            raise ValueError("cents must be a positive whole number")
        self._entries.append((name, cents))

    def total(self) -> int:
        return sum(cents for _, cents in self._entries)

    def by_person(self) -> dict[str, int]:
        totals: dict[str, int] = {}
        for name, cents in self._entries:
            totals[name] = totals.get(name, 0) + cents
        return totals

    def __len__(self) -> int:
        return len(self._entries)


def chunk(items: list[T], size: int) -> Iterator[list[T]]:
    if size < 1:
        raise ValueError("size must be at least 1")
    for start in range(0, len(items), size):
        yield items[start : start + size]       # yield makes it a generator


def safe_int(text: str, default: int | None = None) -> int | None:
    try:
        return int(text)                        # int() already ignores surrounding spaces
    except ValueError:                          # only the error we expect, never a bare except
        return default


def read_lines(path: Path) -> list[str]:
    with path.open(encoding="utf-8") as handle:
        lines = [line.strip() for line in handle]
    return [line for line in lines if line and not line.startswith("#")]


def group_by(items: Iterable[T], key: Callable[[T], Hashable]) -> dict[Hashable, list[T]]:
    groups: dict[Hashable, list[T]] = {}
    for item in items:
        groups.setdefault(key(item), []).append(item)
    return groups


def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:  # None, not []
    return [*(tags or []), tag]                 # a new list: the caller's list is untouched
```

This file passes all 32 tests, and with the two notes files `python check.py` gives 16/16 in a fresh copy. Part of the point is that *you* do not copy it: write yours first.

## Reference `ESSENTIALS.md` (one entry, as a model)

> **add_tag.** The default is `None` instead of an empty list, because a default value is created once when the function is defined and would be shared by every call. It returns a brand new list built from the old one plus the tag, so the caller's list is never changed behind their back.

It names the feature (default evaluation), the trap it avoids (sharing), and says what the *caller* sees. That is what 20 good words look like.

## Reference `TRACEBACKS.md`

| Script | Last exception | Line | Function | Root-cause exception | One-line fix |
|---|---|---|---|---|---|
| a_keyerror.py | KeyError | 7 | lookup | KeyError | use `BALANCES.get(name)` or add Cy |
| b_typeerror.py | TypeError | 12 | add_all | TypeError | convert each amount with `int()` first |
| c_chained.py | ConfigError | 12 | read_port | ValueError | strip the space inside the port value |

**Why script C matters.** The traceback ends with `ConfigError`, a message *you* wrote. The cause is above it: `ValueError` from `int("80 80")`. If you fix `ConfigError` you have fixed nothing. The lesson: **in a chained traceback, start at the first exception.** (Read the sentence between the two parts as well. "The above exception was the direct cause of..." means someone wrote `raise ... from exc`, so the first one is the cause. "During handling of the above exception, another exception occurred" only says the second happened while the first was being handled: it may be a separate bug in the `except` block.) Also note script B: the crash is in `add_all` (line 12), but the *bug* is earlier, where the amounts were left as strings. The last line tells you what, not why.

## Exercise answers

1. **(a)** `[1, 2, 3]` (`x[:]` copies). **(b)** `(1, [2, 3])` (a tuple cannot change, but the list inside it can). **(c)** `555 15`. **(d)** `[0, 1, 2] [3, 2, 1]`.
2. The **real bug**: an empty list divides by zero (`ZeroDivisionError`), but the spec says return 0. The **risky habit**: `nums=[]` as a default. It does not fail today only because the function never changes `nums`; the next edit that appends to it will. Corrected: `def average(nums=None): nums = nums or []; return sum(nums) / len(nums) if nums else 0`.
3. Any honest finding works. Typical: `"it's"` keeps the apostrophe (fine), `"well-known"` stays one word (a choice), `"Ünïcode"` lowercases correctly. What matters is that you decided *whether the spec or the code should change*, and wrote it down.
4. Typical agent list: `None`, an empty string, `"1_000"` (Python accepts underscores: `int("1_000")` is `1000`), full-width digits, a huge number. Run each. You will find some are real and some are not: the habit is to run, not believe.
5. With the float version, **3 of 32** lab tests fail (`1.234`, `1.` and `.5` are accepted instead of rejected). **None of them catches 19.99**: the tests have a blind spot. A test that does: `assert parse_amount("19.99") == 1999`. It fails on the float version (`1998`) and passes on yours. Lesson: a green suite proves only what it covers.

## Self-check

1. The default list is created once and shared by every call that omits the argument. *Revisit: Concepts, Functions.*
2. The **first** exception, the one printed at the top. *Revisit: Concepts, Tracebacks.*
3. Floats cannot represent most decimals exactly (`0.1 + 0.2`), so cents drift. Integers do not. *Revisit: Money is whole cents.*
4. The file is closed even if an exception happens inside the block. *Revisit: Files and `with`.*
5. A **generator object**: nothing runs until you iterate over it. *Revisit: Generators.*

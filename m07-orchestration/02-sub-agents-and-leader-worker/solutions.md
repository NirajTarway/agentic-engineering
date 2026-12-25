# Solutions: M07-02

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `BRIEFS.md`

````markdown
## Worker A: code

**Goal:** Write the function build_report in src/tally/report.py exactly as REPORT_SPEC.md describes.
**Inputs:** REPORT_SPEC.md, src/tally/expenses.py and cli.py (for Expense and cents_to_dollars). Do not read tests/test_report_spec.py.
**Done when:** every rule of the spec holds, python -m pytest passes for the existing tests, and ruff finds nothing.
**Return:** the path of the file you wrote and a list of any rule you found ambiguous. Do not edit or add any test.

## Worker B: tests

**Goal:** Write tests that would fail for any wrong implementation of the report spec.
**Inputs:** REPORT_SPEC.md and the Expense class in tally.expenses only. You have no implementation to look at.
**Done when:** tests/test_report_spec.py has at least six tests covering the example, an empty list, ties for biggest, payer order, equal sums, and the input not changing.
**Return:** the test file, and a list of the spec rules each test covers.

## Worker C: review

**Goal:** Review the finished report implementation against the spec and look for defects.
**Inputs:** REPORT_SPEC.md, src/tally/report.py, tests/test_report_spec.py. Do not change any file.
**Done when:** you checked every rule of the spec against the code and the tests.
**Return:** a list of findings, each with file:line, what is wrong, and a severity (high, medium, low), or the words "no findings" with what you checked.
````

## Lab: `VERDICT.md`

````markdown
## What the reviewer (worker C) found
Worker C reported no high findings and one low one: the report builds the by-payer sums in a separate loop, which could be merged with the biggest search. I agree it is only a style point and leave it.

## What I checked myself
I ran python -m pytest and saw all tests pass, then read the implementation against each of the five spec rules, and tried an example with tied sums and a tied biggest expense by hand to compare with the output.

## Where a brief fell short
The brief for worker A did not say what to do with ties in the biggest expense, and the spec only said the first added wins; a worker could have used the wrong comparison. Next time I will put the tie rule into the brief's done-when as well as the spec.

## Verdict
Approve: the tests were written from the spec only, pass on the implementation and fail on three wrong versions, and my own check of the rules found nothing wrong.
````

The reference code and tests (`src/tally/report.py`, `tests/test_report_spec.py`) are what a good A and B should produce; with them `python check.py` shows `23/23 checks passed`, and the tests fail on all three buggy versions.

### Reference `src/tally/report.py`

```python
"""Plain-text report of a group's expenses."""
from __future__ import annotations

from tally.cli import cents_to_dollars
from tally.expenses import Expense, total_cents


def build_report(expenses: list[Expense]) -> str:
    lines = ["Tally report", f"Expenses: {len(expenses)}", f"Total: {cents_to_dollars(total_cents(expenses))}"]
    if expenses:
        best = expenses[0]
        for e in expenses[1:]:
            if e.amount_cents > best.amount_cents:
                best = e
        lines.append(f"Biggest: {best.description} ({best.payer}, {cents_to_dollars(best.amount_cents)})")
    else:
        lines.append("Biggest: none")
    lines.append("By payer:")
    sums: dict[str, int] = {}
    for e in expenses:
        sums[e.payer] = sums.get(e.payer, 0) + e.amount_cents
    for payer, cents in sorted(sums.items(), key=lambda kv: (-kv[1], kv[0])):
        lines.append(f"  {payer}: {cents_to_dollars(cents)}")
    return "\n".join(lines)
```

### Reference `tests/test_report_spec.py`

```python
from tally.expenses import Expense
from tally.report import build_report


def sample():
    return [Expense("Asha", "Pizza", 2400), Expense("Ben", "Taxi", 1100), Expense("Asha", "Tea", 500)]


def test_spec_example():
    assert build_report(sample()) == (
        "Tally report\nExpenses: 3\nTotal: 40.00\nBiggest: Pizza (Asha, 24.00)\n"
        "By payer:\n  Asha: 29.00\n  Ben: 11.00"
    )


def test_empty():
    assert build_report([]) == "Tally report\nExpenses: 0\nTotal: 0.00\nBiggest: none\nBy payer:"


def test_biggest_tie_first_added_wins():
    e = [Expense("A", "first", 500), Expense("B", "second", 500)]
    assert "Biggest: first (A, 5.00)" in build_report(e)


def test_payers_largest_first():
    e = [Expense("A", "x", 100), Expense("B", "y", 900), Expense("C", "z", 400)]
    assert build_report(e).splitlines()[-3:] == ["  B: 9.00", "  C: 4.00", "  A: 1.00"]


def test_equal_sums_ordered_by_name():
    e = [Expense("Zed", "x", 300), Expense("Amy", "y", 300)]
    assert build_report(e).splitlines()[-2:] == ["  Amy: 3.00", "  Zed: 3.00"]


def test_no_trailing_newline_and_input_unchanged():
    e = sample()
    before = list(e)
    assert not build_report(e).endswith("\n")
    assert e == before
```

## Exercise 1
**Goal:** add `build_report` to `src/tally/report.py` as described in `REPORT_SPEC.md`. **Inputs:** `REPORT_SPEC.md`, `src/tally/expenses.py`, `src/tally/cli.py`. **Done when:** every rule in the spec holds and the existing tests still pass; no test files edited. **Return:** the file path and any rule you found ambiguous.

## Exercise 2
A test writer who sees the code tends to write tests that confirm it, bugs included, and the tests then add no information. A reviewer who wrote the code shares its blind spots; a fresh reader asks different questions.

## Exercise 3
Without Done when, workers typically stop early or add extras (a CLI command nobody asked for), and Return becomes a chatty summary. The brief controls what comes back.

## Exercise 4
A reviewer reading only the spec will usually miss it, because the spec says nothing about whitespace; the lesson is that review against a spec cannot find what the spec omits. You find it by using the program (M06-02).

## Exercise 5
Typical manual steps: approving permissions, copying results between sessions, running the final tests, and the review itself. Say which of these could be removed and which should stay (the review).

## Self-check
1. Goal, Inputs, Done when, Return.
2. Less context means fewer distractions and cheaper runs, and the worker cannot depend on things you did not mean to share.
3. It looked only at what it was given, can be wrong, and you are answerable (M06-07).
4. Tests from the spec are independent evidence; tests from the code only repeat it.
5. Fix the brief (or the spec): otherwise the next run repeats the problem, and you have hidden the cause.

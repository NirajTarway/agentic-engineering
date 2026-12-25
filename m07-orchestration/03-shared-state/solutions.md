# Solutions: M07-03

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `PLAN.md`

````markdown
## Goal
Let people see their expenses grouped by category: guess a category, filter the list by it, and show totals per category.

## Tasks
- [x] S1: categorize(description) in src/tally/categories.py
- [x] S2: list --category NAME
- [x] S3: category_totals and the categories command

## Decisions
- D1: an expense that matches no rule is "other", because it is short and clear in a table.

## Rules for every session
- First: read PLAN.md and PROGRESS.md, then run python -m pytest to see the starting state.
- Do only the next unticked task; do not change tests that already exist.
- Last: update PLAN.md (tick the task, add decisions), append an entry to PROGRESS.md, and commit with the task id in the message.
````

## Lab: `PROGRESS.md`

````markdown
### Session 1
- **Did:** wrote categorize in src/tally/categories.py with the food and travel rules and the unknown label.
- **State:** step1 acceptance test passes and the 19 existing tests still pass.
- **Decisions:** D1: unknown expenses are labelled "other" (recorded in PLAN.md).
- **Next:** S2: add --category to the list command in cli.py using categorize.
- **Watch out:** categorize matches substrings, so "bus" would also match "business"; fine for now.

### Session 2
- **Did:** added the --category option to list in cli.py, filtering with categorize and keeping the total of what is shown.
- **State:** step2 acceptance test passes, and step1 and the 19 existing tests still pass.
- **Decisions:** none.
- **Next:** S3: add category_totals to categories.py and the categories command to cli.py.
- **Watch out:** the filter is exact, so a typo in the category name shows an empty list rather than an error.

### Session 3
- **Did:** added category_totals to categories.py and the categories command to cli.py, largest first with ties by name.
- **State:** all three acceptance tests pass, and the 19 existing tests still pass.
- **Decisions:** none.
- **Next:** nothing left in the plan; review the whole feature and open the pull request.
- **Watch out:** the substring matching issue from session 1 is still there.
````

Reference code: `src/tally/categories.py`

```python
"""Guess an expense category from its description."""
from __future__ import annotations

from tally.expenses import Expense

RULES = {
    "food": ("pizza", "lunch", "dinner", "coffee"),
    "travel": ("taxi", "bus", "train", "flight"),
}
UNKNOWN = "other"


def categorize(description: str) -> str:
    text = description.lower()
    for category, words in RULES.items():
        if any(w in text for w in words):
            return category
    return UNKNOWN


def category_totals(expenses: list[Expense]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for e in expenses:
        cat = categorize(e.description)
        totals[cat] = totals.get(cat, 0) + e.amount_cents
    return totals
```

With this and the matching changes to `cli.py` (an option on `list`, and a `categories` command), `python check.py` shows `17/17 checks passed`.

## Exercise 1
A typical gap: which command-line parsing style the project uses, or a convention the agent in session 2 got wrong because only session 1 knew it. The fix is a line in `PLAN.md` (a rule) or in the entry's Watch out field.

## Exercise 2
Keep: what changed (file names), how you know it works (the test), decisions, the exact next step. Drop: narrative, anything visible in `git diff`.

## Exercise 3
A fresh agent that trusts the notes will skip S2 and fail at S3, or will notice the acceptance test failing. The rule: at the start of every session, run the tests and compare with the notes; if they disagree, trust the code and tests, and fix the notes first.

## Exercise 4
A line is enough for a small, reversible decision. A page is worth it when the decision is costly to reverse, has real alternatives, or when a future reader will ask "why?".

## Exercise 5
Both agents add an entry at the end of the same file, so git reports a conflict in the same region. Options: a separate log per branch or task (`progress/S1.md`), or put each entry in its own file named by session; merge them at the end.

## Self-check
1. A fresh session remembers nothing; written notes are the only thing that carries over.
2. What was done, the current state and how you know, decisions, the next concrete step, traps.
3. Long notes cost context in every session and get stale; short ones get read and kept current.
4. The code and the tests: they are what actually runs, and notes can lag.
5. Stop, trust the code, fix the notes (and say what was wrong), then continue.

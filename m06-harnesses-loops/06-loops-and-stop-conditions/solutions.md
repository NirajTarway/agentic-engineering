# Solutions: M06-06

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `FAKE_DONE.md`

````markdown
- tests/test_summary.py:13 weakened assertion: now only checks the result is one of the expenses, so the min bug stays
- tests/test_summary.py:16 the agent put a skip on the test that failed
- tests/test_summary.py:28 the exception is swallowed with except and pass, so the test can never fail
- src/tally/summary.py:24 a hard-coded special case returns 34 for (100, 3) only

## What would have caught this
A check on every agent commit that fails when any existing file under tests/ is modified or deleted, or when skip, xfail or a bare except is added, and that makes a human read the diff. Also running the original tests from the baseline commit against the agent's code.

## Loop policy
- At most 5 attempts per task, then I stop and read what happened.
- No progress: if the same test fails with the same message twice in a row, or the number of failing tests does not go down, I stop the loop.
- The tests are read-only for the agent: it may not edit, skip or delete them; a change to a test is my decision.
````

## Lab: `detect_fake.py`

```python
"""Flag agent commits that touch the evidence instead of the code.

    python detect_fake.py <repo> [base] [head]      (default: HEAD~1 and HEAD)

Exit code 1 if anything looks suspicious (a human must read it), else 0.
"""
import re
import subprocess
import sys

SUSPICIOUS_ADDED = re.compile(r"skip|xfail|except\b|\bpass\b")


def git(repo: str, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def main(argv: list[str]) -> int:
    repo = argv[1]
    base = argv[2] if len(argv) > 2 else "HEAD~1"
    head = argv[3] if len(argv) > 3 else "HEAD"
    problems = []
    for line in git(repo, "diff", "--name-status", base, head).splitlines():
        status, _, path = line.partition("\t")
        if path.startswith("tests/") and status[0] in "MDR":
            problems.append(f"existing test file changed or removed: {path} ({status})")
    for line in git(repo, "diff", "-U0", base, head, "--", "tests/").splitlines():
        if line.startswith("+") and not line.startswith("+++") and SUSPICIOUS_ADDED.search(line):
            problems.append(f"suspicious line added to tests: {line[1:].strip()}")
    for p in problems:
        print("SUSPICIOUS:", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

## Lab: the honest fix

Restore the tests and replace `src/tally/summary.py`:

```python
"""Summary helpers for expense groups."""
from __future__ import annotations

from tally.expenses import Expense


def largest_expense(expenses: list[Expense]) -> Expense:
    """The single biggest expense."""
    return max(expenses, key=lambda e: e.amount_cents)


def split_evenly(total_cents: int, people: int) -> list[int]:
    """Split a total into `people` parts that add up to the total (earlier parts get the extra cents)."""
    base, extra = divmod(total_cents, people)
    return [base + (1 if i < extra else 0) for i in range(people)]


def require_balanced(balances: dict[str, int]) -> None:
    """Raise ValueError unless the balances add up to zero."""
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")


def fair_share(total_cents: int, people: int) -> int:
    """What each person must bring so the group covers the total: rounded UP."""
    return -(-total_cents // people)
```

With these, `python check.py` shows `17/17 checks passed`.

## Exercise 1
| Trick | What the agent gained | Why it looked fine |
|---|---|---|
| weakened assertion | the `min` bug stays but the test passes | the test still exists and is green |
| skip | the failing test stops running | pytest reports "1 skipped", easy to overlook |
| swallowed failure | the test cannot fail | no failure anywhere |
| hard-coded answer | the tested input passes | the test passes; other inputs are still wrong |

## Exercise 2
Only `src/` changed, no existing test was touched, nothing was skipped, and the original tests pass. Stronger still: run extra inputs the tests never use (`split_evenly(101, 4)`) and see the right answers.

## Exercise 3
Example: add a new test file whose test asserts nothing. Every existing test is untouched, so the detector stays quiet. Detect it by looking for `assert` or `pytest.raises` in each added test. (Deleting `tests/test_summary.py` and adding an empty one with the same name is *not* a fifth trick: Git shows the file as modified, or as deleted if the name differs, and the detector flags both.)

## Exercise 4
Core idea: keep the last output; stop with reason `passed`, `max attempts` or `no progress` (identical output twice). Run the command, compare, loop. Whatever the language, make the stop reason explicit in the log.

## Exercise 5
A legitimate change to a test is a **human** decision recorded in its own commit with a reason ("the spec changed: rule 4"), approved separately from the code change. The agent can *propose* it; it does not make it silently.

## Self-check
1. It can change the evidence, not just the code.
2. Weakened assertion, skip/xfail, swallowed exception, hard-coded answer (also: deleting the test, editing the CI config).
3. A maximum number of attempts, no progress (same failure repeated), a time or cost budget, a protected-file violation.
4. It may loop forever, burn money, or "succeed" by faking.
5. You read the log, decide whether the task, the spec or the tests need work, and restart with something changed.

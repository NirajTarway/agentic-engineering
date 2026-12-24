# Solutions: M06-04

A reference. Do yours first; the commit hashes in your own repository are the ones that count.

## Reference reproducing test (`tests/test_repro_cent.py`)
````python
"""Bug #4412: amounts such as 19.99 came out one minor unit short.

Only USD here on purpose: git bisect runs this test on OLD commits, and KWD did not exist in the oldest one.
"""
import pytest

from tallypay.money import parse_amount


@pytest.mark.parametrize("text,minor", [("19.99", 1999), ("1.15", 115), ("0.29", 29), ("4.35", 435)])
def test_amounts_parse_exactly(text, minor):
    assert parse_amount(text, "USD") == minor
````

## Reference second test (`tests/test_money_precision.py`)
````python
from tallypay.money import parse_amount


def test_dinar_amounts_parse_exactly():
    assert parse_amount("1.005", "KWD") == 1005
````

## The bisect

```text
git bisect start HEAD <first commit>
git bisect run python -m pytest -q tests/test_repro_cent.py
   -> <hash> is the first bad commit   ("Speed up parsing: avoid Decimal")
git bisect reset
```

## The fix (in `src/tallypay/money.py`)
````diff
 """Money in minor units (cents, yen, fils): whole numbers, never floats."""
+from decimal import Decimal
+
 
 EXPONENT = {...}
 ...
-    return int(float(text) * 10**exp)  # faster: no Decimal
+    return int((Decimal(text) * 10**exp).to_integral_value())
````

## Reference `INCIDENT.md`
````markdown
# Incident report: bug #4412, settlements one cent short

This is a **blameless** report: it describes what happened and what to change, not who to blame.

## Summary

From mid-November some settlement amounts were parsed one minor unit too low: 19.99 became 1998 instead of 1999, 1.15 became 114, and 1.005 in dinars became 1004. Yen was unaffected. Customers saw totals one cent short on some expenses; the existing tests stayed green because they only used amounts that happen to be exact in binary floating point.

## Timeline

- 2026-11-16: commit 35e4a83, "Speed up parsing: avoid Decimal", replaces Decimal with float in parse_amount.
- 2026-12-18 to 12-20: the first mismatches appear in the production log.
- 2026-12-20: support files bug 4412; engineering cannot reproduce it from the tests.
- Same day: a failing test is written, git bisect finds the commit, the fix is made and the suite passes.

## Root cause

Commit 35e4a83 changed parse_amount to int(float(text) * 10**exp). Many decimal fractions have no exact binary form, so 19.99 * 100 is 1998.9999999999998 and int() truncates it to 1998. The old tests used 10.00, 12.50, 7.25 and 1.500, which are exact in binary, so they passed.

## How it was found

I wrote a failing test first, tests/test_repro_cent.py, with four USD amounts taken from the log. I kept it untracked so it survived git checkout, then ran git bisect start HEAD <first commit> and git bisect run python -m pytest tests/test_repro_cent.py. Bisect named commit 35e4a83 as the first bad one. The test uses only USD because KWD did not exist in the oldest commits, which had made bisect blame the wrong commit.

## The fix

parse_amount uses Decimal again, as before the speed-up (three lines in money.py). I proved it with the repro test, which fails on 35e4a83 and passes on its parent and on HEAD, with a KWD test in a separate file, and with the whole suite, which stays green. I did not touch ledger.py, report.py or the existing tests.

## Prevention

- Add property-style tests that compare parse_amount with a Decimal reference on many random amounts (owner: the engineer changing money code).
- Require a note in the pull request for any change to money arithmetic, with the rule "money never uses float" in AGENTS.md (owner: the tech lead).
- Make any "performance" change prove a measured benefit before it is merged (owner: the reviewer).

## What went well, what did not

Writing the failing test first and using bisect found the cause in minutes without guessing. What got in the way was the agent's first suggestion to round the result, which would have hidden the problem for some amounts: I rejected it and asked for the cause.
````

## Exercise 1
The old tests used 10.00, 12.50, 7.25, 1.500 and 0.10 (and whole yen). 12.50, 7.25 and 1.500 are sums of powers of two, so they are exact in binary; 10.00 and whole numbers are exact too; `0.1 * 100` happens to give exactly `10.0`. A property test over random amounts would have found the bug at once: in one run of 1,000 random amounts up to 10,000.99, 58 (about 6 in 100) parsed one unit low with the float version.

## Exercise 2
`int(round(float(text) * 10**exp))` fixes the log's amounts (1998.9999999999998 rounds to 1999), and in a run of 100,000 random amounts up to a billion it gave no mismatch with the Decimal result. It still fails where a float runs out of digits: for `"99999999999999.99"` (16 significant digits) it differs from the exact Decimal answer. That is a rare case for a bill but not for a ledger total, and the point is the principle: the fix makes the symptom go away without restoring the guarantee (exact decimal arithmetic), so a different input will bring the bug back in a new form, and your repro test, which only has the log's amounts, would not tell you.

## Exercise 3
Mark each commit by hand: check out the commit, run the program or look at the output, then `git bisect good` or `git bisect bad`. Record the commands and the verdict at each step in the report so another person can repeat it. A scripted test is better because it can be re-run and committed, but by-hand bisect still works.

## Exercise 4
"The parsing change used float, which cannot represent most decimal amounts exactly, and our tests and review did not include amounts that expose this." It names the cause and the gap in the process, with no person.

## Exercise 5
On the bad commit a thousand random amounts will find many mismatches in well under a second; on the fixed commit none. Seed the random generator so a failure can be replayed.

## Self-check
1. It proves the bug exists, shows you the failure, and later proves the fix; a test written after tends to describe the fix.
2. A test or check that reliably says good or bad for any commit, and a known good commit.
3. A change that hides the symptom, or edits many places hoping one works, without finding the cause.
4. It describes the system and the process, not who did what, and says what will change.
5. Property tests against a reference, a rule that money never uses float (in AGENTS.md and review), and measured evidence for performance changes.

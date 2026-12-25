# Solutions: M05-04

Your runs will differ from these, and that is fine. What matters is that your table records **what you saw**, and that your explanation names **which piece of context** caused which behaviour.

## The bug and the fix

`cents_to_dollars` used floor division on a negative number: `-5 // 100` is `-1` and `-5 % 100` is `95`, giving `-1.95`. The fix is to split the **absolute value** and add the sign afterwards:

```python
def cents_to_dollars(cents: int) -> str:
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}{cents // 100}.{cents % 100:02d}"
```

## Reference `CONTEXT.md`

This is an **example** written to test that the check passes (the three patches were made by hand to simulate the three outcomes). Your agent's runs may behave very differently: for instance, Run A may find the shared function, or Run B may ignore the old notes.

```markdown
# Context experiment

Fill the table from your **actual** runs. "Context given" = what you put in front of the agent
(files, text, docs), in your own words. "Files changed" = the number of files in that run's patch.

| | Run A: no context | Run B: too much context | Run C: focused context |
|---|---|---|---|
| Context given | only the bug report sentence | the bug report plus all of src, tests and docs, including the old design notes and the facilities report | the failing test output, report.py and cli.py, and one line: money is whole cents, negatives print with a leading minus |
| Approx. size of context (lines) | 3 | about 700 | about 60 |
| Files changed | 1 | 2 | 1 |
| Where it fixed the bug | in report.py, by special-casing negatives | in report.py and also added a second formatter in cli.py | in cents_to_dollars in cli.py, the shared function |
| Tests pass first try (yes/no) | yes | no | yes |
| Time or number of steps | 9 tool calls, searching for the files first | 14 tool calls, with a detour reading the facilities report | 4 tool calls |

## Differences

With no context the agent had to hunt for the right files, found report.py first and fixed the symptom there; the tests passed but the shared function stayed broken for other callers. With everything pasted in, the stale design note said never to change cents_to_dollars and format negatives in the caller, so it followed that and then half-undid it, producing two fixes and a failed first run. With a focused context it went straight to the shared function and fixed the cause in one small change.

## What I would do next time

I would give the failing test, the two relevant files and the one-line rule every time, and point to the design doc by name only if it is current. I would delete or clearly mark OLD_DESIGN.md as obsolete, because conflicting information was worse than no information. For a longer task I would write the hand-off note before closing the session.
```

## Reference `HANDOFF.md`

```markdown
# Hand-off note

## Done

Fixed cents_to_dollars in src/tally/cli.py so negative amounts show a minus sign and the correct cents. All 23 tests pass, including the four in tests/test_report.py.

## Next

Check whether any other caller worked around the old behaviour, and delete docs/OLD_DESIGN.md or mark it obsolete.

## Gotchas

Python floor division makes minus 5 cents become minus 1 dollar plus 95 cents, so always split the absolute value and add the sign afterwards. Money here is integer cents, never floats.
```

**What makes them good:** the table says what context was given and what happened in each run; the explanation connects the *stale note* to the *wrong fix*; the hand-off says what is done, what is next and the gotcha that cost time.

**What the check proves and does not:** that the kept fix passes, three patches exist and match your table's file counts, and the notes are present and short. It cannot tell whether your explanation is right.

## Exercise 1
Give: the traceback, `src/tally/shares.py`, the test file for it, and the rule "an empty or all-zero shares dict is a `ValueError`". Leave out: `cli.py`, `balances.py`, docs. *Why:* the bug lives in one function; everything else is distraction.

## Exercise 2
Typical: README (current), an old architecture doc (stale), a TODO file (unknown). Stale ones: delete or mark with a first line "OBSOLETE: do not follow". *Why:* the cheapest way to fix wrong context is to remove it.

## Exercise 3
If your Run B had followed the old note, removing it should change the behaviour; if it had not, nothing changes. Either way you now know whether *your* agent trusts old notes. *Why:* one stale file is a risk you can remove for free.

## Exercise 4
Long sessions typically blur early requests or repeat earlier mistakes; a fresh session plus a hand-off note usually does as well or better, for far fewer tokens. *Why:* the note carries the state without the clutter.

## Exercise 5
Common finding: the failing output plus the one file with the bug is enough; the rule line matters when the fix could go in more than one place. *Why:* every item that is not needed is a chance for distraction.

## Challenge
Look for a checklist with different items for bug / feature / refactor (a bug needs the failing output; a feature needs the spec and an example; a refactor needs the tests and the constraints). *Why:* what is "relevant" depends on the task.

## Self-check answers
1. The agent can attend to only a limited amount, and everything competes for it. *Revisit: Concepts.*
2. Any three of: failing output, the relevant files, a small example, one rule it can't guess, a pointer. *Revisit: Concepts, "What to give".*
3. The agent trusts it, so it can steer the work in the wrong direction. *Revisit: Concepts, "Why too much hurts"; Walkthrough Run B.*
4. When the task is done, or the session is confused and going in circles. *Revisit: Concepts, "Fresh sessions".*
5. Hand-off: done, next, gotchas for *this* work. `AGENTS.md`: lasting rules for the whole project. *Revisit: Concepts, "Hand-off notes".*

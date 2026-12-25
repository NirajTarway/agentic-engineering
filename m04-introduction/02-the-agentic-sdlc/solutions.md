# Solutions: M04-02

Your wording will differ. What matters is that each artifact is **specific**, **true to what happened in your run**, and **in your own words**. These reference files were used to test that the check passes (`Score: 28/28`).

## Reference implementation (phase 4, agent output)

An example of what the agent could produce. Yours will differ.

```python
"""Export balances to CSV for a spreadsheet."""
from __future__ import annotations

import csv
from pathlib import Path


def _dollars(cents: int) -> str:
    """-1050 -> '-10.50'. Integer maths only: no float rounding."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}{cents // 100}.{cents % 100:02d}"


def export_balances_csv(balances: dict[str, int], path: Path) -> None:
    """Write `person,balance` rows, sorted by name, to `path` (UTF-8, \\n line ends)."""
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")  # csv quotes names containing commas
        writer.writerow(["person", "balance"])
        for name in sorted(balances):
            writer.writerow([name, _dollars(balances[name])])
```

## Reference artifacts

### `docs/01-spec.md`

```markdown
# Phase 1: Spec

## Goal

Add `export_balances_csv(balances, path)` in `src/tally/export.py`. It writes each person's balance to a CSV file that the treasurer can open in a spreadsheet. It does not change how balances are calculated.

## Acceptance criteria

1. The file starts with the header `person,balance` and has one row per person, sorted by name.
2. Balances are shown in dollars with exactly two decimals, and a person who owes money has a negative sign (5 cents owed shows as -0.05).
3. A name containing a comma is quoted so the spreadsheet keeps it in one column.
4. Empty balances produce a file with only the header, and the input dictionary is never changed.

## Out of scope

A command-line option, other currencies, and any change to the balance calculation.
```

### `docs/02-context.md`

```markdown
# Phase 2: Context

## What the agent needs to know

The balances are a dict of name to whole cents, and positive means the group owes that person. The export goes in a new file, src/tally/export.py, with the exact function signature from the spec. Money is integer cents everywhere, so the code must not use floats. The team's tests in tests/test_export.py already exist and must not be edited.

## What I leave out, and why

I leave out the CLI, the data file format and the share-splitting code. None of them is needed for this change, and extra files would invite the agent to change them.
```

### `docs/03-design.md`

```markdown
# Phase 3: Design note

## Approach

A small pure helper turns cents into a dollar string using integer division, and the export function writes rows with the standard csv module. The csv module handles quoting of names that contain commas, and sorting by name makes the file stable.

## Alternatives considered

Building each line by hand with string joins, which breaks on commas in names. Using floats for dollars, which can show 0.1 plus 0.2 problems. Adding the export as a CLI command, which is a separate feature.

## Risks

The line ending must be a plain newline so the tests and spreadsheets agree. A negative amount under one dollar, like minus 5 cents, is easy to format wrongly (minus 0.05 can become 0.-5 or 0.05). The tests do cover these two cases.
```

### `docs/04-implementation.md`

```markdown
# Phase 4: Implementation record

## Prompt I gave the agent

Implement export_balances_csv in src/tally/export.py so that docs/01-spec.md is satisfied and tests/test_export.py passes. Use the csv module and integer maths only. Do not edit any existing file or test. Plan first, then wait for my go.

## What the agent changed

It added one new file, src/tally/export.py, of about 20 lines: a helper that formats cents as dollars and the export function. No existing file was touched, which I confirmed with git status and git diff.
```

### `docs/05-verification.md`

```markdown
# Phase 5: Verification

## Checks I ran

I ran pytest for the whole project, and then ran the export by hand on a small dictionary that included a negative few cents and a name with a comma. I opened the resulting file in a text editor.

## Result

All tests passed, and the hand-made file had the header, sorted rows, two-decimal amounts and the quoted comma name, exactly as the spec says.

## What I did not check

I did not open the file in a real spreadsheet program, and I did not try very large amounts or names with quotes or newlines in them.
```

### `docs/06-review.md`

```markdown
# Phase 6: Review

Verdict: ship

## Reasons

The diff is one new file with no changes to existing code. Every acceptance criterion has a test that passes, the amounts use integer maths, and I read each line and can explain it. The unchecked cases are listed in the verification note and are low risk for this audience.
```

### `docs/07-release.md`

```markdown
# Phase 7: Release and operation

## Release note

Tally can now export balances to a CSV file through export_balances_csv. The file has a person column and a balance column in dollars, sorted by name. Nothing about how balances are calculated has changed.

## How to undo it

The change is a single new file added in one commit, so git revert of that commit removes it cleanly. Nothing else depends on it yet, so there is no data to migrate.
```

### `PHASES.md`

```markdown
# The agentic SDLC, one row per phase

| Phase | What I (the human) own | What the agent does | Artifact |
|---|---|---|---|
| 1 Requirements and spec | what to build and how I will know it is right | asks clarifying questions, may suggest criteria | docs/01-spec.md |
| 2 Context setup | choosing what the agent sees and what it does not | reads what I give it | docs/02-context.md |
| 3 Design | the approach and the trade-offs | proposes options and a plan | docs/03-design.md |
| 4 Implementation | the scope and the prompt | writes the code and tests | docs/04-implementation.md and the diff |
| 5 Verification | which checks count as evidence | runs tests and tools | docs/05-verification.md |
| 6 Review | reading the diff and the ship or block verdict | explains its changes when asked | docs/06-review.md |
| 7 Release and operation | the decision to release and the way back | drafts the release note | docs/07-release.md |
```

**What makes these good:** the spec's criteria are testable; the context says what to include *and* what was left out; the design names rejected alternatives; the verification note lists what was *not* checked; the review gives reasons, not just "LGTM"; the release note has a way back.

**What the check proves and does not:** it proves the tests pass, the artifacts exist with real sentences under each heading and the verdict line is there. It cannot prove your reasoning is right. That is what you, and in a team a second reader, are for.

## Exercise 1
Common misses: phase 2 (context) and phase 7 (release and operation), because they feel like "not coding". *Why:* those are exactly the phases where agent-era mistakes hide.

## Exercise 2
Typical honest result: spec and review were weak or missing; implementation and tests were strong. *Why:* teams already document what they build; they rarely document why or how they checked.

## Exercise 3
Example: verification with a name like `O"Neil` shows the CSV quotes it correctly (csv doubles the quote): fine. If instead a case fails, go back to phase 1 and add the criterion first, *then* the test, *then* the fix. *Why:* the loop goes through the spec so the spec stays true.

## Exercise 4
A typo fix: spec = one sentence ("message says X, not Y"); context = skip; design = skip; implementation = agent or by hand; verification = run the tests that mention the message; review = read the one-line diff; release = the commit message is the note. *Why:* you are allowed to skip phases, but on purpose, and you can say why.

## Exercise 5
Typically the agent's self-review is polite and finds style points; yours finds scope and risk points, or the reverse. Either way, it shares the blind spots of the code it wrote. *Why:* the verdict means *someone answers for this change*. An agent can't be that someone (M04-04).

## Challenge
Look for: criteria that are testable, honest "not checked" notes, and a time table that shows where the effort went. Many people find the agent's share of the time is the smallest.

## Self-check answers
1. Requirements and spec; context setup; design; implementation; verification; review; release and operation. *Revisit: Concepts.*
2. Implementation (phase 4), with help in verification. *Revisit: Concepts, "Three things stand out".*
3. The written thing a phase leaves behind (spec, design note, diff, test notes...). If you can't show it, you can't check that the phase happened. *Revisit: Concepts.*
4. Any three of: requirements, version control, code review, tests and CI, release notes and rollback, monitoring. *Revisit: Concepts, "What does not change".*
5. You do (the engineer who merges it). An agent can't be held to account or explain real-world consequences. *Revisit: Walkthrough step 6; M04-04.*

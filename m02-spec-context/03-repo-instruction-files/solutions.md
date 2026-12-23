# Solutions: M02-03

Your file will differ. What matters is that each line is **specific**, **true** and **something the agent otherwise gets wrong**.

## Reference `AGENTS.md`

Used to test that the check passes (`Score: 19/19`, with a `CLAUDE.md` containing the single line `@AGENTS.md`).

```markdown
# Instructions for AI agents working on Tally

Tally is a small expense-splitting library and CLI in Python 3.11+.

## Commands

- Run the tests with `python tasks.py test`. This is the only test command; do not call pytest or unittest directly.
- Regenerate generated code with `python tasks.py gen`; check it with `python tasks.py gen --check`.

## Rules

- Money is whole cents stored as `int`. Never use floats for money: no `/`, no `float()`, no `round()`. Use `//` and `%`.
- Currency symbols and decimals live in `data/currencies.csv`. That file is the source of truth.
- Keep changes small and in the files the task names. Add a test for every behaviour you add.
- Type hints on public functions; comments explain why, not what.

## Never

- Never edit anything in `src/tally/_generated/` by hand. Change `data/currencies.csv`, then run `python tasks.py gen`.
- Never edit or delete an existing test to make it pass; never edit `tasks.py` unless the task says so.
- Never commit secrets or add dependencies without asking.
```

## Reference `src/tally/money.py` (agent output; yours will differ)

```python
"""Format whole minor units (cents, or yen) as text. Integer arithmetic only: floats drop cents."""
from __future__ import annotations

from tally._generated.currency_table import CURRENCIES


def format_money(cents: int, currency: str) -> str:
    try:
        symbol, decimals = CURRENCIES[currency]
    except KeyError:
        raise ValueError(f"unknown currency: {currency}") from None
    sign = "-" if cents < 0 else ""
    amount = abs(cents)
    if decimals == 0:
        body = str(amount)
    else:
        unit = 10**decimals
        body = f"{amount // unit}.{amount % unit:0{decimals}d}"
    return f"{sign}{symbol}{body}"
```

The reference run also added the row `JPY,¥,0` to `data/currencies.csv` and ran `python tasks.py gen`.

## Reference `RERUN.md`

The behaviour described is an example; your agent may behave differently.

```markdown
# Before and after

## Before: what went wrong

Without any instructions the agent ran pytest directly from the wrong folder first, then wrote the formatter with cents divided by 100, which produced a float and failed the huge amount test. It also added JPY by editing the generated currency table, which the next regeneration would have wiped out.

## After: what changed

With AGENTS.md in place the same request ran python tasks.py test straight away, used integer division and modulo, and changed data/currencies.csv then ran the generator. The tests passed on the first full run and the generated file matched the CSV.

## What I would add next

A line saying that new public functions need a test in the matching tests file, and the rule that the agent should ask before adding a currency whose decimals are not 0 or 2, because that was a guess it made silently.
```

**What the check proves and does not:** that the tests pass, `money.py` uses no floating point, the generated file matches the CSV, JPY is in the CSV, and that `AGENTS.md` is short, has the three sections, names the real commands and paths, and has no secrets. It cannot tell whether the *agent followed* the file; that is why you compared two runs.

## Exercise 1
"Money is whole cents (`int`); never use floats. Never edit generated files; change the source and regenerate." Everything else ("clean", "best practices", "run the tests regularly") is a wish the agent cannot act on. *Why:* the instruction that stays is the one the agent would otherwise get wrong.

## Exercise 2
Typical findings: a renamed script, a moved directory, a command that needs a flag. *Why:* a lie in an instruction file costs every session.

## Exercise 3
Typical: rules about commands and "never" are followed; style rules are followed less. If a rule was ignored, check whether it is vague, buried, or contradicted by another line. *Why:* the follow-rate tells you which lines earn their place.

## Exercise 4
If the answer is the right command, the file was loaded. If not, the tool did not read it: add the pointer file or find the setting. *Why:* "I wrote a file" is not "the agent saw it".

## Exercise 5
Example for the generated-file rule: a script that runs `python tasks.py gen --check` and exits non-zero on drift; the lab's check does exactly that. *Why:* a check catches the mistake even when the agent ignores the instruction or the file is not loaded.

## Challenge
Look for a before/after that is honest: perhaps only one mistake went away; perhaps a new one appeared. *Why:* instruction files need maintenance like code.

## Self-check answers
1. A Markdown file in the repo, loaded into the agent's context at the start of every session. *Revisit: Concepts.*
2. In: commands, rules, architecture notes, hard limits. Out: secrets, long documentation, unchecked wishes, things the code says, anything untrue. *Revisit: Concepts.*
3. Copies drift apart; thin pointers keep one source of truth. *Revisit: Concepts, "One shared file".*
4. Run the same task without it, note mistakes, add rules, rerun in a fresh session, compare. *Revisit: Concepts, "Test that the agent follows it".*
5. Instructions guide but do not guarantee; a check fails even if the agent ignores the instruction. *Revisit: Concepts, "Rules have a limit".*

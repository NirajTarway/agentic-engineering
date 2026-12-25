# Solutions: M05-06

Your toolbox will differ. What matters is that each item is **small**, **works**, and has a stated **when to use**.

## Reference `prompts/review-checklist.md`

Used to test that the check passes (`Score: 16/16`).

```markdown
# Review checklist (reusable prompt)

## When to use

Use this after an agent has produced a diff and before you approve, merge or open a pull request. Paste it into a fresh session together with the diff, or run it yourself as a checklist.

## Checklist

1. Read the whole diff with `git diff --stat` first, then every changed line, not only the feature.
2. Name anything changed that the ticket did not ask for.
3. Check the tests test behaviour, not just what the code happens to do.
4. Try one input the tests do not use, such as empty, zero or very large.
5. Compare the description's claims with the diff and verify one of them.
6. Money must be integer cents: no floats, no round().
7. Check no public name or signature changed or disappeared, and see the docs for outside users.
8. Look for a new dependency, a hand-edited generated file or a weakened test.
9. Make sure you can explain every changed line; if not, it does not go in.

## Output format

Reply with a verdict line, either "Verdict: approve" or "Verdict: request changes". Then give a reason of two to four sentences naming the specific file, input or missing test, and say what would make it acceptable.
```

## Reference hook

Claude Code (`.claude/settings.json`):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          { "type": "command", "command": "python -m ruff check . 1>&2 || exit 2" }
        ]
      }
    ]
  }
}
```

Portable fallback (`.githooks/pre-commit`, enabled with `git config core.hooksPath .githooks`):

```sh
#!/bin/sh
# Portable fallback hook: refuse the commit if ruff finds problems.
# Enable once with: git config core.hooksPath .githooks
python -m ruff check . || exit 1
```

It reports and never edits; exit code 2 is what puts the findings in front of the agent.

(Hook formats were taken from the tools' documentation on 2026-12-23. If your editor's format differs, trust its current docs.)

## Reference examples

`EXAMPLES/money_cents.py`:

```python
"""Example: money as whole cents. Never use floats.

Run it: python EXAMPLES/money_cents.py
"""
import re


def dollars_to_cents(text: str) -> int:
    """'12.50' -> 1250 and '-0.05' -> -5, using integer maths on the text, not floats."""
    m = re.fullmatch(r"(-?)([0-9]+)(?:\.([0-9]{1,2}))?", text.strip())
    if m is None:
        raise ValueError(f"not an amount: {text!r}")
    sign, whole, frac = m.groups()
    cents = int(whole) * 100 + int((frac or "").ljust(2, "0"))
    return -cents if sign else cents  # the sign belongs to the whole amount, not only to the dollars


def cents_to_dollars(cents: int) -> str:
    """-5 -> '-0.05'. Split the ABSOLUTE value, then add the sign (floor division on negatives is a trap)."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}{cents // 100}.{cents % 100:02d}"


if __name__ == "__main__":
    assert dollars_to_cents("12.50") == 1250
    assert dollars_to_cents("-12.50") == -1250
    assert dollars_to_cents("-0.05") == -5
    assert cents_to_dollars(-5) == "-0.05"
    assert 0.1 + 0.2 != 0.3  # why we do not use floats
    print("money_cents ok:", dollars_to_cents("12.5"), cents_to_dollars(1250), cents_to_dollars(-5))
```

`EXAMPLES/cli_subcommand.py`:

```python
"""Example: how a Tally CLI subcommand is built (argparse, return an exit code, print to stdout).

Pattern, from src/tally/cli.py:
  1. register a subparser in main(): sub.add_parser("name", help="...")
  2. handle it in the `if/else` that follows parse_args()
  3. print results; return 0 on success, 2 on bad input (message to stderr)
  4. test it by calling main([...]) and reading capsys, never by spawning a process

Run it: python EXAMPLES/cli_subcommand.py
"""
import argparse


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="demo")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("hello", help="say hello")
    args = parser.parse_args(argv)
    if args.command == "hello":
        print("hello")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(["hello"]))
```

`EXAMPLES/README.md`:

```markdown
# My examples

One line each: what it shows and when to point an agent at it.

- `money_cents.py`: converting between dollar text and whole cents without floats, including the negative-number trap; point the agent at it for any task that formats, parses or adds money.
- `cli_subcommand.py`: the four steps for adding a command-line subcommand and how to test it with main([...]); point the agent at it for any new CLI command.
```

## Reference change for the `total` task (agent output; yours will differ)

Two small changes in `src/tally/cli.py`: a `total` subparser, and a branch that prints `cents_to_dollars(total_cents(expenses))`.

## Reference `USED.md`

```markdown
# How I used my know-how

## The prompt

Add a total subcommand to the Tally CLI: it prints the sum of all expenses in dollars with two decimals, or 0.00 when there are none. Follow the pattern in EXAMPLES/cli_subcommand.py and format money using EXAMPLES/money_cents.py. Tests are in tests/test_cli_total.py; do not edit them. Plan first.

## What changed because of the examples

The agent made the change in one file without asking how subcommands are built, reused the cents-to-dollars rule instead of dividing by 100, and handled the empty case. Last time I had to explain both patterns in the prompt; this time one line pointing at the examples was enough and the diff was small.

## What I would add to my library next

An example of a test that uses tmp_path and capsys, since I explained that again.
```

**What the check proves and does not:** that the tests pass, ruff is clean, your checklist has the sections and at least six real items, a hook that runs `ruff` is configured in a recognised place, your examples exist, run and print something, and your notes name the examples. It cannot tell whether your hook *fires* in your editor: you tested that in step 2.

## Exercise 1
(a) hook: must happen every time. (b) skill or saved prompt: long and only sometimes needed. (c) instruction line, plus an example: short and always true. (d) hook (a blocking one), backed by a protected-files check: advice is not enough. (e) saved prompt or command: you trigger it, same each time. *Why:* "every time and automatic" versus "on demand" versus "always in context" is the whole decision.

## Exercise 2
You should see ruff's finding (for example `F401 imported but unused`) from the hook, then a clean run after the fix. *Why:* an untested hook is a hope.

## Exercise 3
Example: a test using `tmp_path` to create a data file and `capsys` to read what a command printed. It must run on its own (`python EXAMPLES/tmp_path_test.py` can call `pytest.main([__file__])` or a plain function) and print a result. *Why:* it captures the thing you explained twice.

## Exercise 4
Typical: the "point at the example" prompt is shorter, and needs fewer corrections, because the example is exact where prose is vague. Sometimes prose is enough for simple patterns; then the example is not worth its upkeep. *Why:* know which of your patterns earn a place in the library.

## Exercise 5
A pre-commit script that runs `git diff --cached --name-only --diff-filter=M -- tests` and exits 1 if anything is listed protects *modified* existing tests at commit time. It does not stop new test files, deleting a file (use `--diff-filter=MD`), or edits that are never committed. A tool hook that returns a deny for edits under `tests/` stops it earlier. *Why:* know exactly what your guard guards.

## Challenge
Look for examples that run, one-line "when to use" notes, and at least one item **removed** because it went stale.

## Self-check answers
1. A skill is instructions the agent loads when a task needs it; a hook is a script that runs automatically at set points, without the agent choosing. *Revisit: Concepts.*
2. When it must happen every time or must be blocked: instructions ask, hooks enforce. *Revisit: Concepts, "How to choose".*
3. The agent copies what it sees; a broken or outdated example teaches broken or outdated patterns. *Revisit: Concepts, "Examples must be working examples".*
4. They work in any editor, so the canonical version never depends on one tool. *Revisit: Concepts, "Portable first".*
5. It is small, fast and predictable, and it is tested and visible (committed and mentioned). *Revisit: Concepts, "Hooks need care".*

# M06-02 Agentic manual testing: use the thing you built

| | |
|---|---|
| **Objectives** | explain why green tests do not prove a program works; use a program the way a user would and record what really happens; turn each finding into a regression test; make an agent show real output instead of claims |
| **Prerequisites** | [M06-01](../01-tests-as-definition-of-done/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, pytest, a terminal, your agentic editor |

## Why it matters

Agents are good at making tests pass and good at saying "it works". Neither is the same as the program working. Simon Willison's *agentic manual testing* pattern is simple: after the tests pass, **run the program** and look at what it does, and make the agent do the same and show the real output.

## Intuition

A car passes every bench test of its parts. You still take it for a drive before you hand over the keys, because the bench tests were written by people who thought of the problems they thought of.

### The picture

Green tests cover what somebody thought of. Using the program finds the rest.

```mermaid
flowchart LR
  G["Tests are green"] --> U["Use it like a person: real command, odd input"]
  U -->|"surprise"| N["Note: input, output, expected"]
  N --> T["New failing test"] --> F["Fix"] --> G
  U -->|"no surprise"| E["Keep the notes as evidence"]
```

## Concepts

**Why green is not enough.** Tests cover the cases their author imagined. Real use finds the rest. In Tally's case, an empty data file, a number like `12.345`, a missing folder: none appeared in the tests, because nobody thought of them.

**What to try.** Start with the normal path to see it work. Then go where the happy path does not: **empty** (no data, empty string), **huge or odd** (very large, negative, `inf`), **missing** (file, folder, argument), **malformed** (broken data), **repeated** (do it twice), and **surprising** (what would a tired user type?).

**Record what you saw.** A scenario is a command, an expectation, an observation and a verdict. Writing it down makes the finding reusable and keeps you honest: *what happened* is what the program printed, not what you think it meant.

**Findings become tests.** Every bug found by hand gets a **regression test written first**, one that fails on the buggy code and passes on the fixed code. Then the next change cannot quietly bring it back.

**Agents as drivers.** An agent can run the program and try inputs quickly. Make it paste the **exact command and the real output**. An agent that says "I verified the empty case" without output has verified nothing you can see. You still repeat the key scenarios yourself after the fix.

**Decisions are yours.** "What should happen with `12.345`?" is a product decision, not a coding one: reject, round, or keep? The agent can list the options; you choose, and write the choice down (here the lab gives you the decisions).

## Walkthrough (an example; agent output varies)

Mei has 19 green tests. She makes a scratch folder and tries Tally. The normal case works. She types `add Asha Pizza 12.345`: it says "added", and `list` shows `12.34`. Half a cent is gone, silently. She creates an empty file and runs `list`: a traceback ending in `JSONDecodeError`. `inf`: `OverflowError`. A folder that does not exist: `FileNotFoundError`. She has four findings in ten minutes.

She writes five failing tests that pin the findings down, and sees them red. The agent fixes the code (reject extra decimals, treat an empty file as no data, report file errors as one-line messages). She reads the diff, repeats her four scenarios by hand, and runs the checks. The tests were never wrong; they were incomplete, and now there are five more of them.

## In your tool

Nothing here is tool-specific: any terminal and any agent that can run commands will do. In an agentic editor, the agent's terminal output is the evidence; copy it into `SCENARIOS.md`. **Checked on 2026-12-23:** nothing tool-specific was needed; command syntax was run by the lab. Cursor was not checked.

## Common mistakes

1. **Trusting "all tests pass".** Use the program.
2. **Only the happy path.** Go to the edges.
3. **Accepting a claim without output.** Ask for the command and the real output.
4. **Fixing without a failing test.** The bug returns later.
5. **Testing in your real data folder.** Use a scratch folder.
6. **Deciding silently.** Write down what the right behaviour is.
7. **Letting the agent both find and judge.** You decide what counts as a bug.

<details>
<summary>Optional deep dive: manual testing versus automated end-to-end tests</summary>

Once you know a scenario matters, you can automate it, and `check.py` does exactly that with real subprocess calls. The manual step is for **discovery**: finding what to automate. Automating without exploring only repeats what you already imagined.
</details>

## Summary and key takeaways

- Green tests cover what the author imagined; **use the program** to find the rest.
- Try empty, odd, missing, malformed and repeated inputs.
- Record each scenario: command, expectation, observation, verdict.
- Every finding becomes a **regression test, written first**.
- Make the agent paste **real output**, and repeat key scenarios yourself.

## Further reading

- Simon Willison, [Agentic manual testing](https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/)
- Python documentation: [argparse](https://docs.python.org/3/library/argparse.html) and [decimal](https://docs.python.org/3/library/decimal.html)

## Navigation

Previous: [M06-01 Tests as the definition of done](../01-tests-as-definition-of-done/README.md) · Module: [M06](../README.md) · Next: [M06-03 Static checks](../03-static-checks/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

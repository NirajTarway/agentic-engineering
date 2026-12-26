# M09-03 Brownfield: a change in an unfamiliar, messy codebase

| | |
|---|---|
| **Objectives** | use an agent to map an unfamiliar codebase, and check its map; write characterisation tests before changing behaviour; make the smallest safe change; leave the code a little better |
| **Prerequisites** | [M08-04](../../m08-risk/04-understanding-code/README.md), [M08-03](../../m08-risk/03-quality-risks/README.md), [M06-01](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md), [M09-02](../02-greenfield-service/README.md) |
| **Time** | about 3 to 5 hours |
| **Tools** | Python 3.11+, git, an agent tool |

This lesson is **less guided**: goals and checkpoints, not exact prompts.

## Why it matters

Most real work is not on a new codebase. It is on code that exists, that works in ways nobody wrote down, and that other people depend on. An agent is fast at reading and writing it and has no idea which odd behaviour is a bug and which is relied on. The discipline here is what keeps the speed from breaking things.

## Intuition

You inherit a house and want to add a window. Before you cut the wall, you find out where the pipes and wires run, and photograph the rooms as they are. You cut the smallest hole that works, and afterwards you compare the photographs.

### The picture

Working in code you do not know.

```mermaid
flowchart LR
  M["Map the code with the agent"] --> C["Check the map against the code"] --> P["Pin today's behaviour with tests"] --> S["Smallest safe change"] --> V{"Do only the intended tests change?"}
  V -->|yes| R["Review and merge"]
  V -->|no| S
  P --> N["Note oddities; do not fix them uninvited"]
```

## Concepts

**Map first, then check the map.** Ask an agent for entry points, data flow and global state. Its map is a hypothesis: confirm each claim by reading the line it cites or running the code (M08-04). Claims with specifics (rules, orders, "always") are the ones that fail.

**Characterisation tests.** Tests that pin what the code does **today**, not what it should do (Michael Feathers' term from *Working Effectively with Legacy Code*, cited from memory, not re-read). You run the code, see the output, and write it down as the expectation, odd parts included. They must pass on the **original** code; that is what makes them a safety net. You then change the code and rerun them: a failure means you changed something you did not mean to.

**The smallest safe change.** Add new code next to the old; avoid rewriting the old. Touch as few existing lines as you can. Review the agent's diff for edits you did not ask for (M06-07, M08-03).

**Oddities are not yours to fix (yet).** If something looks like a bug but nobody asked you to fix it, **pin it with a test and write a note**; others may depend on it. Fix it as a separate, agreed change.

**Leave it a little better.** A docstring or a comment explaining a quirk you learned, a test that did not exist. Small, safe and helpful to the next person; not a refactor in the same change.

## Walkthrough (an example)

Hana reads Ledgerly for fifteen minutes, then asks her agent for a map. The agent says slash dates are month-first; she runs `parse_date('05/03/2026')` and gets March 5th: day-first. She writes that down as a quirk, pins it in a test and cites the line. She writes fifteen characterisation tests, commits them, then has the agent add the monthly report as new functions. All her tests still pass on both the old and the new code, and she adds a docstring to the new function. The agent had also wanted to "tidy" `by_category`; she declined, because other scripts might call it.

## In your tool

Nothing tool-specific. Use whatever your agent offers for reading a repository, but verify what it says by running code. How well your tool maps a codebase was **not checked** here.

## Common mistakes

1. **Trusting the agent's map.**
2. **Characterisation tests that pin what you wish the code did.**
3. **Changing code before the tests are committed.**
4. **"Fixing" oddities in the same change.**
5. **Rewriting instead of adding.**
6. **Tests that only run against the new code.**

## Summary and key takeaways

- **Map, pin, change small, prove.**
- Check the agent's map with the code.
- Characterisation tests describe **today**, and must pass on the original.
- Pin oddities, do not fix them uninvited.
- Leave one small improvement; keep the change reviewable.

## Further reading

- Michael Feathers, *Working Effectively with Legacy Code* (the term "characterisation test"; not re-read for this lesson)
- [M08-04 Understanding code you didn't write](../../m08-risk/04-understanding-code/README.md)

## Navigation

Previous: [M09-02 Greenfield](../02-greenfield-service/README.md) · Module: [M09](../README.md) · Next: [M09-04 Debugging and incidents](../04-debugging-and-incidents/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M09](../../study/interview/m09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

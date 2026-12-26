# M05-02 Breaking work into small, scoped tasks

| | |
|---|---|
| **Objectives** | say why small tasks work better with agents; slice a feature vertically; write a task card (goal, files likely touched, done-when, out of scope); order tasks by dependency; check that a diff stayed in scope |
| **Prerequisites** | [M05-01](../01-writing-specs-and-acceptance-criteria/README.md), [M03-03](../../m03-setup/03-git-as-your-safety-net/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

Ask an agent for a whole feature and you get a large diff you cannot really review, a long session where the agent drifts, and an all-or-nothing choice: merge it or throw it away. Ask for one small slice at a time and each diff is readable, each step is checked, and a bad step costs one commit to undo. Small tasks are how you stay in control of fast work.

## Intuition

Moving house in one trip means one enormous, overloaded van where nothing can be checked until the end. Moving in ten trips, each with a list ("kitchen boxes; tick when they are in the right room"), costs more trips and wastes far less when something breaks.

### The picture

Is this card small enough? If one answer is no, cut again.

```mermaid
flowchart TD
  F["Task card"] --> A{"Works end to end?"}
  A -->|yes| B{"Has its own test?"}
  B -->|yes| C{"Can you review it in one sitting?"}
  C -->|yes| G["Give it to the agent, one commit"]
  A -->|no| X["Cut again"]
  B -->|no| X
  C -->|no| X
  X --> F
```

## Concepts

**Why small tasks suit agents.**

| Small task | Why it helps |
|---|---|
| a diff you can read in minutes | reviewing is the bottleneck (M04-01); small diffs get real review |
| less context needed | the agent holds less in its window and drifts less (M04-03) |
| one clear "done" | you can tell whether it worked |
| cheap rollback | one commit to revert, not a tangle (M03-03) |
| independent retries | if one slice goes wrong, retry only that slice |

**Slice vertically, not horizontally.** A *horizontal* slice does one layer for everything (all the data code, then all the logic, then all the interface): nothing works until the last slice. A *vertical* slice delivers a thin piece of behaviour through every layer it needs, so each finished slice works and can be tested. For multi-currency, "store a currency on an expense" (and prove old files still load) is a vertical slice; "write all the data code for the whole feature" is not.

**The task card.** A short, fixed shape, so the agent (and you) can read it at a glance:

| Field | Question |
|---|---|
| **Goal** | what single outcome does this deliver? |
| **Depends on** | which earlier tasks must be done first? |
| **Files likely touched** | which files should change? (a diff outside this list is a warning) |
| **Done when** | the checkable condition, ideally a test |
| **Out of scope** | what must the agent leave alone? |

**Order by dependency.** If task 3 needs the output of task 2, task 2 comes first. Cards that depend on nothing can be done in any order, or in parallel later (M07-05). Writing "Depends on" forces you to notice hidden coupling.

**The card is a hypothesis; the diff tests it.** "Files likely touched" is your *prediction*. When the diff stays inside it, your picture of the code was right. When it does not, one of two things is true: the agent **drifted**, or **you were wrong** about the code. Both are worth knowing, and both tell you something before the code is merged.

**How small is small?** A useful test: could you review the diff in ten minutes and explain every line? Could the task be described in one sentence without "and"? If not, split it.

## Walkthrough (an example; agent output varies)

Priya plans multi-currency expenses. Her first draft is three cards: "data", "logic", "interface". Reading it back she sees each is large and nothing works until the third. She re-slices vertically into five:

1. *Add a currency to an expense* (data; old files still load).
2. *Convert between currencies* (a pure function with fixed integer rates).
3. *Balances in one base currency* (depends on 1 and 2).
4. *Choose a currency when adding an expense* (depends on 1).
5. *Show currencies in the list output* (depends on 4).

She gives the agent **only card 1**:

> **Prompt (You → Agent):** Do this task only. Goal: an Expense gets a `currency` field defaulting to "USD"; old JSON files without it still load. Files you may touch: src/tally/expenses.py and one new test file. Out of scope: converting amounts, the CLI, balances. Plan first.

> **Example agent plan:** "1. Add `currency: str = "USD"` to the dataclass. 2. `load` already builds `Expense(**item)`, so old files work. 3. Add tests for the default and an old-style file."

She reviews a 12-line diff in two files, runs `pytest`, and commits `Task 1: add currency to Expense`. For card 2 she opens a **fresh session**, because card 1's details no longer matter, and it produces a new `rates.py` and its test. Two small commits, each checked.

At card 2 the agent also wants to "update the CLI to use it". She says no: not in the card. If that had been *necessary*, the right move was to fix the card, not to let the diff quietly grow.

## In your tool

Task cards are plain Markdown, so nothing here is tool-specific. Some tools have a built-in task list or "to-do" feature for the agent's own steps; that is separate from your cards, which record **your** slicing decisions. Not checked against any tool's docs for this lesson. A portable habit: paste only the current card into a fresh session, and say which files it may touch.

## Common mistakes

1. **Horizontal slices** that leave nothing working until the end.
2. **Cards that are mini-projects.** If "done when" has three "and"s, split it.
3. **Giving the agent the whole plan** "for context". It then does the future cards too.
4. **No "out of scope".** The agent fills the gap with helpful extras.
5. **Ignoring a diff that left the card's files** because the tests pass. Decide: drift, or a wrong card?
6. **Committing several tasks together.** One task, one commit, so one revert undoes one thing.
7. **Skipping the test on "small" tasks.** The test is part of done.

<details>
<summary>Optional deep dive: when is a big task fine?</summary>

Slicing has overhead: writing cards, fresh sessions, separate reviews. For a throwaway (M04-01) it is not worth it. For a change in an area the agent handles well, with strong tests that catch mistakes, larger steps can be fine. The skill is matching task size to **how checkable** the work is: the harder it is to verify, the smaller the slice should be.
</details>

## Summary and key takeaways

- **Small tasks** mean readable diffs, less drift, clear "done" and cheap rollback.
- Slice **vertically**: each slice works end to end.
- A **task card**: goal, depends on, files likely touched, done when, out of scope.
- Order by **dependency**; one task, one commit, with its test.
- "Files likely touched" is a prediction: a diff outside it means drift or a wrong card.

## Further reading

- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/) (break work into small tasks; review each diff)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (explore, plan, code, commit in small steps)
- Simon Willison, [Using Git with coding agents](https://simonwillison.net/guides/agentic-engineering-patterns/using-git-with-coding-agents/)
- Bill Wake, [INVEST in Good Stories, and SMART Tasks](https://xp123.com/invest-in-good-stories-and-smart-tasks/) (a classic on sizing work)

## Navigation

Previous: [M05-01 Writing specs and acceptance criteria](../01-writing-specs-and-acceptance-criteria/README.md) · Module: [M05](../README.md) · Next: [M05-03 Repo instruction files](../03-repo-instruction-files/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M05](../../study/interview/m05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

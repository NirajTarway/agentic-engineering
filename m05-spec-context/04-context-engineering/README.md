# M05-04 Context engineering: what to give the agent, what to leave out

| | |
|---|---|
| **Objectives** | treat the context window as a budget; give the right files, examples and docs; point to the source of truth rather than pasting it; explain why too much context hurts; start fresh sessions and write hand-off notes |
| **Prerequisites** | [M04-03](../../m04-introduction/03-how-a-coding-agent-works/README.md) (the context window), [M05-03](../03-repo-instruction-files/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

Anthropic's Claude Code best-practice guide describes the context window as the main constraint when working with an agent. Most disappointing agent results come from the **wrong things in the window**: not enough, too much, or something stale and misleading. Choosing what goes in is a skill, and it is yours: *context engineering*.

## Intuition

Briefing a surgeon before an operation: the patient's relevant history, the scan, the one thing to be careful about. Not their entire life story, and not last year's notes that are now wrong. The briefing is short, current and chosen.

### The picture

The window is a budget: decide what goes in, what stays a pointer and what stays out.

```mermaid
flowchart LR
  I{"Does this task need it?"} -->|"yes, and it is short"| G["Give it: failing output, relevant file, the one rule"]
  I -->|"yes, but it is long"| P["Point to it: file and section"]
  I -->|"no, stale or conflicting"| L["Leave it out"]
  G --> W[("Context window")]
  P --> W
  W -->|"session gets long"| H["Hand-off note"] --> N["Fresh session"]
```

## Concepts

**The window as a budget.** The agent can attend to a limited amount of text (M04-03). Everything competes for it: your instructions, files, tool output, the conversation so far. Spend it on what matters for *this* task.

| Too little | Too much |
|---|---|
| the agent searches, guesses, and fixes the symptom | it is distracted by irrelevant material |
| it invents names and APIs | stale or conflicting information misleads it |
| you pay in wrong first attempts | the useful lines are diluted and quality drops |

**What to give.**

| Give | Example |
|---|---|
| the **failing test or error output** | exact, and it says what "fixed" means |
| the **few files that matter** | the two files the bug touches |
| a **small example** of the style or pattern to follow | an existing function that does something similar |
| the **one rule** the agent could not guess | "money is whole cents; negatives print with a minus" |
| a **pointer** to where to look | "the formatting lives in `cli.py`" |

**Point to the source of truth; don't paste a copy.** A pasted copy is a second version that can go stale. Name the file (or, in tools that allow it, attach it) so the agent reads the current one. If you do paste, paste the *relevant part*.

**Why too much hurts.** Three effects, all visible in the lab:

1. **Distraction**: lots of irrelevant text (the facilities report) competes for attention.
2. **Stale information**: an old design note is read as if it were true.
3. **Conflicting information**: the old note says one thing, the code another, and the agent has to pick.

Of the three, *wrong* context is worse than *no* context, because the agent trusts it.

**Fresh sessions.** A long conversation fills the window with old attempts and dead ends. When a task is finished, or the agent is going in circles, **start a fresh session** with a clean, focused briefing. This is cheap, and often better than correcting the old one.

**Hand-off notes between sessions.** Fresh sessions forget everything. A **hand-off note** carries over what matters: what is *done*, what is *next*, and the *gotchas* (what you learned the hard way). Keep it short. Treat it like an instruction file for one piece of work: put lasting lessons into `AGENTS.md` (M05-03), and task state into the hand-off.

**Maintain your context.** Delete or clearly mark obsolete docs. A document that is wrong but findable is a trap for every future session, human or agent.

## Walkthrough (an example; agent output varies)

Priya fixes "the balances report shows `-1.95` for someone who owes 5 cents" three ways.

**Run A, no context.** She pastes the sentence. The agent searches, finds `report.py` first, and special-cases negatives there. Tests pass. But the shared function `cents_to_dollars` is still wrong for any other caller. *Fixed the symptom.*

**Run B, everything.** She attaches `src/`, `tests/` and `docs/`. The agent reads `OLD_DESIGN.md`, which says "do not change `cents_to_dollars`; format negatives in the caller". It follows that, then notices a test still fails and adds a second fix. Two files changed; the first run failed. *The stale doc steered it wrong.*

**Run C, focused.** She gives the failing output, `report.py`, `cli.py` and one line about cents and minus signs. Four steps later: a six-line fix to `cents_to_dollars`. One file, tests green.

Her notes: the third run was not smarter, it was *briefed*. She also marks `OLD_DESIGN.md` obsolete, so it can't mislead again, and writes a hand-off note ("fixed `cents_to_dollars`; floor division gotcha; check other callers") for the next session.

## In your tool

How you attach context varies by tool and changes often. **Not checked against current docs for this lesson**; look for these in your editor:

| What you want | What to look for |
|---|---|
| point the agent at a file | an "@" file mention, an "add to chat" action, or just naming the path in the prompt |
| see what is in the window | a context or token meter |
| start fresh | "new chat" / "new session", or restarting the tool |
| shrink a long session | a summarise or compact command (convenient, but a hand-off note you wrote is more reliable) |

The portable method works everywhere: name the files in your prompt, paste the exact error, keep a `HANDOFF.md`.

## Common mistakes

1. **Pasting the whole repo "to be safe".** Less is often more.
2. **Leaving stale docs around** where agents (and people) will read them as truth.
3. **Describing the error instead of pasting it.** The exact output is better.
4. **Pasting copies** instead of pointing to files.
5. **Continuing a confused session** instead of starting fresh with a better briefing.
6. **No hand-off.** The next session re-discovers everything, or repeats the same mistake.
7. **Judging by one run.** Three runs is a demonstration, not a measurement (M06-08).

<details>
<summary>Optional deep dive: can the agent find the context itself?</summary>

Often yes. A good agent can search the repo, and for some tasks "no context" works fine. But searching costs steps and can land on the wrong thing first (Run A). Giving the *starting point* (the failing test, the file names) keeps its search short, and saves its attention for the actual problem. As projects grow, good structure and a good `AGENTS.md` do part of this job for you.
</details>

## Summary and key takeaways

- The **context window is a budget**: spend it on what this task needs.
- Give: the **failing output**, the **few relevant files**, an **example**, the **one rule** it can't guess, and **pointers**.
- **Point to the source of truth** instead of pasting copies.
- Too much context **distracts**; stale or conflicting context **misleads**. Wrong context is worse than none.
- **Start fresh** sessions; carry state in a short **hand-off note**.
- Keep the repo's docs honest: obsolete docs are a trap.

## Further reading

- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (context as the main constraint)
- Simon Willison, [How coding agents work](https://simonwillison.net/guides/agentic-engineering-patterns/how-coding-agents-work/)
- AI Odyssey, [M19 Agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)) (how the loop uses the window)

## Navigation

Previous: [M05-03 Repo instruction files](../03-repo-instruction-files/README.md) · Module: [M05](../README.md) · Next: [M05-05 Plan before you build](../05-plan-before-you-build/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M05](../../study/interview/m05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# M07-03 Shared state: plan files, progress logs and clean hand-offs

| | |
|---|---|
| **Objectives** | explain why agents need written shared state; design a plan file and a progress log; write a hand-off a fresh session can pick up; keep shared files short and current; treat the repository as the source of truth |
| **Prerequisites** | [M07-01](../01-when-one-agent-isnt-enough/README.md), [M05-04](../../m05-spec-context/04-context-engineering/README.md), [M05-05](../../m05-spec-context/05-plan-before-you-build/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git, pytest, your agentic editor |

## Why it matters

An agent session has no memory beyond its context window. When the window fills, or you start a new session, or a different agent takes over, everything not written down is gone. Work that spans sessions (M07-01's "sequential" shape) or agents (M07-02's workers) needs **shared state**: a small, honest record of the plan, what is done, what was decided and what comes next.

## Intuition

A relay race passes a baton; a hospital shift change passes a handover sheet. Nobody expects the next person to remember the last shift. The sheet is short, specific and written for someone who knows nothing about the day.

### The picture

What must survive a session lives in files that everybody can read.

```mermaid
flowchart LR
  A["Agent, session 1"] -->|"writes"| P["PLAN.md: one owner"]
  A -->|"appends"| L["PROGRESS.md: log"]
  P --> B["Agent, session 2"]
  L --> B
  G["Git: the truth about the code"] --> B
  B -->|"appends"| L
```

## Concepts

**Three places state can live.**
1. **The code and the tests**: what actually exists and works. This is the **source of truth**; notes can lag, code cannot.
2. **A plan file** (`PLAN.md`): the goal, the tasks with their status, the decisions made, and the rules every session follows.
3. **A progress log** (`PROGRESS.md`): one short entry per session: what was done, the current state and how you know, decisions, the exact next step, and traps.
Git history is the fourth, passive one: commit messages naming the task make "what changed and why" easy to find.

**The plan file** is for things that stay true across sessions: the goal, the ordered tasks (`- [ ] S2: ...`), decisions (`D1: unknown is "other", because ...`), and **session rules**: *first read the plan and the log and run the tests; do only the next task; last, update the files and commit with the task id.* Putting the rules in the file means you give each session the same short prompt.

**The progress log** is for what changed. A good entry:
- **Did**: what, in terms of files and behaviour.
- **State**: what works now, and **how you know** (a test run).
- **Decisions**: anything decided (and copy it into the plan's decisions).
- **Next**: the task id and the **first concrete step**.
- **Watch out**: a trap or loose end.

**Keep it short and current.** Every session pays the context cost of reading these files. Cut narrative; keep facts a fresh reader needs. A stale or wrong note is worse than none, because the agent believes it.

**Code outranks notes.** At the start of a session, run the tests and compare with the notes. If they disagree, trust the tests, fix the notes first, and say so in the entry.

**You own the notes.** The agent writes entries, but you review them like code. They are your memory, and the cheapest place to fix a recurring problem.

**Parallel agents and shared files.** If two agents append to one log, they will conflict (M07-05). Prefer one file per task or branch, merged later.

## Walkthrough (an example; agent output varies)

Mateo splits a feature into three tasks and writes `PLAN.md` with the three tasks, one decision (unknown expenses are "other"), and rules: read both files first, do the next task only, update and commit last. Each session gets the same prompt: *"Read PLAN.md and PROGRESS.md and follow the rules. Do the next unticked task."*

Session 1 does S1 and writes its entry, ending with "Next: S2: add `--category` to `list`". Session 2 starts cold, reads the files, runs the tests, does S2. But Mateo notices session 3's agent hesitating over how ties are sorted: the plan never said. He adds a line to the plan, and session 3 finishes. The notes got better each time, and the code is done, with a commit per task.

## In your tool

Plain Markdown files work in any tool, which is why this lesson uses them. Some tools also keep their own memory or summaries between sessions, or let you save "memory" notes; those are convenient but are not under your control or review the way a file in git is, so treat them as a supplement. **Checked on 2026-12-23:** nothing tool-specific was needed. Cursor was not checked. Instruction files (`AGENTS.md` and friends, M05-03) are the natural place to say "read `PLAN.md` and `PROGRESS.md` first".

## Common mistakes

1. **No written state**, relying on the session "remembering".
2. **Notes that are too long**, so they cost context and rot.
3. **Vague hand-offs** ("continue the work").
4. **Trusting stale notes** over the tests.
5. **Letting the agent write notes you never read.**
6. **Decisions living only in a chat**, not in the plan.
7. **One log file for parallel agents.**

<details>
<summary>Optional deep dive: notes versus context compaction</summary>

Many tools summarise ("compact") a long session automatically. That helps one long session, but the summary is written by the model, not reviewed by you, and it does not survive into a new session or a different agent. Written plan and progress files are the durable, reviewable version of the same idea. Use both, and trust the files.
</details>

## Summary and key takeaways

- A session remembers nothing; **write down** what must carry over.
- **Plan file**: goal, tasks and status, decisions, session rules. **Progress log**: Did, State, Decisions, Next, Watch out.
- Hand-offs name the **next task** and its **first step**.
- **Code and tests are the truth**; fix stale notes first.
- Keep notes **short**; you review them like code.

## Further reading

- Simon Willison, [How coding agents work](https://simonwillison.net/guides/agentic-engineering-patterns/how-coding-agents-work/) (context and what carries over)
- AI Odyssey, agent memory background: [05-llms-ai/19-agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops))

## Navigation

Previous: [M07-02 Sub-agents and leader/worker patterns](../02-sub-agents-and-leader-worker/README.md) · Module: [M07](../README.md) · Next: [M07-04 Tools and MCP in practice](../04-tools-and-mcp-in-practice/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M07](../../study/interview/m07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

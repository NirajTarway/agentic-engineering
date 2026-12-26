# M07-01 When one agent isn't enough (and when it is)

| | |
|---|---|
| **Objectives** | recognise when a task should be split; name the costs of using more than one agent (the orchestration tax); choose between one agent, sequential sessions and parallel agents; state an honest limit on how many agents you can supervise |
| **Prerequisites** | [M06-06](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md), [M06-07](../../m06-harnesses-loops/07-reviewing-agent-work/README.md) |
| **Time** | about 60 to 90 minutes |
| **Tools** | Python 3.11+ (for the calculator and checker); no agent needed |

## Why it matters

After M06 you can get reliable work from one agent. The next temptation is more: three agents, five agents, "a team". Sometimes that is right. Often it is slower, costlier and harder to review than one agent doing the job. This lesson is about deciding on purpose. Addy Osmani calls the hidden cost the **orchestration tax**: briefing, coordinating, merging and reviewing all take time of their own, and your attention does not grow just because the agents multiply.

## Intuition

A kitchen with one cook and a clear recipe is fast. Add a second cook to the same pan and they collide. Two cooks on separate dishes help, but only if the dishes are big enough to be worth explaining, and only if someone tastes everything before it goes out. The head chef's palate is the limit, not the number of stoves.

### The picture

Start with one agent. Each step to the right has to pay for itself.

```mermaid
flowchart TD
  A{"Does the task fit one focused session?"} -->|yes| S["Single agent"]
  A -->|no| B{"Are the parts independent, in different files?"}
  B -->|no| Q["Sequential: one after another, with hand-off notes"]
  B -->|yes| C{"Is each part long enough to pay for briefing, merging and review?"}
  C -->|no| Q
  C -->|yes| D{"Can you review them all with care?"}
  D -->|no| Q
  D -->|yes| P["Parallel agents"]
```

## Concepts

**Three shapes of work.**
- **Single**: one agent, one session. The default.
- **Sequential**: several sessions of an agent, **one after another**, each starting fresh and passing notes (a plan file, a progress log: M07-03). Use it when the whole is too big for one context, or when phases differ (research, then build, then review).
- **Parallel**: several agents **at the same time**, each on its own branch (M07-05). Use it when parts are independent.

**Signs a task needs splitting.**
1. It does not fit in one context: the agent starts forgetting early decisions.
2. It has independent parts that touch different files and share no decisions.
3. It needs different skills or stances: researching, implementing, reviewing (a reviewer who did not write the code reads it more freshly).

**Signs it does not.** It is small; its parts are tightly coupled (the same lines, the same decisions); you cannot yet describe the pieces. Coupled work run in parallel means merge conflicts and contradictory choices.

**The orchestration tax.** Each extra agent costs you: writing its **brief**, **reviewing** its result, **merging** its branch into everyone else's, and switching context. The lab's calculator models it with three numbers (briefing, merging and reviewing minutes) and finds the **break-even**: the task length above which parallel beats doing it alone. With the defaults, two agents break even only above 131 minutes of work. Below that, parallel is slower, even though the agents run at the same time.

**The supervision limit.** Agents multiply output, but every result needs your review (M06-07), and your attention is fixed. Most people can supervise two or three agents on unfamiliar work, fewer when the code is critical. Find **your** number by trying and timing it, not by wishing.

**A decision guide.**
1. Can one agent do it in one session? Do that.
2. Too big for one context but steps depend on each other? **Sequential**, with notes.
3. Independent parts, each long enough to repay the tax? **Parallel**, on separate branches.
4. Same lines of code? Never in parallel.

## Walkthrough (an example; agent output varies)

Kofi has five jobs. A typo fix: he just asks one agent. Two independent features of an hour each: tempting to run in parallel, but he runs the calculator and sees the tax would eat the gain, so one agent does both, one after the other. A 6-hour refactor with dependent steps: sequential sessions, with a plan file. A research-then-build task: research in one session, build in a fresh one using the recommendation. Two options that edit the same 30 lines: sequential, because parallel would guarantee a conflict.

Of five jobs, none ends up parallel. That is not a failure of ambition; it is the result of pricing the options. Next month, with a 5-hour migration made of ten independent modules, parallel will win, and he will know why.

## In your tool

The decision is tool-neutral. Tools differ in how they run several agents (built-in sub-agents, background agents, several windows or terminals); later lessons cover them, and say plainly where the pattern needs manual steps. **Checked on 2026-12-23:** nothing tool-specific was needed here. Cursor was not checked.

## Common mistakes

1. **Parallel by default**, because it feels productive.
2. **Splitting coupled work** (the same lines or decisions).
3. **Ignoring review time**: the agents finish, you become the bottleneck.
4. **Briefs that are too vague**, so results disagree.
5. **Pretending your attention scales.**
6. **Never measuring**: your own numbers beat any rule.
7. **Mistaking "too big for one context" for "needs parallel"**: it needs sequential, with notes.

<details>
<summary>Optional deep dive: why a reviewer agent is a different kind of split</summary>

Splitting by *role* (write, then review) is cheap and often worthwhile because the reviewer starts with a fresh context and a different question. It does not replace your review (M06-07), but it can catch things the writer was blind to. M07-02 covers it.
</details>

## Summary and key takeaways

- **Single** is the default; **sequential** for big or phased work; **parallel** only for independent, long-enough parts.
- The **orchestration tax** is real: briefing, merging, reviewing, context switching.
- **Break-even** tells you when parallel pays; below it, one agent wins.
- Your **review attention** limits how many agents you can use.
- Never run two agents on the same lines at the same time.

## Further reading

- Addy Osmani on orchestrating several coding agents and the cost of coordination (the exact article link was not verified for this lesson; search for his writing on agentic engineering)
- AI Odyssey, multi-agent systems background: [05-llms-ai/19-agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops))

## Navigation

Previous: [M06-08 Evaluating your agent setup](../../m06-harnesses-loops/08-evaluating-your-agent-setup/README.md) · Module: [M07](../README.md) · Next: [M07-02 Sub-agents and leader/worker patterns](../02-sub-agents-and-leader-worker/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M07](../../study/interview/m07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# Kit: M09 Practice and Case Studies

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M09](../../m09-practice/README.md) · **Slides:** [m09-practice.md](../slides/m09-practice.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- read a real project's history and say only what the evidence shows
- build a small service from spec to a tagged release
- change a messy codebase with pinned behaviour and a small diff
- reproduce, isolate, fix and prove a production bug

## Before the session (your preparation)

- Check that learners can reach the public AI Odyssey repository, or use the evidence folder copied into the lab.
- M09-04 uses `git bisect`: rehearse it once.
- Remind the group that 'not shown' is a correct answer in M09-01.

## Session plan

### Session A: case study and greenfield (M09-01, M09-02) (about 110 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: which practice goes first under pressure | learners |
| 15 | Talk: what a history shows and does not | facilitator |
| 70 | Labs: M09-01 and the start of M09-02 | learners |
| 15 | Debrief | learners |

### Session B: brownfield (M09-03) (about 110 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: a codebase nobody understands | learners |
| 15 | Talk: map, pin, change small, prove | facilitator |
| 70 | Lab: M09-03 | learners |
| 15 | Debrief | learners |

### Session C: incidents (M09-04) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: one cent short | learners |
| 15 | Talk: reproduce, isolate, fix, prove; blameless reports | facilitator |
| 60 | Lab: M09-04 | learners |
| 15 | Debrief | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M09-01 Case study: how AI Odyssey was built with an agent

[Lesson](../../m09-practice/01-case-study-ai-odyssey/README.md)

- **The one idea to land:** A history shows only what it shows.
- **What to say:** Say 'not shown' when it is not.
- **What to demonstrate:** Trace one lesson from request to commit.
- **Where learners usually get stuck:** Inventing internal details.
- **What a good answer looks like:** A trace with 'not shown' where the evidence ends.

### M09-02 Greenfield: a small service

[Lesson](../../m09-practice/02-greenfield-service/README.md)

- **The one idea to land:** Contract, spec, instructions, tasks, tests first, implement, review, CI, release.
- **What to say:** You own the artifacts; the agent implements.
- **What to demonstrate:** Run the service and call it with `curl`.
- **Where learners usually get stuck:** Skipping the spec because the contract exists.
- **What a good answer looks like:** A tagged release with notes in the tagged commit.

### M09-03 Brownfield: a change in an unfamiliar codebase

[Lesson](../../m09-practice/03-brownfield-change/README.md)

- **The one idea to land:** Map, pin, change small, prove.
- **What to say:** Pin oddities; do not fix them uninvited.
- **What to demonstrate:** Write one characterisation test that passes on the original.
- **Where learners usually get stuck:** 'Cleaning up' behaviour that users rely on.
- **What a good answer looks like:** A small diff and tests that passed before and after.

### M09-04 Debugging and incidents with an agent

[Lesson](../../m09-practice/04-debugging-and-incidents/README.md)

- **The one idea to land:** Reproduce, isolate, fix, prove.
- **What to say:** Beware shotgun fixes.
- **What to demonstrate:** Run `git bisect` on the lab history.
- **Where learners usually get stuck:** Fixing before reproducing.
- **What a good answer looks like:** A failing test first and a blameless report with prevention actions.

## Discussion questions

1. **What did the history of a real project not show?**
   *Listen for:* internal conversations, decisions, prompts

2. **Which artifact would you write first on a new service?**
   *Listen for:* contract and spec

3. **What would you pin before touching old code?**
   *Listen for:* outputs users rely on

4. **How do you know a fix did not just hide the bug?**
   *Listen for:* a failing test before and a wider probe after

## Live-demo script

Goal: show reproduce-then-fix. About 10 minutes.

1. Read the bug report; ask the group what a failing test would look like.
2. Write that test and run it: red.
3. Run `git bisect` between a good and a bad commit and read the culprit.
4. Ask the agent for a hypothesis; check it with one command.
5. Fix, rerun, then run a wider probe.

**When the demo goes wrong, use it:** If bisect surprises you, narrate it: that is what a real incident feels like. Use the surprise to restate: hypothesis first, evidence second.

## Checkpoint

Each learner has an evidence-based trace, a tagged service release, a pinned and changed legacy module, and an incident report.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M09-01 | 3/10 | 10/10 |
| M09-02 | 1/21 | 21/21 |
| M09-03 | 2/12 | 12/12 |
| M09-04 | 1/16 | 16/16 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

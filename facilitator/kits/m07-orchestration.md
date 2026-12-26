# Kit: M07 Orchestration

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M07](../../m07-orchestration/README.md) · **Slides:** [m07-orchestration.md](../slides/m07-orchestration.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- choose single, sequential or parallel for a set of jobs and price the plan
- write briefs for workers and judge what they return
- carry state between sessions with a plan file and a progress log
- connect a read-only tool after auditing it
- run agents in separate worktrees and check the merged logic
- run an agent unattended with safe defaults
- place human approval where a wrong go is costly
- turn these patterns into a small workflow program

## Before the session (your preparation)

- Have `git` 2.5 or newer for worktrees.
- Decide whether each learner's tool has sub-agents; the lab works with separate sessions if not.
- MCP support differs by tool and changes quickly: check your tool's current documentation the day before.
- M07-08 installs LangGraph: have everybody run its `pip install` before the session.
- Do not run any real release or publish; M07-07 is a dry run.

## Session plan

### Session A: when and how to split (M07-01 to M07-03) (about 105 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: five jobs, three agents | learners |
| 15 | Talk: orchestration tax, leader/worker, shared state | facilitator |
| 10 | Demo: write a four-line brief and hand it to a fresh session | facilitator then learners |
| 55 | Labs: M07-01, M07-02, M07-03 | learners |
| 15 | Debrief | learners |

### Session B: tools and parallel work (M07-04, M07-05) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: what can this tool do? | learners |
| 15 | Talk: MCP audit, worktrees, conflicts | facilitator |
| 10 | Demo: create two worktrees and a conflict | facilitator |
| 50 | Labs: M07-04, M07-05 | learners |
| 15 | Debrief | learners |

### Session C: automation and approval (M07-06, M07-07) (about 95 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: an agent at 3 a.m. | learners |
| 15 | Talk: unattended defaults, checkpoints, fatigue | facilitator |
| 10 | Demo: the dry-run release stopping at an approval | facilitator |
| 45 | Labs: M07-06, M07-07 | learners |
| 15 | Debrief | learners |

### Session D: your own workflow (M07-08) (about 110 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: which job comes back every week? | learners |
| 10 | Talk: job card, judge, approval for one version | facilitator |
| 10 | Demo: stop the program during the pause, start it again, approve | facilitator |
| 65 | Lab: M07-08 (decide `WORKFLOW.md` first) | learners |
| 15 | Debrief: who would *not* build one, and why? | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M07-01 When one agent isn't enough

[Lesson](../../m07-orchestration/01-when-one-agent-isnt-enough/README.md)

- **The one idea to land:** Single is the default; parallel pays only above break-even.
- **What to say:** Your review attention is the limit.
- **What to demonstrate:** Use the lab's calculator on one learner's job list.
- **Where learners usually get stuck:** Optimistic estimates that leave out merging and review.
- **What a good answer looks like:** A plan that shows the tax and a justified choice.

### M07-02 Sub-agents and leader/worker

[Lesson](../../m07-orchestration/02-sub-agents-and-leader-worker/README.md)

- **The one idea to land:** Short briefs (Goal, Inputs, Done when, Return); tests from the spec alone.
- **What to say:** When a worker is wrong, fix the brief or the spec.
- **What to demonstrate:** Hand one brief to a fresh session and read the return.
- **Where learners usually get stuck:** Briefs that are long or leave out Done when.
- **What a good answer looks like:** A brief a stranger could execute without asking.

### M07-03 Shared state

[Lesson](../../m07-orchestration/03-shared-state/README.md)

- **The one idea to land:** What must carry over has to be written down.
- **What to say:** Code and tests are the truth; fix stale notes first.
- **What to demonstrate:** Start a fresh session with only PLAN.md and PROGRESS.md.
- **Where learners usually get stuck:** Notes that are long or out of date.
- **What a good answer looks like:** A progress entry that names the next task and its first step.

### M07-04 Tools and MCP in practice

[Lesson](../../m07-orchestration/04-tools-and-mcp-in-practice/README.md)

- **The one idea to land:** Each tool widens power and risk; audit first, read-only first.
- **What to say:** Tool results are untrusted input.
- **What to demonstrate:** Read the server's tool list aloud before connecting.
- **Where learners usually get stuck:** Connecting without reading; assuming all editors behave alike.
- **What a good answer looks like:** An audit note and tests from real values.

### M07-05 Parallel agents: worktrees

[Lesson](../../m07-orchestration/05-parallel-agents-worktrees/README.md)

- **The one idea to land:** One branch and one worktree per agent; test the combination.
- **What to say:** A clean merge is not a correct merge.
- **What to demonstrate:** Create a conflict and resolve it by reading both sides.
- **Where learners usually get stuck:** Resolving by picking a side without checking the logic.
- **What a good answer looks like:** The integration test passes on the merged result.

### M07-06 Agents in automation

[Lesson](../../m07-orchestration/06-agents-in-automation/README.md)

- **The one idea to land:** Unattended means read-only, bounded and loud on failure.
- **What to say:** An AI review is a second opinion: do your own first.
- **What to demonstrate:** Run the review script with a size limit and a timeout.
- **Where learners usually get stuck:** Broad permissions; silent failure; cost surprises.
- **What a good answer looks like:** A script with safe defaults and a loud failure path.

### M07-07 Human approval checkpoints

[Lesson](../../m07-orchestration/07-human-approval-checkpoints/README.md)

- **The one idea to land:** Put a person where a wrong go is costly or irreversible; ask rarely.
- **What to say:** Approvers are people or roles, not the agent.
- **What to demonstrate:** Dry-run the release and read the approval record.
- **Where learners usually get stuck:** Too many checkpoints (fatigue) or none.
- **What a good answer looks like:** A policy that names who, when and what evidence, with denials recorded.

### M07-08 Your own agent workflow in LangGraph

[Lesson](../../m07-orchestration/08-your-own-agent-workflow/README.md)

- **The one idea to land:** Rules in a prompt are requests; rules in a program are rules.
- **What to say:** The coder proposes, the tests judge, a person approves.
- **What to demonstrate:** Exercise 3: an empty `pytest.py` makes a forbid-list approve broken code.
- **Where learners usually get stuck:** Writing above `interrupt()`, and facts kept in variables.
- **What a good answer looks like:** A run that waits, survives a restart and logs who said yes.

## Discussion questions

1. **What did parallel cost you that a single run would not have?**
   *Listen for:* briefing, merging, conflicts, review

2. **What carried over between your sessions, and what was lost?**
   *Listen for:* decisions, the next step

3. **What would you refuse to connect, and why?**
   *Listen for:* write access, broad reach

4. **Where would a checkpoint have caught your last mistake?**
   *Listen for:* a specific step and the evidence shown

5. **When is 'one agent, sequential' the right answer?**
   *Listen for:* most of the time

## Live-demo script

Goal: show that a clean merge can be wrong. About 10 minutes.

1. Create two worktrees from the same commit.
2. In each, make a change that touches a shared helper in different ways.
3. Merge: git reports no conflict (or a trivial one).
4. Run the integration test: it fails.
5. Say: 'textual merging cannot see logic'; fix and re-run.

**When the demo goes wrong, use it:** If the merge conflicts instead, use the conflict: read both sides aloud and decide together, then run the tests.

## Checkpoint

Each learner has a plan for five jobs, three briefs and judgements, a three-session feature using only notes, an audited tool, two merged worktrees, an unattended review script, a checkpoint policy with a dry run, and a small workflow of their own.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M07-01 | 1/16 | 16/16 |
| M07-02 | 1/23 | 23/23 |
| M07-03 | 2/17 | 17/17 |
| M07-04 | 6/17 | 17/17 |
| M07-05 | 0/6 | 6/6 |
| M07-06 | 1/18 | 18/18 |
| M07-07 | 0/22 | 22/22 |
| M07-08 | 0/16 | 16/16 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

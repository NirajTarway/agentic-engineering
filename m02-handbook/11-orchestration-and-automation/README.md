# Chapter 11: Orchestration and automation

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M07-01 When one agent isn't enough](../../m07-orchestration/01-when-one-agent-isnt-enough/README.md), [M07-02 Sub-agents and leader/worker](../../m07-orchestration/02-sub-agents-and-leader-worker/README.md), [M07-03 Shared state](../../m07-orchestration/03-shared-state/README.md), [M07-04 Tools and MCP in practice](../../m07-orchestration/04-tools-and-mcp-in-practice/README.md), [M07-05 Parallel agents and worktrees](../../m07-orchestration/05-parallel-agents-worktrees/README.md), [M07-06 Agents in automation](../../m07-orchestration/06-agents-in-automation/README.md), [M07-07 Human approval checkpoints](../../m07-orchestration/07-human-approval-checkpoints/README.md), [M07-08 Your own agent workflow](../../m07-orchestration/08-your-own-agent-workflow/README.md) |
| **Reading time** | about 15 minutes |

## What it is
**Orchestration** is arranging more than one agent, or an agent plus other tools, to do a job. **Single** is the default; **sequential** (phases, hand-offs) suits big work; **parallel** suits independent parts that are long enough to be worth the overhead. The **orchestration tax** is the real cost: briefing, merging, reviewing, context switching. In a **leader/worker** pattern the leader plans and integrates and workers do narrow tasks with narrow context, each with a short brief (Goal, Inputs, Done when, Return). **Shared state** (a plan file and a progress log) carries what must survive between sessions. **MCP** (Model Context Protocol) lets an agent call tools served by small programs, and each tool widens both power and risk. **Parallel agents** each work in their own **git worktree** on their own branch. **Automation** runs an agent headless, in CI or on a pull request; unattended means read-only, narrow permissions, bounded and loud on failure. **Human approval checkpoints** put a person at the points where a wrong "go" is costly or irreversible. A job that returns often can become a **workflow**: a program that keeps the state, limits the attempts and waits for the approval.

### The picture

Start with one agent. Every step to the right must pay for its overhead.

```mermaid
flowchart LR
  Q{"Independent parts, each long enough?"} -->|no| O["One agent"]
  Q -->|yes| L["Leader writes briefs"]
  L --> A["Worker A"]
  L --> B["Worker B"]
  A --> M["Merge and review: the tax"]
  B --> M
```

## Why it is needed now
One agent can already produce more than you can review. Running several seems like free multiplication, and tools make it easy. But your review attention is the limit, and agents that edit the same lines at the same time produce conflicts that merge cleanly and are still wrong.

## Why it matters
Parallelism that is not worth its overhead is slower and riskier than one agent. Shared state that goes stale misleads the next session. A tool that can write, connected without an audit, is an unreviewed contractor. An unattended agent with broad permissions is an incident waiting for a trigger. And an approval step that fires too often becomes a click-through.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Priya has three independent chores: a docs rewrite, a CLI flag and a data export. She estimates: briefing and review for three agents costs about as much as doing the smallest chore herself, so she runs two in parallel (the flag and the export, in separate worktrees, touching different files) and does the docs sequentially. Both branches edit one shared helper; the merge conflicts, she reads both sides, resolves, and then runs the integration tests: a clean merge had broken a call. Her progress log records what each session did and the next first step. For the nightly review of pull requests she uses a headless run: read-only, ten-minute timeout, comments only. The release script stops for her approval before tagging. *The decisions she owns:* what runs in parallel, the merge resolution and the approvals.

## Common misconceptions

- **"More agents means more speed."** Only for independent work big enough to repay the orchestration tax, and only as many as you can review.
- **"A merge without conflicts is a correct merge."** Textual merging cannot see logic. Run the integration tests on the combination.
- **"An agent in CI can fix things by itself."** Prefer comments and pull requests over direct changes, with read-only defaults and human approval for anything irreversible.

## Where to practise

- [M07-01 When one agent isn't enough](../../m07-orchestration/01-when-one-agent-isnt-enough/README.md): decide single, sequential or parallel for five jobs and price the plan
- [M07-02 Sub-agents and leader/worker](../../m07-orchestration/02-sub-agents-and-leader-worker/README.md): write three briefs as a leader and judge the results
- [M07-03 Shared state](../../m07-orchestration/03-shared-state/README.md): build a feature across three fresh sessions using only a plan file and progress log
- [M07-04 Tools and MCP in practice](../../m07-orchestration/04-tools-and-mcp-in-practice/README.md): connect a read-only tool, audit it first, and turn real data into tests
- [M07-05 Parallel agents and worktrees](../../m07-orchestration/05-parallel-agents-worktrees/README.md): run two agents in worktrees, resolve a conflict, check the logic
- [M07-06 Agents in automation](../../m07-orchestration/06-agents-in-automation/README.md): write an unattended review script with safe defaults
- [M07-07 Human approval checkpoints](../../m07-orchestration/07-human-approval-checkpoints/README.md): write a checkpoint policy and dry-run a release
- [M07-08 Your own agent workflow in LangGraph](../../m07-orchestration/08-your-own-agent-workflow/README.md): turn proposer, tests and approval into a program that survives a restart

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **When is running agents in parallel worth it?**
   *Model answer:* When the parts are independent (different files), each is big enough that the work outweighs the briefing and merging overhead, and you can still review everything. Below the break-even, one agent is faster.

2. **What carries state between agent sessions?**
   *Model answer:* What you write down: a plan file (goal, tasks and status, decisions) and a progress log (what was done, current state, next step). The code and tests remain the truth; fix stale notes first.

3. **What should an unattended agent be allowed to do?**
   *Model answer:* As little as possible: read-only by default, narrow permissions, secrets in a store, a time and size limit, input treated as data, loud failure, and output as comments or pull requests for a human to approve.

## Further reading

- [M07-01 When one agent isn't enough](../../m07-orchestration/01-when-one-agent-isnt-enough/README.md) for the break-even arithmetic
- [Model Context Protocol](https://modelcontextprotocol.io/) (the specification and docs; the protocol changes quickly, so check the current version)
- Git documentation, [git-worktree](https://git-scm.com/docs/git-worktree)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 10](../10-loops-review-and-evaluation/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 12](../12-risk/README.md)

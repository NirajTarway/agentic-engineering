# M07-02 Sub-agents and leader/worker patterns

| | |
|---|---|
| **Objectives** | describe the leader/worker pattern; write a delegation brief with goal, inputs, done-when and return; give workers narrow context; use a reviewer agent as a second opinion without letting it replace your review |
| **Prerequisites** | [M07-01](../01-when-one-agent-isnt-enough/README.md), [M05-01](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md), [M06-07](../../m06-harnesses-loops/07-reviewing-agent-work/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git, pytest, your agentic editor |

## Why it matters

When you split work (M07-01), the split only helps if each piece can be done **without** the rest of the conversation in the worker's head. That is what a good brief is: a small package that says what to do, with what, and how you will know. Sub-agents are the machinery; the brief is the engineering.

## Intuition

A site manager hands a plumber a drawing, a room number and a deadline. They do not recite the history of the building. And the electrician who will inspect the plumber's work is not the plumber.

### The picture

Leader and workers. The tester sees the spec and not the code.

```mermaid
flowchart LR
  Y["You: goal and spec"] --> L["Leader: plans, writes briefs, integrates"]
  L -->|"brief: spec and files"| C["Coder"]
  L -->|"brief: spec only"| T["Tester"]
  C -->|diff| L
  T -->|tests| L
  L -->|"diff and spec"| R["Reviewer"]
  R -->|"second opinion"| Y2["You: verdict"]
  L --> Y2
```

## Concepts

**Leader and workers.** The **leader** (you, or an agent acting for you) plans, delegates and integrates. **Workers** do narrow tasks and return results. Workers do not share memory with each other unless you give them a place to (M07-03).

**Narrow context.** A worker should get only what it needs: the spec, the few files it reads, the rules that apply. Less context is cheaper, faster and distracts less. It also lets you control **independence**: a test-writing worker that never sees the implementation produces tests that are real evidence.

**A good brief** has four parts:
1. **Goal**: one sentence, what to produce.
2. **Inputs**: exactly what it may read (files, the spec), and what it must not.
3. **Done when**: checkable conditions (tests pass, every rule in the spec holds).
4. **Return**: what it hands back and in what shape (paths, findings with severity).
Keep it short. If a brief needs a page, the task is probably too big for one worker.

**Roles that pair well.**
- **Coder**: from the spec; does not touch the tests.
- **Tester**: from the spec only; has not seen the code.
- **Reviewer**: reads spec, code and tests, **changes nothing**, returns findings.
Each role has a different question, which is the point of splitting by role (M07-01).

**A reviewer agent is a second opinion, not the verdict.** It looks only at what you gave it, can miss what the spec omits, and can be wrong. You still do your own review (M06-07). Compare the two: the differences teach you where each is weak.

**Fix the brief, not the output.** When a worker misreads, the cause is usually in the brief or the spec. Editing the output by hand hides the cause, and the next run repeats it. Change the brief and run again.

**Restrict by tools, not by hope.** To make a worker read-only, give it read-only tools; an instruction alone does not enforce a boundary (see "In your tool").

## Walkthrough (an example; agent output varies)

Ayesha writes a spec for a text report. Her brief to the code worker: goal, inputs (spec, two source files), done-when (every rule holds, existing tests pass, no test edits), return (file path, ambiguities). Her brief to the test worker gives only the spec. The tests come back with six cases; they pass on the code. She runs a reviewer with the spec, code and tests. It reports one low finding.

Then her own check: she tries a tie in sums, and an empty list. All fine. But reading the briefs again she notices the code worker was never told how ties for "biggest" work, and got it right only because the spec said so clearly. She adds the tie rule to the brief's done-when for next time. The verdict: approve.

## In your tool

Checked on **2026-12-23**, partly, against the official pages (one page was only partly readable):

- **Claude Code** ([sub-agents](https://code.claude.com/docs/en/sub-agents)): a sub-agent is a Markdown file with YAML frontmatter in `.claude/agents/` (project) or `~/.claude/agents/` (all projects); the body is its system prompt; `name` and `description` are required; `tools` limits what it may use; other fields exist (for example `model`, `permissionMode`, `maxTurns`, `isolation`). Claude can delegate on its own from the `description`, or you can ask for one by name. Whether and how deeply sub-agents may start sub-agents was only seen in a summary of the page: **check the current docs**.
- **VS Code (GitHub Copilot)** ([subagents](https://code.visualstudio.com/docs/copilot/agents/subagents)): a sub-agent performs a focused task in its own context and returns a result to the main agent; a custom agent can be saved as `.github/agents/<name>.agent.md` with frontmatter such as `name`, `description` and `tools`; you ask in chat to use a subagent (or name one). The page notes that instructions alone do not enforce a read-only boundary: restrict the tools. Nested sub-agents: not confirmed for the main harness; check the docs.
- **Cursor:** **not checked**. If your tool has no sub-agents, start **separate fresh sessions** with only the brief: the pattern works the same, with manual copying.

Both features change quickly. Read the current pages before relying on any detail.

## Common mistakes

1. **Vague briefs** ("make it good").
2. **Giving the tester the code.**
3. **Giving workers everything**, then wondering why they wander.
4. **Letting the reviewer be the author.**
5. **Trusting "no findings".**
6. **Fixing the output by hand** and leaving the brief unchanged.
7. **A leader that does the workers' jobs** because delegating felt slow.

<details>
<summary>Optional deep dive: when the leader is an agent</summary>

A leader agent can write briefs and launch workers for you, which saves typing but adds a layer: its briefs may drop detail, and you now review briefs as well as results. Start by writing the briefs yourself until you know what a good one looks like; then let an agent draft them and review its drafts.
</details>

## Summary and key takeaways

- **Leader** plans and integrates; **workers** do narrow tasks with narrow context.
- A **brief**: Goal, Inputs, Done when, Return. Short.
- **Tests from the spec only**, by a worker that has not seen the code.
- A **reviewer agent** gives a second opinion; you still decide.
- When a worker is wrong, **fix the brief or the spec**.

## Further reading

- Claude Code docs: [Sub-agents](https://code.claude.com/docs/en/sub-agents)
- VS Code docs: [Subagents](https://code.visualstudio.com/docs/copilot/agents/subagents)
- AI Odyssey, multi-agent systems background: [05-llms-ai/19-agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops))

## Navigation

Previous: [M07-01 When one agent isn't enough](../01-when-one-agent-isnt-enough/README.md) · Module: [M07](../README.md) · Next: [M07-03 Shared state](../03-shared-state/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M07](../../study/interview/m07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

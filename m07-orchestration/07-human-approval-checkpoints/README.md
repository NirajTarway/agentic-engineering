# M07-07 Human approval checkpoints: where to put a person in the loop

| | |
|---|---|
| **Objectives** | match checkpoints to stakes (plan approval, before destructive commands, before dependency changes, before merge, before release); explain approval fatigue and how to avoid it; record approvals so they can be traced later |
| **Prerequisites** | [M06-04](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md), [M07-05](../05-parallel-agents-worktrees/README.md), [M07-06](../06-agents-in-automation/README.md) |
| **Time** | about 60 to 90 minutes |
| **Tools** | Python 3.11+ |

## Why it matters

Agents can do many things quickly. Some of those things are cheap to undo and some are not. A person in the loop is your last control, but a person asked too often stops reading. The craft is to put checkpoints **where a wrong "go" is costly**, and nowhere else.

## Intuition

A bank does not ask you to confirm every keystroke, but it does ask before a large transfer and shows you the amount and the recipient. The question is rare, the evidence is concrete, and the answer is recorded.

### The picture

Ask only where a wrong "go" is costly, and fail closed.

```mermaid
flowchart LR
  A["Agent wants to act"] --> B{"Costly or hard to undo?"}
  B -->|no| G["Go on; the checks still run"]
  B -->|yes| E["Show the evidence to a person"] --> D{"Decision"}
  D -->|approve| R["Record who, when, evidence, policy"] --> G2["Act"]
  D -->|"deny or no answer"| S["Record it and stop"]
```

## Concepts

**Match the checkpoint to the stakes.** Ask of each step: how bad is a wrong "go"? Can it be undone? How far does it reach (my machine, my team, the public)? Typical checkpoints:
1. **Plan approval**: before work starts, a person agrees on scope and order. Cheap to give, and it prevents wasted runs.
2. **Before destructive commands**: deleting files, force-pushing, dropping data.
3. **Before dependency changes**: new code you did not write enters the project (licence, maintenance, supply-chain risk).
4. **Before merge**: the diff, the tests and the review are seen by a person who can say no (M06-07).
5. **Before release**: publishing is public and often irreversible.

Steps that are read-only, local or repeatable (running tests, building into a scratch folder) need no checkpoint; the log is enough.

**Approval fatigue.** When prompts are frequent, vague ("Continue?") or almost always yes, people approve without reading, and the checkpoint becomes decoration while still feeling like safety. To avoid it: ask rarely; show **evidence** (the diff, the list of paths, the checksum), not just a question; **fail closed** (no answer is no); and review the approval history, since a checkpoint that is approved in two seconds every time should be moved or removed.

**Who approves.** A person or role with the authority and the information to decide, never the agent itself. If the requester is also the approver, say whether that is allowed; for the highest stakes, consider a second person.

**Recording approvals (traceability).** Each decision, approved **or denied**, should record the step, **who**, **when**, what **evidence** was shown, and which **version of the policy** applied. Store it where the team already looks (a pull-request review, a ticket, a committed log). Later, "who said yes to that?" must have an answer.

## Walkthrough (an example)

Hana lists her ten release steps. She marks five as checkpoints: the plan, the new dependency, deleting `dist/`, the merge and the publish. Running the tests and building are logged but not asked about. For the dependency she writes that the approver sees the diff of `requirements.txt` and the package's licence; for the publish, the file list, checksums and a note that it cannot be undone. In the dry run she denies the delete step on purpose and sees the pipeline stop. Then she runs it again, approving all five, and keeps the log.

## In your tool

**Not checked this lesson against current documentation**; the points below are general features that you should verify in your tool's current docs.

- **Claude Code** has permission modes and per-tool allow/ask/deny rules (see [M06-04](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md) and the `--permission-mode` facts in [M07-06](../06-agents-in-automation/README.md), checked 2026-12-23). Tighten "ask" for the destructive and release actions in your policy.
- **GitHub** offers required pull-request reviews on protected branches and deployment environments with required reviewers; these tie an approval to an authenticated account and keep a record. Look up the current menu paths and plan limits.
- **Cursor and VS Code agent modes** have their own confirmation prompts for commands: not checked.

## Common mistakes

1. **A checkpoint on everything.**
2. **A question without evidence.**
3. **Treating silence or a timeout as yes.**
4. **The agent approving itself**, or the requester rubber-stamping.
5. **Approvals nobody recorded.**
6. **Never reviewing the policy** after near-misses.

## Summary and key takeaways

- Put checkpoints where a wrong "go" is **costly or irreversible**: plan, destructive commands, dependencies, merge, release.
- **Fatigue** defeats checkpoints: ask rarely, show evidence, fail closed.
- Approvers are **people or roles**, not the agent.
- Record **who, when, what evidence, which policy**, for denials too.
- You, the learner, set the policy and give the approvals.

## Further reading

- GitHub Docs: [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) and [Managing environments for deployment](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/managing-environments-for-deployment) (not read this session)

## Navigation

Previous: [M07-06 Agents in automation](../06-agents-in-automation/README.md) · Module: [M07](../README.md) · Next: [M07-08 Your own agent workflow](../08-your-own-agent-workflow/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M07](../../study/interview/m07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

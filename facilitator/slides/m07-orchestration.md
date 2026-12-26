---
marp: true
theme: default
paginate: true
---

# M07 Orchestration

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- You have five jobs and three agents. Would you start all three at once?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- choose single, sequential or parallel for a set of jobs and price the plan
- write briefs for workers and judge what they return
- carry state between sessions with a plan file and a progress log
- connect a read-only tool after auditing it

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M07-01: When one agent isn't enough

- **Idea:** Single is the default; parallel pays only above break-even.
- **Watch for:** Optimistic estimates that leave out merging and review.

<!-- Say: Your review attention is the limit. Demonstrate: Use the lab's calculator on one learner's job list. -->

---

## M07-02: Sub-agents and leader/worker

- **Idea:** Short briefs (Goal, Inputs, Done when, Return); tests from the spec alone.
- **Watch for:** Briefs that are long or leave out Done when.

<!-- Say: When a worker is wrong, fix the brief or the spec. Demonstrate: Hand one brief to a fresh session and read the return. -->

---

## M07-03: Shared state

- **Idea:** What must carry over has to be written down.
- **Watch for:** Notes that are long or out of date.

<!-- Say: Code and tests are the truth; fix stale notes first. Demonstrate: Start a fresh session with only PLAN.md and PROGRESS.md. -->

---

## M07-04: Tools and MCP in practice

- **Idea:** Each tool widens power and risk; audit first, read-only first.
- **Watch for:** Connecting without reading; assuming all editors behave alike.

<!-- Say: Tool results are untrusted input. Demonstrate: Read the server's tool list aloud before connecting. -->

---

## M07-05: Parallel agents: worktrees

- **Idea:** One branch and one worktree per agent; test the combination.
- **Watch for:** Resolving by picking a side without checking the logic.

<!-- Say: A clean merge is not a correct merge. Demonstrate: Create a conflict and resolve it by reading both sides. -->

---

## M07-06: Agents in automation

- **Idea:** Unattended means read-only, bounded and loud on failure.
- **Watch for:** Broad permissions; silent failure; cost surprises.

<!-- Say: An AI review is a second opinion: do your own first. Demonstrate: Run the review script with a size limit and a timeout. -->

---

## M07-07: Human approval checkpoints

- **Idea:** Put a person where a wrong go is costly or irreversible; ask rarely.
- **Watch for:** Too many checkpoints (fatigue) or none.

<!-- Say: Approvers are people or roles, not the agent. Demonstrate: Dry-run the release and read the approval record. -->

---

## M07-08: Your own agent workflow

- **Idea:** Rules in a prompt are requests; rules in a program are rules.
- **Watch for:** A list of forbidden files instead of allowed ones; writing before the pause.

<!-- Say: The coder proposes, the tests judge, a person approves. Demonstrate: Stop the program during the pause, start it again, then approve. -->

---

## Discuss

- What did parallel cost you that a single run would not have?
- What carried over between your sessions, and what was lost?
- What would you refuse to connect, and why?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: briefing, merging, conflicts, review; decisions, the next step; write access, broad reach -->

---

## Live demo

- Create two worktrees from the same commit.
- In each, make a change that touches a shared helper in different ways.
- Merge: git reports no conflict (or a trivial one).
- Run the integration test: it fails.

<!-- If it goes wrong: If the merge conflicts instead, use the conflict: read both sides aloud and decide together, then run the tests. -->

---

## Your turn: the lab

- Each learner has a plan for five jobs, three briefs and judgements, a three-session feature using only notes, an audited tool, two merged worktrees, an unattended review script, and a checkpoint policy with a dry run.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- Single first; parallel only above break-even.
- Write down what must survive a session.
- Audit tools; read-only first.
- Test the merged result; approve where it is costly.

<!-- Ask each person to say one takeaway aloud. End on time. -->

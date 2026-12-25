---
marp: true
theme: default
paginate: true
---

# M03 Setup and your first agentic task

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- Everyone says agents are fast. Who here has watched one produce something plausible and wrong?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- choose and set up an agentic editor or CLI, and say what it can read, edit and run
- do the same task by vibe coding and by an engineered route, and compare honestly
- use Git so that any agent change can be seen and undone

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M03-01: Choosing and setting up an agentic editor

- **Idea:** An agentic tool reads, edits and runs commands in a loop; know its permission prompts.
- **Watch for:** Clicking 'allow always' without reading; tool setup taking longer than expected.

<!-- Say: Do not recommend one tool; say what to compare. Demonstrate: Let the tool run the test suite and read the permission prompt aloud. -->

---

## M03-02: The same task twice: vibe coding vs an engineered approach

- **Idea:** Round 1 'seems to work'; round 2 with a spec and holdout tests reveals what round 1 missed.
- **Watch for:** Skipping the spec in round 2 because round 1 'felt fine'.

<!-- Say: Do not tell them the edge cases; let the holdout tests show them. Demonstrate: Reveal the holdout tests after round 1 and read the first failure together. -->

---

## M03-03: Git as your safety net

- **Idea:** Commit before you let an agent loose; `diff` and `restore` are your undo.
- **Watch for:** Not committing before the agent edits; confusing `restore` and `reset`.

<!-- Say: Show that the agent's work is a diff you can read. Demonstrate: Revert one file with `git restore` and one commit with `git revert`. -->

---

## Discuss

- What did round 1 miss that round 2 caught, and how did you find out?
- What would make you click 'deny' on an agent's request?
- What does your tool do when it is unsure?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: an edge case revealed by an independent test; specific actions: network, delete, outside the folder; honest observation of the tool's behaviour -->

---

## Live demo

- Commit a clean state.
- Ask the agent to 'tidy the CLI'. Let it edit.
- Run `git status` and `git diff --stat` and read the list aloud: which files did you expect?
- Restore one unrelated file and keep the rest; run the tests.

<!-- If it goes wrong: If the agent behaves perfectly, edit one file yourself in an unrelated way and ask the room to find it in the diff: it makes the same point. -->

---

## Your turn: the lab

- Each learner has a working tool, a EXPLAIN.md, a comparison of two rounds of the same task, and a small commit history.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- An agentic tool acts: know its permissions.
- 'Seems to work' is not a result.
- Commit before you delegate; read the diff after.

<!-- Ask each person to say one takeaway aloud. End on time. -->

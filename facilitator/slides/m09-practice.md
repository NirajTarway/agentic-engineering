---
marp: true
theme: default
paginate: true
---

# M09 Practice and Case Studies

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- Which of the practices so far would you drop first under deadline pressure, and what would it cost?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- read a real project's history and say only what the evidence shows
- build a small service from spec to a tagged release
- change a messy codebase with pinned behaviour and a small diff
- reproduce, isolate, fix and prove a production bug

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M09-01: Case study: how AI Odyssey was built with an agent

- **Idea:** A history shows only what it shows.
- **Watch for:** Inventing internal details.

<!-- Say: Say 'not shown' when it is not. Demonstrate: Trace one lesson from request to commit. -->

---

## M09-02: Greenfield: a small service

- **Idea:** Contract, spec, instructions, tasks, tests first, implement, review, CI, release.
- **Watch for:** Skipping the spec because the contract exists.

<!-- Say: You own the artifacts; the agent implements. Demonstrate: Run the service and call it with `curl`. -->

---

## M09-03: Brownfield: a change in an unfamiliar codebase

- **Idea:** Map, pin, change small, prove.
- **Watch for:** 'Cleaning up' behaviour that users rely on.

<!-- Say: Pin oddities; do not fix them uninvited. Demonstrate: Write one characterisation test that passes on the original. -->

---

## M09-04: Debugging and incidents with an agent

- **Idea:** Reproduce, isolate, fix, prove.
- **Watch for:** Fixing before reproducing.

<!-- Say: Beware shotgun fixes. Demonstrate: Run `git bisect` on the lab history. -->

---

## Discuss

- What did the history of a real project not show?
- Which artifact would you write first on a new service?
- What would you pin before touching old code?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: internal conversations, decisions, prompts; contract and spec; outputs users rely on -->

---

## Live demo

- Read the bug report; ask the group what a failing test would look like.
- Write that test and run it: red.
- Run `git bisect` between a good and a bad commit and read the culprit.
- Ask the agent for a hypothesis; check it with one command.

<!-- If it goes wrong: If bisect surprises you, narrate it: that is what a real incident feels like. Use the surprise to restate: hypothesis first, evidence second. -->

---

## Your turn: the lab

- Each learner has an evidence-based trace, a tagged service release, a pinned and changed legacy module, and an incident report.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- Say only what the evidence shows.
- Own the artifacts end to end.
- Pin before you change.
- Reproduce before you fix.

<!-- Ask each person to say one takeaway aloud. End on time. -->

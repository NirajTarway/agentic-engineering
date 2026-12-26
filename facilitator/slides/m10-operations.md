---
marp: true
theme: default
paginate: true
---

# M10 Deployment and Operations

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- The last release of your project is broken. How do you go back, right now?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- deploy a version next to the old one, check it and go back with one command
- plan a data change in steps that old and new code survive
- make failures visible and write a runbook that has been run
- limit an agent on call with code, not with words
- sort updates by risk and keep a maintenance calendar

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M10-01: Deploying what an agent built

- **Idea:** A new version must prove itself before it gets users, and the old one stays installed.
- **Watch for:** Processes that stay alive after a failed check.

<!-- Say: The check asks for the version, not only for '200'. Demonstrate: Deploy 1.0.0 and 1.1.0, let 1.2.0 be refused, roll back. -->

---

## M10-02: Releases you can undo

- **Idea:** Old and new code run at the same time, so every step must work for both.
- **Watch for:** Thinking the tests would have shown it.

<!-- Say: Look for the step that has no way back, and put a person there. Demonstrate: Run the one-line rename and let version 1 crash. -->

---

## M10-03: Code you can operate

- **Idea:** A failure nobody can see is worse than a crash.
- **Watch for:** Logging the whole request.

<!-- Say: Which question must the log answer? Demonstrate: Call the original service with an empty group: status 200 and an empty body. -->

---

## M10-04: An agent on call (AIOps)

- **Idea:** The agent proposes, code decides, a person approves what has lasting effect.
- **Watch for:** Putting the limits into the prompt.

<!-- Say: The explanation of the agent is not evidence. Demonstrate: Replay the session and read the audit file aloud. -->

---

## M10-05: Maintenance with agents

- **Idea:** Decide the policy before the update arrives, and keep the agent's instructions true.
- **Watch for:** A calendar with 'the team' as owner.

<!-- Say: Security fixes do not wait; brand-new versions do. Demonstrate: Run the stale check on a real instruction file. -->

---

## Discuss

- Which step of your last database change had no way back?
- Which error in your system would nobody notice?
- What may an agent do at three in the morning without asking?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: dropping, renaming, overwriting data; who approved it; swallowed exceptions, wrong answers with status 200; reading; perhaps one harmless action with a maximum -->

---

## Live demo

- Deploy `1.0.0` and `1.1.0` of the M10-01 lab with the reference `deploy.py`.
- Ask the group what will happen with `1.2.0`; then run it.
- Show `--status`: the old version is still live.
- Roll back, and let somebody measure the time.

<!-- Then ask: what if the new version had changed the database? If the demo goes wrong: read the reason aloud; the old version is still live. -->

---

## Your turn: the lab

- Each learner has a deployment script, a data plan, a runbook that runs, a policy for an agent on call, and a maintenance calendar.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- The old version stays until the new one has proved itself.
- Know the step that has no way back.
- A failure nobody sees is worse than a crash.
- The agent proposes; code and people decide.

<!-- Ask each person to say one takeaway aloud. End on time. -->

---
marp: true
theme: default
paginate: true
---

# M06 Harnesses and Loops

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- An agent says 'all tests pass'. List five ways that could be true while the code is broken.

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- write tests first, lock them and show they can fail
- use the program to find what green tests missed
- run linters and type checkers in one command that can fail
- classify agent actions as allow, ask or deny and keep secrets out of reach

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M06-01: Tests as the definition of done

- **Idea:** Tests first, locked, and able to fail.
- **Watch for:** Writing tests the agent can edit; tests that mirror the code.

<!-- Say: An exam is set before the lesson, not written by the student. Demonstrate: Run the learner's tests against a buggy version. -->

---

## M06-02: Agentic manual testing

- **Idea:** Green tests cover what the author imagined; use the thing.
- **Watch for:** Skipping the written record; fixing before writing a failing test.

<!-- Say: Try empty, odd, missing, malformed and repeated inputs. Demonstrate: Use the CLI with an empty file live. -->

---

## M06-03: Static checks

- **Idea:** Linters and type checkers find bug classes tests miss; one command, able to fail.
- **Watch for:** `noqa`, `type: ignore`, loosened config; fixes that change behaviour.

<!-- Say: Silencing is the enemy: fix the cause. Demonstrate: Plant a defect and show the command fail. -->

---

## M06-04: Sandboxes, permissions and secrets

- **Idea:** Least privilege; secrets out of reach; outside text is data.
- **Watch for:** Broad allow lists; real keys anywhere near the lab.

<!-- Say: Allow, ask, deny: think worst case and reversibility. Demonstrate: Classify one action live and argue the reverse. -->

---

## M06-05: CI gates

- **Idea:** Checks nobody can skip; prove each by breaking something.
- **Watch for:** Not marking a check required; `continue-on-error`.

<!-- Say: Required means blocking; `|| true` means nothing. Demonstrate: Run `ci_local.py` with a planted failure. -->

---

## M06-06: Loops and stop conditions

- **Idea:** Decide when it stops; protect the evidence; catch fake done.
- **Watch for:** Retrying without changing anything; unbounded loops.

<!-- Say: Success means the original evidence is intact. Demonstrate: Show the weakened assertion that made the agent's 'all green'. -->

---

## M06-07: Reviewing an agent's work

- **Idea:** Diff first, shape before lines, description last; verdict with a reason.
- **Watch for:** Starting with the description; stopping at green CI.

<!-- Say: You are answerable for what ships, whoever typed it. Demonstrate: Review one PR aloud with the checklist. -->

---

## M06-08: Evaluating your agent setup

- **Idea:** One run proves little; change one thing; hidden checks.
- **Watch for:** Concluding from one run; counting test edits as passes.

<!-- Say: Say what you can and cannot conclude. Demonstrate: Show two runs of the same task with different results. -->

---

## Discuss

- How would you know your CI gate can fail?
- What would you never let an agent do unasked?
- Which fake-done trick would fool your current setup?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: break something on purpose, see it red, see the merge blocked; delete, push, install, read secrets; an honest answer, with a guard -->

---

## Live demo

- Show a failing test and the agent's 'all tests pass' report.
- Run the tests: green. Open the diff: an assertion was weakened.
- Ask the room what guard would catch this automatically; sketch it.
- Run the guard (the lab's example) and show it fail the run.

<!-- If it goes wrong: If the agent does not weaken a test on its own, do it yourself as 'what an agent might do' and show that the guard catches it. -->

---

## Your turn: the lab

- Each learner has locked tests, a manual-test record, one check command, a permissions policy, a CI workflow proven by failures, a loop guard, a review verdict, and a benchmark report.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- Every check must be able to fail, and you must have seen it fail.
- Least privilege, secrets out of reach.
- Protect the evidence in a loop.
- Review with evidence; measure with more than one run.

<!-- Ask each person to say one takeaway aloud. End on time. -->

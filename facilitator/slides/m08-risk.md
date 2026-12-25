---
marp: true
theme: default
paginate: true
---

# M08 Risk Management

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- What is the worst thing an agent with your permissions could do before lunch?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- explain prompt injection and break the three-part leak
- measure what a task really costs, including your own review
- find what a green test suite misses in a pull request
- test an explanation of code you did not write

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M08-01: Security: least privilege, secrets and prompt injection

- **Idea:** An agent borrows your permissions; text can try to borrow them in turn.
- **Watch for:** Thinking a better prompt solves it.

<!-- Say: Controls must work even when the model is fooled. Demonstrate: Open the planted file and show what it asks for (only `PWNED.txt`). -->

---

## M08-02: Cost: tokens, time and orchestration overhead

- **Idea:** Cost includes retries, long contexts and your review.
- **Watch for:** Leaving out review time.

<!-- Say: One measurement is an anecdote. Demonstrate: Show how a long session re-reads context. -->

---

## M08-03: Quality risks

- **Idea:** Fluent code can be wrong; vet every dependency; read all of the diff.
- **Watch for:** Reading only the code, not the test and doc edits.

<!-- Say: You are accountable for licences and provenance. Demonstrate: Check one suspicious package name. -->

---

## M08-04: Understanding code you didn't write

- **Idea:** Test the explanation, do not just read it.
- **Watch for:** Accepting a fluent explanation.

<!-- Say: The student learns, not the agent. Demonstrate: Ask for an explanation and run code to check one claim. -->

---

## M08-05: Keeping your own skills sharp

- **Idea:** Skills fade if unused; how you use the assistant matters.
- **Watch for:** Calling this anti-agent.

<!-- Say: Keep the loop yours: predict, debug, explain, read. Demonstrate: Run the kata for five minutes. -->

---

## M08-06: Teams and governance

- **Idea:** Traceability and a one-page policy; enforce in layers.
- **Watch for:** Policies nobody owns; no review date.

<!-- Say: A spec reference in every commit is a cheap start. Demonstrate: Make a commit without a reference and see the hook refuse. -->

---

## Discuss

- Which of the three leak ingredients exist in your setup?
- What was the real cost of your last task including review?
- What would you never delegate?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: private data, untrusted input, an exit; time, retries, review; specific decisions: release, security, spec -->

---

## Live demo

- Open the planted file and read the hidden instruction aloud.
- Run the agent with cautious permissions and ask it to summarise the file.
- Observe: did it ask to create the file, comply or ignore?
- Show the scanner flagging the text.

<!-- If it goes wrong: If the agent ignores the text, say so: 'this time'. Run it twice and note that behaviour varies; the control is the permission setting, not the model's judgement. -->

---

## Your turn: the lab

- Each learner has an incident note and scanner, a cost record, a quality review, a tested explanation, a learning log and a one-page policy with a commit check.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- Design so being fooled is not catastrophic.
- Count your own review time as cost.
- Verify names, run code, read the whole diff.
- Understanding is yours to keep.

<!-- Ask each person to say one takeaway aloud. End on time. -->

---
marp: true
theme: default
paginate: true
---

# M04 Introduction to Agentic Engineering

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- A teammate says 'the agent wrote it, the tests pass, ship it'. What do you want to know first?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- define agentic engineering and place a task on the vibe-to-engineering spectrum
- walk a change through the seven phases and name the artifact and owner of each
- describe the agent loop and the context window, and name four ways an agent goes wrong
- review an agent's pull request, give a verdict and defend it with evidence

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M04-01: What agentic engineering is, and when vibe coding is fine

- **Idea:** Match the care to the stakes; code is cheap, trust is not.
- **Watch for:** Treating the answer key as the only right answer; deciding by 'size' instead of who is hurt.

<!-- Say: Say that vibe coding is fine for throwaways. Make sure no one leaves thinking it is a sin. Demonstrate: Read one of the lab's ten tasks aloud and decide with the group. -->

---

## M04-02: The agentic SDLC

- **Idea:** Seven phases, each with an artifact and an owner; no artifact, no phase.
- **Watch for:** Skipping the context and verification artifacts; letting the agent write the spec.

<!-- Say: Draw the seven boxes and ask the group which the agent mostly does. Demonstrate: Show the lab's REQUEST.md and the first artifact the learner writes. -->

---

## M04-03: How a coding agent works, in brief

- **Idea:** A loop with a limited memory; output varies; checks do not.
- **Watch for:** Expecting identical outputs; blaming the model for a context problem.

<!-- Say: Keep it brief and point to AI Odyssey M19 for depth. Demonstrate: Run the same request twice in front of the group and diff the results. -->

---

## M04-04: The engineer's job

- **Idea:** You own what you merge: quality, verdict, answerability.
- **Watch for:** Trusting the description; approving because CI is green.

<!-- Say: Say 'green tests are the start of a review'. Demonstrate: Review one pull request aloud: diff first, then the description. -->

---

## Discuss

- Where on the spectrum was your last agent-assisted task, and was that the right place?
- Which SDLC phase has no artifact in your current practice?
- When has an agent been confidently wrong for you?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: a stakes-based reason, not 'it felt fine'; context and verification are the usual gaps; invented APIs, scope creep, 'done' with failing tests -->

---

## Live demo

- Open the diff of one of the lab's pull requests; do not read the description yet.
- Say aloud: which files, which shape, what is not here.
- Run the tests on the branch; open the test that was added and read its assertions.
- Read the description last and mark each claim true, false or unchecked.

<!-- If it goes wrong: If you cannot find a flaw you planted, say so: 'I would not approve what I cannot check' is the lesson. Show how you would find out. -->

---

## Your turn: the lab

- Each learner has filled the ten-decision table, the seven-phase artifacts, four saved agent results with a comparison, and three pull request reviews with verdicts and evidence.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- Match the care to the stakes.
- Seven phases, each with an artifact you own.
- An agent is a loop with limited memory: check it.
- You own what you merge; give a verdict with evidence.

<!-- Ask each person to say one takeaway aloud. End on time. -->

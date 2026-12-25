---
marp: true
theme: default
paginate: true
---

# M02 Concept Handbook (reading and discussion kit)

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- Ask the group to explain 'agentic engineering' to a colleague in 30 seconds. How different are the answers?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- explain each of the twelve concepts in their own words
- say for each why it is needed now and what goes wrong without it
- apply each concept to a real project in a concept map
- teach a concept to a colleague with the teach-back questions

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## Ch 1-4: Foundations: what it is, the SDLC, how an agent works, the engineer's job

- **Idea:** Writing code is cheap; knowing it is right is not. People own spec, verification and sign-off.
- **Watch for:** Believing 'agentic' means 'hands-off'.

<!-- Say: Use the story in each chapter as a prompt for 'would you have decided the same?' Demonstrate: Ask for a volunteer's recent task and place it on the spectrum live. -->

---

## Ch 5-8: Specs, planning, context, reusable know-how

- **Idea:** Decisions made early and written down are the cheapest; context is a budget.
- **Watch for:** Writing 'how' in a spec; stuffing the instruction file.

<!-- Say: Ask learners for a vague request, then list its ambiguities together on a board. Demonstrate: Turn two vague wishes into Given/When/Then live. -->

---

## Ch 9-10: Harnesses, loops, review, evaluation

- **Idea:** Every check must be able to fail, and you must have seen it fail.
- **Watch for:** Treating CI green as correctness; one run as evidence.

<!-- Say: Ask 'how do you know this gate can fail?' for each part. Demonstrate: Plant a defect in a project and watch CI or the check command go red. -->

---

## Ch 11-12: Orchestration and risk

- **Idea:** More agents multiply review load; risk is a lens, not a list.
- **Watch for:** Assuming parallel is always faster; 'the model will notice an attack'.

<!-- Say: Draw the three ingredients of a prompt-injection leak and ask which to remove. Demonstrate: Estimate the orchestration tax for a real set of tasks. -->

---

## Ch 13: Putting it together

- **Idea:** The practices cover each other's holes; the order of adoption matters.
- **Watch for:** Wanting to adopt everything at once.

<!-- Say: Walk one scenario chapter by chapter, asking the group to name the chapter at each step. Demonstrate: Have a pair re-tell scenario B in their own project's terms. -->

---

## Discuss

- Which concept do you find hardest to apply to your project, and why?
- Which chapter's 'common misconception' did you hold?
- If you could adopt only three practices on Monday, which, and in what order?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: an honest answer, not the one that sounds good; specific, with the thing that changed their mind; harness first, small tasks, review habits -->

---

## Live demo

- Pick a learner's project; write the 'Where it applies' line for Chapter 9 together.
- Ask: 'What is the evidence?' If it is the agent's word, ask again.
- Rewrite the evidence as a command or a file someone could check.
- Run `python check.py` in the shared lab on a copy with that line filled in, to show what it does and does not check.

<!-- If it goes wrong: If the room cannot be concrete, use the reference map in the lab's `solutions.md` and critique it together: it is a different project but shows the level of detail. -->

---

## Your turn: the lab

- Each learner has a `CONCEPT_MAP.md` for a real project that passes `check.py` (shape only) and a self-score on the rubric. The rubric score matters more than the 8/8.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- You can explain each concept, why it is needed now, and what breaks without it.
- The map ties each concept to evidence you could check.
- check.py checks shape; the rubric checks substance.
- Teaching a concept is the best test of understanding it.

<!-- Ask each person to say one takeaway aloud. End on time. -->

---
marp: true
theme: default
paginate: true
---

# M05 Spec-First and Context Engineering

A facilitator's slide outline (Markdown, Marp-compatible). *Not tried with a real group.*

<!-- Speaker notes sit in comments like this one. Welcome the group, say how long the session is, say what they will make. -->

---

## The problem we start with

- Give the group one vague sentence ('let people settle up with as few payments as possible'). How many different programs could satisfy it?

<!-- Ten minutes. Ask the group for their own experience of this before showing anything. Do not solve it yet. -->

---

## What you will be able to do

- write a one-page spec with checkable acceptance criteria
- slice a feature into vertical task cards and keep each commit inside its card
- write an instruction file and show that it changes the agent's behaviour
- give an agent the right amount of context and a clean hand-off

<!-- Read the goals aloud, then say which one the lab proves. -->

---

## M05-01: Writing specs and acceptance criteria

- **Idea:** A spec says what, not how; criteria must be able to fail.
- **Watch for:** Writing how; 'it should be fast'; letting the agent write the tests.

<!-- Say: Ambiguity is where agents go wrong; decide and write it down. Demonstrate: Write one criterion on the board and ask 'what test would fail it?' -->

---

## M05-02: Breaking work into small, scoped tasks

- **Idea:** Slice vertically; one task, one commit, with its test.
- **Watch for:** Horizontal slices; cards too big; commits that bundle two cards.

<!-- Say: Show a task card and a diff outside its 'files likely touched'. Demonstrate: Count the files in a learner's commit against their card. -->

---

## M05-03: Repo instruction files

- **Idea:** A short, true briefing the agent reads every session; test it by rerunning the task.
- **Watch for:** Long wish-lists; stale lines; forgetting that tools name the file differently.

<!-- Say: Instructions guide; checks enforce. Demonstrate: Run the request without the file, add the file, run again; compare. -->

---

## M05-04: Context engineering

- **Idea:** The window is a budget; wrong context is worse than none.
- **Watch for:** Pasting whole files 'to be safe'; continuing a long session instead of a fresh one.

<!-- Say: Point to the source of truth instead of pasting copies. Demonstrate: Show three runs of the same bug with different context and compare the patches. -->

---

## M05-05: Plan before you build

- **Idea:** Review the plan like a design; assumptions hide mistakes.
- **Watch for:** Approving the plan without checking claims; forgetting constraints (no new dependencies).

<!-- Say: Ask the agent for a plan, no edits, and questions first. Demonstrate: Find the claim in the plan that is false by running one `grep`. -->

---

## M05-06: Reusable know-how

- **Idea:** Hoard what you know how to do: examples, prompts, hooks.
- **Watch for:** Hooks that are too big or hidden; examples that do not run.

<!-- Say: Use a hook when it must happen every time. Demonstrate: Run the learner's hook on a bad edit and watch it fire. -->

---

## Discuss

- What decision did you make in your spec that the agent would have guessed?
- When is a task too big?
- What did the instruction file change in the second run?

<!-- Give two minutes of silent writing first, then pairs, then the group. Listen for: a concrete rule such as a tie-break or rounding; a diff nobody can review; no single done-when; something measurable, such as the command or the style -->

---

## Live demo

- Ask the agent for a plan for a small refactor, no edits.
- Read the plan aloud and underline every claim that could be false.
- Check one claim with `grep` in the terminal.
- Correct the plan in PLAN.md and say the correction aloud.

<!-- If it goes wrong: If the plan is flawless, ask the group to find the weakest claim anyway and check it: the habit is the point. -->

---

## Your turn: the lab

- Each learner has a spec with criteria and tests, a task breakdown with commits, an instruction file, three context runs and a hand-off note, a corrected plan, and a small toolbox.

<!-- Learners work; you walk around and ask 'what does the check say?' rather than answering. -->

---

## Take away

- Decide ambiguities in the spec, not in the code.
- Small cards, one commit each.
- Instructions guide, checks enforce.
- Review the plan before the edit.

<!-- Ask each person to say one takeaway aloud. End on time. -->

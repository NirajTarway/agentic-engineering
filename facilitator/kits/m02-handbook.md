# Kit: M02 Concept Handbook (reading and discussion kit)

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M02](../../m02-handbook/README.md) · **Slides:** [m02-handbook.md](../slides/m02-handbook.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- explain each of the twelve concepts in their own words
- say for each why it is needed now and what goes wrong without it
- apply each concept to a real project in a concept map
- teach a concept to a colleague with the teach-back questions

## Before the session (your preparation)

- Read the five chapter groups below once (about two hours) and the shared lab's rubric.
- Ask learners to read the chapter for the day beforehand (10 to 15 minutes each) or read together in the first 15 minutes.
- The Handbook is a reference: use it as pre-reading before a module or as consolidation after it. Do not run it as a lecture series.

## Session plan

### Session: one chapter group as pre-reading or consolidation (use this plan five times) (about 60 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 15 | Silent reading of the chapter, noting one thing they disagree with | learners |
| 15 | Teach-back in pairs: each answers one question aloud without the answer visible | learners |
| 15 | Group discussion of the disagreements and misconceptions | learners (you moderate) |
| 10 | Compare with the model answers; note gaps | learners |
| 5 | Write one line in the concept map for this chapter | learners |

### Session: concept map review (after all chapters) (about 50 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Learners swap maps | learners |
| 20 | Reviewer asks 'show me the evidence' for three sections (see the rubric) | learners |
| 10 | Score with the rubric; each writes one strength and one gap | learners |
| 10 | Group: which chapters were hardest to make concrete | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### Ch 1-4 Foundations: what it is, the SDLC, how an agent works, the engineer's job

[Lesson](../../m02-handbook/01-what-agentic-engineering-is/README.md)

- **The one idea to land:** Writing code is cheap; knowing it is right is not. People own spec, verification and sign-off.
- **What to say:** Use the story in each chapter as a prompt for 'would you have decided the same?'
- **What to demonstrate:** Ask for a volunteer's recent task and place it on the spectrum live.
- **Where learners usually get stuck:** Believing 'agentic' means 'hands-off'.
- **What a good answer looks like:** Answers that name who owns each phase and the artifact it leaves.

### Ch 5-8 Specs, planning, context, reusable know-how

[Lesson](../../m02-handbook/05-specs-and-acceptance-criteria/README.md)

- **The one idea to land:** Decisions made early and written down are the cheapest; context is a budget.
- **What to say:** Ask learners for a vague request, then list its ambiguities together on a board.
- **What to demonstrate:** Turn two vague wishes into Given/When/Then live.
- **Where learners usually get stuck:** Writing 'how' in a spec; stuffing the instruction file.
- **What a good answer looks like:** Criteria that could fail; instruction lines that prevent a specific mistake.

### Ch 9-10 Harnesses, loops, review, evaluation

[Lesson](../../m02-handbook/09-harnesses/README.md)

- **The one idea to land:** Every check must be able to fail, and you must have seen it fail.
- **What to say:** Ask 'how do you know this gate can fail?' for each part.
- **What to demonstrate:** Plant a defect in a project and watch CI or the check command go red.
- **Where learners usually get stuck:** Treating CI green as correctness; one run as evidence.
- **What a good answer looks like:** A named defect that proves each harness part.

### Ch 11-12 Orchestration and risk

[Lesson](../../m02-handbook/11-orchestration-and-automation/README.md)

- **The one idea to land:** More agents multiply review load; risk is a lens, not a list.
- **What to say:** Draw the three ingredients of a prompt-injection leak and ask which to remove.
- **What to demonstrate:** Estimate the orchestration tax for a real set of tasks.
- **Where learners usually get stuck:** Assuming parallel is always faster; 'the model will notice an attack'.
- **What a good answer looks like:** Break-even reasoning; removing one ingredient rather than 'prompting better'.

### Ch 13 Putting it together

[Lesson](../../m02-handbook/13-putting-it-together/README.md)

- **The one idea to land:** The practices cover each other's holes; the order of adoption matters.
- **What to say:** Walk one scenario chapter by chapter, asking the group to name the chapter at each step.
- **What to demonstrate:** Have a pair re-tell scenario B in their own project's terms.
- **Where learners usually get stuck:** Wanting to adopt everything at once.
- **What a good answer looks like:** A three-step adoption plan with evidence for moving on.

## Discussion questions

1. **Which concept do you find hardest to apply to your project, and why?**
   *Listen for:* an honest answer, not the one that sounds good

2. **Which chapter's 'common misconception' did you hold?**
   *Listen for:* specific, with the thing that changed their mind

3. **If you could adopt only three practices on Monday, which, and in what order?**
   *Listen for:* harness first, small tasks, review habits

4. **What would your colleagues push back on?**
   *Listen for:* cost of ceremony; how to respond with stakes

5. **Which claims in the Handbook would you want evidence for?**
   *Listen for:* healthy scepticism; the stories are illustrative

## Live-demo script

Goal: show a concept map entry being made concrete. About 8 minutes; no agent needed.

1. Pick a learner's project; write the 'Where it applies' line for Chapter 9 together.
2. Ask: 'What is the evidence?' If it is the agent's word, ask again.
3. Rewrite the evidence as a command or a file someone could check.
4. Run `python check.py` in the shared lab on a copy with that line filled in, to show what it does and does not check.

**When the demo goes wrong, use it:** If the room cannot be concrete, use the reference map in the lab's `solutions.md` and critique it together: it is a different project but shows the level of detail.

## Checkpoint

Each learner has a `CONCEPT_MAP.md` for a real project that passes `check.py` (shape only) and a self-score on the rubric. The rubric score matters more than the 8/8.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M02 shared lab | 0/8 | 8/8 (shape only; use the rubric for quality) |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

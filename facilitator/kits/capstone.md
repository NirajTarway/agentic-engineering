# Kit: Capstone: ship a feature, agentic-style

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [Capstone](../../capstone/README.md) · **Slides:** [capstone.md](../slides/capstone.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- take one feature from idea to merged, tested, reviewed code
- produce every artifact: spec, tasks, instructions, tests, review, report
- write an evidence-based engineering report and score it against the rubric

## Before the session (your preparation)

- Decide whether the capstone is assessed by the learner alone or with a peer or you as second reviewer (see the assessment guide).
- Run the starter once: it scores 7/21; know which lines fail.
- Reserve 6 to 10 hours per learner over one to two weeks; time boxes below are for kick-off and review sessions only.

## Session plan

### Kick-off (about 60 minutes) (about 60 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: what would you need to trust it? | learners |
| 15 | Walk through the brief, the artifacts and the rubric | facilitator |
| 25 | Learners choose the feature and write the first lines of the spec | learners |
| 10 | Read three specs aloud; ask 'what test would fail this?' | learners |

### Review session (about 75 minutes) (about 75 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 30 | Pair review: each reads the other's report and scores with the rubric | learners |
| 25 | Facilitator second review of two reports (see assessment.md) | facilitator |
| 20 | Debrief: what was hardest, what you would change in your setup | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### Capstone Spec, tasks and instructions

[Lesson](../../capstone/README.md)

- **The one idea to land:** Your artifacts, not the agent's.
- **What to say:** Read the brief and the rubric first.
- **What to demonstrate:** Write a one-page spec line by line with the group.
- **Where learners usually get stuck:** Skipping non-goals; criteria that cannot fail.
- **What a good answer looks like:** A spec you could hand to a stranger.

### Capstone Harness and implementation

[Lesson](../../capstone/README.md)

- **The one idea to land:** Tests first, small commits, checks that can fail.
- **What to say:** The agent works inside your harness.
- **What to demonstrate:** Show one locked test failing and then passing.
- **Where learners usually get stuck:** Letting the agent edit the tests.
- **What a good answer looks like:** Commits that each match a task.

### Capstone Review and report

[Lesson](../../capstone/README.md)

- **The one idea to land:** Evidence, verdict, and a report that names what is not shown.
- **What to say:** You are answerable for what you merge.
- **What to demonstrate:** Score one sample report together.
- **Where learners usually get stuck:** Claims with no evidence; hiding what went wrong.
- **What a good answer looks like:** A report that admits one thing that went wrong and what the learner changed.

## Discussion questions

1. **What part of your harness mattered most?**
   *Listen for:* a specific check that caught something

2. **What would you do differently with the agent next time?**
   *Listen for:* a change to spec, context or checks

3. **What in your report is a claim and what is evidence?**
   *Listen for:* a clear separation

4. **Where did you reject the agent's work?**
   *Listen for:* a specific verdict and reason

## Live-demo script

Goal: show how a rubric line is scored against a report. About 10 minutes.

1. Pick one rubric line.
2. Find the sentence in a sample report that claims it.
3. Find the evidence the report cites; open it.
4. Decide: supported, partly, or not shown.
5. Say the feedback in the template: what is specific, what is checkable, what is missing.

**When the demo goes wrong, use it:** If the sample report is too good, remove the evidence for one claim and show how the score changes.

## Checkpoint

Each learner has a merged feature in their own repository, every artifact, and a report scored by themselves and a second reviewer.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| Capstone check | 7/21 (after the README setup: copy, `git init`, one commit) | 21/21 (then the rubric) |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

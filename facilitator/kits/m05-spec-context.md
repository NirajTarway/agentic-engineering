# Kit: M05 Spec-First and Context Engineering

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M05](../../m05-spec-context/README.md) · **Slides:** [m05-spec-context.md](../slides/m05-spec-context.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- write a one-page spec with checkable acceptance criteria
- slice a feature into vertical task cards and keep each commit inside its card
- write an instruction file and show that it changes the agent's behaviour
- give an agent the right amount of context and a clean hand-off
- review and correct an agent's plan before it edits
- build a small library of prompts, hooks and examples

## Before the session (your preparation)

- Collect two or three vague requests from your own field for the opening.
- Run the M05-03 'before and after' once, so you know how large the change is.
- Remind learners that decisions made in chat belong in the spec.

## Session plan

### Session A: spec and slices (M05-01, M05-02) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: the vague sentence | learners |
| 15 | Talk: what/how, Given/When/Then, vertical slices | facilitator |
| 10 | Demo: turn one criterion into a failing test | facilitator then learners |
| 50 | Labs: M05-01, M05-02 | learners |
| 15 | Debrief: which ambiguity surprised you | learners |

### Session B: instructions and context (M05-03, M05-04) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: the agent used the wrong test command | learners |
| 15 | Talk: instruction files, context as budget | facilitator |
| 10 | Demo: same bug with little and with too much context | facilitator |
| 50 | Labs: M05-03, M05-04 | learners |
| 15 | Debrief | learners |

### Session C: plans and a toolbox (M05-05, M05-06) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: 'looks unused' | learners |
| 15 | Talk: plan review, constraints, hooks vs instructions | facilitator |
| 10 | Demo: find a wrong claim in a plan | facilitator then learners |
| 50 | Labs: M05-05, M05-06 | learners |
| 15 | Debrief | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M05-01 Writing specs and acceptance criteria

[Lesson](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md)

- **The one idea to land:** A spec says what, not how; criteria must be able to fail.
- **What to say:** Ambiguity is where agents go wrong; decide and write it down.
- **What to demonstrate:** Write one criterion on the board and ask 'what test would fail it?'
- **Where learners usually get stuck:** Writing how; 'it should be fast'; letting the agent write the tests.
- **What a good answer looks like:** One page, three criteria, two or three tests the learner wrote first and saw fail.

### M05-02 Breaking work into small, scoped tasks

[Lesson](../../m05-spec-context/02-small-scoped-tasks/README.md)

- **The one idea to land:** Slice vertically; one task, one commit, with its test.
- **What to say:** Show a task card and a diff outside its 'files likely touched'.
- **What to demonstrate:** Count the files in a learner's commit against their card.
- **Where learners usually get stuck:** Horizontal slices; cards too big; commits that bundle two cards.
- **What a good answer looks like:** Each commit matches its card; a diff outside the list triggers a stop.

### M05-03 Repo instruction files

[Lesson](../../m05-spec-context/03-repo-instruction-files/README.md)

- **The one idea to land:** A short, true briefing the agent reads every session; test it by rerunning the task.
- **What to say:** Instructions guide; checks enforce.
- **What to demonstrate:** Run the request without the file, add the file, run again; compare.
- **Where learners usually get stuck:** Long wish-lists; stale lines; forgetting that tools name the file differently.
- **What a good answer looks like:** A short file with commands, rules and limits, and a measurable change in the second run.

### M05-04 Context engineering

[Lesson](../../m05-spec-context/04-context-engineering/README.md)

- **The one idea to land:** The window is a budget; wrong context is worse than none.
- **What to say:** Point to the source of truth instead of pasting copies.
- **What to demonstrate:** Show three runs of the same bug with different context and compare the patches.
- **Where learners usually get stuck:** Pasting whole files 'to be safe'; continuing a long session instead of a fresh one.
- **What a good answer looks like:** A hand-off note short enough to read in a minute and complete enough to continue.

### M05-05 Plan before you build

[Lesson](../../m05-spec-context/05-plan-before-you-build/README.md)

- **The one idea to land:** Review the plan like a design; assumptions hide mistakes.
- **What to say:** Ask the agent for a plan, no edits, and questions first.
- **What to demonstrate:** Find the claim in the plan that is false by running one `grep`.
- **Where learners usually get stuck:** Approving the plan without checking claims; forgetting constraints (no new dependencies).
- **What a good answer looks like:** A corrected PLAN.md and a public API that is unchanged after the work.

### M05-06 Reusable know-how

[Lesson](../../m05-spec-context/06-reusable-know-how/README.md)

- **The one idea to land:** Hoard what you know how to do: examples, prompts, hooks.
- **What to say:** Use a hook when it must happen every time.
- **What to demonstrate:** Run the learner's hook on a bad edit and watch it fire.
- **Where learners usually get stuck:** Hooks that are too big or hidden; examples that do not run.
- **What a good answer looks like:** A review prompt, a small hook and runnable examples, pointed to rather than pasted.

## Discussion questions

1. **What decision did you make in your spec that the agent would have guessed?**
   *Listen for:* a concrete rule such as a tie-break or rounding

2. **When is a task too big?**
   *Listen for:* a diff nobody can review; no single done-when

3. **What did the instruction file change in the second run?**
   *Listen for:* something measurable, such as the command or the style

4. **What would you leave out of the context for your last task?**
   *Listen for:* a specific file or history, with a reason

5. **Which claim in the agent's plan was wrong?**
   *Listen for:* 'unused' functions, files that do not exist

## Live-demo script

Goal: show how a plan claim is checked in one minute. About 8 minutes.

1. Ask the agent for a plan for a small refactor, no edits.
2. Read the plan aloud and underline every claim that could be false.
3. Check one claim with `grep` in the terminal.
4. Correct the plan in PLAN.md and say the correction aloud.
5. Only then say 'go'.

**When the demo goes wrong, use it:** If the plan is flawless, ask the group to find the weakest claim anyway and check it: the habit is the point.

## Checkpoint

Each learner has a spec with criteria and tests, a task breakdown with commits, an instruction file, three context runs and a hand-off note, a corrected plan, and a small toolbox.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M05-01 | 1/5 | 5/5 |
| M05-02 | 2/10 | 10/10 |
| M05-03 | 2/7 | 7/7 |
| M05-04 | 1/7 | 7/7 |
| M05-05 | 8/10 | 10/10 |
| M05-06 | 2/8 | 8/8 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

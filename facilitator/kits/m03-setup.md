# Kit: M03 Setup and your first agentic task

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M03](../../m03-setup/README.md) · **Slides:** [m03-setup.md](../slides/m03-setup.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- choose and set up an agentic editor or CLI, and say what it can read, edit and run
- do the same task by vibe coding and by an engineered route, and compare honestly
- use Git so that any agent change can be seen and undone

## Before the session (your preparation)

- Learners may use different tools: that is expected. Write down the permission model of each tool in the room (what asks, what is automatic).
- Run the M03-02 holdout steps once yourself; they are the surprise of the lesson.
- Have a clean repository ready for the Git demo.

## Session plan

### Session A: tool and first task (M03-01, M03-02) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: plausible and wrong | learners |
| 15 | Talk: what an agentic editor is; permissions | facilitator |
| 10 | Demo: ask the agent to explain a function, then to change it | facilitator |
| 50 | Lab: M03-01 setup and M03-02 same task twice | learners |
| 15 | Debrief: compare round 1 and round 2 | learners |

### Session B: git as a safety net (M03-03) (about 80 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: the agent changed 12 files; which ones? | learners |
| 15 | Talk: status, diff, commit, restore | facilitator |
| 10 | Demo: undo an agent edit three ways | facilitator |
| 35 | Lab: M03-03 | learners |
| 10 | Debrief | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M03-01 Choosing and setting up an agentic editor

[Lesson](../../m03-setup/01-choosing-an-agentic-editor/README.md)

- **The one idea to land:** An agentic tool reads, edits and runs commands in a loop; know its permission prompts.
- **What to say:** Do not recommend one tool; say what to compare.
- **What to demonstrate:** Let the tool run the test suite and read the permission prompt aloud.
- **Where learners usually get stuck:** Clicking 'allow always' without reading; tool setup taking longer than expected.
- **What a good answer looks like:** EXPLAIN.md in the learner's own words; tests pass.

### M03-02 The same task twice: vibe coding vs an engineered approach

[Lesson](../../m03-setup/02-the-same-task-twice/README.md)

- **The one idea to land:** Round 1 'seems to work'; round 2 with a spec and holdout tests reveals what round 1 missed.
- **What to say:** Do not tell them the edge cases; let the holdout tests show them.
- **What to demonstrate:** Reveal the holdout tests after round 1 and read the first failure together.
- **Where learners usually get stuck:** Skipping the spec in round 2 because round 1 'felt fine'.
- **What a good answer looks like:** COMPARE.md with a specific difference, such as an edge case round 1 missed.

### M03-03 Git as your safety net

[Lesson](../../m03-setup/03-git-as-your-safety-net/README.md)

- **The one idea to land:** Commit before you let an agent loose; `diff` and `restore` are your undo.
- **What to say:** Show that the agent's work is a diff you can read.
- **What to demonstrate:** Revert one file with `git restore` and one commit with `git revert`.
- **Where learners usually get stuck:** Not committing before the agent edits; confusing `restore` and `reset`.
- **What a good answer looks like:** A history of small commits and a note on what each undo command does.

## Discussion questions

1. **What did round 1 miss that round 2 caught, and how did you find out?**
   *Listen for:* an edge case revealed by an independent test

2. **What would make you click 'deny' on an agent's request?**
   *Listen for:* specific actions: network, delete, outside the folder

3. **What does your tool do when it is unsure?**
   *Listen for:* honest observation of the tool's behaviour

4. **How would you explain the safety net to a colleague who commits rarely?**
   *Listen for:* commit before delegating; diff after

## Live-demo script

Goal: show an agent making a plausible mistake and Git making it visible. About 8 minutes.

1. Commit a clean state.
2. Ask the agent to 'tidy the CLI'. Let it edit.
3. Run `git status` and `git diff --stat` and read the list aloud: which files did you expect?
4. Restore one unrelated file and keep the rest; run the tests.

**When the demo goes wrong, use it:** If the agent behaves perfectly, edit one file yourself in an unrelated way and ask the room to find it in the diff: it makes the same point.

## Checkpoint

Each learner has a working tool, a EXPLAIN.md, a comparison of two rounds of the same task, and a small commit history.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M03-01 | 2/3 | 3/3 |
| M03-02 | 0/5 | 5/5 |
| M03-03 | 4/12 | 12/12 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

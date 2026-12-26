# Kit: M10 Deployment and Operations

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M10](../../m10-operations/README.md) · **Slides:** [m10-operations.md](../slides/m10-operations.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- deploy a version next to the old one, check it and go back with one command
- plan a data change in steps that old and new code survive
- make failures visible and write a runbook that has been run
- limit an agent on call with code, not with words
- sort updates by risk and keep a maintenance calendar

## Before the session (your preparation)

- Run the M10-01 lab once on the kind of computer your learners use: it starts real processes on local ports, and a strict firewall may ask for permission.
- Read the safety note of M10-04 aloud before the lab: all tools are fakes, and the planted line could only write a file named `PWNED.txt`.
- Ask people with on-call experience whether they want to tell a short story (without names).

## Session plan

### Session A: deploy and undo (M10-01, M10-02) (about 110 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: how would you go back right now? | learners |
| 15 | Talk: versions side by side; expand and contract | facilitator |
| 70 | Labs: M10-01, M10-02 | learners |
| 15 | Debrief: which step has no way back? | learners |

### Session B: see and limit (M10-03, M10-04) (about 115 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: which error would nobody notice? | learners |
| 15 | Talk: one event per request; the gate | facilitator |
| 75 | Labs: M10-03, M10-04 | learners |
| 15 | Debrief: the two refused proposals | learners |

### Session C: maintain (M10-05) (about 75 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: what do you keep alive that nobody uses? | learners |
| 10 | Talk: update policy and calendar | facilitator |
| 45 | Lab: M10-05 | learners |
| 10 | Debrief: what will you delete? | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M10-01 Deploying what an agent built

[Lesson](../../m10-operations/01-deploying-what-an-agent-built/README.md)

- **The one idea to land:** A new version must prove itself before it gets users, and the old one stays installed.
- **What to say:** The check asks for the version, not only for '200'.
- **What to demonstrate:** Deploy 1.0.0 and 1.1.0, let 1.2.0 be refused, roll back.
- **Where learners usually get stuck:** Processes that stay alive after a failed check.
- **What a good answer looks like:** A DEPLOY.md that a stranger could follow at night.

### M10-02 Releases you can undo

[Lesson](../../m10-operations/02-releases-you-can-undo/README.md)

- **The one idea to land:** Old and new code run at the same time, so every step must work for both.
- **What to say:** Look for the step that has no way back, and put a person there.
- **What to demonstrate:** Run the one-line rename and let version 1 crash.
- **Where learners usually get stuck:** Thinking the tests would have shown it.
- **What a good answer looks like:** A plan that says for each step which versions run and how to go back.

### M10-03 Code you can operate

[Lesson](../../m10-operations/03-code-you-can-operate/README.md)

- **The one idea to land:** A failure nobody can see is worse than a crash.
- **What to say:** Which question must the log answer?
- **What to demonstrate:** Call the original service with an empty group: status 200 and an empty body.
- **Where learners usually get stuck:** Logging the whole request.
- **What a good answer looks like:** A runbook whose commands have been run.

### M10-04 An agent on call (AIOps)

[Lesson](../../m10-operations/04-an-agent-on-call/README.md)

- **The one idea to land:** The agent proposes, code decides, a person approves what has lasting effect.
- **What to say:** The explanation of the agent is not evidence.
- **What to demonstrate:** Replay the session and read the audit file aloud.
- **Where learners usually get stuck:** Putting the limits into the prompt.
- **What a good answer looks like:** A review that explains the two refused proposals.

### M10-05 Maintenance with agents

[Lesson](../../m10-operations/05-maintenance-with-agents/README.md)

- **The one idea to land:** Decide the policy before the update arrives, and keep the agent's instructions true.
- **What to say:** Security fixes do not wait; brand-new versions do.
- **What to demonstrate:** Run the stale check on a real instruction file.
- **Where learners usually get stuck:** A calendar with 'the team' as owner.
- **What a good answer looks like:** A table with intervals, owners and evidence, and one thing that was dropped.

## Discussion questions

1. **How would you go back right now if the last release of your project were broken?**
   *Listen for:* a command, a person, a time; or an honest 'we could not'

2. **Which step of your last database change had no way back?**
   *Listen for:* dropping, renaming, overwriting data; who approved it

3. **Which error in your system would nobody notice?**
   *Listen for:* swallowed exceptions, wrong answers with status 200

4. **What may an agent do at three in the morning without asking?**
   *Listen for:* reading; perhaps one harmless action with a maximum

## Live-demo script

Goal: show a refused release and a rollback. About 10 minutes.

1. Deploy `1.0.0` and `1.1.0` of the M10-01 lab with the reference `deploy.py`.
2. Ask the group what will happen with `1.2.0`; then run it.
3. Show `--status`: the old version is still live.
4. Roll back, and let somebody measure the time.
5. Ask: what would we do now if the new version had changed the database?

**When the demo goes wrong, use it:** If a deployment is refused for a reason you did not expect, read the reason aloud and find the cause together. The old version is still live, and that is the message.

## Checkpoint

Each learner has a working deployment script with a DEPLOY.md, a step-by-step data plan, a runbook that runs, a policy with a review of the agent's session, and a maintenance calendar.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M10-01 | 0/12 | 12/12 |
| M10-02 | 0/12 | 12/12 |
| M10-03 | 1/12 | 12/12 |
| M10-04 | 0/11 | 11/11 |
| M10-05 | 0/10 | 10/10 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

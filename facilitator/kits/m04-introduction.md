# Kit: M04 Introduction to Agentic Engineering

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M04](../../m04-introduction/README.md) · **Slides:** [m04-introduction.md](../slides/m04-introduction.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- define agentic engineering and place a task on the vibe-to-engineering spectrum
- walk a change through the seven phases and name the artifact and owner of each
- describe the agent loop and the context window, and name four ways an agent goes wrong
- review an agent's pull request, give a verdict and defend it with evidence

## Before the session (your preparation)

- Prepare three real small tasks from your own work for the vibe-or-engineer discussion.
- Run `python setup_branches.py` in the M04-04 lab so you know which branch hides which flaw. Do not reveal it.
- For M04-03, check that each learner's tool can run a short request in a fresh session.

## Session plan

### Session A: what and who owns what (M04-01, M04-02) (about 95 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: 'ship it' | learners |
| 15 | Talk: spectrum; seven phases and artifacts | facilitator |
| 10 | Demo: place one of your tasks on the spectrum and say why | facilitator |
| 45 | Labs: M04-01 ten decisions, M04-02 one feature through the phases | learners |
| 15 | Debrief: where did you disagree with the answer key? | learners |

### Session B: how it works and what you owe (M04-03, M04-04) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: same request, different answers | learners |
| 15 | Talk: the loop, the context window, failure modes; the three duties | facilitator |
| 10 | Demo: review one planted-flaw diff aloud | facilitator |
| 50 | Labs: M04-03 four runs, M04-04 three pull requests | learners |
| 15 | Debrief: whose verdict differed and why | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M04-01 What agentic engineering is, and when vibe coding is fine

[Lesson](../../m04-introduction/01-what-agentic-engineering-is/README.md)

- **The one idea to land:** Match the care to the stakes; code is cheap, trust is not.
- **What to say:** Say that vibe coding is fine for throwaways. Make sure no one leaves thinking it is a sin.
- **What to demonstrate:** Read one of the lab's ten tasks aloud and decide with the group.
- **Where learners usually get stuck:** Treating the answer key as the only right answer; deciding by 'size' instead of who is hurt.
- **What a good answer looks like:** A reason that names a fact: who depends on it, how long it lives, whether you can see it is right.

### M04-02 The agentic SDLC

[Lesson](../../m04-introduction/02-the-agentic-sdlc/README.md)

- **The one idea to land:** Seven phases, each with an artifact and an owner; no artifact, no phase.
- **What to say:** Draw the seven boxes and ask the group which the agent mostly does.
- **What to demonstrate:** Show the lab's REQUEST.md and the first artifact the learner writes.
- **Where learners usually get stuck:** Skipping the context and verification artifacts; letting the agent write the spec.
- **What a good answer looks like:** A short artifact per phase in `docs/`, written by the learner.

### M04-03 How a coding agent works, in brief

[Lesson](../../m04-introduction/03-how-a-coding-agent-works/README.md)

- **The one idea to land:** A loop with a limited memory; output varies; checks do not.
- **What to say:** Keep it brief and point to AI Odyssey M19 for depth.
- **What to demonstrate:** Run the same request twice in front of the group and diff the results.
- **Where learners usually get stuck:** Expecting identical outputs; blaming the model for a context problem.
- **What a good answer looks like:** Four saved results and a comparison that notes one concrete difference.

### M04-04 The engineer's job

[Lesson](../../m04-introduction/04-the-engineers-job/README.md)

- **The one idea to land:** You own what you merge: quality, verdict, answerability.
- **What to say:** Say 'green tests are the start of a review'.
- **What to demonstrate:** Review one pull request aloud: diff first, then the description.
- **Where learners usually get stuck:** Trusting the description; approving because CI is green.
- **What a good answer looks like:** A verdict and a reason per PR, backed by something the learner ran.

## Discussion questions

1. **Where on the spectrum was your last agent-assisted task, and was that the right place?**
   *Listen for:* a stakes-based reason, not 'it felt fine'

2. **Which SDLC phase has no artifact in your current practice?**
   *Listen for:* context and verification are the usual gaps

3. **When has an agent been confidently wrong for you?**
   *Listen for:* invented APIs, scope creep, 'done' with failing tests

4. **What evidence would convince you that a bug fix is real?**
   *Listen for:* a test that fails without the change, reproduced output

5. **Is 'block' ever unfriendly?**
   *Listen for:* a specific reason and what would make it a yes

## Live-demo script

Goal: review a diff aloud, so learners see the order: diff, then evidence, then description. About 10 minutes.

1. Open the diff of one of the lab's pull requests; do not read the description yet.
2. Say aloud: which files, which shape, what is not here.
3. Run the tests on the branch; open the test that was added and read its assertions.
4. Read the description last and mark each claim true, false or unchecked.
5. State the verdict and the one sentence that would turn it into a yes.

**When the demo goes wrong, use it:** If you cannot find a flaw you planted, say so: 'I would not approve what I cannot check' is the lesson. Show how you would find out.

## Checkpoint

Each learner has filled the ten-decision table, the seven-phase artifacts, four saved agent results with a comparison, and three pull request reviews with verdicts and evidence.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M04-01 | 1/13 | 13/13 |
| M04-02 | 1/11 | 11/11 |
| M04-03 | 1/7 | 7/7 |
| M04-04 | 2/11 (3/11 after `setup_branches.py`) | 11/11 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

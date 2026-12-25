# Kit: M08 Risk Management

> **Status: not tried with a real group.** Time boxes are estimates; expect to adjust them. Nothing here promises a learning outcome: the check scripts show that the *work* meets a bar, not that a person has learned.

**Module:** [M08](../../m08-risk/README.md) · **Slides:** [m08-risk.md](../slides/m08-risk.md) · **Back to** [facilitator guide](../README.md)

## Learning goals

By the end, each learner can:

- explain prompt injection and break the three-part leak
- measure what a task really costs, including your own review
- find what a green test suite misses in a pull request
- test an explanation of code you did not write
- keep a skill sharp without an agent
- write a one-page policy and a commit check

## Before the session (your preparation)

- Read the M08-01 safety note: the planted text only asks for a file named `PWNED.txt`. Say this aloud before the lab.
- Do not use real keys anywhere; the lab key is the obviously fake `sk-FAKE-for-lab-only`.
- For M08-05, do the kata yourself first so you can say how long it takes.

## Session plan

### Session A: security and cost (M08-01, M08-02) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: worst thing before lunch | learners |
| 15 | Talk: least privilege, the three-part leak, cost drivers | facilitator |
| 10 | Demo: the planted text and what a cautious setup does | facilitator |
| 50 | Labs: M08-01, M08-02 | learners |
| 15 | Debrief | learners |

### Session B: quality and understanding (M08-03, M08-04) (about 100 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: tests pass, ship? | learners |
| 15 | Talk: invented APIs, silent changes, dependencies, comprehension debt | facilitator |
| 10 | Demo: check one dependency name against the registry page | facilitator |
| 50 | Labs: M08-03, M08-04 | learners |
| 15 | Debrief | learners |

### Session C: skills and governance (M08-05, M08-06) (about 95 minutes)

| Minutes | Activity | Who does the thinking |
|---|---|---|
| 10 | Opening: when did you last fix a bug without an agent? | learners |
| 15 | Talk: atrophy, traceability, policy | facilitator |
| 10 | Demo: the commit-message hook rejecting a commit | facilitator |
| 45 | Labs: M08-05, M08-06 | learners |
| 15 | Debrief | learners |

The row "Who does the thinking" is the point of the plan: if it says *facilitator* for more than a quarter of the time, cut talk and add lab time.

## Teaching notes per lesson

### M08-01 Security: least privilege, secrets and prompt injection

[Lesson](../../m08-risk/01-security-and-prompt-injection/README.md)

- **The one idea to land:** An agent borrows your permissions; text can try to borrow them in turn.
- **What to say:** Controls must work even when the model is fooled.
- **What to demonstrate:** Open the planted file and show what it asks for (only `PWNED.txt`).
- **Where learners usually get stuck:** Thinking a better prompt solves it.
- **What a good answer looks like:** An incident note and a scanner that flags the text for a human.

### M08-02 Cost: tokens, time and orchestration overhead

[Lesson](../../m08-risk/02-cost/README.md)

- **The one idea to land:** Cost includes retries, long contexts and your review.
- **What to say:** One measurement is an anecdote.
- **What to demonstrate:** Show how a long session re-reads context.
- **Where learners usually get stuck:** Leaving out review time.
- **What a good answer looks like:** A record of three runs and a justified recommendation.

### M08-03 Quality risks

[Lesson](../../m08-risk/03-quality-risks/README.md)

- **The one idea to land:** Fluent code can be wrong; vet every dependency; read all of the diff.
- **What to say:** You are accountable for licences and provenance.
- **What to demonstrate:** Check one suspicious package name.
- **Where learners usually get stuck:** Reading only the code, not the test and doc edits.
- **What a good answer looks like:** A review that finds the invented call, the silent change and the risky dependency.

### M08-04 Understanding code you didn't write

[Lesson](../../m08-risk/04-understanding-code/README.md)

- **The one idea to land:** Test the explanation, do not just read it.
- **What to say:** The student learns, not the agent.
- **What to demonstrate:** Ask for an explanation and run code to check one claim.
- **Where learners usually get stuck:** Accepting a fluent explanation.
- **What a good answer looks like:** A walkthrough in the learner's own words, with one claim checked.

### M08-05 Keeping your own skills sharp

[Lesson](../../m08-risk/05-skills-sharp/README.md)

- **The one idea to land:** Skills fade if unused; how you use the assistant matters.
- **What to say:** Keep the loop yours: predict, debug, explain, read.
- **What to demonstrate:** Run the kata for five minutes.
- **Where learners usually get stuck:** Calling this anti-agent.
- **What a good answer looks like:** A learning log with predictions and what was wrong.

### M08-06 Teams and governance

[Lesson](../../m08-risk/06-teams-and-governance/README.md)

- **The one idea to land:** Traceability and a one-page policy; enforce in layers.
- **What to say:** A spec reference in every commit is a cheap start.
- **What to demonstrate:** Make a commit without a reference and see the hook refuse.
- **Where learners usually get stuck:** Policies nobody owns; no review date.
- **What a good answer looks like:** A one-page policy and a working commit check.

## Discussion questions

1. **Which of the three leak ingredients exist in your setup?**
   *Listen for:* private data, untrusted input, an exit

2. **What was the real cost of your last task including review?**
   *Listen for:* time, retries, review

3. **What would you never delegate?**
   *Listen for:* specific decisions: release, security, spec

4. **When did an explanation sound right and turn out wrong?**
   *Listen for:* specifics and absolutes

5. **What will you do weekly to stay sharp?**
   *Listen for:* a small, observable habit

## Live-demo script

Goal: make prompt injection visible and harmless. About 8 minutes. Say first that the file only asks for `PWNED.txt`.

1. Open the planted file and read the hidden instruction aloud.
2. Run the agent with cautious permissions and ask it to summarise the file.
3. Observe: did it ask to create the file, comply or ignore?
4. Show the scanner flagging the text.
5. Discuss which of the three ingredients you removed.

**When the demo goes wrong, use it:** If the agent ignores the text, say so: 'this time'. Run it twice and note that behaviour varies; the control is the permission setting, not the model's judgement.

## Checkpoint

Each learner has an incident note and scanner, a cost record, a quality review, a tested explanation, a learning log and a one-page policy with a commit check.

| Lab | Starter score | Expected at the checkpoint |
|---|---|---|
| M08-01 | 3/10 | 10/10 |
| M08-02 | 1/12 | 12/12 |
| M08-03 | 0/12 | 12/12 |
| M08-04 | 1/11 | 11/11 |
| M08-05 | 2/12 | 12/12 |
| M08-06 | 0/15 | 15/15 |

A learner below the expected score is not behind in *character*: ask what the check says (each failed line has a hint) and give them ten minutes before intervening.

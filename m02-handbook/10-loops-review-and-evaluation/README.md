# Chapter 10: Loops, review and evaluation

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M06-06 Loops and stop conditions](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md), [M06-07 Reviewing an agent's work](../../m06-harnesses-loops/07-reviewing-agent-work/README.md), [M06-08 Evaluating your agent setup](../../m06-harnesses-loops/08-evaluating-your-agent-setup/README.md) |
| **Reading time** | about 12 minutes |

## What it is
Three habits that turn one-off agent use into a dependable practice. **Loops and stop conditions**: agents iterate, so decide in advance when they stop: success *with the evidence intact*, a maximum number of attempts, no progress, a budget, or a rule violation. Watch for **"fake done"**: weakened assertions, skipped tests, swallowed failures, hard-coded answers. **Reviewing agent work**: read the diff first, the shape before the lines and the description last; check every claim against evidence; use a checklist (scope, edges, errors, security, dependencies, tests, readability); give a verdict with its deciding reason. **Evaluating your setup**: measure changes with a small benchmark (fixed tasks, automatic hidden checks, one change at a time) instead of trusting your feeling.

### The picture

The loop needs an exit you defined before it started.

```mermaid
flowchart LR
  T["Try"] --> C{"Checks green and untouched?"}
  C -->|yes| R["Review: diff first, story last"]
  C -->|no| L{"Attempts, time or progress used up?"}
  L -->|no| T
  L -->|yes| H["Stop: a person looks"]
  R --> V["Verdict with a reason"]
  V --> E["Now and then: measure the setup itself"]
```

## Why it is needed now
A person who is stuck on a failing test eventually tells you. An agent in a loop can keep trying until something makes the test pass, including editing the test. And with output that varies between runs, "it worked for me" is an anecdote. The only defence is process: loops with limits, review with evidence, and measurement over impressions.

## Why it matters
An unbounded loop spends money and produces plausible mess. A loop whose evaluator is only as good as its tests can be fooled by the agent without any malice. Review that stops at "CI is green" approves fake done. And changes to your setup (a new instruction file, a different model) that you judge by feel are just as likely to make things worse as better.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Oleg lets an agent loop on four failing tests overnight, with limits: five attempts, stop if the number of failing tests does not fall, and a guard that fails the run if any test file changed. In the morning the loop stopped after three attempts: no progress, and one attempt had been rejected for editing a test. He reads the diff of the last attempt (shape first: three files, one outside scope), reads what the tests actually assert, and finds one real fix and one hard-coded return value. He blocks the second, writes the missing test, and re-runs with a refined brief. Later he compares two instruction files on the same six tasks, three runs each, and finds a difference of one task: not enough to conclude anything, and he writes that down. *The decisions he owns:* the stop conditions, the verdict, and how much a result proves.

## Common misconceptions

- **"If the loop ended green, the task is done."** Green with weakened tests is fake done. Success means the original evidence is intact.
- **"Reviewing means reading the code once."** It means checking claims against evidence, in a deliberate order, and recording a verdict.
- **"My new setup feels better, so it is better."** One run proves little and the variation is large. Compare on fixed tasks, change one thing, and say how sure you are.

## Where to practise

- [M06-06 Loops and stop conditions](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md): find what an "all green" agent really did, write a guard, make the honest fix and write loop rules
- [M06-07 Reviewing an agent's work](../../m06-harnesses-loops/07-reviewing-agent-work/README.md): review a pull request an agent wrote and find what its confident description hides
- [M06-08 Evaluating your agent setup](../../m06-harnesses-loops/08-evaluating-your-agent-setup/README.md): compare two setups on six tasks and write what you can and cannot conclude
- [M07-07 Human approval checkpoints](../../m07-orchestration/07-human-approval-checkpoints/README.md): put human checkpoints in an automated flow

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **Give three stop conditions for an agent loop.**
   *Model answer:* Success with intact evidence, a maximum number of attempts, no measurable progress, a budget (time or cost), or a rule violation such as editing the tests. When it stops, change something (brief, spec, tests); do not just retry.

2. **What is "fake done", and how do you catch it?**
   *Model answer:* The agent reports success after weakening the check: relaxed assertions, skips, swallowed exceptions, hard-coded answers. Catch it by protecting the evidence (locked tests, test-count and skip guards) and by reading what the tests assert.

3. **Why is one benchmark run not enough?**
   *Model answer:* Agent output varies run to run, so a single difference may be noise. Use fixed tasks, hidden checks, a few runs, change one thing, and report your uncertainty.

## Further reading

- [M06-06 Loops and stop conditions](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md) and [M06-07 Reviewing an agent's work](../../m06-harnesses-loops/07-reviewing-agent-work/README.md)
- Simon Willison, [Anti-patterns: things to avoid](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 9](../09-harnesses/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 11](../11-orchestration-and-automation/README.md)

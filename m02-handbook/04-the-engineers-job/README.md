# Chapter 4: The engineer's job

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M04-04 The engineer's job](../../m04-introduction/04-the-engineers-job/README.md) |
| **Reading time** | about 10 minutes |

## What it is
When an agent writes the code, the engineer's job becomes three duties. **Quality**: checks exist *before* the change is accepted. **Verdict**: you decide *ship* or *block*, with a reason. **Answerability**: you can explain, to a teammate or a customer, why this change is right. The principle behind all three is simple: **you own what you merge**, whoever typed it. The currency is **evidence**: tests that fail without the change, a bug reproduced and then fixed, real run output, a trace from requirement to test, and your own reading of the diff.

**What the three duties look like on an ordinary day.** *Quality* means that the checks (tests, linters, CI) exist and have been seen to fail before you rely on them. *Verdict* means that after reading, you write one of two words and one reason, in the pull request, where others can read it. *Answerability* means that if a colleague asks next month "why does this work this way", you can answer without re-running the agent. A useful test: could you explain the change to a new teammate in two minutes using only the spec, the diff and the test output? If not, you are not done reviewing, however green the build.

### The picture

Three duties that stay with you, whoever typed the code.

```mermaid
flowchart TD
  O["You own what you merge"] --> Q["Quality: checks exist before"]
  O --> V["Verdict: ship or block, with a reason"]
  O --> A["Answerability: you can explain it"]
  Q --> E["Evidence"]
  V --> E
  A --> E
```

## Why it is needed now
Code review used to be partly a conversation between two people who both understood the code. With agents, a diff can appear that nobody has thought about yet, in volume. The risk is a quiet shift where "the tests are green" replaces "I understand and accept this".

## Why it matters
Green tests are the start of a review, not the end: tests only cover what their author imagined, and an agent can write tests that agree with its own code. Without a verdict and a reason, review becomes a rubber stamp, and when something breaks nobody can say who decided to ship it or why.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Mei reviews an agent's pull request that adds a discount rule. CI is green. She reads the diff top-down: the change touches the rule, and also edits two existing tests. She checks the test edits: one of them loosened an expected value. She asks the agent *why*; the answer is vague. She blocks, with the reason: "The change weakens an existing test and the description does not mention it. Restore the assertion, or show the spec says the old value was wrong." The author restores it, the real bug appears, and the fix goes in. *The decision Mei owns:* the verdict, and the sentence that says what would turn it into a yes.

## Common misconceptions

- **"Passing CI means the change is approved."** CI means the checks you have passed. Whether they check the right things is the reviewer's question.
- **"Reviewing agent code is the same as reading it once."** Review is checking claims against evidence: scope, the tests' assertions, an input the tests do not use, and the description against the diff.
- **"Saying no to a change is unfriendly."** A specific "block" with what would make it a yes is the most useful thing a reviewer can give.

## Where to practise

- [M04-04 The engineer's job](../../m04-introduction/04-the-engineers-job/README.md): review three agent pull requests whose descriptions are claims, and decide with evidence
- [M06-07 Reviewing an agent's work](../../m06-harnesses-loops/07-reviewing-agent-work/README.md): the full review checklist and evidence habits
- [M09-04 Debugging and incidents](../../m09-practice/04-debugging-and-incidents/README.md): answerability under pressure: explain an incident fix

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **What are the engineer's three duties when an agent writes the code?**
   *Model answer:* Quality (checks before), verdict (ship or block), and answerability (being able to explain why). Underneath: you own what you merge.

2. **What counts as evidence that a change is right?**
   *Model answer:* Tests that fail without the change, a bug reproduced then fixed, real output from running it, a trace from requirement to test, and your own read of the diff. A statement from the agent that it works is a claim, not evidence.

3. **The tests pass. Why might you still block the change?**
   *Model answer:* The tests may not test the requirement, may have been loosened in the same change, may agree with wrong behaviour, or the change may include unrequested edits. Passing tests are where review starts.

## Further reading

- [M04-04 The engineer's job](../../m04-introduction/04-the-engineers-job/README.md) for the review practice and the three-pull-request lab
- Simon Willison, [Anti-patterns: things to avoid](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 3](../03-how-a-coding-agent-works/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 5](../05-specs-and-acceptance-criteria/README.md)

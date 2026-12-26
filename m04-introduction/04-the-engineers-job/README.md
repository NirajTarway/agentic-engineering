# M04-04 The engineer's job: quality, the ship/block verdict and answerability

| | |
|---|---|
| **Objectives** | state the engineer's three duties for agent-made work (quality, the verdict, answerability); say what counts as evidence; review an agent's pull request like a teammate's; know when to say no |
| **Prerequisites** | [M04-01](../01-what-agentic-engineering-is/README.md) to [M04-03](../03-how-a-coding-agent-works/README.md), [M03-03](../../m03-setup/03-git-as-your-safety-net/README.md) (reading a diff) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git |

## Why it matters

When an agent writes the code, one thing does not move: **you own what you merge.** If it breaks production, "the AI wrote it" is not an answer to your team, your users or your manager. The agent cannot be asked "why did you do this?" in a meeting, or be responsible for a customer's lost data. You can. So the engineer's job is not typing any more. It is deciding what is safe to ship, and being able to explain why.

## Intuition

A pilot uses autopilot for most of a flight. The pilot is still the one who answers for the flight. They watch the instruments, set the limits before take-off, and decide to land or divert. Nobody asks the autopilot for the incident report.

### The picture

From "it is done" to a verdict you can defend.

```mermaid
flowchart LR
  C["Agent says: done"] --> D["Read the diff"] --> T["Do the tests check behaviour?"] --> X["Try an input the tests do not use"] --> E{"Is there evidence for every claim?"}
  E -->|yes| S["Ship, and be able to say why"]
  E -->|no| B["Block, and say what is missing"]
```

## Concepts

Addy Osmani, writing about engineers who "own the outer loop", names three duties. They make a good frame for the job:

| Duty | What it means | In practice |
|---|---|---|
| **Quality** | the checks you set up *before* the agent runs | tests, linters, specs, CI: the evidence-producing machinery (Module M06) |
| **Verdict** | the final decision: ship, block, redirect, narrow, or reject | you read the evidence and decide; the agent does not |
| **Answerability** | being able to explain why the change was made, why it is safe, and what happens if it is wrong | notes, a clear PR description, a diff you understood |

**You own what you merge.** If you can't explain a change, it does not go in. Osmani's rule of thumb is that if you cannot explain what a module does, it does not go in.

**What counts as evidence?** "The agent said it works" is a claim. These are evidence:

| Evidence | Why it counts |
|---|---|
| a test that **fails without the change** and passes with it | it proves the test is *about* the change (the red/green idea from M03-02) |
| a **reproduced bug that no longer reproduces** | you saw it fail, then saw it fixed |
| **logs or output** from actually running the code | not just reading it (Willison: code that has never been executed works by luck) |
| a **traceable link** from requirement to test | someone can follow "the ticket said X" to "this test checks X" |
| your own **read of the diff** | the part no tool can do for you |

**Reviewing an agent's diff like a teammate's pull request.** Same standards, with extra suspicion in four places:

1. **Does it do what was asked, and only that?** (Scope creep is common; M03-03.)
2. **Do the tests test the *behaviour*, or just what the code happens to do?** An agent's own tests can share its blind spots, because they come from the same understanding.
3. **Try an input the tests don't use.** Edge cases, empty input, two of the same thing at once.
4. **Compare the description with the diff.** "Handles all cases" is a claim; find one that is not handled.

Willison names the opposite as an anti-pattern: filing a pull request with code you haven't reviewed yourself, which just delegates the real work to the next person. **Never open or merge what you haven't reviewed.**

**When to say no.** Request changes, or block, when: the change is out of scope; you can't explain it; the evidence is thin (green tests that don't test the claim); it touches something risky without a reason; or it mixes unrelated changes so you can't review them one by one. "No, but here is what would make it a yes" is a complete review.

## Walkthrough (an example)

Priya reviews an agent's PR for a `settle_up` function. The description says "Handles all cases. 23 tests pass."

1. **Reads the scope.** One new file and one test file. In scope.
2. **Runs the tests.** `23 passed`: the start, not the verdict.
3. **Reads the loop.** She sees `if debtors[i][1] == 0: ... elif creditors[j][1] == 0: ...`. The `elif` means that when a debtor and a creditor both reach zero at the same moment, only one pointer moves. She wonders what happens next.
4. **Tries it.** Four people: two owed 10.00, two owing 10.00. The result contains a payment of **0 cents**. The tests had at most three people, so the case is untested, and "handles all cases" is not true.
5. **Writes the verdict.** *Request changes.* Reason: a zero-cent payment appears when both sides clear together; the description overstates the coverage; please fix and add a four-person test. She did not rewrite it herself. She named the failure and the missing test.

Look at what the agent's own tests missed: they were written *from* the code's idea of the problem. That is why the review, and the evidence you gather yourself, matter.

## In your tool

Reviewing is mostly plain git and reading, and works the same in every tool:

| Task | How |
|---|---|
| see which files changed | `git diff --stat main..branch` |
| read every change | `git diff main..branch`, or your editor's diff view |
| run the change | `git switch branch`, then your tests |
| record the review | a plain `REVIEW.md`, or the review feature of your Git hosting site |

Many editors and hosting sites can also run an AI review. That is a second reader, not the verdict: M07-06 covers it. Not checked against any specific tool for this lesson.

## Common mistakes

1. **Approving because the tests are green.** Ask what the tests do *not* cover.
2. **Accepting the description.** It is written by the same agent that wrote the code.
3. **Reviewing only the feature.** The unrelated change is often in another file.
4. **Rewriting it all yourself** instead of saying what is wrong. You lose the point of delegation and the record of why.
5. **Rubber-stamping small PRs.** Small is easy to read, so read it.
6. **Letting the agent be the reviewer of its own work.** A second opinion is useful; it is not the verdict (M06-07).
7. **Vague reasons**: "looks fine" or "needs work". Name the file, the input, the missing test.

<details>
<summary>Optional deep dive: why not just add more checks?</summary>

Quality (the checks) is half the job, and Module M06 builds it. But checks encode what you already thought of. The verdict covers what you didn't: a change that passes every check and is still wrong for the product, the team or the risk. And answerability exists because a person will eventually ask "why?". Automated checks cannot answer that, so the engineer who merged it must.
</details>

## Summary and key takeaways

- **You own what you merge.** Three duties: **quality** (checks before), **verdict** (ship or block), **answerability** (explain why).
- **Evidence** beats claims: tests that fail without the change, reproduced-then-fixed bugs, real run output, a trace from requirement to test, and your own read of the diff.
- Review agent diffs like a teammate's: scope, test quality, an input the tests don't use, and description vs diff.
- **Green tests are the start of a review, not the end.**
- Saying no, with a specific reason and what would make it a yes, is part of the job.

## Further reading

Checked on **2026-12-23** (pages read for this lesson).

- Addy Osmani, [Own the outer loop](https://www.oreilly.com/radar/own-the-outer-loop/), O'Reilly Radar (quality, verdict, answerability)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/) (review each diff with the same rigour as a teammate's PR)
- Simon Willison, [Anti-patterns: things to avoid](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/) (unreviewed code on collaborators)
- Simon Willison, [Agentic manual testing](https://simonwillison.net/guides/agentic-engineering-patterns/agentic-manual-testing/)

## Navigation

Previous: [M04-03 How a coding agent works](../03-how-a-coding-agent-works/README.md) · Module: [M04](../README.md) · Next: [M05-01 Writing specs and acceptance criteria](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M04](../../study/interview/m04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

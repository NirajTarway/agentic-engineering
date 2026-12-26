# M09-04 Debugging and incidents with an agent: reproduce, isolate, fix, prove

| | |
|---|---|
| **Objectives** | turn a bug report into a proven fix: reproduce with a failing test first; isolate with `git bisect` and logs; fix the cause; prove the fix and that nothing else broke; write a short blameless incident report; avoid the agent's "shotgun fixes" |
| **Prerequisites** | [M06-01](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md), [M06-06](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md), [M08-05](../../m08-risk/05-skills-sharp/README.md), [M09-03](../03-brownfield-change/README.md) |
| **Time** | about 3 to 4 hours |
| **Tools** | Python 3.11+, git, an agent tool |

This lesson is **less guided**: goals and checkpoints, not exact prompts.

## Why it matters

An agent can read a stack trace and propose a patch in seconds. That speed is a trap when the patch hides the symptom instead of fixing the cause, or when nobody can show the bug is gone. The four verbs (reproduce, isolate, fix, prove) are what turn a fast guess into an engineering result, and they are exactly where your own judgement matters most (M08-05).

## Intuition

A doctor does not treat a cough with the first drug that sounds right. They reproduce the symptom, narrow down the cause, treat it, and check that the symptom is gone and nothing new has appeared. The note in the file is what the next doctor reads.

### The picture

Four steps, in order. Skipping the first is how shotgun fixes begin.

```mermaid
flowchart LR
  R["Reproduce: a failing test"] --> I["Isolate: bisect, one hypothesis at a time"] --> F["Fix the cause"] --> P{"Prove: the test passes, and a wider probe"}
  P -->|no| I
  P -->|yes| W["Blameless report and prevention"]
```

## Concepts

1. **Reproduce first.** Write a test that fails because of the bug, using the data from the report. It proves the bug is real, it tells you what "fixed" means, and it stays as a regression test. A failing test for the *right reason* (an assertion about the wrong value, not an import error) is the aim.
2. **Isolate.** Narrow down *where* and *when*. Logs show which inputs are wrong and which are right (the lab's log shows 19.99 wrong, 12.50 right: what do the wrong ones have in common?). `git bisect` finds the first commit where a test goes from passing to failing, by halving the history: `git bisect start BAD GOOD`, then `git bisect run <command>`, then `git bisect reset`.
3. **Fix the cause.** Ask the agent for the cause and the smallest change, not for a patch for the symptom. Review the diff (M06-07): one file, a few lines, no edits to old tests.
4. **Prove.** The repro test fails on the bad commit, passes on its parent and on HEAD; the whole suite passes; old tests are unchanged; a wider probe (more inputs than the report's) passes.
5. **Write it down, blamelessly.** Summary, timeline, root cause, how it was found, the fix, prevention actions, what went well and what did not. Describe the system and the process, never "who". The aim is that it cannot happen the same way again.

**Shotgun fixes.** The agent changes several things at once, rounds the result, special-cases the failing amounts, or edits the test so it passes. They can make a repro test green and leave the cause in place. A narrow fix with a stated cause is the defence; a wider probe and a property test are the proof.

**Bisect pitfalls (all met while building this lesson's lab).**
- A test that is **committed** at HEAD does not exist in old commits, so bisect sees "no tests" and calls every old commit bad. Keep the repro test untracked while you bisect.
- A test that needs a feature added later (a currency that did not exist yet) makes bisect blame the commit that added the feature. Use only features that existed in the old commits.
- Always `git bisect reset` afterwards.

## Walkthrough (an example)

Hana reads the log and notices the wrong amounts are 19.99, 1.15 and 1.005, while 12.50 and 7.25 are fine. She writes a failing test with those amounts, runs it, and sees an assertion, not an import error. She keeps it untracked and runs `git bisect run`; it names "Speed up parsing: avoid Decimal". Her agent first suggests rounding the float result; she asks instead what the commit changed and why that matters, and gets the explanation about binary fractions. The fix restores Decimal in three lines. She commits the test, then the fix, runs the whole suite and a wider probe, and writes the incident report with a prevention item: a property test against a Decimal reference.

## In your tool

Nothing is tool-specific. Whether your tool can run `git bisect` for you, or how it handles long debugging sessions, was **not checked**; do the bisect yourself at least once so that you know what it does.

## Common mistakes

1. **Fixing before reproducing.**
2. **Accepting a patch for the symptom.**
3. **Bisecting with a committed test** (every old commit looks bad).
4. **Editing the old tests to make them pass.**
5. **Proving the fix only with the report's own examples.**
6. **A write-up that names a person instead of a gap.**

## Summary and key takeaways

- **Reproduce, isolate, fix, prove**, in that order.
- A failing test first; `git bisect` to find the commit; a small fix for the cause.
- Beware **shotgun fixes**; prove with a wider probe.
- Write a **blameless** report with prevention actions.
- The student learns, not the agent: you hold the hypothesis, the agent helps test it.

## Further reading

- Git documentation: [`git bisect`](https://git-scm.com/docs/git-bisect) (the page was not re-read for this lesson; the commands used here were run in the lab's build)
- [M08-05 Keeping your own skills sharp](../../m08-risk/05-skills-sharp/README.md)

## Navigation

Previous: [M09-03 Brownfield](../03-brownfield-change/README.md) · Module: [M09](../README.md) · Next: [M10-01 Deploying what an agent built](../../m10-operations/01-deploying-what-an-agent-built/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M09](../../study/interview/m09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

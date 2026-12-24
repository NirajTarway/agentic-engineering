# M06-02 Greenfield: a small service from spec to release

| | |
|---|---|
| **Objectives** | use everything end to end on a new codebase: spec, tasks, instruction file, test-first, static checks, CI, review, and a release (tag and notes); keep ownership of every artifact while the agent implements |
| **Prerequisites** | M02 to M05 (the whole course so far), especially [M02](../../m02-spec-context/README.md), [M03-01](../../m03-harnesses-loops/01-tests-as-definition-of-done/README.md), [M03-05](../../m03-harnesses-loops/05-ci-gates/README.md) and [M05-03](../../m05-risk/03-quality-risks/README.md) |
| **Time** | about 3 to 5 hours |
| **Tools** | Python 3.11+, git, an agent tool, `curl` or a browser |

This lesson is **less guided**: the lab gives goals and checkpoints, not exact prompts.

## Why it matters

Each earlier lesson practised one idea on a small example. Real work needs them together, in order, and with the small decisions in between. A new codebase is the friendliest place to do that, because nothing has to be reverse-engineered, and the friendliest place to see which habits you skip when you are in a hurry.

## Intuition

Building a small shed teaches carpentry more than any number of joints cut on scrap. You plan, measure, build in order, check at each stage, and hand over a shed with an instruction sheet. The lab is the shed.

## Concepts (the order of work)

1. **Contract first.** The customer's `CONTRACT.md` says what the service must do; you do not edit it.
2. **Your spec.** `SPEC.md`: goal, scope, the decisions the contract leaves open, non-goals, numbered acceptance checks (M02).
3. **Instructions for the agent.** `AGENTS.md`: commands, conventions, boundaries (M02, M03).
4. **Tasks.** Small enough to finish, test and commit separately (M04-03).
5. **Tests first.** Red before green (M03-01). The tests go through real HTTP.
6. **Implement, then review.** The agent writes; you read **all** of the diff, run it by hand, and look for invented names, silent changes and risky dependencies (M03-07, M05-03).
7. **Static checks and CI.** Narrow permissions, a timeout, no secrets (M03-03, M03-05, M05-01).
8. **Release.** Notes in the tagged commit; a version tag identifies what shipped.
9. **Record.** Commit history that tells the story (M05-06).

**You own every artifact.** The agent may draft tests, code and notes; the spec, the tasks, the instruction file, the review, the CI policy and the decision to release are yours.

## Walkthrough (an example)

Hana writes her spec, noticing the contract is silent on how the data file is read at start-up, and records her choice. She writes the tests and commits them failing. The agent's first implementation passes every test but accepts `true` as an amount, because `True` is an `int` in Python. Hana's contract-based test for booleans catches it. The agent also adds a "helpful" `requests` dependency that is not needed; she rejects it in review. She tags `v0.1.0` with notes. Every step of this is a habit from an earlier module.

## In your tool

Nothing is tool-specific except CI. The lab's reference workflow uses GitHub Actions; action versions change quickly, so **look up the current ones** (not checked in this lesson). If you do not use GitHub, write the equivalent for your CI.

## Common mistakes

1. **Letting the agent write the spec** and then grading it against itself.
2. **Writing tests after the code.**
3. **A CI workflow with default or write permissions.**
4. **Accepting a dependency** for something the standard library does.
5. **Tagging before the notes are committed.**
6. **One giant commit.**

## Summary and key takeaways

- Do the work in order: **contract, spec, instructions, tasks, tests first, implement, review, CI, release**.
- **You own the artifacts**; the agent implements under your review.
- Test through the **real interface** (HTTP here).
- A tag with notes in the tagged commit makes a release **identifiable**.
- The student learns, not the agent.

## Further reading

- Python documentation: [`http.server`](https://docs.python.org/3/library/http.server.html)
- [M03-05 CI gates](../../m03-harnesses-loops/05-ci-gates/README.md) and your CI provider's current documentation for action versions.

## Navigation

Previous: [M06-01 Case study: AI Odyssey](../01-case-study-ai-odyssey/README.md) · Module: [M06](../README.md) · Next: [M06-03 Brownfield](../03-brownfield-change/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

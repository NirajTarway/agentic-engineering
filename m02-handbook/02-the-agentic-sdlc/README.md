# Chapter 2: The agentic SDLC and who owns what

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M04-02 The agentic SDLC](../../m04-introduction/02-the-agentic-sdlc/README.md) |
| **Reading time** | about 10 minutes |

## What it is
The **software development life cycle** (SDLC) is the sequence of work a change goes through. The course uses seven phases: **spec, context, design, implementation, verification, review, release and operation**. In the agentic version the agent does most of the *implementation* and part of the *verification*; people own what comes before (what to build, what the agent needs to know, the design) and after (judging the result, shipping, running it). Each phase leaves an **artifact**: a spec, an instruction file, a plan, a diff, a test report, a verdict, a release note. No artifact, no phase.

**What each phase leaves behind.** *Spec*: a one-page `SPEC.md` with acceptance criteria. *Context*: an instruction file and the list of files the task needs. *Design*: a short plan or decision note. *Implementation*: a diff in small commits. *Verification*: test and check output, and notes from using the program. *Review*: a verdict with a reason. *Release and operation*: a tag, release notes, and how to roll back. The agent can *draft* several of these, but each one is only real once a person has read it and accepted it. That is the practical meaning of "humans own the phase": the artifact has your name on it.

### The picture

Seven phases, seven artifacts. People own both ends.

```mermaid
flowchart LR
  subgraph People
    S["Spec: SPEC.md"] --> C["Context: AGENTS.md"] --> D["Design: PLAN.md"]
  end
  D --> I["Implementation: a diff"] --> V["Verification: test output"]
  subgraph People again
    R["Review: verdict"] --> O["Release and operate: tag, way back"]
  end
  V --> R
```

## Why it is needed now
When a human wrote the code, the phases blurred together in one head: the person who understood the problem also designed, typed and tested. An agent has no such continuity. It forgets between sessions (Chapter 3) and does not know your unwritten rules. So what used to live in someone's head now has to be written down, and the boundaries between phases matter because they are the places where a human checks the agent's work.

## Why it matters
If you only watch the implementation phase, the failures look like "the agent got it wrong", when the real cause was upstream (an ambiguous spec, a missing constraint) or downstream (nobody checked). Teams that skip the artifacts cannot say, after an incident, what was asked, what was decided or who approved it.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

A team asks an agent to "add CSV export". The result works on the demo data and breaks on names with commas. In the review they trace it: the *spec* never said how to quote fields (a spec gap), the *context* did not include the existing escaping helper (a context gap), and the tests were written by the same agent from its own code (a verification gap). Fixing the agent's code would have patched one symptom. They add the quoting rule to the spec, point the instruction file at the helper, and have the next export's tests written from the spec first. *The decision they own:* which phase to fix, not which prompt to retry.

## Common misconceptions

- **"The SDLC is obsolete once agents write code."** Version control, review, tests, CI and rollback still apply. Agents change who types, not whether you need them.
- **"Implementation is the hard part, so that is where to focus."** It is now the cheap part. The leverage is in the spec, the checks and the review.
- **"Artifacts are paperwork."** They are the only memory the next session (or the next person) has, and the evidence you will want after an incident.

## Where to practise

- [M04-02 The agentic SDLC](../../m04-introduction/02-the-agentic-sdlc/README.md): take one feature (a CSV export) through all seven phases in miniature, writing one small artifact per phase
- [M05-01 Writing specs and acceptance criteria](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md): write the spec artifact properly
- [M06-07 Reviewing an agent's work](../../m06-harnesses-loops/07-reviewing-agent-work/README.md): write the review artifact: a verdict with evidence

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **Name the phases and say which the agent mostly does.**
   *Model answer:* Spec, context, design, implementation, verification, review, release and operation. The agent mostly does implementation and helps with verification; people own the rest.

2. **What is an artifact, and why does each phase need one?**
   *Model answer:* A written output: a spec, a plan, a diff, a test report, a verdict. It lets the next session or person continue, lets a reviewer check, and leaves a record. A phase with no artifact cannot be checked.

3. **An agent's change failed in production. Where do you look first?**
   *Model answer:* Not at the prompt. Trace back through the artifacts: was the spec clear, did the agent have the context, did a check exist that could have caught this, who reviewed it. Fix the phase that failed.

## Further reading

- [M04-02 The agentic SDLC](../../m04-introduction/02-the-agentic-sdlc/README.md) for the table of phases, owners and artifacts
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 1](../01-what-agentic-engineering-is/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 3](../03-how-a-coding-agent-works/README.md)

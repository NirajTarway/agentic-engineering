# Chapter 1: What agentic engineering is

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M04-01 What agentic engineering is](../../m04-introduction/01-what-agentic-engineering-is/README.md) |
| **Reading time** | about 10 minutes |

## What it is
**Agentic engineering** is building software where AI agents do scoped implementation, execution and iteration, while **people own** the architecture, the specs, the verification and the accountability for what ships. An *agent* is a tool that can read files, edit them and run commands in a loop until it decides the task is done (Chapter 3). Agentic engineering sits at the disciplined end of a spectrum: **vibe coding** (prompt, accept what comes back, judge by whether it seems to work) → **agentic coding** (agents with defined roles and constraints) → **agentic engineering** (production-grade: specs, checks, review, reliability). The spectrum is IBM's framing, and the one-line definition follows IBM's and Addy Osmani's descriptions; the course's view is that you should move to the right as the stakes rise.

### The picture

The same tools, more and more discipline. The stakes decide how far to the right you must work.

```mermaid
flowchart LR
  V["Vibe coding: prompt and accept"] --> A["Agentic coding: roles and limits"] --> E["Agentic engineering: specs, checks, verdicts"]
  T["Throwaway script"] -.-> V
  U["Internal tool"] -.-> A
  M["People depend on it"] -.-> E
```

## Why it is needed now
Until recently a person typed nearly every line, so typing speed and design thinking were bundled together. Agents separated them. Simon Willison's phrase is that *writing code is cheap now*: a first draft, a prototype, a second approach to compare, all cost minutes. What did **not** get cheaper is knowing the code is right, understanding it, and maintaining it for years. That is why a new discipline is needed: the old one assumed code was expensive to produce and therefore got reviewed as it was written.

## Why it matters
Without the distinction, teams fail in one of two directions. Treat everything as a throwaway and a prototype quietly becomes the billing system with no tests and nobody who understands it. Treat everything as high-stakes and you spend a day of ceremony on a script you will run once. The skill is *matching the care to the stakes*, task by task, and being honest about which one you are doing.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Dana needs a script to rename 300 photos. She vibe-codes it in ten minutes, runs it on a copy of the folder, looks at the result and deletes the script. Good judgment: if it is wrong, she sees it, and nobody else depends on it. The next week her team asks her to add a refund endpoint to the shop's payment service. She does not vibe it. She writes down what a refund must and must not do, asks the agent to work in small steps with tests, reads every diff, and only merges when CI is green and she can explain each change. *The decision she owns:* which of the two this is. She wrote that decision in the pull request ("production payments: full process") so a reviewer can disagree with it.

## Common misconceptions

- **"Vibe coding is always bad."** It is the right tool for throwaways, learning and exploring an idea, where being wrong is cheap and visible. The mistake is using it where it is neither.
- **"Agentic engineering means the agent does everything."** Agents do the scoped typing and iterating. The human steps (what to build, how we will know it works, whether to ship) stay human.
- **"If code is cheap, review and tests are less important."** The reverse: the more code is produced, the more the scarce resource, careful attention, matters.

## Where to practise

- [M04-01 What agentic engineering is](../../m04-introduction/01-what-agentic-engineering-is/README.md): the lab gives you ten tasks: decide vibe or engineer for each, with a reason
- [M03-02 The same task twice](../../m03-setup/02-the-same-task-twice/README.md): do one task twice, vibe style and engineered, and compare what you had to fix

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **What is the difference between vibe coding and agentic engineering?**
   *Model answer:* In vibe coding you prompt and accept, judging by whether it seems to work. In agentic engineering you start from a spec and checks, let the agent do scoped work, review every diff and sign off. The difference is who owns correctness: the person, with evidence.

2. **If an agent can write the code in minutes, what is still expensive?**
   *Model answer:* Reviewing it, understanding it, being sure it is correct and tested, and maintaining it over years. Typing got cheap; trust did not.

3. **When is vibe coding the right choice?**
   *Model answer:* When the cost of being wrong is small and you can see it (a throwaway script, a learning exercise, a prototype you will discard), and nobody else depends on the result.

## Further reading

- IBM Think, [What is agentic coding?](https://www.ibm.com/think/topics/agentic-coding) and [What is agentic engineering?](https://www.ibm.com/think/topics/agentic-engineering)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/)
- Simon Willison, [Writing code is cheap now](https://simonwillison.net/guides/agentic-engineering-patterns/code-is-cheap/)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Handbook index](../README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 2](../02-the-agentic-sdlc/README.md)

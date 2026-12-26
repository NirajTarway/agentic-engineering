# Chapter 13: Putting it together

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M09-01 Case study: AI Odyssey](../../m09-practice/01-case-study-ai-odyssey/README.md), [M09-02 Greenfield service](../../m09-practice/02-greenfield-service/README.md), [M09-03 Brownfield change](../../m09-practice/03-brownfield-change/README.md), [M09-04 Debugging and incidents](../../m09-practice/04-debugging-and-incidents/README.md), [M10 Deployment and Operations](../../m10-operations/README.md), and the [capstone](../../capstone/README.md) |
| **Reading time** | about 20 minutes |

## What it is
The previous twelve chapters are parts; this one is the whole. In real work the concepts arrive together, in an order. A useful frame is the seven phases of Chapter 2 with a harness (Chapter 9) around them: **spec** (Chapter 5), **context** (Chapter 7), **design and plan** (Chapter 6), **implement** (the agent), **verify** (Chapters 9 and 10), **review** (Chapters 4 and 10) and **release and operate** (Chapters 9 and 12). Orchestration (Chapter 11) is a multiplier you add last, and risk (Chapter 12) is a lens you hold over all of it. This chapter walks **four scenarios** end to end, then shows how to adopt the practice in a team step by step.

### The picture

The whole practice on one page.

```mermaid
flowchart LR
  S["Spec"] --> C["Context"] --> P["Plan"] --> I["Agent implements"] --> V["Verify"] --> R["Review"] --> O["Release and operate"]
  O -->|"what we learned"| S
  H["Harness"] -.-> I
  H -.-> V
  K["Risk lens"] -.-> R
  K -.-> O
```

## Why it is needed now
The individual practices are easy to nod at and easy to skip. What changes behaviour is seeing them under pressure in a realistic job, where a deadline, a messy codebase or an outage pulls toward shortcuts.

## Why it matters
Used alone, each practice has a hole: tests without a spec test the wrong thing; a spec without review is a wish; review without evidence is a rubber stamp. Used together, they cover each other. And teams that adopt everything at once usually adopt nothing: the order matters.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

*All four scenarios are illustrative.*

**Scenario A: a small greenfield service** (practised in [M09-02](../../m09-practice/02-greenfield-service/README.md)). A customer wants an HTTP service that splits bills. *Spec* (Ch 5): the contract and acceptance criteria, with the customer's examples. *Context* (Ch 7): an `AGENTS.md` with the run and test commands. *Plan* (Ch 6): five task cards, vertical slices. *Tests first* (Ch 9): through the real HTTP interface, locked. *Implement*: the agent, one card at a time. *Verify and review* (Ch 9, 10, 4): static checks, a manual session using `curl`, a diff review with a verdict. *Release* (Ch 9): CI required, a tag, release notes. *Risk* (Ch 12): no secrets, no extra dependencies. The owner decides the contract, the verdicts and the release.

**Scenario B: a change in an unfamiliar codebase** (practised in [M09-03](../../m09-practice/03-brownfield-change/README.md)). A 2019 ledger program with global state and no tests needs one new feature. *Map, pin, change small, prove.* *Context* (Ch 7): ask the agent for a map, then check the map against the code (Ch 3: invented structure). *Pin* (Ch 9): characterisation tests that describe today's behaviour, including its oddities, and that pass on the original. *Plan* (Ch 6): the smallest change, constraints stated (do not fix the oddities uninvited). *Review* (Ch 4, 12): the diff against the cards; understanding (comprehension debt). The owner keeps the odd behaviour that users rely on, and fixes it only by decision.

**Scenario C: an incident** (practised in [M09-04](../../m09-practice/04-debugging-and-incidents/README.md)). Production is one cent short. *Reproduce* with a failing test before any fix. *Isolate* with `git bisect` (the commit, not just the file). *Fix* the cause, small. *Prove* with a wider probe so a shotgun fix cannot pass by luck. *Write a blameless report* with prevention actions (traceability, Ch 12; a new check, Ch 9). The owner holds the hypothesis; the agent helps test it.

**Scenario D: a release that goes wrong** (practised in [M10](../../m10-operations/README.md)). At five past nine, averages disappear for some customers. *See* (Ch 9): every request leaves one event with its release, so the log says at once that all errors belong to the version from nine o'clock. *Ask an agent* (Ch 11, 12): it reads a thousand lines and proposes a rollback, with the log lines as evidence. A gate made of ordinary code checks that these lines exist and that this action needs a person. *Go back*: the person on duty approves, and the old version, still installed, is live again in seconds. This works because the database change of that release was made in steps that both versions survive. *Afterwards*: a blameless report, a test, a better criterion in the spec (Ch 5), and an entry in the maintenance calendar. The agent did much of the reading; people decided what went live, what could not be undone, and what the agent was allowed to do.

**Adopting this in a team, step by step** (the course's suggestion, not a measured recipe):

1. **Agree the vocabulary and the stakes**: Chapters 1 and 4 in one meeting; list what is never delegated.
2. **Make the harness first**: one command that runs the checks, CI with required gates, a secrets rule (Chapter 9).
3. **Write the shared instruction file** and keep it true (Chapter 7).
4. **Start with small, scoped tasks and written specs** on low-risk work (Chapters 5 and 6).
5. **Add review habits**: verdict with a reason, the checklist (Chapter 10).
6. **Measure** with a tiny benchmark or a log of attempts and review time (Chapters 10 and 12).
7. **Add orchestration and automation** only where the numbers justify it, with checkpoints (Chapter 11).
8. **Write the one-page policy** and review it on a date (Chapter 12).

## Common misconceptions

- **"The practices are a menu; pick what you like."** They cover each other's holes. Skipping the harness or the spec undermines the rest.
- **"Real projects are too messy for this."** Messy projects are where pinning, small changes and honest review matter most (scenario B).
- **"Adopt everything in the first week."** Start with the harness and small tasks; add more as the team's habits, and the evidence, support it.

## Where to practise

- [M09-01 Case study: AI Odyssey](../../m09-practice/01-case-study-ai-odyssey/README.md): read the public history of a real project and say only what the evidence shows
- [M09-02 Greenfield service](../../m09-practice/02-greenfield-service/README.md): build a small service from spec to tagged release
- [M09-03 Brownfield change](../../m09-practice/03-brownfield-change/README.md): make a change in a codebase nobody understands
- [M09-04 Debugging and incidents](../../m09-practice/04-debugging-and-incidents/README.md): reproduce, isolate, fix and prove a production bug
- [M10 Deployment and Operations](../../m10-operations/README.md): deploy with a way back, change data in steps, write a tested runbook, limit an agent on call, plan the maintenance
- [Capstone](../../capstone/README.md): take one feature from idea to merged, tested, reviewed code, and write up the evidence

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **Walk me through how you would add a feature with an agent, start to finish.**
   *Model answer:* Spec with acceptance criteria and non-goals; context and an instruction file; small task cards and a plan I review; tests first and locked; the agent implements card by card; static checks, manual use and my own diff review with a verdict; CI as a required gate; release with notes. Every step has an artifact.

2. **How do you change code you do not understand?**
   *Model answer:* Map it (and check the map), pin today's behaviour with characterisation tests, change as little as possible, then prove nothing else moved. Keep the oddities unless you decide otherwise.

3. **What would you do first in a team that has no practice yet?**
   *Model answer:* Build the harness: one check command, CI with required gates, and a secrets rule. Then a short shared instruction file, then small scoped tasks with written specs.

## Further reading

- [The capstone](../../capstone/README.md): one feature, end to end, with every artifact
- [M09-01 Case study: AI Odyssey](../../m09-practice/01-case-study-ai-odyssey/README.md) for what a real project's history does and does not show
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 12](../12-risk/README.md) · Module: [M02 Handbook](../README.md) · Next: [the concept-to-practice lab](../lab/README.md)

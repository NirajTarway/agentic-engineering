# Chapter 6: Task decomposition and planning

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M05-02 Small, scoped tasks](../../m05-spec-context/02-small-scoped-tasks/README.md), [M05-05 Plan before you build](../../m05-spec-context/05-plan-before-you-build/README.md) |
| **Reading time** | about 12 minutes |

## What it is
**Decomposition** is cutting a feature into **small, scoped tasks**, each of which works end to end (a *vertical slice*), has its own tests and ends in its own commit. A **task card** says: goal, depends on, files likely touched, done when, out of scope. **Planning** is asking the agent for a plan *before* it edits anything: the steps, the files, its assumptions and its questions. You then **review the plan like a design**: is each claim true, what breaks if it is wrong, was this asked for? Corrections go into a written `PLAN.md` so they survive the session.

**What a task card looks like.** *Goal*: "store the currency with each expense". *Depends on*: card 1. *Files likely touched*: `models.py`, `test_models.py`. *Done when*: the new tests pass and the old ones are unchanged. *Out of scope*: conversion, display. The list of files is a *prediction*: a diff outside it means the agent drifted or the card was wrong, and either is worth stopping for. One card, one commit, with its test. If a card cannot be described in these five lines, it is probably two cards.

### The picture

Cut through all layers, not along them: every card works by itself.

```mermaid
flowchart TD
  F["Feature: currencies"] --> A["Card 1: store the currency, with test"]
  A --> B["Card 2: show it, with test"]
  B --> C["Card 3: refuse mixed groups, with test"]
  A --> CA["Commit"]
  B --> CB["Commit"]
  C --> CC["Commit"]
```

## Why it is needed now
An agent can start a huge change with total confidence and a diff of 2,000 lines. Humans could not do that quickly, so we never needed a rule against it. Now the limit is no longer how much can be typed but how much can be understood, reviewed and rolled back.

## Why it matters
Large diffs hide mistakes: the reviewer's attention runs out, so the plausible parts get approved with the wrong parts. Small tasks give a readable diff, a clear done, and cheap rollback: one commit to revert, not a week of work. Plans matter for the same reason from the other side: an assumption like "this function looks unused" costs one sentence to check before the edit, and an hour to find after.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Ana needs multi-currency expenses added to a small app. Her first instinct is one prompt. Instead she writes five cards: (1) a `Money` type, (2) store the currency per expense, (3) convert for totals, (4) show it in the CLI, (5) migrate old data. Each has *done when*, and card 3 says *out of scope: live exchange rates*. For card 3 she asks the agent for a plan first. The plan says it will delete `legacy_total()` as unused. Ana greps and finds one caller in the import script. She corrects the plan in `PLAN.md`: keep `legacy_total()`. The commit for card 3 touches the files listed on the card; one extra file in a diff would be a signal to stop and ask. *The decision she owns:* the cut points, and the correction to the plan.

## Common misconceptions

- **"Planning is slower than just starting."** For anything beyond a few lines, correcting a plan is faster than reviewing and unwinding a wrong implementation.
- **"Smaller tasks mean more work."** The same work, in a form you can review. The overhead is writing a few lines per card.
- **"The agent's plan is reliable because it read the code."** It read some of the code. "Looks unused" is not "is unused": check the claims that, if wrong, would break something.

## Where to practise

- [M05-02 Small, scoped tasks](../../m05-spec-context/02-small-scoped-tasks/README.md): slice a feature into cards, then do the first two with one commit each
- [M05-05 Plan before you build](../../m05-spec-context/05-plan-before-you-build/README.md): get a plan, find what is wrong in it, correct it before any edit, and check the public API afterwards
- [M07-03 Shared state](../../m07-orchestration/03-shared-state/README.md): keep the plan and a progress log in files across sessions

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **Why prefer vertical slices?**
   *Model answer:* Each slice works end to end, so it can be tested, reviewed and merged on its own. Horizontal layers (all the data code, then all the UI) leave nothing runnable until the end.

2. **What do you look for when reviewing an agent's plan?**
   *Model answer:* Claims that are not true (unused, safe to delete), steps nobody asked for, files outside the scope, missing constraints (keep the public API, no new dependencies), and the questions it should have asked.

3. **What does it mean if the diff touches files not on the task card?**
   *Model answer:* Either the agent drifted, or the card was wrong. Both are worth stopping for: ask which, and fix the card or the diff.

## Further reading

- [M05-02 Small, scoped tasks](../../m05-spec-context/02-small-scoped-tasks/README.md) and [M05-05 Plan before you build](../../m05-spec-context/05-plan-before-you-build/README.md)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (explore, plan, then code)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 5](../05-specs-and-acceptance-criteria/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 7](../07-context-and-instruction-files/README.md)

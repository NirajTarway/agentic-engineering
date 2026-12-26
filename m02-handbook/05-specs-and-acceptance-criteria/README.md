# Chapter 5: Specs and acceptance criteria

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M05-01 Writing specs and acceptance criteria](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md) |
| **Reading time** | about 12 minutes |

## What it is
A **spec** is a short written description of *what* a change must do, not *how*. The course's version has: the goal, the scope and non-goals, inputs and outputs, the rules, the edge cases, and **acceptance criteria**. Acceptance criteria are written as **Given / When / Then** and each one must be **checkable**: there is a test, or an observation, that *could fail*. "Fast" and "user-friendly" are wishes. "Given 3 people and 1000 cents, when we split, then the shares are 334, 333, 333 and add up to 1000" is a criterion. A good spec fits on a page.

**A minimal spec skeleton.** *Goal*: one sentence. *Scope*: what is included. *Non-goals*: what is deliberately not. *Inputs and outputs*: types and examples. *Rules*: the decisions (rounding, ordering, ties, errors). *Edge cases*: empty, one, huge, invalid. *Acceptance criteria*: Given / When / Then, each checkable. Write the rules as decisions, not descriptions: "the leftover cent goes to the first name alphabetically", not "leftovers are handled fairly". Then turn two or three criteria into tests yourself, run them, and watch them fail. A test you have seen fail is a target; a test you have never seen fail is a hope.

### The picture

A wish becomes a criterion when something could show that it is not met.

```mermaid
flowchart LR
  W["Wish: 'split fairly'"] --> Q{"Could a test fail?"}
  Q -->|no| R["Decide the rule: who gets the last cent?"]
  R --> G["Given, when, then"]
  Q -->|yes| G
  G --> T["Test, seen red"]
```

## Why it is needed now
A human colleague fills gaps with common sense and by asking you. An agent fills gaps with the most likely guess and does not ask unless you tell it to. Every ambiguity in the request becomes a decision the agent makes silently, and you only learn which way it went by reading the code. The spec is where you make those decisions on purpose, while changing them still costs one sentence.

## Why it matters
A bug in the spec is the cheapest bug to fix and the most expensive to find late. Without criteria you have no definition of done, so "the agent finished" means "it stopped". Worse, if the agent writes both the code and the tests, the tests can only agree with whatever it guessed. Decisions made in a chat window and never written down vanish when the session ends and come back as surprises.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Ravi asks an agent to "let people settle up with as few payments as possible". The first result is neat and wrong for his case: it ignores that two friends only ever pay in whole euros. Ravi writes one page. Goal; non-goal (no currencies, no rounding to units); rule (amounts in whole cents, the leftover cent goes to the first person alphabetically); three examples as Given/When/Then, one with a tie. He turns two of the examples into tests himself and watches them fail. The agent now implements against a target. The tie-breaking rule was a decision he made in the spec, not one the agent made for him. *The decision he owns:* the tie rule, written where the next session can see it.

## Common misconceptions

- **"A spec is a long document."** A page is plenty. If it is longer, it probably contains how, not what, or things nobody will check.
- **"The agent will ask if something is unclear."** Often it will guess. Tell it to list its assumptions and questions first (Chapter 6), and close the ambiguities yourself in the spec.
- **"Acceptance criteria are the tester's job, later."** They are written before the work, by the owner of the requirement, and the first few become tests before any implementation.

## Where to practise

- [M05-01 Writing specs and acceptance criteria](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md): start from one vague sentence, write the spec, turn three criteria into tests yourself, then let an agent implement
- [M06-01 Tests as the definition of done](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md): make those tests the locked definition of done

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **What goes in a spec, and what stays out?**
   *Model answer:* In: goal, scope and non-goals, inputs and outputs, rules, edge cases, acceptance criteria. Out: how to implement it, and anything nobody will check.

2. **What makes an acceptance criterion checkable?**
   *Model answer:* A test or an observation could fail it. It names concrete inputs and an expected result (Given / When / Then). "Should be fast" cannot fail; "returns in under 200 ms for 1000 rows on the test machine" can.

3. **Why write some tests before the agent writes any code?**
   *Model answer:* The tests carry your decisions, and they are an independent target. If the agent writes both, the tests agree with its guess, and a wrong guess looks like a pass.

## Further reading

- [M05-01 Writing specs and acceptance criteria](../../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md) (worked example and template)
- Simon Willison, [Red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/) (tests first, with an agent)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 4](../04-the-engineers-job/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 6](../06-task-decomposition-and-planning/README.md)

# M08-06 Teams and governance: traceability, audit trails and policies

| | |
|---|---|
| **Objectives** | make agent work traceable (spec references in commits, markers on agent-assisted commits); keep audit trails of approvals and session records; write a team policy for agent use (allowed tools and data, review rules, what is never delegated); roll agents out step by step; onboard a team |
| **Prerequisites** | [M07-07](../../m07-orchestration/07-human-approval-checkpoints/README.md), [M08-01](../01-security-and-prompt-injection/README.md), [M08-05](../05-skills-sharp/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git |

## Why it matters

One person with an agent can manage the risks by habit. A team cannot: people differ, turn over, and forget. A short policy, a few enforced rules and a record of what happened turn good individual habits into something the team can rely on, audit and improve.

## Intuition

A kitchen with several cooks needs a few written rules (wash hands, label allergens, log the fridge temperature) more than a single cook does. The rules are short, a few are checked automatically, and the log is what you open when something goes wrong.

### The picture

One page, named people, and a date to look at it again.

```mermaid
flowchart LR
  R["Risk level of the work"] --> P["Policy: what may an agent do here?"]
  P --> W["Who approves, who answers"]
  W --> T["Trace: spec, change, review, release"]
  T --> L["Look back: incidents and measures"]
  L -->|"on a fixed date"| P
```

## Concepts

**Traceability.** After an incident you want to answer: what changed, why (which spec or issue), who and which tool wrote it, who reviewed it, who approved it. Make that cheap:
- a **spec reference in every commit** (`Spec: SPEC-12` or `Spec: #34`), enforced by a `commit-msg` hook locally and by CI centrally;
- **mark agent-assisted commits**, for example with a `Co-Authored-By:` trailer naming the tool (the trailer format is a git convention; check how your hosting service treats it);
- **link** pull requests to issues and specs.

**Audit trails of approvals.** Every approval and denial (M07-07) is recorded where the team already looks (the pull-request review, a ticket, a committed log), with who, when and what evidence was shown.

**Session records.** Keep enough to explain and audit agent work later: a short summary of the prompts, decisions and checks, or the transcript where your tool provides one. Decide where it is stored, who can read it, and how long it is kept; **do not store secrets or personal data** in it (M08-01).

**A team policy for agent use.** One page, written to be read. Typical sections: purpose; allowed tools and data (including what must never be given to an agent); review rules; what is **never delegated** (merge and release approval, dependency and licence decisions, the spec, credentials and incidents); traceability; approvals; rollout; owner and review date. A long policy is an unread policy.

**Rolling out step by step.** Start with a **pilot**: a few experienced people, a bounded area, success criteria set beforehand. Learn from it (review time, defects, cost, satisfaction), improve the shared instruction files and the policy, then widen to the team with onboarding, then to critical repositories. This follows the staged approach in Anthropic's guide to scaling agentic coding (cited in the course plan; **not re-read for this lesson**).

**Onboarding.** New people need the policy, the instruction files, a no-agent kata (M08-05), a review practice (M06-07) and a small first task with the spec written first.

**Enforcement has layers.** A local hook is quick feedback and can be skipped; CI is the central check; review and culture catch what neither can.

## Walkthrough (an example)

Hana's team writes `AGENT_POLICY.md` on one page and adds a commit-msg hook that rejects any commit without a `Spec:` line. In the pilot, the hook catches nine commits in the first week, the pull-request template asks for the session summary, and one engineer finds that `--no-verify` bypasses the hook, so the team adds the same check to CI. After four weeks they compare review time and defects against the criteria they set at the start, and then widen the rollout.

## In your tool

Nothing here is tool-specific. Whether your tool exports session transcripts, and how your hosting service shows `Co-Authored-By` trailers, was **not checked**: look in their current documentation.

## Common mistakes

1. **A policy nobody reads** (too long, no owner).
2. **Rules with no enforcement.**
3. **Only a local hook** (skipped with `--no-verify`).
4. **No pilot criteria**, so the pilot proves nothing.
5. **Session records that contain secrets.**
6. **Treating agent use as a secret** instead of marking it.

## Summary and key takeaways

- **Traceability** answers who, why, with what, and who approved.
- A **spec reference in every commit** is a cheap, enforceable start.
- **Record** approvals and sessions without storing secrets.
- A good policy is **one page**, with an owner and a review date, and names what is **never delegated**.
- Roll out in **stages** with criteria; enforce in **layers**.
- You have now met the risks (security, cost, quality, comprehension, skills, governance): the practice module puts them together.

## Further reading

- Anthropic's guide to scaling agentic coding (look up the current page; not re-read for this lesson)
- [M06-05 CI gates](../../m06-harnesses-loops/05-ci-gates/README.md) for the central version of the check.

## Navigation

Previous: [M08-05 Keeping your own skills sharp](../05-skills-sharp/README.md) · Module: [M08](../README.md) · Next: [M09-01 Case study: AI Odyssey](../../m09-practice/01-case-study-ai-odyssey/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M08](../../study/interview/m08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

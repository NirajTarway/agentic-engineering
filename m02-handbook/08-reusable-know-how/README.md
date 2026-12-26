# Chapter 8: Reusable know-how

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M05-06 Reusable know-how](../../m05-spec-context/06-reusable-know-how/README.md) |
| **Reading time** | about 10 minutes |

## What it is
**Reusable know-how** is what you build once so that neither you nor the agent has to rediscover it: a library of small, **working examples** you can point to; **saved prompts** and **custom commands** you trigger yourself; **skills** that an agent loads on demand; and **hooks** that run automatically at fixed moments (for example, running the linter after every edit). The rule of thumb: use a **hook** when something must happen *every time*; an **instruction** when it is short and always true; a **skill** when it is a longer routine needed only sometimes; an **example** when a pattern is easier to show than to describe. Start with portable forms (a `prompts/` folder, an `EXAMPLES/` folder, a Git pre-commit hook) and add tool-specific versions later.

**The portable starter kit.** A `prompts/` folder with two or three prompts you have actually used and improved (review, write tests for this function, explain this module). An `EXAMPLES/` folder with small, passing examples of your project's patterns. A tiny pre-commit hook that runs the formatter and tests. All three are plain files in the repository, so they work with any tool and are reviewed like code. Tool-native versions (slash commands, skills, hook settings) are worth adding once the plain versions have proven themselves, and not before.

### The picture

Where does this piece of know-how belong?

```mermaid
flowchart TD
  K["We keep explaining this"] --> Q1{"Must it happen every time?"}
  Q1 -->|yes| H["Hook or CI check"]
  Q1 -->|no| Q2{"Short and always true?"}
  Q2 -->|yes| I["Instruction file"]
  Q2 -->|no| Q3{"Easier shown than told?"}
  Q3 -->|yes| E["Example in the repository"]
  Q3 -->|no| S["Skill or saved prompt"]
```

## Why it is needed now
Every session starts from nothing (Chapter 3), and the same lessons get re-taught: how we write tests, how we do migrations, how we word a review. Agents make it cheap to follow a pattern exactly *if* a good example exists, and cheap to repeat a mistake if one does not.

## Why it matters
Without a library, quality depends on how well you phrase the request that day. With one, a good review prompt is one reference away and a good test is a pattern to copy. The risks run the other way too: a hook runs without asking, so a sloppy or hidden hook can do damage silently. And examples that do not run teach the agent bad habits convincingly.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Noor keeps asking the agent to "review this diff" and gets different depth each time. She writes one review prompt that lists what to check (scope, edges, errors, tests that could fail), saves it in `prompts/review.md`, and tests it on two old pull requests. She also keeps one small, passing example of how her project tests an HTTP handler in `EXAMPLES/` and points to it in her task prompts. Her last addition is a pre-commit hook that runs `ruff` and the tests; it is five lines, in the repository, so everybody can see it. *The decision she owns:* what goes into the library, and that each item runs and is small.

## Common misconceptions

- **"More automation is always better."** Each hook or skill is code that acts for you. Keep them small, tested and visible.
- **"A saved prompt is the same as a rule."** A saved prompt is something you trigger. A hook or a check is something that happens regardless.
- **"I can keep it all in my head."** You cannot, and the agent cannot at all: write down what you know how to do.

## Where to practise

- [M05-06 Reusable know-how](../../m05-spec-context/06-reusable-know-how/README.md): build a review prompt, a lint hook and a small example library, then use them on a task
- [M06-03 Static checks](../../m06-harnesses-loops/03-static-checks/README.md): turn the hook idea into one command that runs all checks
- [M08-06 Teams and governance](../../m08-risk/06-teams-and-governance/README.md): share the library as team policy

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **When do you use a hook instead of an instruction?**
   *Model answer:* When something must happen every time regardless of what the agent remembers or decides: running the linter after edits, blocking a commit that has no spec reference. Instructions are for short, always-true guidance.

2. **What makes a good example for an agent?**
   *Model answer:* It runs, it is small, it shows one pattern, and you point the agent to it instead of pasting it.

3. **What is the risk of hooks?**
   *Model answer:* They execute without asking. A hook that is large, untested or hidden can change things or leak data silently, so keep hooks small, visible and tested.

## Further reading

- [M05-06 Reusable know-how](../../m05-spec-context/06-reusable-know-how/README.md) for the portable forms and the tool-native ones
- Claude Code docs, [Skills](https://code.claude.com/docs/en/skills) and [Hooks](https://code.claude.com/docs/en/hooks) (one tool's version of these ideas)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 7](../07-context-and-instruction-files/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 9](../09-harnesses/README.md)

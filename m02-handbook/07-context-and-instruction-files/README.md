# Chapter 7: Context engineering and instruction files

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M05-03 Repo instruction files](../../m05-spec-context/03-repo-instruction-files/README.md), [M05-04 Context engineering](../../m05-spec-context/04-context-engineering/README.md) |
| **Reading time** | about 12 minutes |

## What it is
**Context engineering** is deciding what the agent sees: the failing output, the few relevant files, one example, the one rule it cannot guess, and pointers to the source of truth. The context window is a *budget*, and more is not better. An **instruction file** (`AGENTS.md`, `CLAUDE.md`, Cursor rules, Copilot instructions) is the briefing the agent reads at the start of every session: the commands to run, the rules of the codebase, short architecture notes and hard limits. Keep it **short and true**. Prefer one shared `AGENTS.md` with thin tool-specific pointers, and **test it** by running the same task with and without it.

**A small example of the file.** Commands (`python -m pytest -q`, `ruff check .`); layout (code in `src/`, tests in `tests/`); rules (type hints on public functions, no new dependencies without asking); architecture in three lines with a pointer to the longer document; hard limits (never edit `migrations/`, never commit `.env`). That is about 15 lines. When a rule keeps being broken, move it into a check. When a line has not been true for a month, delete it. Review the file in pull requests like code, because it changes how every later change is made.

### The picture

Context is a budget: a few things earn their place, the rest stays reachable.

```mermaid
flowchart LR
  A["Always: short instruction file"] --> W["Context window"]
  B["For this task: failing output, few files, one example"] --> W
  C["On demand: pointers to longer documents"] -.-> W
  X["Whole repository, old chat"] -->|"leave out"| N["Not in the window"]
```

## Why it is needed now
A human new to your project asks around and learns the unwritten rules over weeks. An agent starts every session as that new person on day one, with perfect typing and no history. If the rules are not in a file, they do not exist for it. And because sessions are limited in what they can hold (Chapter 3), what you put in competes with what you leave out.

## Why it matters
Too little context makes the agent guess your conventions. Too much distracts it, and stale or conflicting context misleads it: a README that describes a build command that no longer works will be followed faithfully. Wrong context is worse than none. Instructions also only *guide*: they do not enforce. A rule that must hold every time belongs in a check (Chapter 9), not in a sentence.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Li notices that the agent keeps using `unittest` in a pytest project and runs the wrong command. He writes a short `AGENTS.md`: the exact test command, "tests use pytest; no unittest", where the code lives, "never edit `migrations/`", and a line pointing at the architecture doc instead of pasting it. He runs the same task before and after: the second run uses the right command and the right test style. A week later the file mentions a script that was renamed; the agent fails on it. Li adds "check this file whenever you rename a command" to his own checklist. *The decision he owns:* what is true enough to write, and what to leave out.

## Common misconceptions

- **"A longer instruction file is better."** Past a point it dilutes the important rules. Short, true and tested beats long and aspirational.
- **"Paste everything relevant into the prompt."** Point to the source of truth instead of pasting copies, and give only what this task needs.
- **"Instruction files enforce rules."** They influence behaviour. Anything that must hold goes into a test, a linter or a CI gate.

## Where to practise

- [M05-03 Repo instruction files](../../m05-spec-context/03-repo-instruction-files/README.md): run a request before any instructions, write `AGENTS.md`, run it again and compare
- [M05-04 Context engineering](../../m05-spec-context/04-context-engineering/README.md): fix one bug with three amounts of context and keep the best, plus a hand-off note
- [M07-03 Shared state](../../m07-orchestration/03-shared-state/README.md): carry state between sessions in short notes

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **What belongs in an instruction file, and what does not?**
   *Model answer:* In: commands, rules, short architecture notes, hard limits. Out: secrets, long documents (point to them), wishes, and anything untrue.

2. **Why can more context make results worse?**
   *Model answer:* It dilutes attention and can contradict itself. Unrelated or stale text distracts and misleads, so the window should hold what this task needs.

3. **How do you know your instruction file works?**
   *Model answer:* Run the same task with and without it, in fresh sessions, and compare. If the result does not improve, the file is not doing its job.

## Further reading

- [agents.md](https://agents.md): the convention and the tools that read it
- Claude Code docs, [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- VS Code docs, [Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 6](../06-task-decomposition-and-planning/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 8](../08-reusable-know-how/README.md)

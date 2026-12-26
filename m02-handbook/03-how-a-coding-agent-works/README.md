# Chapter 3: How a coding agent works, and its limits

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M04-03 How a coding agent works](../../m04-introduction/03-how-a-coding-agent-works/README.md) |
| **Reading time** | about 10 minutes |

## What it is
A coding agent is a **loop** around a language model: it reads the task, plans, calls a **tool** (read a file, edit, run a command), observes the result, and repeats until it decides it is done. Its working memory is the **context window**, a limited amount of text it can attend to at once: your instructions, the files it has read, the command output so far. The model produces text one piece at a time, so **output varies from run to run**. This chapter is deliberately brief. How agents are built, in depth, is taught in AI Odyssey (module M19, linked below).

**A closer look at one turn of the loop.** The agent receives your request plus its instructions and any files it has read. It decides on a step, for example "open `tests/test_cli.py`". The tool runs and its output goes back into the context. The model reads the new context and picks the next step. Nothing is remembered outside that context, so a long session can bury your original request under pages of output. This is why the course keeps asking for fresh sessions with a short hand-off note, tasks of a size that fits, and checks that do not depend on what the agent remembers. It is also why the same request can lead to different results on different days: small differences early in the loop compound.

### The picture

One turn of the loop. Everything the agent knows must fit in the context.

```mermaid
flowchart LR
  C["Context: task, rules, files, output so far"] --> M["Model picks the next step"]
  M -->|"tool call"| T["Read, edit or run"]
  T -->|"result is added"| C
  M -->|"thinks it is done"| D["Stops: now you check"]
```

## Why it is needed now
Earlier assistants only talked. Now the model acts: it edits files and runs commands in your repository with your permissions. That makes its mistakes real and its limits practical: you need to know them in order to put the right checks around it.

## Why it matters
Agents are strong at boilerplate, refactors, tests and searching a codebase. They are weak in predictable ways: **invented APIs** (a function that does not exist, said confidently), **overconfidence** ("done" with failing tests), **silent scope creep** (editing things you did not ask for) and **guessing unstated requirements**. If you treat one answer as the truth you inherit these. If you treat it as one sample, and check it, you can use the strengths safely.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Sam asks an agent to add retry logic using a library's `Retry` helper. The agent writes clean code, and says the tests pass. Sam runs them: an import error. The helper exists in another library with a similar name. Sam pastes the *error text* back, and tells the agent to read the installed library's source before changing anything. The second attempt works. Later the agent "also tidied" two unrelated files; Sam spotted it in the diff because the plan had listed which files would change. *The decisions Sam owns:* run the tests himself instead of trusting the report, and keep the scope in writing.

## Common misconceptions

- **"The agent knows my project."** It knows only what is in its context this session, plus general training. Your unwritten rules do not exist for it.
- **"If the answer sounds confident, it is probably right."** Fluency and correctness are separate. Confident, wrong answers are the characteristic failure.
- **"Running it again will give the same answer."** Output varies. One run proves little (Chapter 10); the checks, not the model, are what is stable.

## Where to practise

- [M04-03 How a coding agent works](../../m04-introduction/03-how-a-coding-agent-works/README.md): give the same request to your agent four times, the fourth with a cluttered context, and compare the results
- [M05-04 Context engineering](../../m05-spec-context/04-context-engineering/README.md): manage the context window deliberately
- [M08-03 Quality risks](../../m08-risk/03-quality-risks/README.md): catch invented APIs and silent changes

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **Describe what a coding agent does in one breath.**
   *Model answer:* It loops: read the task, plan, use a tool such as editing or running a command, look at the result, and repeat until it thinks it is done.

2. **What is the context window and why should you care?**
   *Model answer:* The limited text the model can attend to. Long sessions and piles of unrelated material blur its focus; stale or conflicting material misleads it. You manage it: give what the task needs, start fresh sessions, hand over with short notes.

3. **Name three failures of coding agents and one control for each.**
   *Model answer:* Invented APIs: run the code and read the real source. Overconfident "done": run the checks yourself. Scope creep: write the scope and review the diff against it.

## Further reading

- AI Odyssey, [M19 Agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)): the inside, in depth
- Simon Willison, [How coding agents work](https://simonwillison.net/guides/agentic-engineering-patterns/how-coding-agents-work/)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (context is the main constraint)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 2](../02-the-agentic-sdlc/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 4](../04-the-engineers-job/README.md)

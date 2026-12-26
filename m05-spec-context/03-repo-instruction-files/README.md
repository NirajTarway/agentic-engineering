# M05-03 Repo instruction files: AGENTS.md, CLAUDE.md, Cursor rules, Copilot instructions

| | |
|---|---|
| **Objectives** | explain what an instruction file is and when the agent reads it; decide what belongs in one and what doesn't; choose between one shared `AGENTS.md` and tool-specific files; keep the file short and true; test that the agent follows it |
| **Prerequisites** | [M05-01](../01-writing-specs-and-acceptance-criteria/README.md), [M05-02](../02-small-scoped-tasks/README.md), [M04-03](../../m04-introduction/03-how-a-coding-agent-works/README.md) (the context window) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

Every new agent session starts with no memory of your project. Without help it guesses how to run the tests, what the style is, and what it must not touch, and it guesses the same wrong way every time. An **instruction file** is the briefing the agent reads at the start of every session. Writing it once fixes a whole class of repeated mistakes.

## Intuition

A new colleague's first-day sheet: how to run things, the three rules everyone follows, and the two places never to touch. You do not hand a new colleague the whole company wiki, and you do not leave them without the sheet.

### The picture

An instruction file is tested like code: does a fresh session do the right thing?

```mermaid
flowchart LR
  W["Write: commands, rules, limits"] --> N["New session, no other help"]
  N --> Q{"Did it follow the file?"}
  Q -->|yes| K["Keep the line"]
  Q -->|no| S{"Can a check enforce it?"}
  S -->|yes| H["Move it into a hook or CI"]
  S -->|no| W2["Say it shorter and clearer"]
  W2 --> N
```

## Concepts

**What an instruction file is.** A Markdown file in your repository that the agent loads into its context at the start of a session (so it uses part of the window every time: M04-03). Different tools look for different file names. In 2026 there is a shared convention, `AGENTS.md`, described as "a README for agents".

**What belongs in it** (things the agent cannot work out from the code, and gets wrong without being told):

| Section | Example |
|---|---|
| **Commands**: how to build, test, run | `python tasks.py test` (the *only* test command) |
| **Rules**: conventions and constraints | money is whole cents, never floats; add a test for new behaviour |
| **Architecture**: where things live and how they relate | the CSV is the source of truth for currencies |
| **Never**: hard limits | never edit generated files by hand; never edit existing tests to pass |

**What doesn't belong:**

| Leave out | Why |
|---|---|
| **secrets** (keys, passwords, tokens) | the file is committed and read by tools and people |
| **long documentation** | it fills the context window on every session; link to docs instead |
| **wishes nobody checks** ("write clean code") | the agent cannot act on them and neither can a reviewer |
| **things the code already says** | extra tokens, and they go stale |
| **anything untrue** | an instruction file that is out of date misleads every session |

**Short and true.** Anthropic's Claude Code documentation suggests keeping a `CLAUDE.md` under about 200 lines. The lab's cap is 80. Each line should be something you would be annoyed to explain a third time. **True** means: the commands run, the paths exist. The lab's check verifies that every path you mention exists, because stale instructions are a common failure.

**One shared file vs tool-specific files.** If every tool you use reads `AGENTS.md`, you need only that. If one doesn't, add a **thin pointer file** for that tool that refers to `AGENTS.md` rather than copying it. Two copies of the rules will drift apart.

**Test that the agent follows it.** An instruction file is a hypothesis. The test is the lab's loop: run a task *without* it, note the mistakes, add the rules, run the **same task again** in a fresh session, and see whether the mistakes are gone. A rule the agent ignores is unclear, buried, contradicted by something else, or too much among too many.

**Rules have a limit.** Instructions *guide*, they do not *guarantee*. A rule like "never edit existing tests" is enforced by your check (the protected-file hashes in this course's labs), not by hoping. For hard limits, add an automatic check (M06) or a hook (M05-06).

## Walkthrough (an example; agent output varies)

Priya runs the request with no instruction file.

> **Example agent behaviour (before):** it runs `pytest` from the wrong folder, gets an import error, fixes it by adding a path hack, writes `format_money` with `cents / 100`, and adds JPY by editing `src/tally/_generated/currency_table.py` directly.

Three repeated mistakes, all visible in the diff. She writes `AGENTS.md` (26 lines):

```markdown
## Commands
- Run the tests with `python tasks.py test`. This is the only test command.
## Rules
- Money is whole cents stored as `int`. Never use floats: no `/`, `float()`, `round()`.
- Currency data lives in `data/currencies.csv`. That file is the source of truth.
## Never
- Never edit anything in `src/tally/_generated/` by hand. Change the CSV, then run `python tasks.py gen`.
- Never edit an existing test to make it pass.
```

She resets, starts a fresh session, and sends the same request. This time it runs `python tasks.py test` first, uses `//` and `%`, adds the JPY row to the CSV and runs the generator. Her diff is smaller and the check passes.

She notices one thing she did **not** cover: the agent guessed that yen has zero decimals. She adds a line to the file: "When a currency's decimals are not 0 or 2, ask me."

## In your tool

Checked on **2026-12-23** against the official documentation linked below. Tool details change often; trust the current docs if they differ.

| | Claude Code | Cursor | VS Code (GitHub Copilot) |
|---|---|---|---|
| Main project file | `CLAUDE.md` (project root or `.claude/CLAUDE.md`); personal: `CLAUDE.local.md`; user-wide: `~/.claude/CLAUDE.md` | **not checked** (its docs redirected during checking). The AGENTS.md site lists Cursor among tools that read `AGENTS.md`. | `.github/copilot-instructions.md`, or `AGENTS.md` |
| Reads `AGENTS.md`? | only if there is **no** `CLAUDE.md` in the working directory or above; to use both, write `@AGENTS.md` inside `CLAUDE.md` | see above (verify in Cursor's own docs) | yes: the docs call it a cross-agent format |
| Scoped rules | `.claude/rules/*.md` (optional `paths:` frontmatter) | not checked | `.github/instructions/*.instructions.md` with an `applyTo` pattern |
| Make a first draft | `/init` | not checked | not checked |
| Docs | [memory](https://code.claude.com/docs/en/memory) | [cursor.com/docs](https://cursor.com/docs) | [custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions) |

Other agentic editors: check whether the tool reads `AGENTS.md` ([agents.md](https://agents.md) lists tools that do). If not, create its own file with one line: "Read AGENTS.md first."

## Common mistakes

1. **Writing a manual.** Long files crowd the context window and are not followed. Cut to what the agent gets wrong.
2. **Duplicating the rules** in `AGENTS.md`, `CLAUDE.md` and a Copilot file. They drift. One source, thin pointers.
3. **Aspirations instead of rules.** "High quality code" cannot be followed or checked.
4. **Stale paths and commands.** Re-check them when files move. The lab's check does.
5. **Putting secrets in it.** It is committed and read by tools.
6. **Trusting it blindly.** An instruction is not enforcement. Hard limits need a check.
7. **Never testing it.** If you did not rerun the same task, you do not know it works.

<details>
<summary>Optional deep dive: instruction file or skill?</summary>

An instruction file is loaded **every** session, so it must stay small. Know-how that only some tasks need (how to write a database migration, your release checklist) is better as a **skill** or a **command** that the agent loads on demand: M05-06. Rule of thumb: *always true and short* goes in `AGENTS.md`; *sometimes needed and long* goes in a skill.
</details>

## Summary and key takeaways

- An instruction file is the briefing the agent reads at the start of every session.
- Put in **commands, rules, architecture notes and hard limits**; leave out secrets, long docs, wishes and anything untrue.
- Prefer **one shared `AGENTS.md`** with thin tool-specific pointers.
- Keep it **short and true**, and **test it** by rerunning the same task.
- Instructions guide; checks enforce.

## Further reading

- [agents.md](https://agents.md): the convention, and the tools that read it
- Claude Code docs, [How Claude remembers your project (memory)](https://code.claude.com/docs/en/memory)
- VS Code docs, [Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices)

## Navigation

**See also:** [M01-09 Start a project the agentic way](../../m01-python/09-start-a-project-the-agentic-way/README.md) shows a first `AGENTS.md` inside a health-checked project.

Previous: [M05-02 Breaking work into small, scoped tasks](../02-small-scoped-tasks/README.md) · Module: [M05](../README.md) · Next: [M05-04 Context engineering](../04-context-engineering/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M05](../../study/interview/m05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# M05-06 Reusable know-how: skills, custom commands, hooks and a personal library of examples

| | |
|---|---|
| **Objectives** | turn what you have learned into things the agent can reuse: skills, custom commands or saved prompts, hooks, and a personal library of working examples; know when each is the right tool and when a line in the instruction file is enough |
| **Prerequisites** | [M05-03](../03-repo-instruction-files/README.md), [M05-04](../04-context-engineering/README.md), [M05-05](../05-plan-before-you-build/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git, ruff (installed by the lab), your agentic editor |

## Why it matters

By now you have repeated yourself: the same review checklist, the same "money is whole cents" explanation, the same "run the linter". Every repetition is cost and a chance to forget something. Simon Willison's advice is to **hoard things you know how to do**: keep small, working examples and routines so you (and the agent) can reuse what already works, instead of re-deriving it each time.

## Intuition

A good workshop has jigs, templates and a pegboard with the right tool outlined on it. You do not re-measure the same cut each time, and you do not rely on remembering to wear goggles: there is a sign at the saw. The jigs are examples, the pegboard is your library, and the sign is a hook.

### The picture

Which form should a piece of know-how take?

```mermaid
flowchart TD
  A{"Must it happen every time, automatically?"} -->|yes| H["Hook"]
  A -->|no| B{"Short and always true for this project?"}
  B -->|yes| I["Instruction file"]
  B -->|no| C{"Easier to show than to say?"}
  C -->|yes| E["Working example"]
  C -->|no| D{"Do you want to start it yourself?"}
  D -->|yes| M["Command or saved prompt"]
  D -->|no| S["Skill, loaded when needed"]
```

## Concepts

Four reusable things, each for a different job:

| Tool | What it is | Use it for |
|---|---|---|
| **Skill** | a folder of instructions (and optionally scripts) that the agent loads **when a task needs it** | know-how that is long or only sometimes needed (a release checklist, a migration recipe) |
| **Custom command / saved prompt** | a prompt you run by name (a slash command, or a file you paste) | a routine you trigger yourself, the same way each time (review this diff) |
| **Hook** | a script that runs **automatically** at set points (after an edit, before a tool call) | things that must happen every time, without anyone remembering (lint after edit; block edits to protected files) |
| **Library of examples** | small, working snippets in a folder | patterns easier to *show* than to *describe* (how we handle money; how a CLI command is built) |

**How to choose.** Ask three questions:

1. **Must it happen every time, automatically?** A hook. (Instructions *ask*; hooks *enforce*.)
2. **Is it long, or needed only for some tasks?** A skill or a saved prompt, loaded on demand, so it does not fill the window every session.
3. **Is it short, always true, and about this project?** A line in `AGENTS.md` (M05-03).

And: **is a pattern easier to show than to say?** An example file. "Do it like `EXAMPLES/cli_subcommand.py`" is shorter and more precise than three paragraphs.

**Examples must be working examples.** An example that does not run, or uses a style you no longer follow, teaches the agent to copy your mistakes. Keep them small, runnable (`python EXAMPLES/x.py` prints something), lint-clean, and with a one-line note saying when to use them. Then **point to them** in prompts rather than pasting them (M05-04).

**Hooks need care.** They run without asking. A good hook is:

- **small and fast** (it runs often);
- **predictable** (lint, format, or block; not "do something clever");
- **tested** (trigger it deliberately);
- **committed**, so the team shares it, and **visible** (people should know it exists).

A hook can also *block*: for example, refuse any edit to files under `tests/`. That is stronger than an instruction in `AGENTS.md` that the agent may ignore (M05-03).

**Portable first.** Skills, commands and hooks differ between tools and change fast. A plain `prompts/` folder, an `EXAMPLES/` folder and a git pre-commit hook work in **any** editor, and are a good home for the canonical version. Add the tool-native version (a skill, a slash command) as a convenience that points to the same content.

**Keep your library alive.** Add an example when you explain something for the second time. Delete one when the pattern changes. A library is a small garden, not a landfill.

## Walkthrough (an example; agent output varies)

Priya has explained "money is whole cents, and mind the negative numbers" in three different sessions. She decides to stop.

1. **Example.** She writes `EXAMPLES/money_cents.py`: two small functions and a demo that proves `0.1 + 0.2 != 0.3` and `-5` formats as `-0.05`. She adds `EXAMPLES/cli_subcommand.py` (how a subcommand is registered, handled and tested) and a README line for each.
2. **Saved prompt.** She turns the course's review checklist into `prompts/review-checklist.md` (when to use; nine items; a verdict format). For her editor she also creates the tool's own command pointing at it.
3. **Hook.** She sets her editor to run `ruff` after each edit, and commits the config. She tests it: an unused import, a complaint, a fix.

A week later: *"Add a `total` subcommand. Follow `EXAMPLES/cli_subcommand.py`, and format money using `EXAMPLES/money_cents.py`. Plan first."* The agent produces a small diff that already respects the patterns. The hook runs after its edits. She runs her saved review prompt on the diff, and approves.

What she did **not** do: explain cents again, remember to lint, or retype the checklist.

## In your tool

Checked on **2026-12-23** against the official documentation linked below, partly. This area changes fast; trust the current docs where they differ. **Cursor was not checked** (its docs redirected during checking).

| | Claude Code | Cursor | VS Code (GitHub Copilot) |
|---|---|---|---|
| **Skill** | folder `.claude/skills/<name>/SKILL.md` (project) or `~/.claude/skills/<name>/SKILL.md` (personal); `description` in the frontmatter tells the agent when to use it ([skills](https://code.claude.com/docs/en/skills)) | not checked | a folder with `SKILL.md` (frontmatter `name`, `description`); folder locations not confirmed ([agent skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)) |
| **Command / saved prompt** | `.claude/commands/<name>.md` gives `/<name>`; the docs say new work should prefer a skill, and old command files keep working | not checked | **prompt files**: `.github/prompts/<name>.prompt.md`, run with `/<name>` in chat ([prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files)) |
| **Hook** | `hooks` in `.claude/settings.json` (shareable) or `.claude/settings.local.json` (yours); events such as `PostToolUse` and `PreToolUse`, with a `matcher` like `"Edit\|Write"`; a `PreToolUse` hook can block ([hooks](https://code.claude.com/docs/en/hooks)) | not checked | a **preview** feature: JSON files in `.github/hooks/`, events such as `postToolUse` and `preToolUse` ([hooks](https://code.visualstudio.com/docs/agent-customization/hooks)) |
| **Manual fallback** | `prompts/`, `EXAMPLES/` and `.githooks/pre-commit` | same | same |

The lab's `check.py` accepts either a Claude Code `PostToolUse` hook that runs `ruff`, a VS Code `postToolUse` hook that runs `ruff`, or the portable pre-commit hook. For other editors, use the pre-commit fallback, and add your editor's native hook if it has one.

An example of the Claude Code hook the lab accepts (check the current docs before relying on it). Two details matter: the hook only *reports* (no `--fix`, so it never edits files behind your back), and it sends ruff's findings to standard error and exits with code **2**, because after an edit that is what shows them to the agent. With exit code 0 the agent never sees standard error, and with any other code the failure does not block. (Checked in the hooks documentation on 2026-12-25; the hook itself was not run in a live session.)

```json
{
  "hooks": {
    "PostToolUse": [
      { "matcher": "Edit|Write", "hooks": [ { "type": "command", "command": "python -m ruff check . 1>&2 || exit 2" } ] }
    ]
  }
}
```

## Common mistakes

1. **Putting everything in `AGENTS.md`.** Long know-how belongs in a skill or saved prompt, loaded on demand.
2. **Hooks that do too much.** A slow or surprising hook gets disabled, or worse, trusted.
3. **Examples that do not run.** Run them in your checks.
4. **Duplicating an example's content in the prompt.** Point to the file.
5. **Never pruning.** Stale examples teach stale patterns.
6. **Relying on an instruction where a hook belongs.** "Never edit tests" in a file is advice. A blocking hook is a rule.
7. **A hook nobody knows about.** Commit it, and mention it in `AGENTS.md`.

<details>
<summary>Optional deep dive: when is a hook the wrong tool?</summary>

Hooks run on every matching event, so they suit cheap, deterministic checks. For slow checks (a full test suite, a security scan) use a CI gate (M06-05) instead. For decisions that need judgment (is this change in scope?), use review, not a hook. And remember a hook runs on your machine with your permissions: only run hooks from sources you trust.
</details>

## Summary and key takeaways

- **Hoard what you know how to do**: keep working examples and routines you can point the agent at.
- **Skill** = loaded on demand; **command / saved prompt** = you trigger it; **hook** = runs automatically; **examples** = patterns that are easier to show than say.
- Use a **hook** when something must happen every time; an **instruction** when it is short and always true.
- Examples must **run**, be **small**, and be **pointed to**, not pasted.
- Start **portable** (`prompts/`, `EXAMPLES/`, a pre-commit hook), then add tool-native versions.
- Hooks run without asking: keep them small, tested and visible.

## Further reading

- Simon Willison, [Hoard things you know how to do](https://simonwillison.net/guides/agentic-engineering-patterns/hoard-things-you-know-how-to-do/)
- Claude Code docs: [Skills](https://code.claude.com/docs/en/skills) and [Hooks](https://code.claude.com/docs/en/hooks)
- VS Code docs: [Prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files), [Agent skills](https://code.visualstudio.com/docs/agent-customization/agent-skills), [Hooks](https://code.visualstudio.com/docs/agent-customization/hooks)
- Ruff documentation: [docs.astral.sh/ruff](https://docs.astral.sh/ruff/)

## Navigation

Previous: [M05-05 Plan before you build](../05-plan-before-you-build/README.md) · Module: [M05](../README.md) · Next: [M06-01 Tests as the definition of done](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M05](../../study/interview/m05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

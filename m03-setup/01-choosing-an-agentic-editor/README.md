# M03-01 Choosing and setting up an agentic editor

| | |
|---|---|
| **Objectives** | explain what an agentic editor is; compare the main options on capabilities; install one; set cautious approval modes; have the agent explain code before changing it, and check what it says |
| **Prerequisites** | Python basics, a terminal, basic git. Nothing about AI agents. |
| **Time** | about 60 to 90 minutes |
| **Tools** | Python 3.11+, git, and one agentic editor (Claude Code, Cursor, VS Code with GitHub Copilot, or similar) |

## Why it matters

Your first agent session sets your habits. If the first thing you do is give an agent full permission and a vague task, you learn that agents are magic. If the first thing you do is make it *read, explain and ask*, you learn that they are tools you supervise. This lesson builds the second habit.

## Intuition

Picture a new colleague who types extremely fast, has read a lot, and has never seen your project. On day one you would not hand over the production keys. You would say: "Read the code, tell me what you think it does, and ask before you touch anything." Then you would check their answer against the code.

That is the whole lesson.

### The picture

Choose by your constraints first, then by one small trial, not by a feature list.

```mermaid
flowchart LR
  C["Constraints: data rules, budget, editor"] --> S["Two candidates"]
  S --> T["The same small task in both"]
  T --> E["Compare evidence: diff, checks, your effort"]
  E --> D["Decide, write down why, look again later"]
```

## Concepts

**Agentic editor.** An editor or command-line tool whose AI can **read files**, **edit them** and **run commands**, in a loop, until it decides the task is done. A plain chat window can only talk. An agentic editor can act. (How that loop works inside is taught in [AI Odyssey, M19 Agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)); here you only need to use it.)

**Approval (permission) mode.** The setting that decides what the agent may do without asking you. Typical levels:

| Level | The agent may | Use it |
|---|---|---|
| Ask for everything | read freely; asks before every edit and command | **start here** |
| Auto-accept edits | edit files without asking; still asks before commands | when you trust the task and use git (M03-03) |
| Auto / bypass | run almost anything on its own | not in this course's early lessons; only in a sandbox (M06-04) |

**Why start cautious.** The agent can be wrong, and a command can do damage that a wrong sentence cannot: deleting files, installing packages, sending data over the network. Asking costs you a click. Not asking can cost you an afternoon.

**How to choose an editor.** Compare on capabilities, not hype or price (plans change, so this course quotes no prices):

| Question | Why it matters |
|---|---|
| Does it work in the terminal, in an editor window, or both? | match your habits |
| Can you see and control approvals per action? | safety |
| Does it show diffs before applying edits? | review (M06-07) |
| Does it read project instruction files (M05-03)? | repeatable behaviour |
| Does it work with your OS and Python setup? | the labs must run |
| Which models can you use, and is there a plan that fits you? | check the tool's current pricing page yourself |

Every lab in this course works with any of them.

## Walkthrough (an example; your agent's output will differ)

The engineer, Priya, has opened the lab in her editor and set it to ask before everything.

**1. She tests the leash.** *Prompt:* "Create a file called hello.txt." The editor shows a permission prompt. She clicks **No**. Good: the leash works.

**2. She asks for an explanation, read-only.**

> **Prompt (You → Agent):** Explain this project to me. Read the files first. Do not change anything. Tell me what each file does and how to run it.

> **Example agent output:** "Tally is a small expense tracker. `expenses.py` defines an `Expense` record and functions to add, total, load and save. `cli.py` is a command-line front end with `add` and `list` commands. Run it with `python -m tally.cli add Asha Pizza 24.00`. Tests are in `tests/`, run with `pytest`. Money is kept in cents..."

**3. She checks it.** The summary says amounts are "kept in cents". She opens `expenses.py` and finds `amount_cents: int`. True. It also says data is saved "to a database". She searches and finds `json.dumps` and a file path. **False**: it is a JSON file. She notes the error.

**4. She writes `EXPLAIN.md` herself.** She does not paste the summary. She writes: "Tally keeps a list of who paid what, stored in a JSON file." The wrong "database" claim does not enter her notes.

**5. She decides.** In "One thing I'd change" she writes a *suggestion* (a per-person total) and does not ask the agent to build it. She runs `pytest` and `python check.py`: `6/6`.

What Priya decided, and the agent didn't: which mode to use, which claim to trust, what goes in her notes, and that today's job ends at "understand".

## In your tool

Checked on **2026-12-23** against the official documentation linked below. Tools change often: if something here does not match your screen, trust the current docs.

| | Claude Code | Cursor | VS Code (GitHub Copilot agent mode) |
|---|---|---|---|
| Install | `winget install Anthropic.ClaudeCode` (Windows), `brew install --cask claude-code` (macOS), or the install script on the [quickstart](https://code.claude.com/docs/en/quickstart). Check with `claude --version`. | Download the editor from [cursor.com](https://cursor.com). **Not checked** against the docs on this date (docs site redirected). | Install [VS Code](https://code.visualstudio.com), then set up GitHub Copilot ([docs](https://code.visualstudio.com/docs/copilot/agents/overview)). |
| Start | `cd` into the folder, run `claude` | open the folder, open the Agent panel | open the folder, open the Chat view in agent mode |
| Cautious mode | `default` ("Manual" in the CLI): asks before edits, commands and network. Switch modes with `Shift+Tab`. | Not checked: look for the setting that controls auto-running commands and keep it off. | "Manual permissions" (the default). |
| Approve a step | answer the prompt: Yes / No | per tool call | "Allow Once" or "Skip"; avoid "Always Allow" for now |
| Riskier settings to avoid today | `bypassPermissions`, `auto`; `acceptEdits` is fine from M03-03 | auto-run / "yolo"-style options | "Allow all", terminal auto-approve settings (`chat.tools.terminal.autoApprove`) |
| Docs | [permissions](https://code.claude.com/docs/en/permissions) | [cursor.com/docs](https://cursor.com/docs) | [approvals](https://code.visualstudio.com/docs/agents/run/approvals) |

Other agentic editors: look for the same three things: a way to see what it will do, a prompt before edits, a prompt before commands.

Free-tier availability and prices vary and change: check each tool's own pricing page.

## Common mistakes

1. **Granting full permission on day one** "to save clicks". You can't review what you didn't see.
2. **Pasting the agent's explanation as your notes.** Then you've learned nothing, and its errors are now yours. Write it yourself.
3. **Trusting a confident summary.** Agents state wrong things in the same tone as right ones. Verify one claim, every time.
4. **Letting "explain" turn into "fix".** If the agent starts editing, stop it. One task per session.
5. **Choosing by hype.** Pick what runs on your machine and lets you control approvals. You can switch later: the skills transfer.
6. **Opening your most valuable repository first.** Practise on a throwaway copy.

<details>
<summary>Optional deep dive: why does "read first" help the agent too?</summary>

The agent only knows what is in its context: your prompt, and the files it reads. An agent that has read the code before acting makes fewer guesses. Asking it to explain first also shows you early whether it has understood the project. If its explanation is wrong, its edits would have been wrong too. M05-04 returns to this under *context engineering*; M04-03 explains the context window.
</details>

## Summary and key takeaways

- An **agentic editor** reads, edits and runs commands in a loop.
- Start in the **strictest approval mode**; loosen it only with a reason, git, and (later) a sandbox.
- **Explain before change**: ask the agent to read and explain, then **check** its claims against the code.
- You write your own notes. The agent is a source, not an author.
- Done = evidence: `pytest` and `python check.py`, not the agent's say-so.

## Further reading

- [Claude Code: quickstart](https://code.claude.com/docs/en/quickstart) and [permissions](https://code.claude.com/docs/en/permissions)
- [VS Code: tool approvals](https://code.visualstudio.com/docs/agents/run/approvals)
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (explore first, then plan, then code)
- Simon Willison, [Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/)

## Navigation

Previous: (start) · Module: [M03 Setup and your first agentic task](../README.md) · Next: [M03-02 The same task twice](../02-the-same-task-twice/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M03](../../study/interview/m03.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

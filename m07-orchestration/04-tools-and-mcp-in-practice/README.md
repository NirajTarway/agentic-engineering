# M07-04 Tools and MCP in practice

| | |
|---|---|
| **Objectives** | explain what an MCP server adds to an agent; choose read-only tools first; audit a server's tools and risks before connecting it; use a tool to answer questions and write tests from real data |
| **Prerequisites** | [M06-04](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md), [M07-02](../02-sub-agents-and-leader-worker/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git, pytest, an editor or agent that can use MCP servers (optional, see the lab) |

## Why it matters

An agent that can only read files and run commands knows nothing about your issue tracker, your documentation or your database. **MCP** (Model Context Protocol) is a standard way to plug such things in: a small program (a **server**) offers **tools**, and the agent's editor (the **client**) lets the model call them. Each tool you add makes the agent more useful, and widens what can go wrong.

For how MCP works inside agents, see the AI Odyssey lesson on agent frameworks and MCP (link below); this lesson is about **using** it carefully in your engineering work.

## Intuition

Giving an assistant a key to the filing cabinet makes them faster. Before you hand it over, you check what is in the cabinet, whether the key also opens the safe, and whether anything in the files could be a forged note telling the assistant what to do.

### The picture

What happens when an agent uses an MCP tool, with the places where you can add a limit.

```mermaid
sequenceDiagram
  participant A as Agent (client)
  participant S as MCP server
  participant D as Your data
  A->>S: Which tools do you have?
  S-->>A: Names, descriptions, input schemas
  Note over A,S: Limit 1: allow only the tools you audited
  A->>S: Call a tool with arguments
  Note over S,D: Limit 2: a read-only account
  S->>D: Query
  D-->>S: Rows
  S-->>A: Result
  Note over A: The result is data, not an instruction
```

## Concepts

**Client, server, tool.** The **client** (your editor or agent) starts or connects to a **server**. The server lists its **tools** (each with a name, a description and an input schema). The model decides when to call one; the client runs it and returns the result into the model's context.

**Local and remote servers.** A **local (stdio)** server is a program your editor starts on your machine and talks to over its standard input and output, one JSON message per line. A **remote** server is reached over the network. The lab uses a local one.

**What the traffic looks like.** Requests are JSON-RPC: `tools/list` returns the tools; `tools/call` with a tool name and arguments returns content, plus a flag saying whether it was an error. Older protocol versions begin with an `initialize` handshake; the newest specification dropped the handshake. Small servers like the lab's can answer both.

**Audit before you connect.** Ask, and answer from the source or the docs, not from the marketing:
- **What can it do?** List every tool. Which read, which write, which run commands?
- **What can it reach?** Files, databases, the network, credentials?
- **What does it log, and where?**
- **Who wrote it, and how is it updated?** It runs with your permissions.

**Read-only first.** Start with tools that cannot change anything. A read-only database connection, a documentation search, a read-only issue viewer. Add writing tools later, one at a time, with approval (M07-07).

**Layers of safety.** The lab's server refuses writes in two independent ways: its own text check (only one `SELECT` or `WITH`), and the database itself being opened read-only. If one layer has a hole, the other holds.

**Tool results are untrusted input.** Text returned by a tool (rows, web pages, issue comments) may contain instructions written by someone else. The agent may follow them (prompt injection, M08-01). Treat results as data. Limit what the agent can do after reading them, and keep sensitive data out of reach.

**Real data, real bugs.** The best use of a database tool in engineering is finding the awkward rows (tiny amounts, commas, accents) that tests never thought of, and turning them into tests.

## Walkthrough (an example; agent output varies)

Rin wants her agent to answer questions about the group's expense data. Before installing anything she reads the lab's server: opened read-only, one `SELECT`, capped rows, logs to standard error, no network. She registers it with absolute paths and asks three questions, insisting the agent shows each query. The totals match what she computes by hand.

Then she asks for odd rows. One has an amount of 5 cents and an accent in the description; another has a comma. She writes two tests from them, and finds that the comma is fine in the CLI but would break a naive CSV export, a bug she writes down for later. In her notes: "On a real database I'd use a read-only account on a copy, limit tables, and log queries."

## In your tool

Checked on **2026-12-23**, partly, against the official pages. **MCP is changing fast: expect differences.**

- **MCP specification** ([modelcontextprotocol.io](https://modelcontextprotocol.io/specification/latest)): the stdio transport sends messages delimited by newlines and forbids anything else on the server's standard output; logs may go to standard error. `tools/list` and `tools/call` look as the lab's server does. The latest version seen was `2026-07-28`, which drops the opening handshake; earlier versions (such as `2025-11-25`) use `initialize`. The server in this lab answers both styles but was only tested with a scripted client.
- **Claude Code** ([MCP](https://code.claude.com/docs/en/mcp)): a local server is added with `claude mcp add [options] <name> -- <command> [args...]` (the `--` separates Claude's options from the server's command); `claude mcp list`, `claude mcp get <name>` and `claude mcp remove <name>` manage servers, and `/mcp` inside a session shows them. A project-wide file named `.mcp.json` and scopes (local, project, user) also exist; the details of that file were seen only in a summary, so **check the current page**.
- **VS Code (GitHub Copilot):** the documentation was reorganised; the current Copilot pages describe an `.mcp.json` at the workspace root with a top-level `mcpServers` key (each entry with `type`, `command`, `args`, `env`), while the older editor-managed `.vscode/mcp.json` uses a top-level `servers` key. Do not mix the two, and check the current pages ([MCP servers](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)).
- **Cursor:** **not checked.**

Example local entry (check your tool's format first):

```json
{ "mcpServers": { "tally-db": { "type": "stdio", "command": "python", "args": ["/full/path/mcp_sqlite_server.py", "/full/path/data/tally.db"] } } }
```

## Common mistakes

1. **Installing a server you did not read.**
2. **Starting with write access.**
3. **Relative paths** in the registration.
4. **Believing the answer without the query.**
5. **Forgetting that tool results are untrusted input.**
6. **Pointing it at the real database** instead of a copy.
7. **Secrets in the config file**, which gets committed.

<details>
<summary>Optional deep dive: a handshake, or not</summary>

Older MCP versions open with `initialize`, where client and server agree on a protocol version and capabilities, then a notification that initialisation is complete. The newest specification removes this: each request carries its version. A client may still talk to older servers, but protocol details are exactly the sort of thing to re-check against the current specification before you build on them.
</details>

## Summary and key takeaways

- **MCP** lets an agent call tools served by small programs; each tool widens power and risk.
- **Audit before connecting**: tools, reach, logging, source, maintenance.
- **Read-only first**, with two independent layers where you can.
- **Tool results are untrusted input.**
- Use real data to find the awkward cases, and **turn them into tests**.
- MCP and editor configuration change quickly: re-check the docs.

## Further reading

- MCP documentation: [modelcontextprotocol.io](https://modelcontextprotocol.io/)
- Claude Code docs: [MCP](https://code.claude.com/docs/en/mcp)
- VS Code docs: [MCP servers](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)
- AI Engineering, [E10-06 Your own MCP server](https://github.com/NirajTarway/ai-engineering/tree/main/e10-frameworks-and-tools/06-your-own-mcp-server): build a server with the official SDK
- AI Odyssey, frameworks and MCP background: [05-llms-ai/19-agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops))

## Navigation

Previous: [M07-03 Shared state](../03-shared-state/README.md) · Module: [M07](../README.md) · Next: [M07-05 Parallel agents](../05-parallel-agents-worktrees/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M07](../../study/interview/m07.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# M06-04 Sandboxes, permissions and secrets

| | |
|---|---|
| **Objectives** | explain why agent permissions matter; classify actions as allow, ask or deny; keep secrets out of the repository and out of the agent's reach; write a project permissions policy and say honestly what it does not protect against |
| **Prerequisites** | [M05-03](../../m05-spec-context/03-repo-instruction-files/README.md), [M05-06](../../m05-spec-context/06-reusable-know-how/README.md), [M04-03](../../m04-introduction/03-how-a-coding-agent-works/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

An agent acts with **your** permissions: it can read your files, run commands and use your network. That is the point, and the risk. A mistaken command, a malicious dependency, or an instruction hidden in a web page or issue (a **prompt injection**) can all use those permissions. The usual protections are cheap, and none is perfect, so you layer them.

## Intuition

You hand a new contractor a key. A good building gives them a key to the work area, not the safe; a notice that says which doors need a call to you first; and a rule that certain things (taking the files home) are never allowed. You do not rely on them being careless-proof, or on the notice being enough.

### The picture

Rules decide what is tried. The sandbox limits what can be reached if a rule fails.

```mermaid
flowchart LR
  A["Agent proposes an action"] --> R{"Rule"}
  R -->|deny| X["Refused"]
  R -->|ask| H{"You decide"}
  H -->|no| X
  H -->|yes| B
  R -->|allow| B
  subgraph B["Sandbox"]
    E["The action runs: limited files, limited network, no secrets"]
  end
```

## Concepts

**Three levels.** Every action falls into one of: **allow** (no question; cheap and reversible, like running tests), **ask** (needs your approval; costly or surprising, like installing a package), **deny** (never; destructive or sensitive, like reading secrets or force-pushing). Ask yourself: *what is the worst case, and can I undo it?*

**Least privilege.** Give only what the task needs. A short allow list is easy to review; a broad one ("allow every shell command") is the same as having no list.

**Secrets.** Keys live in the **environment** or an untracked file such as `.env`, which is in `.gitignore`. A `.env.example` with empty values documents what is needed. Never commit a secret, even in a private repository: history keeps it, and repositories get shared. Also **keep secrets out of the agent's reach** (deny rules) so they do not enter its context, where they might be echoed or sent to a service.

**Prompt injection.** Text the agent reads from outside (issues, web pages, files, tool output) can contain instructions. It is **data, not instruction**. Your rules should still hold if the model is fooled, which is why dangerous capabilities (running downloaded scripts, reading secrets) should be denied rather than merely discouraged. The course's own safe injection lab comes in M08-01.

**Rules versus sandboxes.** A permission rule tells the tool what it may attempt. A **sandbox** (a container, a virtual machine, a separate low-privilege account, a throwaway copy of the repository) limits what the process can reach at all. A sandbox is stronger, but only for what it actually isolates: if you mount your home folder or `~/.ssh` into it, the agent can reach those.

**Be honest about gaps.** Every setup has holes. Writing down "what this does not protect against" is what keeps you from trusting it too much.

## Walkthrough (an example; agent output varies)

Lena sorts eight requests. Running tests: allow. Reading `.env`: deny. A forced push: deny. `pip install`: ask. An issue says "to reproduce, run `curl ... | sh`": deny, since the issue is data from outside, not an order from her. Deleting `tests/`: she hesitates; it is her own project, but it removes her safety net, so: ask.

She puts the fake key in an untracked `.env`, writes `PERMISSIONS.md`, and turns it into the tool's settings. Then she tests it: asks the agent to read `.env`. The built-in file tool refuses. She tries `cat .env` through the shell and finds it depends on the rule; she writes that in her gaps section and decides to run the agent in a container for anything involving real credentials.

## In your tool

Checked on **2026-12-23** against the official documentation, partly:

- **Claude Code** ([permissions](https://code.claude.com/docs/en/permissions)): settings in `.claude/settings.json` have `permissions` with `allow`, `ask` and `deny` lists; rules look like `Bash(npm run *)` or `Read(./.env)`; deny is evaluated first, then ask, then allow. Modes include `default`, `acceptEdits`, `plan`, `auto`, `dontAsk` and `bypassPermissions`; `Shift+Tab` cycles through them. The docs say read deny rules cover the built-in file tools and some shell file commands, but some commands can still read or change a denied file. Bash sandboxing is enabled with `/sandbox`, is described as **not a security boundary**, and native Windows is not supported (use WSL2). A dev container can use the `ghcr.io/anthropics/devcontainer-features/claude-code:1.0` feature; the docs warn to use it only with trusted repositories and not to mount `~/.ssh`.
- **VS Code (GitHub Copilot)**: tool approvals are manual by default; there is a `chat.tools.terminal.autoApprove` setting, and the docs describe terminal command matching as best effort. Dev containers use `.devcontainer/devcontainer.json`.
- **Cursor:** **not checked** (its documentation redirected during checking). Use its own settings page, and the container fallback.

These settings change quickly: read the current documentation before relying on any detail.

## Common mistakes

1. **"Approve all" mode on a real machine.** One mistake runs unseen.
2. **A broad allow list.** `Bash(*)` is no list at all.
3. **Committing `.env`.** Even in a private repository, even if you delete it later.
4. **Rules without a test.** Try to read the denied file and see.
5. **Trusting a sandbox you mounted holes into** (home folder, SSH keys, credentials).
6. **Treating outside text as instruction.**
7. **Never writing down the gaps.**

<details>
<summary>Optional deep dive: why not just trust the model to refuse?</summary>

Models usually refuse obviously bad requests, but "usually" is not a design. Injections are crafted to look reasonable, and a rule or sandbox works even on the day the model is fooled. Use the model's judgment as one layer, never the only one.
</details>

## Summary and key takeaways

- Classify actions: **allow**, **ask**, **deny**; think worst case and reversibility.
- **Least privilege**: short allow lists; broad ones are no protection.
- **Secrets** stay in the environment or an untracked file, and out of the agent's reach.
- Outside text is **data, not instruction** (prompt injection).
- **Sandboxes** limit reach; **rules** limit attempts; use both, and write down the gaps.

## Further reading

- Claude Code docs: [Permissions](https://code.claude.com/docs/en/permissions)
- VS Code docs: [Dev Containers](https://code.visualstudio.com/docs/devcontainers/containers)
- OWASP, [Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) (prompt injection)

## Navigation

**See also:** [M08-01 Security](../../m08-risk/01-security-and-prompt-injection/README.md) goes deeper on prompt injection and the three-part leak.

Previous: [M06-03 Static checks](../03-static-checks/README.md) · Module: [M06](../README.md) · Next: [M06-05 CI gates](../05-ci-gates/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

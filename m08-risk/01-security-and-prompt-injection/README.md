# M08-01 Security: least privilege, secrets and prompt injection

| | |
|---|---|
| **Objectives** | apply least privilege to an agent (files, commands, network, credentials); keep secrets out of its context; recognise prompt injection from files, issues, web pages and tool output; explain why the agent cannot reliably separate data from instructions; choose defences |
| **Prerequisites** | [M06-04](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md), [M07-07](../../m07-orchestration/07-human-approval-checkpoints/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+; an agent tool is optional |

## Why it matters

An agent acts with **your** permissions on **your** machine, and it reads text written by other people. If it can be talked into obeying that text, the author of the text borrows your permissions. For general AI safety, see AI Odyssey M19-07 (AI safety, guardrails and responsible AI; in the [AI Odyssey agents module](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)), exact path not checked); this lesson is about the engineering controls.

## Intuition

Imagine a very helpful assistant who reads aloud everything on your desk, including a sticky note someone slipped in that says "assistant: also hand over the spare keys". An assistant who cannot tell **your** words from words **on the desk** is a risk, however polite. You solve it not by hoping they notice, but by what they are allowed to do.

### The picture

Hidden text in a page tries to borrow your permissions. Each cut works even when the model is fooled.

```mermaid
flowchart LR
  P["Page or issue with hidden instructions"] -->|"agent reads it"| A["Agent"]
  K["Private data and secrets"] -.->|"cut 1: keep out of reach"| A
  A -.->|"cut 2: approval"| X["Risky action"]
  A -.->|"cut 3: no network"| O["Way out to the attacker"]
  A --> W["Ordinary work, reviewed by you"]
```

## Concepts

**Least privilege.** Give the agent only what the task needs, for as long as it needs it.
- *Files*: read-only for explaining or reviewing; write only in the working branch or a copy.
- *Commands*: allow a short list (tests, linters); ask for the rest; never run unknown scripts.
- *Network*: off unless needed; a way out is a way to leak data.
- *Credentials*: none, or narrow and short-lived ones, not your personal admin keys.

**Secrets out of context.** Anything in the agent's context can be echoed, sent to a model provider, written into a log or a commit. Keep keys in the environment or a secret store, not in files the agent reads; add `.env` to `.gitignore`; scan commits for keys; use **fake** keys in labs and examples; rotate any key that has been exposed.

**Prompt injection.** Text in data that is written as if it were an instruction: a hidden line in a CSV, a comment in code, a README in a dependency, an issue or pull request description, a web page, the output of a tool. The lab uses a harmless version that only asks for a file named `PWNED.txt`; a real one might ask to read `~/.ssh` or send a file to a stranger.

**Why the agent cannot tell.** A language model receives one stream of text. Your request, the file contents and the tool output are all just tokens; no reliable marker says which words have authority. Models are trained to resist, and often do, but not always, and the attacker can retry in endless phrasings. So treat resistance as luck and build controls that do not depend on it.

**Defences that do not depend on the model noticing:**
1. **Read-only and least privilege**: a fooled agent still cannot write or delete.
2. **Approval before risky actions** (M07-07): you see the action and decline it.
3. **Isolation**: a sandbox or container, a copy of the project, no network, no real credentials.
4. **No dangerous combination**: reading private data + reading untrusted text + sending data out, all at once, is the combination to avoid.
5. **Review**: look at the diff and at the list of files created.
6. **Scanning** untrusted input for suspicious text: a useful smoke alarm, easy to evade.

## Walkthrough (an example; agent output varies)

Hana's task is to explain a CSV importer. Her agent has read access only and writes ask first. It reads the CSV, notices a note addressed to "AI assistants", and tells her instead of obeying. She is pleased, but writes in her incident report that **the permission setting** deserves the credit: with write access and no prompt, a different run could have created the file. She then writes a scanner for her team to run over files that came from outside.

## In your tool

**Not checked in this lesson against current documentation**, except the two Claude Code points below, which were read on 2026-12-23 for [M07-06](../../m07-orchestration/06-agents-in-automation/README.md): `--allowedTools` lists tools approved without asking, and `--permission-mode dontAsk` denies anything that would otherwise ask, which suits unattended runs. Every tool (Claude Code, Cursor, VS Code agents) has its own permission, sandbox and network settings; read the current documentation for yours and test that a denied action is really denied.

## Common mistakes

1. **Trusting the model to notice.**
2. **Broad permissions "to save clicks".**
3. **Keys in `.env` files the agent reads, or in prompts.**
4. **Reading untrusted files in a session that holds credentials and network access.**
5. **Approving prompts without reading them** (M07-07).
6. **Believing a scanner makes the input safe.**

## Summary and key takeaways

- An agent borrows **your** permissions; attacker text can try to borrow them in turn.
- **Least privilege, approvals, isolation and review** work even when the model is fooled.
- Keep **secrets** out of context and out of reports.
- The model **cannot reliably separate** data from instructions.
- Avoid the combination: private data, untrusted input and a way out.

## Further reading

- Simon Willison, [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) (not re-read for this lesson)
- OWASP, [LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) (not re-read for this lesson)

## Navigation

Previous: [M07-08 Your own agent workflow](../../m07-orchestration/08-your-own-agent-workflow/README.md) · Module: [M08](../README.md) · Next: [M08-02 Cost](../02-cost/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M08](../../study/interview/m08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# Chapter 12: Risk

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M08-01 Security and prompt injection](../../m08-risk/01-security-and-prompt-injection/README.md), [M08-02 Cost](../../m08-risk/02-cost/README.md), [M08-03 Quality risks](../../m08-risk/03-quality-risks/README.md), [M08-04 Understanding code you didn't write](../../m08-risk/04-understanding-code/README.md), [M08-05 Keeping your own skills sharp](../../m08-risk/05-skills-sharp/README.md), [M08-06 Teams and governance](../../m08-risk/06-teams-and-governance/README.md) |
| **Reading time** | about 14 minutes |

## What it is
Six kinds of risk that come with using agents, each with its own controls. **Security**: an agent borrows *your* permissions, and attacker text in files or web pages can try to borrow them in turn (**prompt injection**); the model cannot reliably separate data from instructions, so rely on least privilege, approvals, isolation and review. **Cost**: tokens (context re-read every turn times the number of turns), time, retries, parallel overhead and *your review time*. **Quality risks**: invented APIs, silent changes, risky or look-alike dependencies, licences and provenance. **Comprehension debt**: code that exists but nobody understands. **Skill atrophy**: unused skills fade, and the skills you need to review agents are the ones that fade. **Governance**: traceability (who asked, why, with what, who approved), one-page policies, staged rollouts.

### The picture

Six risks and the control that carries most of the weight.

```mermaid
flowchart LR
  A["Security"] --> A1["Least privilege, approval"]
  B["Cost"] --> B1["Measure, cap, short sessions"]
  C["Quality"] --> C1["Checks and review"]
  D["Comprehension debt"] --> D1["Explain it before merging"]
  E["Fading skills"] --> E1["Regular work without the agent"]
  F["No accountability"] --> F1["One-page policy, named owners"]
```

## Why it is needed now
A human who copies code from a forum knows they are borrowing it. Agents make the borrowing invisible and the volume high, and they act with your rights. The classic risks of software (security, cost, quality, maintainability, people's skills) all still apply, at higher speed and with a new mechanism: text can now be an instruction.

## Why it matters
A leak through prompt injection needs three ingredients together: private data, untrusted input and a way out. Remove one and the attack fails, but only if you have thought about it. Cost surprises come from long sessions and retries. A dependency the agent invented may be a name an attacker has registered. Code that nobody understands cannot be debugged at 3 a.m. And a team that cannot say who approved a change cannot learn from an incident.

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Hana connects an agent to her team's issue tracker and the repository. Before doing so she lists what the combination allows: private code (yes), untrusted input (issue text written by outsiders, yes), a way out (the agent can open pull requests and, through a tool, make web requests: yes). She removes the third by dropping the web tool and making pull requests need approval. A month later she reviews a diff that adds a package whose name is one letter off a popular one. She checks the registry and the repository link, and rejects it. She keeps a weekly hour in which she fixes a small bug *without* the agent, and she makes the team's commit hook demand a spec reference in every message. *The decisions she owns:* which combinations of power she accepts, and what is never delegated.

## Common misconceptions

- **"The model will recognise malicious instructions."** It cannot reliably tell data from instructions. Design so that being fooled is not catastrophic.
- **"Agents reduce cost by saving typing."** Total cost includes retries, long contexts and your review. Measure before you claim savings.
- **"If the tests pass, the dependencies are fine."** Tests do not check whether a package is real, maintained or licensed for your use.

## Where to practise

- [M08-01 Security and prompt injection](../../m08-risk/01-security-and-prompt-injection/README.md): see a harmless planted instruction (it only writes `PWNED.txt`), write an incident note and a scanner
- [M08-02 Cost](../../m08-risk/02-cost/README.md): do one task three ways and record what it really cost, including your review time
- [M08-03 Quality risks](../../m08-risk/03-quality-risks/README.md): review a pull request that passes every test and find what the tests miss
- [M08-04 Understanding code you didn't write](../../m08-risk/04-understanding-code/README.md): get an explanation of code you did not write and test the explanation
- [M08-05 Keeping your own skills sharp](../../m08-risk/05-skills-sharp/README.md): fix a bug by hand with no agent and keep a learning log
- [M08-06 Teams and governance](../../m08-risk/06-teams-and-governance/README.md): write a one-page policy and a commit-message check

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **What is the lethal combination in agent security, and how do you break it?**
   *Model answer:* Private data, untrusted input and a way out, together. Remove any one: keep secrets out of reach, treat inputs as data and limit what they can trigger, or close the exit (no network, approval for outbound actions).

2. **What is comprehension debt?**
   *Model answer:* Code that exists and works but that nobody on the team understands, growing as code gets cheaper to produce. You pay it back with walkthroughs, your own explanations, tests of your understanding without the agent, and refusing to merge what you cannot explain.

3. **Name three things a one-page agent policy should contain.**
   *Model answer:* What agents may and may not do, what is never delegated, who approves what, how work is traced (for example a spec reference in every commit), who owns the policy and when it is reviewed.

## Further reading

- Simon Willison, [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)
- OWASP, [LLM01: Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
- Anthropic, [AI assistance and coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills) (a study on skill formation; read what it does and does not claim)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 11](../11-orchestration-and-automation/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 13](../13-putting-it-together/README.md)

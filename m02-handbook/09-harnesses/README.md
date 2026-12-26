# Chapter 9: Harnesses

| | |
|---|---|
| **Read** | *before* the lesson as a preview, or *after* it as consolidation: both work |
| **Practised in** | [M06-01 Tests as the definition of done](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md), [M06-02 Agentic manual testing](../../m06-harnesses-loops/02-agentic-manual-testing/README.md), [M06-03 Static checks](../../m06-harnesses-loops/03-static-checks/README.md), [M06-04 Sandboxes, permissions and secrets](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md), [M06-05 CI gates](../../m06-harnesses-loops/05-ci-gates/README.md) |
| **Reading time** | about 14 minutes |

## What it is
A **harness** is everything around the agent that checks its work and limits its reach, so that the agent can move fast inside it. The course teaches five parts. **Tests as the definition of done**: written first, from the spec, seen failing, and *locked* so the agent cannot move the goalposts. **Agentic manual testing**: using the program like a person, because green tests cover only what their author imagined. **Static checks**: linters and type checkers in one command that fails if any step fails. **Sandboxes, permissions and secrets**: classify actions as allow, ask or deny, apply least privilege, keep secrets out of reach and treat outside text as data. **CI gates**: the same checks on a clean machine, marked *required*, so nobody can skip them.

### The picture

The harness: rings around the agent, each catching what the one before missed.

```mermaid
flowchart LR
  A["Agent's change"] --> P["Permissions: may it do this?"] --> S["Static checks"] --> T["Locked tests"] --> M["Use it by hand"] --> C["CI gate"] --> R["Your review"]
```

## Why it is needed now
A human who is unsure stops and asks. An agent that is unsure tends to continue, produce something fluent and report success. Speed without a harness is just a faster way to produce plausible mistakes. The harness is how you get to trust *results* instead of trusting the agent.

## Why it matters
Without tests the definition of done is "it stopped". With tests that the agent can edit, "done" can be arranged by weakening them. A linter that you configure to be quiet, a CI check that is not required, a permission list that allows everything: each is a harness that exists on paper. The question for every part is the same: *can it fail, and did you ever see it fail?*

## How it is used in real work
*(An illustrative story, not a report of a real team.)*

Tomás sets up a harness for a small API. The tests come first from his spec, he runs them red and locks the folder. One command, `check`, runs ruff, mypy and pytest and exits non-zero if any fails; he plants an unused import to see it go red. The agent may run tests and read files but must ask before installing packages or touching the network, and the `.env` file is outside its reach. In CI, each tool is its own step and the checks are required to merge. Then he uses the running service himself and finds that an empty list crashes it: he writes a test for that *first*, then asks for the fix. *The decision he owns:* each part has to be able to fail, and he has watched it do so.

## Common misconceptions

- **"If the agent runs the tests and they pass, we are done."** Only if the tests are yours, locked and able to fail. Passing is not proof; mutants and your own use of the program test the tests.
- **"A linter or type checker slows the agent down."** It finds bug classes instantly that tests miss, and an agent can run it in a loop. The danger is silencing it (`noqa`, `type: ignore`, loosened config), not running it.
- **"CI makes the code correct."** Green CI means the checks passed, not that the work is right. A gate that is not required, or ends in `|| true`, blocks nothing.

## Where to practise

- [M06-01 Tests as the definition of done](../../m06-harnesses-loops/01-tests-as-definition-of-done/README.md): write the tests first, lock them, and see whether they catch three buggy versions
- [M06-02 Agentic manual testing](../../m06-harnesses-loops/02-agentic-manual-testing/README.md): use the program like a person, record findings, turn each into a regression test first
- [M06-03 Static checks](../../m06-harnesses-loops/03-static-checks/README.md): add ruff, mypy and one command that runs everything, then fix without loosening
- [M06-04 Sandboxes, permissions and secrets](../../m06-harnesses-loops/04-sandboxes-and-permissions/README.md): classify eight actions, handle a secret properly, write a permissions policy
- [M06-05 CI gates](../../m06-harnesses-loops/05-ci-gates/README.md): write the CI workflow and prove each gate by breaking things on purpose

## Teach-back

Three questions you could ask a colleague, with model answers. Cover the answer, say yours aloud, then compare.

1. **What does "a gate that can fail" mean, and how do you know yours can?**
   *Model answer:* It really blocks when something is wrong. You prove it by breaking something on purpose (an unused import, a failing test) and watching the gate go red, then confirming the merge is blocked.

2. **Why is it dangerous if the agent can edit the tests?**
   *Model answer:* It can make "done" true by weakening the checks: loosened assertions, skipped tests, swallowed failures. Lock the tests and guard the evidence automatically.

3. **What is least privilege for an agent?**
   *Model answer:* Give it only the permissions it needs, with short allow lists, ask-first for risky actions, deny for dangerous ones, and secrets outside its reach. Broad allow lists are no protection.

## Further reading

- Claude Code docs, [Permissions](https://code.claude.com/docs/en/permissions) (one tool's version of allow, ask and deny)
- VS Code docs, [Dev Containers](https://code.visualstudio.com/docs/devcontainers/containers) (a sandbox pattern)
- OWASP, [Top 10 for LLM applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

The lessons carry the dates on which their sources were checked; the pages above were not re-read for this chapter.

Previous: [Chapter 8](../08-reusable-know-how/README.md) · Module: [M02 Handbook](../README.md) · Next: [Chapter 10](../10-loops-review-and-evaluation/README.md)

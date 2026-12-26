<!-- made by tools/build_study.py from study/src/decision-guides.md: do not edit here -->
# Decision guides

Six one-page maps for questions that come up every day when you work with agents. They are starting points, not laws: you answer for the result.

- [Prompt quickly, or engineer it?](#prompt-quickly-or-engineer-it)
- [One agent or several?](#one-agent-or-several)
- [Which permission?](#which-permission)
- [The agent is stuck](#the-agent-is-stuck)
- [May I merge this?](#may-i-merge-this)
- [It broke in production](#it-broke-in-production)

## Prompt quickly, or engineer it?

```mermaid
flowchart TD
  A{"Will anybody else<br/>depend on it?"} -- no --> B{"Can it harm data,<br/>money or people?"}
  B -- no --> V["Prompt, try, throw away"]
  B -- yes --> E["Criteria first, plan,<br/>checks, review"]
  A -- yes --> E
  V --> C{"Still in use<br/>next week?"}
  C -- yes --> E
```

| Behind it | Lessons |
|---|---|
| the border | [M04-01](../m04-introduction/01-what-agentic-engineering-is/README.md), [M03-02](../m03-setup/02-the-same-task-twice/README.md) |
| criteria and plans | [M05-01](../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md), [M05-05](../m05-spec-context/05-plan-before-you-build/README.md) |
| who answers for it | [M04-04](../m04-introduction/04-the-engineers-job/README.md) |

**Where this map is wrong:** "nobody depends on it" is often a guess. Ask before you delete the script.

## One agent or several?

```mermaid
flowchart TD
  A{"Does the work fit<br/>into one session?"} -- yes --> S["One agent"]
  A -- no --> B{"Are the parts<br/>independent?"}
  B -- no --> Q["One after the other,<br/>with a plan file"]
  B -- yes --> C{"Do you have time to<br/>review all of it?"}
  C -- no --> Q
  C -- yes --> P["Parallel, one worktree each"]
  P --> T["Test the merged result"]
```

| Behind it | Lessons |
|---|---|
| the price of coordination | [M07-01](../m07-orchestration/01-when-one-agent-isnt-enough/README.md) |
| briefs for workers | [M07-02](../m07-orchestration/02-sub-agents-and-leader-worker/README.md) |
| notes between sessions | [M07-03](../m07-orchestration/03-shared-state/README.md) |
| worktrees | [M07-05](../m07-orchestration/05-parallel-agents-worktrees/README.md) |
| a workflow of your own | [M07-08](../m07-orchestration/08-your-own-agent-workflow/README.md) |

**Where this map is wrong:** a second agent as a reviewer is cheap and often useful, even for small work.

## Which permission?

```mermaid
flowchart TD
  A{"Only reading?"} -- yes --> K{"Keys or<br/>private data?"}
  K -- yes --> N["No"]
  K -- no --> Y["Allow"]
  A -- no --> B{"Can it be undone<br/>with git?"}
  B -- yes --> C["Allow in a branch"]
  B -- no --> D{"Does it leave<br/>this computer?"}
  D -- yes --> P["A person does it"]
  D -- no --> Q["Ask each time"]
```

| Behind it | Lessons |
|---|---|
| permissions and sandboxes | [M06-04](../m06-harnesses-loops/04-sandboxes-and-permissions/README.md) |
| git as a safety net | [M03-03](../m03-setup/03-git-as-your-safety-net/README.md) |
| approvals | [M07-07](../m07-orchestration/07-human-approval-checkpoints/README.md) |
| outside text, private data, a way out | [M08-01](../m08-risk/01-security-and-prompt-injection/README.md) |
| tools of others | [M07-04](../m07-orchestration/04-tools-and-mcp-in-practice/README.md) |

**Where this map is wrong:** harmless permissions can be dangerous together. Reading outside text, plus your files, plus the network is a leak.

## The agent is stuck

```mermaid
flowchart TD
  A{"Same error<br/>three times?"} -- no --> G["Let it go on,<br/>within its limits"]
  A -- yes --> S["Stop. Back to the<br/>last good state"]
  S --> B{"What is missing?"}
  B -- "information" --> I["Show an example, the docs,<br/>the exact error"]
  B -- "a smaller step" --> C["Cut the task"]
  B -- "a correct test" --> T["Check the test yourself"]
  I & C & T --> F["Fresh session"]
```

| Behind it | Lessons |
|---|---|
| stop rules | [M06-06](../m06-harnesses-loops/06-loops-and-stop-conditions/README.md) |
| context | [M05-04](../m05-spec-context/04-context-engineering/README.md), [M04-03](../m04-introduction/03-how-a-coding-agent-works/README.md) |
| smaller tasks | [M05-02](../m05-spec-context/02-small-scoped-tasks/README.md) |
| looking for causes | [M09-04](../m09-practice/04-debugging-and-incidents/README.md) |

**Where this map is wrong:** sometimes ten minutes by hand are quicker than every branch of this map.

## May I merge this?

```mermaid
flowchart TD
  A{"Does it do what was asked,<br/>and nothing else?"} -- no --> X["Send it back"]
  A -- yes --> B{"All checks green,<br/>tests unchanged?"}
  B -- no --> X
  B -- yes --> C{"Would the tests<br/>notice a mistake?"}
  C -- no --> X
  C -- yes --> D{"Can you explain<br/>the risky lines?"}
  D -- no --> R["Read, try, ask"]
  D -- yes --> M["Merge: you answer for it"]
```

| Behind it | Lessons |
|---|---|
| review | [M06-07](../m06-harnesses-loops/07-reviewing-agent-work/README.md), [M08-04](../m08-risk/04-understanding-code/README.md) |
| tests that can fail | [M06-01](../m06-harnesses-loops/01-tests-as-definition-of-done/README.md), [M01-05](../m01-python/05-testing-with-pytest/README.md) |
| gates | [M06-05](../m06-harnesses-loops/05-ci-gates/README.md), [M06-03](../m06-harnesses-loops/03-static-checks/README.md) |
| typical faults | [M08-03](../m08-risk/03-quality-risks/README.md) |

**Where this map is wrong:** it takes the size as given. A change of 600 lines is an answer to the first question: no.

## It broke in production

```mermaid
flowchart TD
  A{"Are users being<br/>harmed now?"} -- yes --> B{"Is there a<br/>safe way back?"}
  B -- yes --> R["Go back first"]
  B -- no --> O["Switch the feature off"]
  A -- no --> C["Reproduce it:<br/>a test that fails"]
  R --> C
  O --> C
  C --> D["Smallest repair,<br/>normal checks"]
  D --> E["Which check should<br/>have caught it?"]
```

| Behind it | Lessons |
|---|---|
| ways back | [M10-02](../m10-operations/02-releases-you-can-undo/README.md) |
| finding the cause | [M09-04](../m09-practice/04-debugging-and-incidents/README.md) |
| code that can be operated | [M10-03](../m10-operations/03-code-you-can-operate/README.md) |
| an agent as a helper | [M10-04](../m10-operations/04-an-agent-on-call/README.md) |

**Where this map is wrong:** if data has leaked, going back does not help. Replace the keys, and tell the people responsible at once ([M08-01](../m08-risk/01-security-and-prompt-injection/README.md)).

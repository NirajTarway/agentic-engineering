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
| the border | M04-01, M03-02 |
| criteria and plans | M05-01, M05-05 |
| who answers for it | M04-04 |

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
| the price of coordination | M07-01 |
| briefs for workers | M07-02 |
| notes between sessions | M07-03 |
| worktrees | M07-05 |
| a workflow of your own | M07-08 |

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
| permissions and sandboxes | M06-04 |
| git as a safety net | M03-03 |
| approvals | M07-07 |
| outside text, private data, a way out | M08-01 |
| tools of others | M07-04 |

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
| stop rules | M06-06 |
| context | M05-04, M04-03 |
| smaller tasks | M05-02 |
| looking for causes | M09-04 |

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
| review | M06-07, M08-04 |
| tests that can fail | M06-01, M01-05 |
| gates | M06-05, M06-03 |
| typical faults | M08-03 |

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
| ways back | M10-02 |
| finding the cause | M09-04 |
| code that can be operated | M10-03 |
| an agent as a helper | M10-04 |

**Where this map is wrong:** if data has leaked, going back does not help. Replace the keys, and tell the people responsible at once (M08-01).

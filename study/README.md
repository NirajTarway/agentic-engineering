<!-- made by tools/build_study.py from study/src/map.md and the lessons: do not edit here -->
# Learning map and study guide

Where to begin, in which order, and how to keep what you learned. In a hurry? Go to [your route](#pick-a-route). Interview next week? Go to [the interview route](#the-interview-route).

## How to study: prove it

An agent can do these labs for you in minutes. Then the agent has practised, and you have not. So prove each lesson to yourself:

1. **Predict.** Before you run a check or start an agent, write down what you expect. One line is enough.
2. **Build and judge.** Do the lab until `check.py` is green. The steps marked **You** are yours: specs, decisions, reviews, sign-off.
3. **Say it aloud.** Explain in two minutes what the agent did, what you changed, and why you accepted the rest. Then answer one [interview question](#all-lessons) of the module, with an example from your own lab.
4. **Repeat** after a day, a week and a month. The [flashcards](cards.html) count the days for you: download the file and open it in a browser. The [practice page](../practice/README.md) has short situations to decide.

If you cannot say it, you are not finished.

## A weekly rhythm

A lesson takes one to two hours. Our guess, not a measurement:

| Day | 45 to 60 minutes |
|---|---|
| 1 | Read, predict, first half of the lab |
| 2 | Second half of the lab, check green, say it aloud |
| 3 | Flashcards (10 minutes), one exercise |
| 4 | Use the idea once in your real work, and note what happened |
| 5 | Next lesson |

**Day 4 is the most important one.** This course is about habits, and habits form at work.

## What builds on what

An arrow means "you will use this there".

```mermaid
flowchart TD
  M01["M01 Python"] --> M03["M03 Setup, first task"]
  M03 --> M04["M04 Introduction"]
  M04 --> M05["M05 Specs and context"]
  M04 --> M06["M06 Harnesses and loops"]
  M05 --> M07["M07 Orchestration"]
  M06 --> M07
  M06 --> M08["M08 Risk"]
  M07 --> M08
  M05 --> M09["M09 Practice"]
  M08 --> M09
  M07 --> M10["M10 Deploy and operate"]
  M08 --> M10
  M09 --> CAP["Capstone"]
  M10 --> CAP
```

M02 is the [Handbook](../m02-handbook/README.md): thirteen short chapters to read before, after or beside the lessons.

## Pick a route

| You are ... | Route |
|---|---|
| **new to modern Python** | M01 to M10 in order, then the [capstone](../capstone/README.md) |
| **a developer who already uses an agent** | [M03-03](../m03-setup/03-git-as-your-safety-net/README.md), [M04-01](../m04-introduction/01-what-agentic-engineering-is/README.md), [M05-01](../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md), [M05-02](../m05-spec-context/02-small-scoped-tasks/README.md), [M05-05](../m05-spec-context/05-plan-before-you-build/README.md), [M06-01](../m06-harnesses-loops/01-tests-as-definition-of-done/README.md), [M06-04](../m06-harnesses-loops/04-sandboxes-and-permissions/README.md), [M06-07](../m06-harnesses-loops/07-reviewing-agent-work/README.md), [M08-01](../m08-risk/01-security-and-prompt-injection/README.md), [M08-04](../m08-risk/04-understanding-code/README.md), then the [capstone](../capstone/README.md) |
| **in a hurry: one weekend** | [M03-02](../m03-setup/02-the-same-task-twice/README.md), [M03-03](../m03-setup/03-git-as-your-safety-net/README.md), [M05-01](../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md), [M06-01](../m06-harnesses-loops/01-tests-as-definition-of-done/README.md), [M06-07](../m06-harnesses-loops/07-reviewing-agent-work/README.md) |
| **a team lead** | [M04-02](../m04-introduction/02-the-agentic-sdlc/README.md), [M04-04](../m04-introduction/04-the-engineers-job/README.md), [M05-03](../m05-spec-context/03-repo-instruction-files/README.md), [M06-05](../m06-harnesses-loops/05-ci-gates/README.md), [M06-08](../m06-harnesses-loops/08-evaluating-your-agent-setup/README.md), [M07-07](../m07-orchestration/07-human-approval-checkpoints/README.md), [M08-02](../m08-risk/02-cost/README.md), [M08-06](../m08-risk/06-teams-and-governance/README.md), and the [facilitator guide](../facilitator/README.md) |
| **interested in several agents and automation** | [M06-04](../m06-harnesses-loops/04-sandboxes-and-permissions/README.md), [M06-06](../m06-harnesses-loops/06-loops-and-stop-conditions/README.md), [M07-01](../m07-orchestration/01-when-one-agent-isnt-enough/README.md), [M07-02](../m07-orchestration/02-sub-agents-and-leader-worker/README.md), [M07-03](../m07-orchestration/03-shared-state/README.md), [M07-05](../m07-orchestration/05-parallel-agents-worktrees/README.md), [M07-06](../m07-orchestration/06-agents-in-automation/README.md), [M07-07](../m07-orchestration/07-human-approval-checkpoints/README.md), [M07-08](../m07-orchestration/08-your-own-agent-workflow/README.md) |
| **responsible for operation** | [M06-05](../m06-harnesses-loops/05-ci-gates/README.md), [M07-07](../m07-orchestration/07-human-approval-checkpoints/README.md), [M08-01](../m08-risk/01-security-and-prompt-injection/README.md), and [M10-01](../m10-operations/01-deploying-what-an-agent-built/README.md), [M10-02](../m10-operations/02-releases-you-can-undo/README.md), [M10-03](../m10-operations/03-code-you-can-operate/README.md), [M10-04](../m10-operations/04-an-agent-on-call/README.md), [M10-05](../m10-operations/05-maintenance-with-agents/README.md) |

Not sure whether you need M01? [M01-01](../m01-python/01-python-essentials/README.md) begins with a short test.

### The interview route

Two weeks, about an hour a day.

1. **Days 1 to 3:** read the [decision guides](decision-guides.md). For each, tell yourself a story in which you took one of the branches.
2. **Days 4 to 9:** one or two modules a day: the revision sheet, then the situations, aloud, with a clock (two minutes each). Mark the ones that went badly.
3. **Days 10 to 12:** do the labs behind your bad answers. "I built this, and it failed first because ..." is stronger than any definition.
4. **Days 13 and 14:** the capstone. Its spec, review and evidence are a project you can show and talk about.

No list of questions can promise you a job. These train the thing that such talks look for: a decision, with reasons, and evidence.

## Three courses, one path

```mermaid
flowchart LR
  AO["AI Odyssey<br/>how models work"] --> AE["AI Engineering<br/>products built on models"]
  AG["Agentic Engineering<br/>software built with agents"] --> AE
  AE --> J["Your product"]
  AG --> J
```

- [AI Odyssey](https://github.com/NirajTarway/ai-odyssey): statistics, machine learning, deep learning. Its lessons on LLMs, agents and MLOps are still being written.
- [AI Engineering](https://github.com/NirajTarway/ai-engineering): evaluation, RAG, agents, LangChain and LangGraph, operation. Its [learning map](https://github.com/NirajTarway/ai-engineering/blob/main/study/README.md) works like this one.
- They can be done in any order. If you have the time: M03 to M06 here together with E01 to E04 there.

## All lessons

Every module has interview questions with answers and a revision sheet of one or two pages. The [glossary](../GLOSSARY.md) finds a term.

### M01 Modern Python for Agentic Engineers

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M01-01](../m01-python/01-python-essentials/README.md) | Python essentials for reading agent code | 2 to 3 hours (30 minutes if you pass the skip-test) | read and judge the Python an agent writes: built-in types, functions and arguments, classes, comprehensions, exceptions, files and `with`, generators, and tracebacks |
| [M01-02](../m01-python/02-environments-and-dependencies/README.md) | Environments and dependencies | 90 minutes | explain what a virtual environment is and why every project gets its own |
| [M01-03](../m01-python/03-a-modern-project/README.md) | A modern project: pyproject.toml and the src layout | 2 hours | read and write a `pyproject.toml` |
| [M01-04](../m01-python/04-typed-readable-python/README.md) | Typed, readable Python | 2 hours | read and write type hints (`list[int]`, `X \| None`) |
| [M01-05](../m01-python/05-testing-with-pytest/README.md) | Testing with pytest | 2 hours | write tests with `assert`, `parametrize`, fixtures, `tmp_path`, `capsys` and `pytest.raises` |
| [M01-06](../m01-python/06-code-quality-ruff-and-mypy/README.md) | Code quality: ruff and mypy | 2 hours | say what a linter, a formatter and a type checker each catch |
| [M01-07](../m01-python/07-git-and-github-for-projects/README.md) | Git and GitHub for projects | 2 hours | read a history |
| [M01-08](../m01-python/08-packaging-and-distribution/README.md) | Packaging and distribution | 2 hours | explain what a wheel and an sdist are |
| [M01-09](../m01-python/09-start-a-project-the-agentic-way/README.md) | Start a project the agentic way | 2.5 hours | turn the module's habits into one checklist |

Revise: [interview questions](interview/m01.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m01.pdf)

### M03 Setup and your first agentic task

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M03-01](../m03-setup/01-choosing-an-agentic-editor/README.md) | Choosing and setting up an agentic editor | 60 to 90 minutes | explain what an agentic editor is |
| [M03-02](../m03-setup/02-the-same-task-twice/README.md) | The same task twice: vibe coding vs an engineered approach | 90 minutes | do one feature two ways |
| [M03-03](../m03-setup/03-git-as-your-safety-net/README.md) | Git as your safety net | 60 to 90 minutes | work on a branch per task |

Revise: [interview questions](interview/m03.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m03.pdf)

### M04 Introduction to Agentic Engineering

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M04-01](../m04-introduction/01-what-agentic-engineering-is/README.md) | What agentic engineering is, and when vibe coding is fine | 45 to 60 minutes | define agentic engineering |
| [M04-02](../m04-introduction/02-the-agentic-sdlc/README.md) | The agentic SDLC: each phase, and who owns what | 90 minutes | name the seven phases of the agentic SDLC |
| [M04-03](../m04-introduction/03-how-a-coding-agent-works/README.md) | How a coding agent works, in brief | 90 minutes (the lab involves four agent sessions) | describe the agent loop (read, plan, act with tools, observe, repeat) |
| [M04-04](../m04-introduction/04-the-engineers-job/README.md) | The engineer's job: quality, the ship/block verdict and answerability | 90 minutes | state the engineer's three duties for agent-made work (quality, the verdict, answerability) |

Revise: [interview questions](interview/m04.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m04.pdf)

### M05 Spec-First and Context Engineering

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M05-01](../m05-spec-context/01-writing-specs-and-acceptance-criteria/README.md) | Writing specs and acceptance criteria | 90 to 120 minutes | say what a good spec contains |
| [M05-02](../m05-spec-context/02-small-scoped-tasks/README.md) | Breaking work into small, scoped tasks | 90 minutes | say why small tasks work better with agents |
| [M05-03](../m05-spec-context/03-repo-instruction-files/README.md) | Repo instruction files: AGENTS.md, CLAUDE.md, Cursor rules, Copilot instructions | 90 minutes | explain what an instruction file is and when the agent reads it |
| [M05-04](../m05-spec-context/04-context-engineering/README.md) | Context engineering: what to give the agent, what to leave out | 90 minutes | treat the context window as a budget |
| [M05-05](../m05-spec-context/05-plan-before-you-build/README.md) | Plan before you build: plan modes, questions first, constraints | 90 minutes | ask for a plan before any edits |
| [M05-06](../m05-spec-context/06-reusable-know-how/README.md) | Reusable know-how: skills, custom commands, hooks and a personal library of examples | 90 to 120 minutes | turn what you have learned into things the agent can reuse: skills, custom commands or saved prompts, hooks, and a personal library of working examples |

Revise: [interview questions](interview/m05.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m05.pdf)

### M06 Harnesses and Loops

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M06-01](../m06-harnesses-loops/01-tests-as-definition-of-done/README.md) | Tests as the definition of done: test-first with an agent | 90 to 120 minutes | write tests from a spec before any code exists |
| [M06-02](../m06-harnesses-loops/02-agentic-manual-testing/README.md) | Agentic manual testing: use the thing you built | 90 minutes | explain why green tests do not prove a program works |
| [M06-03](../m06-harnesses-loops/03-static-checks/README.md) | Static checks: linters, type checkers and one command that runs them all | 90 minutes | explain what linters and type checkers find that tests do not |
| [M06-04](../m06-harnesses-loops/04-sandboxes-and-permissions/README.md) | Sandboxes, permissions and secrets | 90 minutes | explain why agent permissions matter |
| [M06-05](../m06-harnesses-loops/05-ci-gates/README.md) | CI gates: checks nobody can skip | 90 minutes | explain what continuous integration adds to local checks |
| [M06-06](../m06-harnesses-loops/06-loops-and-stop-conditions/README.md) | Loops and stop conditions: retry, evaluate, and catching "fake done" | 90 to 120 minutes | describe the agent loop (try, check, retry) and design its stop conditions |
| [M06-07](../m06-harnesses-loops/07-reviewing-agent-work/README.md) | Reviewing an agent's work: diffs, evidence and a checklist | 90 to 120 minutes | review an agent's change by reading the diff, not the summary |
| [M06-08](../m06-harnesses-loops/08-evaluating-your-agent-setup/README.md) | Evaluating your agent setup: a small benchmark | 2 to 3 hours (it needs real agent runs) | explain why changes to instructions and workflow should be measured, not trusted |

Revise: [interview questions](interview/m06.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m06.pdf)

### M07 Orchestration and Multi-Agent Patterns

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M07-01](../m07-orchestration/01-when-one-agent-isnt-enough/README.md) | When one agent isn't enough (and when it is) | 60 to 90 minutes | recognise when a task should be split |
| [M07-02](../m07-orchestration/02-sub-agents-and-leader-worker/README.md) | Sub-agents and leader/worker patterns | 90 to 120 minutes | describe the leader/worker pattern |
| [M07-03](../m07-orchestration/03-shared-state/README.md) | Shared state: plan files, progress logs and clean hand-offs | 90 to 120 minutes | explain why agents need written shared state |
| [M07-04](../m07-orchestration/04-tools-and-mcp-in-practice/README.md) | Tools and MCP in practice | 90 to 120 minutes | explain what an MCP server adds to an agent |
| [M07-05](../m07-orchestration/05-parallel-agents-worktrees/README.md) | Parallel agents: git worktrees, branches and merge conflicts | 90 to 120 minutes | run agents in parallel without them overwriting each other, using a branch and a worktree per agent |
| [M07-06](../m07-orchestration/06-agents-in-automation/README.md) | Agents in automation: headless runs, agents in CI, AI review on pull requests | 90 to 120 minutes | run an agent without a person at the keyboard |
| [M07-07](../m07-orchestration/07-human-approval-checkpoints/README.md) | Human approval checkpoints: where to put a person in the loop | 60 to 90 minutes | match checkpoints to stakes (plan approval, before destructive commands, before dependency changes, before merge, before release) |
| [M07-08](../m07-orchestration/08-your-own-agent-workflow/README.md) | Your own agent workflow in LangGraph | 90 minutes | turn the leader/worker, stop-rule and approval patterns of this module into a program |

Revise: [interview questions](interview/m07.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m07.pdf)

### M08 Risk Management

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M08-01](../m08-risk/01-security-and-prompt-injection/README.md) | Security: least privilege, secrets and prompt injection | 90 minutes | apply least privilege to an agent (files, commands, network, credentials) |
| [M08-02](../m08-risk/02-cost/README.md) | Cost: tokens, time and orchestration overhead | 2 to 3 hours (the lab does one task three ways) | explain where agent cost comes from (context size, retries, parallel agents, long sessions) |
| [M08-03](../m08-risk/03-quality-risks/README.md) | Quality risks: invented APIs, silent changes, risky dependencies, licences | 90 to 120 minutes | spot invented functions and options |
| [M08-04](../m08-risk/04-understanding-code/README.md) | Understanding code you didn't write: walkthroughs, explanations and comprehension debt | 90 minutes | explain "comprehension debt" and why it grows quietly |
| [M08-05](../m08-risk/05-skills-sharp/README.md) | Keeping your own skills sharp: avoiding skill atrophy | 60 to 90 minutes | name the skills that can atrophy (debugging, reading unfamiliar code, design judgement) and why this matters most for juniors |
| [M08-06](../m08-risk/06-teams-and-governance/README.md) | Teams and governance: traceability, audit trails and policies | 90 minutes | make agent work traceable (spec references in commits, markers on agent-assisted commits) |

Revise: [interview questions](interview/m08.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m08.pdf)

### M09 Practice and Case Studies

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M09-01](../m09-practice/01-case-study-ai-odyssey/README.md) | Case study: how AI Odyssey was built with an agent | 3 hours (the lab is about 90 minutes of it, plus reading) | read a real project's history through the course's lens: spec-first, context engineering, harness and loops, checkpoints and human sign-off |
| [M09-02](../m09-practice/02-greenfield-service/README.md) | Greenfield: a small service from spec to release | 3 to 5 hours | use everything end to end on a new codebase: spec, tasks, instruction file, test-first, static checks, CI, review, and a release (tag and notes) |
| [M09-03](../m09-practice/03-brownfield-change/README.md) | Brownfield: a change in an unfamiliar, messy codebase | 3 to 5 hours | use an agent to map an unfamiliar codebase, and check its map |
| [M09-04](../m09-practice/04-debugging-and-incidents/README.md) | Debugging and incidents with an agent: reproduce, isolate, fix, prove | 3 to 4 hours | turn a bug report into a proven fix: reproduce with a failing test first |

Revise: [interview questions](interview/m09.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m09.pdf)

### M10 Deployment and Operations

| Lesson | | Time | After it you can |
|---|---|---|---|
| [M10-01](../m10-operations/01-deploying-what-an-agent-built/README.md) | Deploying what an agent built: release, check, switch, go back | 90 to 120 minutes | separate build, deploy and release |
| [M10-02](../m10-operations/02-releases-you-can-undo/README.md) | Releases you can undo: flags and two-step data changes | 90 to 120 minutes | hide unfinished or risky behaviour behind a flag that has an owner and an end date |
| [M10-03](../m10-operations/03-code-you-can-operate/README.md) | Code you can operate: logs, signals and a runbook that works | 90 minutes | ask for operability in the spec, not after the first outage |
| [M10-04](../m10-operations/04-an-agent-on-call/README.md) | An agent on call: AIOps with firm limits | 90 to 120 minutes | say what AIOps is and where a coding agent helps in an incident |
| [M10-05](../m10-operations/05-maintenance-with-agents/README.md) | Maintenance with agents: updates, dead weight and the setup itself | 75 to 90 minutes | sort dependency updates by risk and decide which may be merged without a person |

Revise: [interview questions](interview/m10.md) · [revision sheet (PDF)](https://github.com/NirajTarway/agentic-engineering/releases/latest/download/m10.pdf)

### Capstone

[Ship a feature, agentic-style](../capstone/README.md): everything together.

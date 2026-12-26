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
| **a developer who already uses an agent** | M03-03, M04-01, M05-01, M05-02, M05-05, M06-01, M06-04, M06-07, M08-01, M08-04, then the [capstone](../capstone/README.md) |
| **in a hurry: one weekend** | M03-02, M03-03, M05-01, M06-01, M06-07 |
| **a team lead** | M04-02, M04-04, M05-03, M06-05, M06-08, M07-07, M08-02, M08-06, and the [facilitator guide](../facilitator/README.md) |
| **interested in several agents and automation** | M06-04, M06-06, M07-01, M07-02, M07-03, M07-05, M07-06, M07-07, M07-08 |
| **responsible for operation** | M06-05, M07-07, M08-01, and M10-01, M10-02, M10-03, M10-04, M10-05 |

Not sure whether you need M01? M01-01 begins with a short test.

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

@@LESSONS@@

### Capstone

[Ship a feature, agentic-style](../capstone/README.md): everything together.

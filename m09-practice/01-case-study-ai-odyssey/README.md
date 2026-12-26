# M09-01 Case study: how AI Odyssey was built with an agent

| | |
|---|---|
| **Objectives** | read a real project's history through the course's lens: spec-first, context engineering, harness and loops, checkpoints and human sign-off; notice what a harness catches and what it misses; separate what the evidence shows from what you would like to assume |
| **Prerequisites** | [M08-06](../../m08-risk/06-teams-and-governance/README.md) (the course so far) |
| **Time** | about 3 hours (the lab is about 90 minutes of it, plus reading) |
| **Tools** | a text editor; a browser for the public repository |

This module's lessons are **longer and less guided**: the steps give goals and checkpoints, not exact prompts.

## Why it matters

Practices are easier to believe when you can see them in a real project. AI Odyssey is a public learning project built with an agent; its history is a case study you can read for free. It also shows the limits: a history shows outcomes, not the thinking.

### The picture

How to read a project's history without inventing anything.

```mermaid
flowchart LR
  C["Commit"] --> Q["Exact quote"] --> M["Which practice does it show?"]
  M -->|"visible"| R["Your reading, next to the quote"]
  M -->|"not visible"| N["Write: not shown"]
  F["Later fix commit"] --> H["Which check was missing?"]
```

## What the public repository shows

Everything below comes from the commit history of <https://github.com/NirajTarway/ai-odyssey> as copied into the lab's `evidence/COMMITS.md` on 2026-12-24 (87 commits in the local clone at that time). Nothing is added from outside it.

- **One commit per lesson**, with a fixed subject pattern ("Add lesson M05-01: ...") and a structured body: *Lesson*, *Playground*, *Exercises*, *Data*, *Testing*. That is a standing format, which is what makes the work reviewable.
- **Testing is reported in the commit**: for example, notebooks executed "in the local venv and the Colab-pinned venv", online and offline; widget callbacks and negative tests; quoted numbers checked against outputs; links checked. That is a harness, applied before the commit.
- **Agent assistance is marked** with a `Co-Authored-By:` trailer naming the tool.
- **Problems still appeared later**: one commit says Plotly figures inside ipywidgets callbacks "do not render in Google Colab" and redraws the charts with Matplotlib; another re-checks a loop against NumPy's `matrix_power`; two smaller commits fix a link and a missing requirement. A harness is never complete.
- **What it does not show**: the prompts, the number of attempts, the time, the cost, what the reviewer looked at, or what the checks caught before commit. This lesson does not guess.

## A real session, with its mistakes

The history above shows results. This second case shows the **work**: how an agent built module M10 of this course, and what followed, in one day (2026-12-26). The agent wrote this account about its own work, so read it like any report by an author: useful, and not neutral. Only events that happened are listed; the facts are in [`lab/evidence/SESSION.md`](lab/evidence/SESSION.md).

| What went wrong | Who or what noticed | What changed |
|---|---|---|
| The agent began to write lessons before the plan and the prompts existed. | **A person**, who stopped it. | The order of work became a written rule of the project. |
| The check of the M10-02 lab never ended when a learner's backfill never ended. | **A test with wrong solutions**: every check is run against answers that are wrong on purpose. | The check gives up after 50 rounds and says why. |
| The same check accepted feature flags that always choose the same people. | The same test. | The check compares two flags. |
| A checker reported a broken link that was a line of Python code. | **A tool**, wrongly. | First the code was written differently. The checker raised the same false alarm again when this very page was written; then the checker was repaired. |
| 95 of 101 links to the sister course led to pages that say "Coming soon". An earlier check had said "all links work". | **A person's question** ("which of the courses is better?"), which made the agent read the pages. | Such links are marked, and a check compares the marks with a list. |
| Descriptions under several new charts did not fit the numbers in the charts. | **Running the code** and reading both side by side. | The descriptions were corrected. |

Three things to take from it:

1. **A green check answers only the question it asks.** "Does the page open?" is not "does the page teach this?". The link check was right and useless at the same time.
2. **Checks are code, and code has bugs.** Four of the six events were about a check: one hung, one was too kind, one gave a false alarm, one asked the wrong question. Run every check against answers that are wrong on purpose.
3. **People noticed the largest mistakes:** the wrong order and the wrong promise. Nothing was broken in either case, so no tool could turn red. That is the part of the review that stays yours.

## Concepts used (all from earlier modules)

| Practice | Where it shows |
|---|---|
| spec-first (M05) | the lesson structure and the exercises named in each commit |
| context engineering (M05) | the repeated shape of every lesson, which makes briefing an agent repeatable |
| harness and loops (M06) | tests in two environments; computed numbers checked against output |
| checkpoints and sign-off (M07-07) | one reviewable commit per lesson; "awaiting review" status (in the repository's files, not the commit messages) |
| traceability (M08-06) | the co-author trailer |

## The lab in one paragraph

You pick one of three lesson commits and map it onto eight SDLC phases (Plan, Specify, Design, Build, Test, Review, Release, Maintain), each with a named practice, an **exact quote** and your own reading, or "not shown". Then you analyse two later fix commits, propose two harness improvements, and list what the repository does not show. `check.py` verifies that your quotes really appear in the evidence, which is the point: **claims need evidence**.

## In your tool

Nothing is tool-specific. Do the lab with your editor; an agent can help you find the quotes, but the readings and the improvements are yours.

## Common mistakes

1. **Inventing process the history does not show.**
2. **Quoting from memory** instead of from the evidence.
3. **Treating one project as proof** that a practice works.
4. **Proposing improvements that are vague** ("test more").
5. **Forgetting that the author is reporting on their own work.**

## Summary and key takeaways

- A real project can illustrate the practices, but only as far as its evidence goes.
- **Structured commits** and **reported tests** make work reviewable.
- **Harnesses are never complete**: each later fix is a chance to add a check.
- Say **"not shown"** when you do not know.
- **A check answers only its own question**; people notice what no check was asked.
- The student learns, not the agent: the readings are yours.

## Further reading

- The AI Odyssey repository: <https://github.com/NirajTarway/ai-odyssey>

## Navigation

Previous: [M08-06 Teams and governance](../../m08-risk/06-teams-and-governance/README.md) · Module: [M09](../README.md) · Next: [M09-02 Greenfield](../02-greenfield-service/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M09](../../study/interview/m09.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# Facilitator Guide

For someone who will **teach** the Agentic Engineering course to a study group, a workshop or a team. You are a competent coder; you do not need to be a trained teacher, and you do not need to be an expert in every agentic tool.

> **Honest limit: this guide has not been tried with a real group.** It was written from the finished course, and every time box is an estimate. Expect to adjust timings after the first session, and tell the learners you are doing so. The guide promises no learning outcomes: the check scripts show that learners' *work* meets a bar, not that a person has learned or can do it unaided.

## The principle

**The learners do the thinking.** Every session plan has them writing the spec, making the decision or giving the verdict; a demo shows a skill, and then they do it. The course teaches *students, not agents*: specs, reviews, decisions and sign-off are always the learner's steps. If you notice the agent doing the thinking in your room, stop the lab and ask the learner to say it aloud.

## What is here

| File | What it is |
|---|---|
| [formats.md](formats.md) | three ways to run the course (study group, 8-week workshop, 2-day intensive), online vs in person, group size, setup, mixed tools, the cost conversation |
| [readiness.py](readiness.py) | a standard-library script learners run before day one |
| [kits/](kits/) | one **kit per module** (M01 to M10, including the Concept Handbook) and the capstone: goals, session plan, teaching notes per lesson, discussion questions, a live-demo script with a fallback, a checkpoint |
| [slides/](slides/) | one Markdown **slide outline** per kit (Marp-compatible: `marp: true` front matter; no proprietary files), and a ready-to-show **HTML deck** with the same name, built from it |
| [assessment.md](assessment.md) | using `check.py` as a progress signal, the capstone rubric with a second reviewer, a mid-course quiz with answer key, a feedback template, spotting delegated thinking |
| [tips.md](tips.md) | running a live agent demo, mixed speeds, mixed tools, honest answers to common questions, a troubleshooting table |

Kits link to the lessons; they do not copy them. Read the lesson before you teach it, and do the lab yourself once.

## The kits

| Kit | Module | Slides |
|---|---|---|
| [M01 Python](kits/m01-python.md) | [M01](../m01-python/README.md) | [outline](slides/m01-python.md) · [deck](slides/m01-python.html) |
| [M02 Concept Handbook](kits/m02-handbook.md) | [M02](../m02-handbook/README.md) | [outline](slides/m02-handbook.md) · [deck](slides/m02-handbook.html) |
| [M03 Setup](kits/m03-setup.md) | [M03](../m03-setup/README.md) | [outline](slides/m03-setup.md) · [deck](slides/m03-setup.html) |
| [M04 Introduction](kits/m04-introduction.md) | [M04](../m04-introduction/README.md) | [outline](slides/m04-introduction.md) · [deck](slides/m04-introduction.html) |
| [M05 Spec-first and context](kits/m05-spec-context.md) | [M05](../m05-spec-context/README.md) | [outline](slides/m05-spec-context.md) · [deck](slides/m05-spec-context.html) |
| [M06 Harnesses and loops](kits/m06-harnesses-loops.md) | [M06](../m06-harnesses-loops/README.md) | [outline](slides/m06-harnesses-loops.md) · [deck](slides/m06-harnesses-loops.html) |
| [M07 Orchestration](kits/m07-orchestration.md) | [M07](../m07-orchestration/README.md) | [outline](slides/m07-orchestration.md) · [deck](slides/m07-orchestration.html) |
| [M08 Risk](kits/m08-risk.md) | [M08](../m08-risk/README.md) | [outline](slides/m08-risk.md) · [deck](slides/m08-risk.html) |
| [M09 Practice](kits/m09-practice.md) | [M09](../m09-practice/README.md) | [outline](slides/m09-practice.md) · [deck](slides/m09-practice.html) |
| [M10 Deployment and operations](kits/m10-operations.md) | [M10](../m10-operations/README.md) | [outline](slides/m10-operations.md) · [deck](slides/m10-operations.html) |
| [Capstone](kits/capstone.md) | [Capstone](../capstone/README.md) | [outline](slides/capstone.md) · [deck](slides/capstone.html) |

## Using the practice page

The [practice page](../practice/README.md) works well as a warm-up: one card on the screen, everybody shows one, two or three fingers, then two people with different answers explain. Four cards take about ten minutes (an estimate). Let the group argue before you click.

## Using the slides

**To present:** download or clone the repository and open the `.html` deck in a browser (GitHub shows its source instead of the slides). Arrow keys move, **N** shows the speaker notes, Print makes a PDF. The lesson diagrams need an internet connection; offline you see their text.

**To change a deck:** edit the `.md` outline and run `python tools/build_slides.py`.

Each outline has 10 to 16 slides, one idea per slide, with speaker notes in HTML comments; the deck adds a slide for each lesson diagram. They are plain Markdown: open them in any editor, or render them with Marp (free) or any Markdown-to-slides tool. Nothing depends on a paid or proprietary format. Edit them freely; the point is a skeleton, not a script.

## Checked and not checked

- Every score in the kits comes from the course's own checks (starter and finished scores). Starter scores are checked on Windows and, by the course workflow, on Linux; finished scores were checked on Windows.
- Tool-specific details (editor permissions, MCP, CI settings) change quickly. The kits tell you to check your learners' tools the day before, and say which lessons are affected.
- Examples use no real names or emails. Keys in labs are obviously fake (`sk-FAKE-for-lab-only`).
- Nothing in the guide has been reviewed by a trained teacher.

Back to the [course map](../README.md).

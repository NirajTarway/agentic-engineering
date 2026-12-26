# Agentic Engineering

A free, self-paced, hands-on course: build software **with** AI agents, in a disciplined way. The agent does scoped work; you own the spec, the checks, the review and what ships.

Planning, decisions and generation prompts live in the sibling `Agentic_Engineering` workspace.

Sister courses: [AI Odyssey](https://github.com/NirajTarway/ai-odyssey) (how the techniques work; its lessons on LLMs, agents and MLOps are still being written, see [free lessons for the time until then](WHILE_YOU_WAIT.md)) and [AI Engineering: Building AI Products](https://github.com/NirajTarway/AI-Engineering) (building, evaluating and operating products on foundation models).

## Modules

| Module | Status |
|---|---|
| [M01 Modern Python for Agentic Engineers](m01-python/README.md) | done, awaiting review (9 lessons) |
| [M02 Concept Handbook](m02-handbook/README.md) (a reference, 13 chapters, one shared lab) | done, awaiting review |
| [M03 Setup and your first agentic task](m03-setup/README.md) | done, awaiting review (3 lessons) |
| [M04 Introduction to Agentic Engineering](m04-introduction/README.md) | done, awaiting review (4 lessons) |
| [M05 Spec-First and Context Engineering](m05-spec-context/README.md) | done, awaiting review (6 lessons) |
| [M06 Harnesses and Loops](m06-harnesses-loops/README.md) | done, awaiting review (8 lessons) |
| [M07 Orchestration](m07-orchestration/README.md) | done, awaiting review (8 lessons) |
| [M08 Risk Management](m08-risk/README.md) | done, awaiting review (6 lessons) |
| [M09 Practice and Case Studies](m09-practice/README.md) | done, awaiting review (4 lessons) |
| [M10 Deployment and Operations](m10-operations/README.md) (deploy, undo, operate, AIOps, maintain) | done, awaiting review (5 lessons) |
| [Capstone: ship a feature, agentic-style](capstone/README.md) | done, awaiting review |
| [Facilitator Guide](facilitator/README.md) (for people who teach the course; **not tried with a real group**) | done, awaiting review |

**Numbering changed on 2026-12-25.** Two new modules were planned for the front of the course (M01 Python and M02 Concept Handbook), so the modules built earlier moved up by three. M01 (Python) and M02 (Concept Handbook) are written. If you already read and write small Python programs, you can start at M03 (M01-01 has a 12-question skip-test). Old references map like this (the rule is old module number + 3):

| Old | New | Old | New |
|---|---|---|---|
| M00-01..03 | M03-01..03 | M04-01..07 | M07-01..07 |
| M01-01..04 | M04-01..04 | M05-01..06 | M08-01..06 |
| M02-01..06 | M05-01..06 | M06-01..04 | M09-01..04 |
| M03-01..08 | M06-01..08 | Capstone | Capstone |

Commit messages in the history keep the old IDs.

## Before you start

- **You need:** Python 3.11 or newer, git, a terminal, and one agentic editor or command-line agent (M03-01 helps you choose; no lab depends on a particular one).
- **Time:** about 70 to 80 hours in all (M01 Python is about 17 of them; skip it if you already write modern Python). Lessons are roughly 1 to 2 hours each (an estimate, not measured with learners); the capstone is 6 to 10.
- **Order:** do the modules in order (M01 to M10; M02 is a reference you can read alongside), then the capstone. Within a module, do the lessons in order.
- **Every lab** is checked by `python check.py` (standard library only) and starts failing on purpose. Run `pip install -r requirements.txt` in the lab first.
- **Check your setup first:** `python facilitator/readiness.py` (standard library only; installs nothing).
- **Extras:** [Books and references](REFERENCES.md) · [Coverage and overlap audit](COVERAGE.md) (what overlaps with AI Odyssey, what neither course covers) · [Glossary](GLOSSARY.md) · [Facilitator Guide](facilitator/README.md) (if you will teach it) · [maintainer tools](tools/README.md)

## Using a lesson
Read the lesson `README.md` (every lesson and handbook chapter has a picture; say it in your own words before you read on), do the `lab/`, finish with `python check.py`, then try `exercises.md` and compare with `solutions.md`.

After a module, open the [practice page](practice/README.md): 48 short situations from real working days (what do you do?), with a reason for every answer, and three simulators: the cost of a long session, one agent or several (both also in 3D, to turn around), and the review queue. It is one file, works offline and sends nothing anywhere.

Licence: code [MIT](LICENSE), written content [CC BY 4.0](LICENSE-CONTENT.md).

## Honest limits

Cursor's documentation was not checked, and several "In your tool" sections say "not checked". Reference reviews, reports and cost examples are composed for teaching, not measured agent runs; the exception is the session in [M09-01](m09-practice/01-case-study-ai-odyssey/README.md), which happened, told by the agent that did the work. The simulators calculate with your numbers and measure nothing. No learner has tried the course yet. Facts about tools change quickly: verify them against current documentation.

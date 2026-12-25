# Agentic Engineering

A free, self-paced, hands-on course: build software **with** AI agents, in a disciplined way. The agent does scoped work; you own the spec, the checks, the review and what ships.

Planning, decisions and generation prompts live in the sibling `Agentic_Engineering` workspace.

## Modules

| Module | Status |
|---|---|
| [M00 Setup and your first agentic task](m00-setup/README.md) | done, awaiting review (3 lessons) |
| [M01 Introduction to Agentic Engineering](m01-introduction/README.md) | done, awaiting review (4 lessons) |
| [M02 Spec-First and Context Engineering](m02-spec-context/README.md) | done, awaiting review (6 lessons) |
| [M03 Harnesses and Loops](m03-harnesses-loops/README.md) | done, awaiting review (8 lessons) |
| [M04 Orchestration](m04-orchestration/README.md) | done, awaiting review (7 lessons) |
| [M05 Risk Management](m05-risk/README.md) | done, awaiting review (6 lessons) |
| [M06 Practice and Case Studies](m06-practice/README.md) | done, awaiting review (4 lessons) |
| [Capstone: ship a feature, agentic-style](capstone/README.md) | done, awaiting review |

## Before you start

- **You need:** Python 3.11 or newer, git, a terminal, and one agentic editor or command-line agent (M00-01 helps you choose; no lab depends on a particular one).
- **Time:** about 40 to 50 hours in all. Lessons are roughly 1 to 2 hours each (an estimate, not measured with learners); the capstone is 6 to 10.
- **Order:** do the modules in order, M00 to M06, then the capstone. Within a module, do the lessons in order.
- **Every lab** is checked by `python check.py` (standard library only) and starts failing on purpose. Run `pip install -r requirements.txt` in the lab first.
- **Extras:** [Glossary](GLOSSARY.md) · [maintainer tools](tools/README.md)

## Using a lesson
Read the lesson `README.md`, do the `lab/`, finish with `python check.py`, then try `exercises.md` and compare with `solutions.md`.

Licence: code [MIT](LICENSE), written content [CC BY 4.0](LICENSE-CONTENT.md).

## Honest limits

Cursor's documentation was not checked, and several "In your tool" sections say "not checked". Reference reviews, reports and cost examples are composed for teaching, not measured agent runs. Facts about tools change quickly: verify them against current documentation.

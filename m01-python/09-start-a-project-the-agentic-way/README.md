# M01-09 Start a project the agentic way

| | |
|---|---|
| **Objectives** | turn the module's habits into one checklist; write a spec before asking an agent to scaffold; scaffold a project with an agent under explicit rules; check the result with a health script; write an `AGENTS.md` that tells an agent how to work in the project; know what a health score does *not* prove |
| **Prerequisites** | M01-01 to M01-08 (this lesson uses all of them) |
| **Time** | about 2.5 hours |
| **Tools** | Python 3.11+, uv (or pip), pytest, ruff, mypy, git |

## Why it matters

Every project an agent builds for you starts somewhere: a scaffold. If the scaffold is flat, untyped, untested and ignorant of `.gitignore`, every later change inherits the mess, and the agent will happily extend it. If the scaffold is sound and says in a file how to work in it, the agent has rails. This lesson is the end of the Python module and the start of the course proper: from here on you hand projects like this one to agents (M03 onwards).

## Intuition

A pilot does not decide from memory whether the plane is ready: they walk through a checklist, every time, however good they are. The agent is a fast, confident co-pilot who sometimes skips a line. You write the checklist (or choose it), you run it, and you do not take off on 17 out of 20.

### The picture

The first hour of a project: the checks exist before the agent writes a line.

```mermaid
flowchart LR
  A["Repository and environment"] --> B["One check command, seen failing"]
  B --> C["AGENTS.md: commands and rules"]
  C --> D["Small spec and first test"]
  D --> E["Agent writes code"] --> F["You review and commit"]
  F --> D
```

## Concepts

**The healthy-project checklist.** Twenty yes/no questions, each one something you already learned: a `pyproject.toml` that parses with the required metadata (M01-03), a supported Python version, an SPDX licence and a `LICENSE` file, no email in the metadata (M01-02/08), the src layout and an entry point (M01-03), a README that shows how to run it, at least three tests that pass (M01-05), full type annotations and mypy (M01-04), ruff (M01-06), a `.gitignore` for `.venv`, `.env` and caches, a Git repository with more than one commit and a clean tree (M01-07), no `setup.py`, no legacy patterns (`unittest`, `os.path`, `typing.List`), no secrets, and an instructions file for agents.

**A health script.** The lab's `doctor.py` checks all twenty and prints what failed and how to fix it. It does not *change* anything. The checks it can do are mechanical; the things it cannot do (is the design right? do the tests mean anything?) are yours.

**Spec first.** Before the agent writes a line, you write five lines: what the tool does, inputs, outputs, three examples with expected results. The examples become tests. An agent given a vague request ("make a CLI tool") fills in the blanks with defaults.

**Rules in the prompt, checks after.** Tell the agent the course rules (src layout, `pyproject.toml` only, type hints, pytest, ruff, mypy, no secrets, no new dependencies), and *then check* that it followed them. Both halves matter: instructions are hopes, checks are facts.

**`AGENTS.md`.** A plain Markdown file in the project root that tells an agent how to work there: the exact commands to run the tests and tools, the layout, the rules, and the limits. Many agent tools read a file like this automatically (the name differs by tool; M05-03 covers this). Keep it short and concrete; commands, not slogans.

**Score honestly.** 20/20 means the hygiene is in place. It does not mean the project is correct, useful or well designed. Do not tune the checker to raise your score, and do not accept a scaffold below your mark.

## Walkthrough (an example; agent output varies from run to run)

Tomás wants a tool that renames photo files by date. He writes the spec first: input a folder, output renamed files `YYYY-MM-DD_001.jpg`, three examples, no network, never overwrite. He gives it to an agent along with the course rules and asks for the scaffold in `my_project/`. The agent reports "done, tests pass."

Tomás runs the doctor: 16/20. The failed items: an email address in `pyproject.toml` (copied from his Git settings), `ruff format --check`, no `AGENTS.md`, and a single commit that includes a `.venv` he had not noticed was missing from `.gitignore`. He removes the email, formats, writes `AGENTS.md` himself (the commands, and "never overwrite a file; ask before deleting"), fixes `.gitignore`, and commits in three steps. 20/20.

In `HEALTH.md` he writes what the score does not say: the agent's tests check three filenames, none of them with a missing date. He adds two tests himself.

The agent scaffolded. Tomás wrote the spec, ran the checklist, wrote the rules, and found what the checklist cannot see.

## In your tool

Every agentic editor or CLI can run the doctor like any other command; ask it to run `python doctor.py my_project` and paste the output, then fix one item at a time and read each diff. Instruction files differ by tool: some read `AGENTS.md`, some a tool-specific name (for example `CLAUDE.md`), and some need it added in settings. Keeping the real content in `AGENTS.md` and pointing the tool-specific file at it is a common pattern. This lesson does not depend on any one tool.

Checked on 2026-12-25 by running the lab (doctor.py, check.py) with Python 3.14, pytest 9.2, ruff 0.17.8 and mypy 2.5 on Windows. The `AGENTS.md` convention and which tools read it are stated from general knowledge and were **not** re-checked against current tool documentation for this lesson; M05-03 does that for the tools it covers.

## Spot the legacy

| Legacy | Why | Modern |
|---|---|---|
| a scaffold from a cookie-cutter template you did not read | you own every line you accept | spec first, scaffold with rules, check after |
| `setup.py` + `requirements.txt` + `tox.ini` + `.flake8` | four files for what one file now does | `pyproject.toml` |
| "the agent said the tests pass" | a claim, not evidence | you run the checks and read the output |
| a README that says "see code" | users and agents cannot start | install and run commands in the README |
| no instructions for the agent | it guesses commands and style | `AGENTS.md` |

## Common mistakes

- **Starting without a spec.** The agent invents the requirements.
- **Accepting "done".** Run the doctor (and the tests) yourself.
- **Tuning the checker.** A score you can raise by editing the checker is worthless; the lab protects `doctor.py` for that reason.
- **A long `AGENTS.md` of slogans.** Short, concrete, with exact commands.
- **Stopping at 20/20.** The checker sees hygiene, not meaning.

<details>
<summary>Optional deep dive: what a 21st check would be</summary>

Mechanical checks are cheap, so it is tempting to keep adding them: a CI file, a lock file, a security scanner, a coverage threshold. Each one catches a class of problem and creates a rule that someone must maintain. Add a check when a real mistake slipped through and you would like never to see it again, not before.
</details>

## Summary

- A healthy project is a list of small, checkable facts; write it down once and run it every time.
- Spec first, scaffold with rules, check after; never accept "done" without evidence.
- `AGENTS.md` gives the agent the commands and the limits.
- A score measures hygiene only: meaning, correctness and design remain your job.
- This is the bridge: the next module (M02 and then M03) assumes you can start and check a project like this.

## Lab

[`lab/`](lab/README.md): run the doctor on a messy sample and a good one, spec and scaffold your own small tool (with an agent if you like), bring it to at least 18/20 with the tests and secrets items passing, and write `HEALTH.md`. Then [exercises](exercises.md) and [solutions](solutions.md).

## Further reading

- [Python Packaging User Guide: writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) (official).
- [uv documentation: projects](https://docs.astral.sh/uv/concepts/projects/) (official).
- [ruff documentation](https://docs.astral.sh/ruff/) and [mypy documentation](https://mypy.readthedocs.io/) (official).
- [AGENTS.md](https://agents.md/) (the convention's own site; read it to see what it suggests).

**See also:** [M05-03 Repo instruction files](../../m05-spec-context/03-repo-instruction-files/README.md) goes deeper on writing and testing `AGENTS.md`.

Previous: [M01-08 Packaging and distribution](../08-packaging-and-distribution/README.md) · Module: [M01](../README.md) · Next: [M02 Concept Handbook](../../m02-handbook/README.md)

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M01](../../study/interview/m01.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

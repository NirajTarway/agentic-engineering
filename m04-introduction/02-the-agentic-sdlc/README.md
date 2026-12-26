# M04-02 The agentic SDLC: each phase, and who owns what

| | |
|---|---|
| **Objectives** | name the seven phases of the agentic SDLC; for each, say what the human owns, what the agent does and which artifact it produces; know which traditional practices still apply unchanged |
| **Prerequisites** | [M04-01](../01-what-agentic-engineering-is/README.md); [M03-03](../../m03-setup/03-git-as-your-safety-net/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

"Use an agent" is not a process. Teams that do well with agents can say, for each step from request to release, *who decides, who does, and what is written down*. Without that, work drifts: the agent decides what to build, nobody reviews it, and nobody can say afterwards why it is the way it is.

## Intuition

A building project has an architect (decides), builders (do), inspectors (check) and paperwork at each stage. Adding a very fast builder does not remove the architect or the inspector. It makes them *more* important, because the builder can now make mistakes at ten times the speed.

### The picture

The seven phases. Blue phases are decided by you; the agent works mostly in the orange ones. Dotted arrows are the way back.

```mermaid
flowchart LR
  S["1 Spec"] --> C["2 Context"] --> D["3 Design"] --> I["4 Implementation"] --> V["5 Verification"] --> R["6 Review"] --> O["7 Release and operation"]
  V -.->|"checks fail"| I
  V -.->|"the criteria were wrong"| S
  R -.->|"block"| D
  classDef you fill:#d1e9ff,stroke:#0b4a6f,color:#101828
  classDef agent fill:#fedf89,stroke:#b54708,color:#101828
  class S,C,D,R,O you
  class I,V agent
```

## Concepts

The agentic SDLC (software development life cycle) is the usual sequence with a clear split of ownership. **Artifact** means the written thing each phase leaves behind.

| # | Phase | Human owns | Agent does | Artifact |
|---|---|---|---|---|
| 1 | Requirements and spec | what to build; how you will know it is right | asks questions; may suggest criteria and edge cases | spec with acceptance criteria |
| 2 | Context setup | what the agent sees and what it does not | reads the files, docs and instructions you give it | instruction file / context notes |
| 3 | Design | the approach and its trade-offs | proposes options, drafts a plan | design note |
| 4 | Implementation | scope and the prompt | writes code and tests in small steps | diff (a commit or branch) |
| 5 | Verification | which checks count as evidence | runs tests, linters, the program | test run and notes |
| 6 | Review | reading the diff; the **ship or block** verdict | explains changes when asked | review record |
| 7 | Release and operation | the decision to release; the way back | drafts release notes; helps diagnose problems | release note, rollback plan |

Three things stand out:

1. **The agent's work is concentrated in phase 4 and parts of 5.** Everything that decides *what is right* sits before and after it, with you.
2. **Each phase has a thing you can point at.** If you cannot show the artifact, the phase did not happen.
3. **The phases are not a straight line.** Verification fails, and you go back to the spec. Review finds a gap, and you go back to design. Good teams loop, in small steps.

**What does not change.** Much of traditional software engineering still applies unchanged, and matters more:

- requirements gathering and writing criteria;
- version control, branches and small commits (M03-03);
- code review, by someone who understands the change;
- automated tests and continuous integration;
- release notes, staged rollouts and the ability to roll back;
- monitoring and incident response.

The agent speeds up one activity, writing code. It does not remove the need for the others.

## Walkthrough (an example; agent output varies)

Priya takes "export balances to CSV" through the phases. (She is working on the same lab you will do, so some details are shown but not all.)

**1. Spec.** The request says "dollars, two decimals, negative if they owe, sort by name, commas in names". She writes four criteria. One she adds herself, which the treasurer never mentioned: *empty balances give just the header*.

**2. Context.** She decides the agent needs the function signature, the unit (cents), the file location, and the rule "don't edit tests". She leaves out the CLI and the share-splitting code: not needed, and extra context invites extra changes.

**3. Design.** Approach: a small helper for cents-to-dollars with integer division, plus the `csv` module. Rejected: building lines by hand (commas in names would break it) and floats (rounding).

**4. Implementation.** She asks for a plan first.

> **Example agent plan:** "1. Add `src/tally/export.py`. 2. Helper `_dollars(cents)`. 3. `export_balances_csv` writes a header then sorted rows with `csv.writer`. I will not modify existing files. Question: should the file end with a newline?"

She answers "yes, `\n`", says go, and gets a 20-line new file. `git status`: nothing else changed.

**5. Verification.** `pytest`: green. She also runs the export by hand with `{"Smith, Jo": 5, "Ben": -5}` and opens the file: the comma name is quoted and `Ben,-0.05` is correct. Not checked: a real spreadsheet.

**6. Review.** She reads each line. `Verdict: ship`, with reasons. **Her** decision.

**7. Release.** A release note and "revert the one commit" as the way back.

The agent wrote one file. Priya wrote seven documents. That ratio is the point.

## In your tool

Nothing is phase-specific to one editor, but each tool has features for some phases:

| Phase | What to look for in your editor | Checked? |
|---|---|---|
| 2 Context | an instruction file for the project (M05-03 covers `AGENTS.md`, `CLAUDE.md`, Cursor rules and Copilot instructions) | later, in M05-03 |
| 3-4 Plan, implement | a plan or ask-first mode (M03-02) | see M03-02 |
| 5 Verification | the terminal, to run `pytest` yourself | any editor |
| 6 Review | the diff view or `git diff` | any editor |

Other agentic editors: the phases are the same. Match each to whatever your editor offers, and use plain files in `docs/` for the artifacts.

## Common mistakes

1. **Letting the agent write the spec and then trusting it.** It may suggest criteria; *you* decide what is right.
2. **Skipping context setup** and wondering why the agent invents file names.
3. **Treating tests passing as the end.** Phase 6 (review) and 7 (release) still exist.
4. **Writing artifacts after the fact** to "match" what was built. Write the spec first, or it only describes what happened.
5. **Not recording what you did not check.** Honest gaps are what make a verification useful.
6. **Handing the verdict to the agent.** "Looks good to me" from the agent is not a verdict.
7. **Making artifacts too big.** A page each is plenty. Small and true beats long and ignored.

<details>
<summary>Optional deep dive: do you need all seven for every task?</summary>

No. M04-01 said stakes decide how much process you need. A tiny change might need a one-line spec, a quick diff review and a commit message. The seven phases are a checklist of what *could* need a decision, so you skip a phase on purpose, not by accident. In this lab you do them all, in miniature, so you have felt each one.
</details>

## Summary and key takeaways

- Seven phases: **spec, context, design, implementation, verification, review, release/operation**.
- The agent does most of the **implementation** and part of **verification**; the human owns what is right before and after.
- Every phase leaves an **artifact**. No artifact, no phase.
- Traditional practice (version control, review, tests, CI, rollback) **still applies**.
- You will reuse your filled-in `PHASES.md` table in later modules.

## Further reading

- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/) (plan and spec first, review each diff, own the codebase)
- Addy Osmani, [Own the outer loop](https://www.oreilly.com/radar/own-the-outer-loop/) (O'Reilly Radar)
- IBM Think, [What is agentic engineering?](https://www.ibm.com/think/topics/agentic-engineering)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices)

## Navigation

Previous: [M04-01 What agentic engineering is](../01-what-agentic-engineering-is/README.md) · Module: [M04](../README.md) · Next: [M04-03 How a coding agent works](../03-how-a-coding-agent-works/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M04](../../study/interview/m04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

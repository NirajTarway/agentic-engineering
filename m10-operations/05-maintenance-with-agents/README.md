# M10-05 Maintenance with agents: updates, dead weight and the setup itself

| | |
|---|---|
| **Objectives** | sort dependency updates by risk and decide which may be merged without a person; keep instruction files true; give routine work an interval, an owner and evidence; know what to stop maintaining |
| **Prerequisites** | [M10-01](../01-deploying-what-an-agent-built/README.md), [M05-03](../../m05-spec-context/03-repo-instruction-files/README.md), [M07-06](../../m07-orchestration/06-agents-in-automation/README.md) |
| **Time** | about 75 to 90 minutes |
| **Tools** | Python 3.11+, an agent tool of your choice (the lab also works without one) |

## Why it matters

Software is written once and kept alive for years. Libraries get security fixes, interfaces disappear, flags are forgotten, documents describe a program that no longer exists. This is the work nobody likes, and agents are good at much of it: reading change notes, adapting forty calls, running the tests, writing a clean summary. They also need maintenance themselves. An instruction file that names a deleted script teaches every new session something false.

## Intuition

A house needs small regular work: clean the gutter in autumn, test the smoke alarm, repaint the window frames. Skip it and you save time every single month until the ceiling is wet. A helper makes the work faster. Somebody still has to own the calendar and decide which room is no longer used.

### The picture

Sort by risk first; the agent does the dull part, a person decides about the risky part.

```mermaid
flowchart LR
  U["New version available"] --> M{"Major change?"}
  M -->|yes| P["Plan it as a task with a spec"]
  M -->|no| A{"Very new and not a security fix?"}
  A -->|yes| W["Wait some days"]
  A -->|no| T{"Tests green?"}
  T -->|no| R["Person reviews"]
  T -->|yes| K{"Patch or minor?"}
  K -->|minor| R
  K -->|patch| G["Merge, and watch"]
```

## Concepts

1. **Version numbers are promises.** In `MAJOR.MINOR.PATCH`, a patch fixes, a minor version adds, a major version may break you ([semver.org](https://semver.org/)). Below `1.0.0` anything may change, so treat a new minor version there like a major one. A promise is not a proof: your tests are the proof.
2. **An update policy** decides before the update arrives. In this lab: patch and green tests → **merge**; minor, or red tests → **review**; major → **plan**; very new → **wait**.
3. **Why wait?** Sometimes an attacker takes over a package and publishes a harmful version. Such versions are often discovered within days. Waiting a week costs little. The exception is a **security fix**: there, waiting is the risk.
4. **Small and often.** Ten small updates in ten weeks are easier than one jump over ten versions, because when something breaks you know which one it was. Pin exact versions in a lock file (M01-02), so that an update happens only when you decide it.
5. **What the agent does well:** read the change notes, find every call that is affected, adapt it, run the tests, write down what it could **not** verify. What stays with you: whether to take a major version at all, and anything the tests do not cover.
6. **The agent's setup ages too.** Check the instruction file for paths and commands that no longer exist. Remove rules nobody needs. After a change of model, run your small benchmark again (M06-08): old advice can become useless or harmful.
7. **Deleting is maintenance.** Unused code, expired flags (M10-02), skipped tests, features with three users. Each one costs reading time for people and context for agents.
8. **A calendar with names.** Every recurring task has an interval, an owner and **evidence** that it was done.

## Walkthrough (an example)

On Monday, eight updates are waiting.

1. `httpkit 2.4.1 → 2.4.2`, tests green, 20 days old: **merge**. `authlib-mini 1.8.0 → 1.8.1`, one day old, but a security fix, tests green: **merge** today.
2. `tablefmt 3.1.0 → 3.2.0`, green: a minor version, so **review**. `dateparse 5.0.3 → 5.0.4` is a patch, but the tests are red: **review**. Somebody relied on the bug that was fixed.
3. `webcore 4.9.0 → 5.0.0`: **plan**. `fastqueue 0.7.2 → 0.8.0`: also **plan**, because a zero in front promises nothing.
4. `imgtool 1.2.3 → 1.2.4` is two days old, `chartkit 6.1.0 → 6.2.0` three: **wait**.
5. For `webcore`, Lena writes a task card and lets the agent list every affected call first. (Example output: "17 calls in 6 files; 2 of them are not covered by tests.") Those two get tests **before** the update.
6. While reading, the agent runs `tools/format.py`, because `AGENTS.md` says so. The file was deleted in spring, so the agent writes a new one. Lena removes the invented script and repairs the instruction file. The script was not the mistake; the outdated sentence was.

## In your tool

Nothing in the lab is tool-specific. GitHub's Dependabot can open update pull requests, and its `cooldown` option delays version updates for a number of days but not security updates ([GitHub Docs: Dependabot options](https://docs.github.com/en/code-security/dependabot/working-with-dependabot/dependabot-options-reference), checked on 2026-12-26). Other services do similar work and were **not checked**. Where Claude Code, Cursor and VS Code look for instruction files is covered in M05-03.

## Common mistakes

1. **Merging every green update automatically**, including major ones.
2. **Never updating**, until a security fix forces a jump over three major versions.
3. **Letting the agent change the tests** until an update is green.
4. **Updating everything in one commit.**
5. **An instruction file that only grows.**
6. **A calendar full of tasks owned by "the team".**

<details>
<summary>Optional deep dive: supply chain in one minute</summary>

Each dependency brings its own dependencies, and any of them can be attacked. Useful habits, in order of cost: fewer dependencies (agents add them quickly, so ask for each one why the standard library is not enough); check that a package name really exists and is the right one, since agents sometimes invent names and attackers register names that look similar (M08-01); lock files with checksums; a waiting time; and a list of what your release contains. [SLSA](https://slsa.dev/) describes levels of protection for the build itself.

</details>

## Summary and key takeaways

- **Policy before updates**: merge, review, plan or wait.
- Security fixes do not wait; brand-new versions do.
- Maintain the **agent's setup** like code: no stale paths, no dead rules.
- Every routine has an **interval, an owner and evidence**.
- The cheapest maintenance is what you have deleted.

## Further reading

- [Semantic Versioning](https://semver.org/)
- [Google SRE Book: Eliminating Toil](https://sre.google/sre-book/eliminating-toil/)
- [GitHub Docs: Securing your supply chain](https://docs.github.com/en/code-security/dependabot)

## Navigation

Previous: [M10-04 An agent on call](../04-an-agent-on-call/README.md) · Module: [M10](../README.md) · Next: [Capstone](../../capstone/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M10](../../study/interview/m10.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

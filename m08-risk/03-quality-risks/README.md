# M08-03 Quality risks: invented APIs, silent changes, risky dependencies, licences

| | |
|---|---|
| **Objectives** | spot invented functions and options; catch plausible but wrong code; detect silent behaviour changes outside the task; vet new dependencies (is it real, maintained, safe, licensed?); recognise typosquatting; know the licence risk of copied code; apply defences |
| **Prerequisites** | [M06-07](../../m06-harnesses-loops/07-reviewing-agent-work/README.md), [M08-01](../01-security-and-prompt-injection/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git |

## Why it matters

Green tests are the start of trust, not the end. Agents write fluent, confident code, and fluent code that is wrong looks the same as code that is right. The risks here do not announce themselves: a function that does not exist, a rule that quietly changed, a package that is not what its name suggests.

## Intuition

A new colleague who never says "I'm not sure" will sometimes invent a colleague's phone number with total confidence. You do not stop asking them for help; you check the numbers that matter before you dial.

### The picture

Four quality risks and the cheapest check for each.

```mermaid
flowchart LR
  A["Invented function"] --> A1["Run it; read the real documentation"]
  B["Silent change"] --> B1["Read the diff; pin behaviour with tests"]
  C["Look-alike package"] --> C1["Check name, owner and age before installing"]
  D["Copied code"] --> D1["Ask for the origin and the licence"]
```

## Concepts

**Invented APIs.** The agent calls a function, option or constant that does not exist (`csv.QUOTE_SMART`), or exists in another library or version. It fails only when that line runs, so untested paths hide it. *Defence:* run the code, look names up in the official documentation, use type checking and linting (M06-03), and be wary of tests that only check that something exists.

**Plausible but wrong code.** It runs, it looks right, it is subtly off: wrong rounding, an off-by-one, a missing edge case. *Defence:* tests that pin behaviour with concrete examples (M06-01), and your own reasoning about edge cases.

**Silent behaviour changes.** The change touches code outside the task, or edits tests to match new behaviour. *Defence:* read **all** of the diff, including tests and docstrings; ask "was this in the task?"; keep **characterisation tests** around behaviour that must not change (money, public output); be suspicious when a test's expected value was edited.

**Risky dependencies.** Each new package is code you did not write, running with your permissions. Ask: **Is it real?** (exists, with history) **Is the name close to a popular one?** (typosquatting: `colourama` for `colorama`) **Is it maintained?** **Do we need it?** **What is its licence?** **How much does it pull in?** Then pin the version and record the decision. Never install a doubtful package to "see what it is": installing can run its code.

**Licences and provenance.** Agents can reproduce code that resembles open-source code with obligations (attribution, copyleft). You are responsible for what you merge. Ask where code came from; check dependencies' licences; when unsure, rewrite from the specification or ask someone qualified. This is general guidance, not legal advice.

**Defences in one list:** pin dependencies; a dependency review step; tests around behaviour that must not change; read the whole diff; run the code; ask the author (agent or human) the awkward questions.

## Walkthrough (an example)

Hana reviews an agent's pull request titled "Add CSV export and coloured list output". Tests are green. She reads the diff and sees an unfamiliar import, runs the new `export` function and gets an `AttributeError` on a csv constant, looks the constant up and finds it is invented, then compares `split_by_shares` before and after and finds the leftover cent now goes to a different person. Her review requests changes, lists three findings with how she knows each, asks where the code came from, and says what she could not check.

## In your tool

Nothing tool-specific is needed: this lesson is about reading and running code. Some tools can add dependency or licence scanning to CI; look in your platform's current documentation (**not checked here**).

## Common mistakes

1. **Trusting green tests.**
2. **Skimming the test diff.**
3. **Installing a package to see what it is.**
4. **Accepting a dependency for a cosmetic feature.**
5. **Leaving behaviour that must not change unpinned.**
6. **Never asking where code came from.**

## Summary and key takeaways

- Fluent code can be wrong; **verify names, run the code, diff the behaviour**.
- Read all of a diff, especially edits to tests and docs.
- Vet every dependency: real, close to another name, maintained, needed, licensed.
- **Pin** behaviour that must not change.
- You are accountable for licences and provenance of what you merge.

## Further reading

- Python documentation, [the csv module](https://docs.python.org/3/library/csv.html) (to see which constants exist)
- [M06-07 Reviewing agent work](../../m06-harnesses-loops/07-reviewing-agent-work/README.md)

## Navigation

Previous: [M08-02 Cost](../02-cost/README.md) · Module: [M08](../README.md) · Next: [M08-04 Understanding code you didn't write](../04-understanding-code/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M08](../../study/interview/m08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

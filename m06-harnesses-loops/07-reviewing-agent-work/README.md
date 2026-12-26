# M06-07 Reviewing an agent's work: diffs, evidence and a checklist

| | |
|---|---|
| **Objectives** | review an agent's change by reading the diff, not the summary; check each claim against evidence; use a review checklist; give a verdict you can defend; explain why you never open a pull request you have not reviewed |
| **Prerequisites** | [M04-04](../../m04-introduction/04-the-engineers-job/README.md), [M06-01](../01-tests-as-definition-of-done/README.md), [M06-06](../06-loops-and-stop-conditions/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

The agent writes the code; **you** answer for it. Addy Osmani describes the engineer's duties as quality, verdict and answerability: you keep the standard, you decide whether it ships, and you can explain and defend what shipped. None of these can be handed to the agent. A confident summary ("all tests pass, no new dependencies") is exactly when to read most closely.

## Intuition

A building inspector does not take the contractor's word that the wiring is done. They look at the wiring. The contractor's report tells the inspector where to look; the inspection is what counts.

### The picture

Read in this order. The agent's own summary comes last, because it is a claim.

```mermaid
flowchart LR
  S["Shape: which files, how big?"] --> L["Lines: scope, edges, errors, tests"] --> E["Evidence: run it yourself"] --> D["Description: does it match?"] --> V{"Verdict"}
  V -->|ship| M["Merge, with a reason"]
  V -->|block| B["One reason and what would change it"]
```

## Concepts

**Diff before description.** Read the change first, then the description, and note where they disagree. Descriptions are the author's story, and an agent's stories are fluent whether or not they are true.

**Look at the shape first.** How many files and lines? Is there anything the task did not need (a new dependency, an unrelated file, a config change)? Surprises in the *shape* are often the biggest findings. Smaller pull requests are easier to review: ask the agent for small steps (M05-02).

**Check claims against evidence.** For each claim, find proof: "tests pass" (run them, and read what they assert), "no new dependencies" (look at the dependency files), "no behaviour change" (look for changed lines in old code). A claim you have not checked is a guess.

**What to look for in agent code**, a checklist you can adapt:
- **scope**: does it match what was asked, nothing more;
- **correctness at the edges**: empty, first and last, boundaries, dates, negative numbers;
- **errors**: not swallowed, not turned into "success";
- **security**: nothing built from outside input and passed to a shell, a query or a file path; no secrets;
- **dependencies**: each new one has a reason;
- **tests**: they would fail if the code were wrong (M06-01); none skipped or weakened (M06-06);
- **readability**: could you explain every line, or is there code nobody asked for?

**Severity and verdict.** Rank findings by what goes wrong if you miss them. **Approve** when nothing important remains, **request changes** when anything affects correctness, security or trust, **reject** when the approach is wrong. Write the verdict with the one reason that decides it.

**Use an agent as a second reviewer, not the first.** Another agent may spot things you missed, and miss things obvious to you. Do your own pass first (otherwise you will anchor on its list), then compare.

**Never open a pull request you have not reviewed.** Opening it says "I think this is ready". If you have not read it, you are asking a colleague to be the first person to look at your agent's output, and to do your job.

## Walkthrough (an example; agent output varies)

Ines asks an agent for a report and CSV export. It replies with a tidy description: all tests pass, no new dependencies. She reads the shape: five files, 118 lines, and `pyproject.toml` is among them. That already contradicts the second claim: it adds `pandas`, and only a function nothing calls uses it.

Then the code. In the date filter, the docstring says "end exclusive" and the code says `<= end`. The viewer helper builds a shell command from a path. The export function catches every exception, does `pass`, and returns `True`. She runs the tests (24 pass) and reads the export test: `assert result is not None`, which cannot fail. Five findings; the verdict is "request changes". She did not write one line of the code, and she is still the one who would have been answerable for it.

## In your tool

Review is tool-neutral: `git diff` works everywhere, and editors have diff views that make reading easier. Some tools have built-in review commands or agents; their quality varies, which is why they come second. **Checked on 2026-12-23:** nothing tool-specific was needed; the git commands were run by the lab. Cursor was not checked.

## Common mistakes

1. **Reading the description instead of the diff.**
2. **Skipping the shape** (size, extra files, config changes).
3. **Running the tests and stopping** there.
4. **Believing claims** ("no new dependencies") without checking.
5. **A review that is only style comments** while correctness and security go unread.
6. **Asking an agent to review first**, then agreeing with it.
7. **Opening the pull request first and reviewing "later".**

<details>
<summary>Optional deep dive: reviewing at scale</summary>

When agents produce more code than you can read line by line, you move up a level: smaller tasks, strong tests you wrote, automated gates (M06-05), and sampling the riskiest areas (security, data, money) by hand. The aim is not to read less out of laziness, but to put your attention where an error costs most. If a change is too big to review, the right answer is to split it, not to approve it.
</details>

## Summary and key takeaways

- **You** are answerable for what ships, whoever typed it.
- Read the **diff first**, the **shape** before the lines, and the **description last**.
- **Check every claim** against evidence; read what the tests assert.
- Use a **checklist**: scope, edges, errors, security, dependencies, tests, readability.
- Give a **verdict** with its deciding reason; never open a pull request you have not reviewed.

## Further reading

- Addy Osmani on the engineer's duties of quality, verdict and answerability (search for his writing on agentic engineering; the exact article link was not verified for this lesson)
- Simon Willison, [Anti-patterns: things to avoid](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/)
- Git documentation: [git-diff](https://git-scm.com/docs/git-diff)

## Navigation

Previous: [M06-06 Loops and stop conditions](../06-loops-and-stop-conditions/README.md) · Module: [M06](../README.md) · Next: [M06-08 Evaluating your agent setup](../08-evaluating-your-agent-setup/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# M03-02 The same task twice: vibe coding vs an engineered approach

| | |
|---|---|
| **Objectives** | do one feature two ways; write acceptance criteria before asking for code; ask for a plan first; review a diff; compare the rounds on correctness, diff size and how sure you are, and explain *how you know* it works |
| **Prerequisites** | [M03-01](../01-choosing-an-agentic-editor/README.md): an agentic editor set to ask before edits and commands; basic git |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

Both approaches often produce code that *looks* right. The difference shows up later: in a bug report, in a bill that is a cent out, in a review nobody can finish. This lesson lets you feel the difference on one small feature, with numbers.

## Intuition

You ask a colleague for "a function that splits a bill by shares". They come back in five minutes with something tidy that passes your two examples. Do you ship it?

Now picture asking differently: "It must always add up to the exact total. A person with zero shares pays nothing. Bad input is an error. First tell me your plan." You get the same function, but this time you can check each sentence.

Neither colleague was smarter. In the second case *you* did the engineering: you decided what "correct" means before any code existed.

### The picture

Same task, same agent, two ways of working. Only one of them tells you whether it is right.

```mermaid
flowchart TD
  T["One task"] --> A["Way 1: 'make it work'"]
  T --> B["Way 2: spec and tests first"]
  A --> A1["Looks right"] --> A2["Hidden edge cases fail"]
  B --> B1["Red tests"] --> B2["Green tests"] --> B3["You know what works"]
```

## Concepts

**Vibe coding.** Prompting loosely, accepting what comes back and judging it by whether it seems to work. It is a fine way to explore an idea or build a throwaway script. It is a poor way to build something others rely on, because "seems to work" is not evidence. (M04-01 places it on a spectrum.)

**Engineered approach.** You write down what "done" means first, ask for a plan, review the change, and run checks. The agent still does the typing.

| Step | Vibe | Engineered |
|---|---|---|
| Before | one loose prompt | **acceptance criteria**: statements you can check |
| Plan | none | agent proposes, you correct, **before** any edit |
| Change | accept it | **read the diff** |
| Proof | "it ran" | tests for each criterion, run by you |

**Acceptance criterion.** One sentence describing behaviour that is either true or false when you test it. "Handles rounding well" is not one. "The parts always add up to the exact total, so 100 cents between three equal shares gives 34, 33 and 33" is.

**Edge case.** An input at the boundary of what the code expects: zero, empty, negative, huge, or "doesn't divide evenly". Bugs live here, and agents (like people) test the middle first.

**Hidden tests (a holdout).** Tests the agent never sees while it works. They answer: did it solve the problem, or did it just fit the examples it was shown?

**Money is whole cents.** Tally stores cents as integers. `0.1 + 0.2` is not `0.3` in floating point. Splitting 100 cents three ways means someone pays the extra cent. Deciding *who*, consistently, is a design decision: yours.

## Walkthrough (an example; agent output varies from run to run)

Priya starts round 1.

> **Prompt (You → Agent):** Add splitting an expense by shares to Tally, in src/tally/shares.py, as split_by_shares(amount_cents, shares).

> **Example agent output (round 1):**
> ```python
> def split_by_shares(amount_cents, shares):
>     total = sum(shares.values())
>     return {n: round(amount_cents * s / total) for n, s in shares.items()}
> ```

The two visible tests go green. She feels about a 4 out of 5 sure. She commits, then copies in the hidden tests: **13 of 23 pass**. `100` cents between three equal shares gives `33 + 33 + 33 = 99`. All-zero shares crash with `ZeroDivisionError`, and an empty dictionary quietly returns `{}`, instead of a clear error. A huge amount goes through a float and loses cents. Her confidence was wrong, and nothing in the code told her.

Round 2. Before any code she writes `SPEC.md` with six criteria (see [solutions](solutions.md)). She asks the agent for a plan.

> **Example agent plan:** "1. Validate input. 2. Use integer maths. 3. Give each person amount × share ÷ total, rounded down. 4. Give the leftover cents to the people who lost most. Questions: how to break ties?"

Her decisions: **accepted** integer maths and the largest-remainder idea; **answered** the tie question ("by name, so listing order never matters"), and added that to the spec; **rejected** the agent's suggestion to also add a CLI command ("out of scope"). She reviews the diff: 40 lines, with tests for each criterion, no floats. All 23 hidden tests pass. She is a 5 out of 5, and can say why.

Round 2 took five times as long. Was it worth it? For a throwaway script, no. For money, yes. The lesson is not that one round is "right". It is that **only one of them let her know**.

## In your tool

Checked on **2026-12-23**, partly. Features move quickly: use the current docs if this differs.

| Need | Claude Code | Cursor | VS Code (GitHub Copilot agent mode) |
|---|---|---|---|
| Plan before edits | `plan` permission mode; press `Shift+Tab` to cycle modes ([permissions](https://code.claude.com/docs/en/permissions)) | not checked | not checked |
| Keep edits reviewable | `default` mode asks before edits | not checked | "Manual permissions" asks before tool use ([approvals](https://code.visualstudio.com/docs/agents/run/approvals)) |
| See the diff | `git diff` in the terminal | the editor's diff view, or `git diff` | the editor's diff view, or `git diff` |

Any agentic editor: if it has no plan mode, write the prompt yourself: *"Do not edit any files. Give me a plan and your questions."* That works everywhere.

## Common mistakes

1. **Writing the criteria after the code.** You will unconsciously describe what the code does. Write them first.
2. **Vague criteria.** "Handles edge cases" can't be tested. Name the cases.
3. **Showing the agent the hidden tests.** Then you are testing its memory, not its work. Keep a holdout.
4. **Letting the agent write the spec alone.** It can suggest criteria; *you* decide which are right. In M05 you will practise this.
5. **Skipping the diff because the tests pass.** Tests only prove what they test. Read the change.
6. **Concluding "vibe coding is bad".** Sometimes round 1 passes everything. The question is whether you would have *known*.
7. **Comparing unfairly.** Same feature, same agent, same starting code: change the *method*, not the tools.

<details>
<summary>Optional deep dive: why largest-remainder?</summary>

Give each person the rounded-down exact share, then hand out the leftover cents one at a time to the people whose exact share lost the most from rounding down. The parts then always add up exactly, and no one is more than one cent from fair. Rounding each share independently (`round()`) cannot guarantee this: 33.33 rounds to 33 three times and a cent vanishes. Ties need a rule (here, by name) or the answer would depend on dictionary order. The point for you is not the algorithm: it is that *someone had to decide*, and the engineer should be the one who decides.
</details>

## Summary and key takeaways

- A result that passes the examples you saw is not the same as a result you can trust.
- Engineered = **criteria first, plan, review, run checks**.
- Acceptance criteria turn "correct" into something testable; edge cases are where they matter.
- A **holdout test set** tells you whether the agent solved the problem or fitted the examples.
- Compare by *how sure you are and why*, not only whether it passed.
- Vibe coding is fine when the stakes are low and you accept not knowing.

## Further reading

- Simon Willison, [Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/)
- IBM Think, [What is agentic coding?](https://www.ibm.com/think/topics/agentic-coding)
- Python docs: [floating-point arithmetic: issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html)

## Navigation

Previous: [M03-01 Choosing and setting up an agentic editor](../01-choosing-an-agentic-editor/README.md) · Module: [M03](../README.md) · Next: [M03-03 Git as your safety net](../03-git-as-your-safety-net/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M03](../../study/interview/m03.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

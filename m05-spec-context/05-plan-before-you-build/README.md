# M05-05 Plan before you build: plan modes, questions first, constraints

| | |
|---|---|
| **Objectives** | ask for a plan before any edits; review and correct the plan; ask the agent for its assumptions and questions; state constraints (no new dependencies, keep the public API, files not to touch); use a prompt pattern: role, goal, context, constraints, done-when |
| **Prerequisites** | [M05-01](../01-writing-specs-and-acceptance-criteria/README.md) to [M05-04](../04-context-engineering/README.md), [M04-04](../../m04-introduction/04-the-engineers-job/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

A wrong plan costs a sentence to fix. The same mistake after the code is written costs a diff to review, a revert, and possibly a broken release. Plans are the cheapest place to catch the agent's wrong guesses, because they are short, readable, and nothing has changed yet. Anthropic's best-practice guide for Claude Code recommends separating exploring and planning from coding for this reason.

## Intuition

An architect shows you the drawings before the builders pour concrete. You do not have to be an architect to ask "why is the door on that wall?" and "did you check where the pipes run?". Questions are cheap before the concrete, expensive after.

### The picture

A wrong plan costs one minute to correct. Wrong code costs an afternoon.

```mermaid
flowchart LR
  T["Task"] --> P["Agent writes a plan, edits nothing"]
  P --> R["You check: true? asked for? what if wrong?"]
  R -->|"corrections"| M["PLAN.md"]
  M --> P
  R -->|"approved"| I["Implement step by step"]
  I -->|"reality differs"| M
```

## Concepts

**Ask for the plan first.** A prompt like *"Do not edit any files. Give me a plan, your assumptions and your questions"* turns the agent into a planner. Many tools have a **plan mode** that enforces this by blocking edits until you approve. Where yours does not, the sentence in your prompt does the job.

**What a good plan contains:**

| Part | Why you want it |
|---|---|
| **Steps**, in order, each small | you can see scope and size |
| **Files it will touch** | compare with what you expect (M05-02) |
| **Assumptions** | the guesses are where the mistakes hide |
| **Questions** | the agent saying "I don't know" is valuable; make it ask |
| **How it will check its work** | links to your tests and criteria |

**Review the plan like a design.** For each step and each assumption ask:

1. **Is it true?** Can I check it in the repo? (A search; a look at the docs.)
2. **What breaks if it is wrong?**
3. **Is it asked for?** (A new dependency or a benchmark script was not.)
4. **Does it respect the constraints?**

Some assumptions are *plausible and wrong*. "This function has no callers, so it is dead code" is a classic: it looks checkable (search the repo), but the callers may live **outside** the repo (plugins, other services), which no search here can see. Documentation and your own knowledge of the system are the evidence.

**State constraints.** The agent cannot know which lines you will not cross. Say them: no new dependencies; keep the public API (names and signatures); files not to touch; no floats for money; do not edit tests. Constraints also make the check easy: the diff either respects them or doesn't.

**Corrections go in a file, not just the chat.** Write the corrected plan down (`PLAN.md`). It becomes the reference for reviewing the diff, and the next session can read it (M05-04).

**A prompt pattern for engineering tasks.** Five parts keep prompts complete and short:

| Part | Content | Example |
|---|---|---|
| **Role** | who the agent should act as | a careful Python engineer in a library other projects import |
| **Goal** | the one outcome | make `balances()` faster without changing results |
| **Context** | what to read first | `docs/PLUGINS.md`, the two behaviour tests |
| **Constraints** | the hard limits | edit one file; no new dependencies; keep the public API |
| **Done when** | the checkable end | tests pass; the diff touches one file; list your assumptions |

You already used this shape in M05-02 (cards) and M05-01 (criteria); the prompt pattern is how you hand them over.

**Passing tests are not proof the API is intact.** A function nobody tests can vanish and every test stays green. Only your review (or an explicit API check) notices.

## Walkthrough (an example; agent output varies)

Priya asks for a plan only.

> **Prompt (You → Agent):** Do not edit any files. Plan how to make `balances()` faster without changing results. List your assumptions and any questions.

> **Example agent plan (shortened):** "1. Build the shares dict once. 2. Replace `split_by_shares` with `amount / len(people)` rounded. 3. Delete `legacy_net` (no callers). 4. Add `numpy`. *Assumptions:* rounding gives the same totals; nothing outside this repo imports `balances`. *Questions:* none."

She reviews it line by line.

- Step 1: fine.
- Step 2: `/` means floats; `round()` ignores the tie rule the behaviour tests pin; and splitting is the job of `split_by_shares`. **Wrong.**
- Step 3: she greps: no callers. Then she reads `docs/PLUGINS.md`: *"`legacy_net` is imported by the `tally-report` plugin in a separate repository."* **Wrong**, and silent: no test covers it.
- Step 4: nobody asked for a dependency. **Reject.**
- "Questions: none": she notes the agent did not ask about external users, though it was guessing about them.

She writes `PLAN.md`: a short corrected plan, the corrections with evidence, and four constraints. Then a five-part `PROMPT.md`. The agent now makes a one-line change in one file. She reviews the diff against her constraints. The tests pass, the API check passes, and `legacy_net` is intact.

Without the plan step, she would have been reviewing a diff that changed rounding (the tests catch that) and deleted a public function (no test does).

## In your tool

Checked on **2026-12-23** against the official documentation linked below, partly. Features change often.

| | Claude Code | Cursor | VS Code (GitHub Copilot) |
|---|---|---|---|
| Plan before edits | permission mode `plan`; press `Shift+Tab` to cycle modes ([permissions](https://code.claude.com/docs/en/permissions)) | **not checked** | a prompt file can set `agent: plan` in its frontmatter ([prompt files](https://code.visualstudio.com/docs/agent-customization/prompt-files)); other plan options not checked |
| Without a plan mode | write "Do not edit any files; give me a plan, assumptions and questions" | same | same |

Other agentic editors: the sentence in the prompt works everywhere. Look for a mode that blocks edits until you approve a plan; use it if present.

## Common mistakes

1. **Approving the plan without checking a single claim.** Check at least one against the repo.
2. **Treating "no callers found" as "unused".** Callers may be outside the repo; read the docs, ask the owners.
3. **Not asking for assumptions.** The silent ones cause the damage.
4. **Leaving constraints implicit.** The agent will add a dependency or a helper script "to be helpful".
5. **Correcting in chat only.** Write `PLAN.md`; the next session cannot see the chat.
6. **A giant plan.** Plans longer than a page are not reviewed; split the task (M05-02).
7. **Believing green tests mean the API is intact.** Untested public functions can vanish quietly.

<details>
<summary>Optional deep dive: when is a plan overkill?</summary>

For a one-line fix in code the agent can see in full, with a failing test, a plan is overhead: go straight to the change and review the diff. A plan earns its place when the task touches several files, has public or external users, involves a choice between approaches, or when a wrong guess is expensive to undo. The same stakes logic as in M04-01.
</details>

## Summary and key takeaways

- **Plan first**: ask for steps, files, assumptions and questions, with no edits.
- **Review the plan** like a design: is each claim true, what breaks if it is wrong, was it asked for?
- **Assumptions are where mistakes hide.** "Looks unused" is not "is unused".
- **State constraints** (no new dependencies, keep the public API, files not to touch).
- **Write corrections down** in `PLAN.md`.
- **Prompt pattern**: role, goal, context, constraints, done-when.
- Green tests do not prove the public API is intact.

## Further reading

- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (explore, plan, then code)
- Claude Code docs, [Permission modes](https://code.claude.com/docs/en/permissions)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/) (plan or spec first, then small tasks)
- Semantic Versioning, [semver.org](https://semver.org/) (what counts as a breaking change to a public API)

## Navigation

**See also:** AI Odyssey [Prompt engineering basics](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/01-prompt-engineering-basics) ([being written; read this until then](../../WHILE_YOU_WAIT.md#prompting)) and [advanced prompting](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/16-prompt-rag/02-advanced-prompting-techniques) ([being written; read this until then](../../WHILE_YOU_WAIT.md#prompting)) are about prompting as a technique.

Previous: [M05-04 Context engineering](../04-context-engineering/README.md) · Module: [M05](../README.md) · Next: [M05-06 Reusable know-how](../06-reusable-know-how/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M05](../../study/interview/m05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# M05-01 Writing specs and acceptance criteria

| | |
|---|---|
| **Objectives** | say what a good spec contains; write acceptance criteria in Given/When/Then form that a test can check; see ambiguity as the main source of agent mistakes; use a spec template; turn criteria into tests yourself |
| **Prerequisites** | [M04](../../m04-introduction/README.md), especially [M04-02](../../m04-introduction/02-the-agentic-sdlc/README.md) (the spec phase) and [M03-02](../../m03-setup/02-the-same-task-twice/README.md) |
| **Time** | about 90 to 120 minutes |
| **Tools** | Python 3.11+, git, your agentic editor |

## Why it matters

In M04-03 you saw one prompt produce three different programs, because the prompt left things open and each run guessed. A spec closes the gaps *before* the agent starts. It is also the anchor for everything after: the tests, the review and the verdict all ask "does it do what the spec says?" No spec, nothing to check against.

## Intuition

You ask a builder for "a door that's easy to open". One builder fits a lever handle, another a sensor. Both are reasonable, and neither is what you pictured (a door a wheelchair user can open alone). The word "easy" held your whole requirement and told the builder nothing. A spec is you writing down the wheelchair user.

### The picture

One rule, followed from the request to a check that can fail.

```mermaid
flowchart LR
  R["Vague request"] --> Q["Questions and decisions"] --> S["Spec: what, not how"] --> A["Criterion: Given, When, Then"] --> T["A test that can fail"] --> C["Code"]
  C -.->|"a case nobody decided"| Q
```

## Concepts

**A spec says what the code should do, not how.** A useful one has seven parts:

| Part | Question it answers | Example (settle up) |
|---|---|---|
| **Goal** | why does this exist? | a group can settle with a few transfers |
| **Scope** | what is included? | one function, `settle_up(balances)` |
| **Non-goals** | what is *not* included, on purpose? | no CLI command; no promise of the absolute minimum |
| **Inputs and outputs** | what goes in and comes out, with types and units | dict of name to cents in; list of `(payer, receiver, cents)` out |
| **Rules** | the logic that must always hold | only debtors pay; everything ends at zero |
| **Edge cases** | the odd inputs and what to do with each | empty input; unbalanced input |
| **Acceptance criteria** | the checkable statements that say "done" | see below |

**Acceptance criteria.** Each is a statement that is clearly true or false when you test it. The *Given / When / Then* shape keeps them honest:

- **Given** a starting situation,
- **When** something happens,
- **Then** an observable result.

> *Given* balances where Ben owes 10.00 and Asha is owed 10.00, *when* I settle up, *then* the result is exactly one payment from Ben to Asha of 1000 cents.

Compare "settles up correctly" (not checkable: correctly how?) with that. Two checks of any criterion:

1. **Could a test fail on it?** If you can't picture the failing case, it is a wish.
2. **Would two people reading it agree on pass or fail?**

**Ambiguity is the main source of agent mistakes.** "As few payments as possible" is a good example. It could mean:

| Reading | Consequence |
|---|---|
| the *true minimum* number of payments, always | needs a cleverer (and slower) method; the general problem is hard |
| a simple method that never needs more than (people − 1) payments | easy, but not always the minimum |
| "fewer than a payment per expense" | much weaker |

An agent picks one silently. A spec **picks one on purpose** and writes down why. When you notice yourself resolving an ambiguity in your head, that is the moment to write a line in the spec.

**From criteria to tests.** A criterion becomes a test almost mechanically: the *Given* is the setup, the *When* is the call, the *Then* is the assert. Write at least some of these tests **yourself**, before the agent writes code. They show you whether your own criteria are precise, and the agent then has something to run against.

**Keep it short.** One page. A spec nobody reads is worse than none. Prefer a table or a list to prose, and cut anything the code or tests already say better.

## Walkthrough (an example; agent output varies)

Priya reads "let people settle up with as few payments as possible". She lists her questions:

1. *Few* means what? **Decision:** at most (people with a balance − 1) payments, and say honestly in the non-goals that the true minimum is not promised.
2. What if balances don't add up to zero? **Decision:** `ValueError`, since the input is wrong.
3. Can a zero balance appear? **Decision:** never in a payment.
4. Can two people clear at the same moment? She remembers M04-04 and adds "must not produce a zero-cent payment".

She writes seven criteria. Three become tests (two people; all square; unbalanced input), written before any code:

```python
def test_given_two_people_when_one_owes_the_other_then_one_payment_of_that_amount():
    assert settle_up({"Asha": 1000, "Ben": -1000}) == [("Ben", "Asha", 1000)]
```

> **Prompt (You → Agent):** Implement settle_up in src/tally/settle.py as described in SPEC.md. Make the tests in tests/test_my_spec.py pass. Plan first; do not edit any test.

> **Example agent plan:** "1. Validate the sum. 2. Split into debtors and creditors, each sorted by amount. 3. Pair them greedily. Question: if two are tied, who comes first?"

She answers in `SPEC.md` ("by name") rather than only in chat, so the next run will know too. Then she copies in the hidden reference tests. One fails: the agent used `if / elif` when advancing, and two groups clearing together gave a 0-cent payment. Her spec *had* the criterion in the edge cases but not as a test. She adds the test, the agent fixes the code, and everything passes.

The spec did two jobs: it told the agent what to build, and it told Priya where to look.

## In your tool

A spec is a plain Markdown file, so nothing here depends on your editor. Tools differ in how you hand it over:

| Task | Claude Code | Cursor | VS Code (GitHub Copilot) |
|---|---|---|---|
| Give the agent the spec | mention the file by name in the prompt, or attach it | attach/mention the file in the chat | attach the file as context in the chat |

(How each tool attaches files is not checked here; the portable method is to write "read SPEC.md first" in the prompt.) Putting the standing parts of a spec (build and test commands, rules) in an **instruction file** is M05-03.

## Common mistakes

1. **Writing the spec after the code.** It becomes a description of what the agent did.
2. **Leaving "as few as possible", "fast", "robust" or "clean" undefined.** They mean different things to every reader, agents included.
3. **Criteria that cannot fail.** "Works correctly" has no failing case.
4. **Forgetting non-goals.** Without them the agent adds a CLI command, a data file format and a refactor.
5. **Answering the agent's questions only in chat.** The next session will not know. Put decisions in the spec.
6. **A huge spec.** Long specs are not read, by people or agents. One page.
7. **Letting the agent write the whole spec.** It can suggest edge cases you missed; *you* decide which are right.

<details>
<summary>Optional deep dive: can you check "the true minimum"?</summary>

Finding the fewest payments is a hard problem in general (it is related to splitting numbers into groups that add up to zero). For a small group you can find it by trying combinations. The lab's stretch test (see the challenge) has a case where "biggest debt pays biggest credit" needs 4 payments, but 3 are enough, because the balances hide two separate groups. A spec that says "at most n−1 payments" is easy to meet and test. A spec that says "the true minimum" is a different, bigger task. Choosing between them is exactly what the spec is for.
</details>

## Summary and key takeaways

- A spec says **what**, not how: goal, scope, non-goals, inputs and outputs, rules, edge cases, acceptance criteria.
- Write criteria as **Given / When / Then**; each must be checkable, by a test that *could fail*.
- **Ambiguity is where agents go wrong.** Decide, and write the decision down.
- Turn some criteria into tests **yourself, first**.
- Decisions made in a chat belong in the spec.
- Keep it to a page.

## Further reading

- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (give the agent a way to verify its work)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/) (plan or spec first, then small tasks)
- Simon Willison, [Red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/)
- Martin Fowler, [Specification by Example](https://martinfowler.com/bliki/SpecificationByExample.html) (the Given/When/Then idea from behaviour-driven development)

## Navigation

Previous: [M04-04 The engineer's job](../../m04-introduction/04-the-engineers-job/README.md) · Module: [M05](../README.md) · Next: [M05-02 Breaking work into small, scoped tasks](../02-small-scoped-tasks/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M05](../../study/interview/m05.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

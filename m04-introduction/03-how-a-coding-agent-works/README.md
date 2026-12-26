# M04-03 How a coding agent works, in brief

| | |
|---|---|
| **Objectives** | describe the agent loop (read, plan, act with tools, observe, repeat); explain the context window and why agents lose focus in long sessions; explain why output varies between runs; list typical strengths and weaknesses; use this to work better with an agent |
| **Prerequisites** | [M03](../../m03-setup/README.md), [M04-01](../01-what-agentic-engineering-is/README.md) |
| **Time** | about 90 minutes (the lab involves four agent sessions) |
| **Tools** | Python 3.11+, git, your agentic editor |

> **Link, don't repeat.** This is only enough of the inside to work well with an agent. How agents are built (tool calling, the loop, writing one yourself) is taught in AI Odyssey's M19 Agents module: [tool use (M19-01), agent loops (M19-02), an agent from scratch (M19-03)](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)). Read those if you want the details.

## Why it matters

Agents seem to behave oddly: brilliant at 10 a.m., confused at 4 p.m.; a different answer to the same question; a confident reference to a function that does not exist. These are not random moods. They follow from how agents work, and once you know the few causes you can predict, prevent or catch most of them.

## Intuition

Imagine a very capable contractor who works from a whiteboard of limited size. Everything they know about your job is on that whiteboard: your instructions, the files they have looked at, their own notes. When the board is full, something is erased to make room. Each time, they re-read the board and decide what to do next, with some chance in how they phrase and choose. They have also read a great deal in the past, so they often sound sure, even about things that are not on the board.

### The picture

The loop. Every turn adds to the context window, which has a limit.

```mermaid
flowchart LR
  T["Your task"] --> W[("Context window")]
  W --> P["Plan the next step"] --> A["Act with a tool: read, edit, run"]
  A --> O["Observe the output"] --> W
  P -->|"it believes it is done"| F["Final answer"]
  F --> Y{"Your checks"}
  Y -->|"fail: give it the output"| W
  Y -->|pass| M["You review"]
```

## Concepts

**The loop.** A coding agent repeats a cycle until it decides it is done:

1. **Read**: look at your request and what is in its context.
2. **Plan**: decide the next step.
3. **Act**: call a *tool*: read a file, edit a file, run a command, search.
4. **Observe**: take the tool's result back in as new context.
5. **Repeat.**

So an agent is not "chat that happens to edit files". It is a loop in which every result feeds the next decision. That is why it can iterate on a failing test, and also why one early mistake can carry through many steps.

**The context window.** The model can only consider a limited amount of text at once: your instructions, the conversation, the files it read, tool output, and its own earlier replies. That limit is the **context window**. Consequences:

| What happens | Why |
|---|---|
| it "forgets" an early instruction in a long session | the instruction is still far back among thousands of lines, or has been summarised or dropped to make room |
| it loses focus after you paste in a lot | unrelated text competes with what matters; more context is not always better (M05-04) |
| it re-reads files or repeats itself | it can't remember what it did before, only what is in the window |
| a fresh session can do better than a long one | the window is clean and the task is stated plainly |

**Why output varies.** The model chooses text with some built-in randomness, and the context differs slightly each run (a file it happened to read first, a command's timing). So the same prompt can give different programs, each reasonable. That is not a malfunction. It is a reason never to treat one answer as *the* answer, and to put checks (tests, specs) between you and any single run.

**Strengths and weaknesses.** Agents are typically good at:

- boilerplate and repetitive edits;
- refactoring with tests to catch mistakes;
- writing tests for code that already has a clear purpose;
- searching and summarising a codebase;
- trying something, running it, and fixing what the output says.

and typically weaker at:

- **inventing APIs**: calling a function or option that does not exist, stated confidently;
- **overconfidence**: "done, all tests pass" when it did not run them, or ran fewer than it said;
- **silent scope creep**: changing things you did not ask about (you saw this in M03-03);
- **guessing unstated requirements** and picking one meaning without telling you (you will see this in the lab);
- **long sessions**: quality can drift as the window fills.

**What to do about it.** Match each cause to a habit:

| Cause | Habit | Where in the course |
|---|---|---|
| it only knows what is in the window | give it the *right* context, and little else | M05-04 |
| variation between runs | specify what matters; test it | M05-01, M06-01 |
| it guesses unstated requirements | write acceptance criteria | M05-01 |
| overconfident claims | run the checks yourself; read the diff | M06, M04-04 |
| long sessions | one task per session; fresh start; commit often | M03-03, M05-02 |

## Walkthrough (an example; agent output varies)

Priya gives an agent the request "Add a function `parse_amount(text)` that turns money text into cents. For example `12.50` becomes `1250`" in three fresh sessions.

- **Run 1** writes a `Decimal`-based function. It removes every comma, so `12,50` becomes 125000 cents (twelve hundred and fifty dollars). It silently picked "comma = thousands separator".
- **Run 2** is three lines using `float`. It passes the examples but rejects `1,000.50` and is not safe for money.
- **Run 3** is a regex. It treats a comma followed by two digits as a decimal comma, so `12,50` becomes 1250 cents, and it rejects `1e3`.

The prompt did not say what a comma means, so each run guessed differently, and each guess was reasonable. All three pass the clear tests. If Priya had accepted run 1 on the strength of "the tests passed", the `12,50` meaning would have shipped by accident.

Then she starts a fourth session and first pastes in a 240-line unrelated report. The agent writes a version that returns 0 for bad input instead of raising `ValueError`. That breaks a requirement that was stated (in the tests). It is not proof the report caused it (one run proves nothing; M06-08 shows how to measure), but it is exactly the kind of thing to be suspicious of.

What she did: **kept** run 1's structure, **decided** a comma at the thousands position is a separator but `12,50` is an error unless the spec says otherwise, and wrote that down. The agent can't make that decision: it is about what *users* mean.

## In your tool

Features that relate to this lesson differ between tools and change quickly. **Not checked** against current documentation for this lesson, so look for these in your own editor's docs:

| What to look for | Why it matters here |
|---|---|
| a way to start a **fresh session** / new chat | the lab needs clean sessions |
| a **context or token usage** indicator | shows the window filling up |
| a way to **clear or summarise** a long conversation | helps when a session gets long |
| the setting that shows **which files the agent read** | lets you check what was in its context |

Any agentic editor: a fresh session is "new chat" or "new conversation". If in doubt, close the tool and reopen the project.

## Common mistakes

1. **Treating one run as the answer.** It is one sample.
2. **Re-asking in the same long session** after a mistake, when a fresh session with a better prompt would do better.
3. **Pasting everything "just in case".** More context can mean less focus.
4. **Believing "done".** Agents report success they did not verify. Run the checks yourself.
5. **Leaving requirements unstated, then being surprised** by the agent's guess.
6. **Blaming the model.** Most surprises come from missing context, missing criteria or missing checks, which you control.

<details>
<summary>Optional deep dive: is the variation really "random"?</summary>

The model produces text one piece at a time, choosing among likely next pieces. Settings called *temperature* or *sampling* control how adventurous that choice is. Many agent tools do not let you set it, and even with the same settings the *context* can differ between runs, so variation remains. More about this in AI Odyssey's LLM modules, and about the loop in M19-02.
</details>

## Summary and key takeaways

- An agent is a **loop**: read, plan, act with a tool, observe, repeat.
- Its working memory is the **context window**, which is limited: long sessions and piles of unrelated text can hurt focus.
- Output **varies** between runs. Treat any single answer as one sample, and put checks between you and it.
- Strengths: boilerplate, refactors, tests, search. Weaknesses: **invented APIs, overconfidence, silent scope creep, guessing unstated requirements**.
- You can control most of this: right context, clear criteria, fresh sessions, your own checks.

## Further reading

- AI Odyssey, [M19 Agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops)): the inside, in depth
- Simon Willison, [How coding agents work](https://simonwillison.net/guides/agentic-engineering-patterns/how-coding-agents-work/) (listed in his guide; read for the practical view)
- Anthropic, [Claude Code best practices](https://code.claude.com/docs/en/best-practices) (context is the main constraint)
- Simon Willison, [First run the tests](https://simonwillison.net/guides/agentic-engineering-patterns/first-run-the-tests/)

## Navigation

Previous: [M04-02 The agentic SDLC](../02-the-agentic-sdlc/README.md) · Module: [M04](../README.md) · Next: [M04-04 The engineer's job](../04-the-engineers-job/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M04](../../study/interview/m04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

# M08-04 Understanding code you didn't write: walkthroughs, explanations and comprehension debt

| | |
|---|---|
| **Objectives** | explain "comprehension debt" and why it grows quietly; ask an agent for a linear walkthrough and for explanations at different levels; check an explanation instead of trusting it; keep comprehension up as code gets cheaper to produce |
| **Prerequisites** | [M06-07](../../m06-harnesses-loops/07-reviewing-agent-work/README.md), [M08-03](../03-quality-risks/README.md) |
| **Time** | about 90 minutes |
| **Tools** | Python 3.11+; an agent tool is optional |

## Why it matters

When code was cheap to write only by hand, the author understood it by default. Now an agent can produce a module in minutes, tests pass, review says "looks fine", and nobody on the team could explain it. The code is fine until the day it is not, and then the team must understand it under pressure. The cost of that gap is real, and it is invisible until it is due.

## Intuition

A town grows by letting a robot build houses. Each house passes inspection. Years later, a pipe bursts, and nobody has the plan of where the pipes run. The houses were never the problem; the missing map was.

### The picture

Do not merge what nobody can explain.

```mermaid
flowchart LR
  C["Agent-written code"] --> P["Predict: what does it return?"] --> R["Run it"]
  R -->|"wrong prediction"| Q["Ask, read, draw it"] --> P
  R -->|"right"| E["Explain it in two minutes"]
  E -->|"cannot"| Q
  E -->|"can"| M["Merge, with a note for the next person"]
```

## Concepts

**Comprehension debt.** The gap between the code that exists and what the people responsible for it understand. The idea comes from Addy Osmani's writing on AI-assisted development (the lesson's planning notes cite it; not re-read for this lesson). Like technical debt, it grows quietly because working code gives no signal, and it is paid back with interest when something breaks or must change.

**Asking for a walkthrough.** A **linear walkthrough** goes through the code in the order it runs, file by file or function by function, quoting the lines it refers to (Simon Willison describes this pattern in his guides on agentic engineering; not re-read for this lesson). Useful requests: "walk through this module in execution order, citing line numbers"; "explain it at three levels: one sentence, for a new teammate, line by line"; "list what you are least sure of". Ask for the data shapes first, then the main flow, then the edge cases.

**Checking an explanation.** An explanation is fluent whether or not it is right. Check it the way you would check any claim:
- **Run it**: a one-line call in the REPL or a small test often settles a claim in seconds.
- **Read the lines it cites**: do they say what it says they say?
- Be most suspicious of **specific details** and absolutes: numbers, orderings, tie rules, "always", "never", "the minimum".
- Treat a *correct* explanation of *wrong* code as a trap too: explaining is not reviewing.

**Writing it in your own words.** Pasting the agent's summary proves nothing. Writing the walkthrough yourself forces you to find the parts you cannot explain.

**Keeping comprehension up.** Explain each merged change in your own words in the pull request; ask people to explain modules they did not write (without tools) now and then; prefer small changes you can follow; keep a short "how this works" note next to code that matters; make a small change yourself before you rely on a module.

## Walkthrough (an example)

Hana inherits `settle.py`. She reads it for five minutes, writes down her guesses, then reads an agent's walkthrough with five numbered claims. She verifies three by running one-liners: "leftover cents go to the first person in the list" turns out to be false (they go to the first by name); "returns the minimum number of transfers" is false (greedy gives 4 where 3 suffice); "zero balances never appear" is true. She writes the walkthrough in her own words, then answers five questions without the agent and misses one, which she runs to learn why.

## In your tool

Nothing is tool-specific: ask whichever agent you use for a walkthrough, and verify it by running code. Some tools can answer questions about a whole repository; check what yours reads and what it may be missing (**not checked here**).

## Common mistakes

1. **"It passes the tests, so I understand it."**
2. **Pasting the agent's explanation as your own.**
3. **Verifying only the claims that sound doubtful.**
4. **Never making a small change before relying on code.**
5. **Reviewing only the diff, never the module around it.**

## Summary and key takeaways

- **Comprehension debt** grows quietly as code gets cheaper.
- Ask for a **linear walkthrough** and for **levels** of explanation.
- **Run code** to check claims; most suspicious of specifics and absolutes.
- Write your **own** walkthrough; test yourself **without the agent**.
- The student learns, not the agent: understanding is yours to keep.

## Further reading

- Addy Osmani on comprehension debt and AI-assisted engineering (look up the current article; not re-read for this lesson)
- Simon Willison's guides on agentic engineering patterns (look up the current pages; not re-read for this lesson)

## Navigation

Previous: [M08-03 Quality risks](../03-quality-risks/README.md) · Module: [M08](../README.md) · Next: [M08-05 Keeping your own skills sharp](../05-skills-sharp/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M08](../../study/interview/m08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

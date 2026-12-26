# M08-02 Cost: tokens, time and orchestration overhead

| | |
|---|---|
| **Objectives** | explain where agent cost comes from (context size, retries, parallel agents, long sessions); measure it with what your tool reports; choose cheaper patterns; count the hidden cost of your own review time and the orchestration tax |
| **Prerequisites** | [M06-06](../../m06-harnesses-loops/06-loops-and-stop-conditions/README.md), [M07-01](../../m07-orchestration/01-when-one-agent-isnt-enough/README.md), [M07-05](../../m07-orchestration/05-parallel-agents-worktrees/README.md) |
| **Time** | about 2 to 3 hours (the lab does one task three ways) |
| **Tools** | Python 3.11+, git; an agent tool |

## Why it matters

Agents make it cheap to start work and easy to forget what the work costs: in tokens, in waiting, and above all in your attention. A habit of asking "what did that really cost?" keeps the speed gain real. This lesson uses **no prices**, because they change: compare relative usage.

## Intuition

Think of a meeting where everyone must be re-told the whole history each time someone speaks. A short meeting is fine; a three-hour meeting spends most of its time on recaps. Splitting the work into short meetings with a one-page brief costs less, but writing the briefs costs something too.

### The picture

Every turn sends the whole conversation again. That is where the cost comes from.

```mermaid
flowchart LR
  T1["Turn 1: context 1"] --> T2["Turn 2: context 1 and 2"] --> T3["Turn 3: context 1, 2 and 3"] --> TN["Turn n: everything so far"]
  TN --> S["Total grows with the square of the turns"]
  S --> C["Shorter sessions, smaller files, fresh start with a hand-off note"]
```

## Concepts

**Where cost comes from.**
1. **Context size.** On every turn the model reads the whole conversation again. A session that starts with 4,000 tokens and adds 1,500 per turn reads 772,500 tokens over 30 turns, but three separate 10-turn sessions read only 322,500 (the model in `usage_model.py`, with made-up numbers). Total input grows with the **square** of the turns.
2. **Retries.** Each failed attempt adds output, error text and a longer context. The fifth attempt is dearer than the first.
3. **Parallel agents.** Each agent pays for its own context, and you pay the **orchestration tax** (briefing, merging, reviewing; M07-01).
4. **Long sessions** drift, and old output crowds out what matters (M05 context).

**Measuring.** Use what your tool reports: tokens or a usage panel, if it has one. Not every tool shows token counts; the **fallback** is attempts, wall-clock minutes and the size of the diff. Always add **your review minutes**: nobody else measures them.

**The hidden cost: your review time.** A fast agent producing a large diff can cost more in total than a slower agent producing a small one (the lab's exercise 3). Small tasks have small diffs that are cheap to review and to trust.

**Cheaper patterns.**
- **Focused context**: only the files and spec the step needs (M05).
- **Small tasks**: one step per session, then stop.
- **Stop early**: after two failed attempts with the same symptom, restart with a clearer brief or debug by hand.
- **The right model for the job**: if your tool lets you choose, a smaller one for routine steps, a stronger one for hard design and debugging.
- **Parallelism only when** pieces are independent and the task is big enough to repay the tax.

## Walkthrough (an example; numbers invented)

Hana adds a small `stats` command three ways. Her prediction: the long session costs most tokens, parallel workers finish fastest. Results: the long session needs three attempts and 32 minutes in total; focused sessions two attempts and 23; parallel workers 27 because the merge and review time ate the clock gain. She recommends focused sessions for tasks of this size, and notes that one run each is an anecdote, not a benchmark.

## In your tool

**Not checked against current documentation.** Tools differ: some show token counts or a usage panel, some show only a percentage of a plan, some show nothing. Find out what **yours** reports, and where; if it reports nothing, use the fallback (attempts, minutes, diff size). Features such as automatic context summarising or prompt caching can change the cost shape; read your tool's current docs and treat `usage_model.py` as a simplification that ignores them.

## Common mistakes

1. **Never looking at usage until a limit hits.**
2. **Counting agent time but not review time.**
3. **One endless session for everything.**
4. **Retrying the same prompt again and again.**
5. **Parallel agents for small tasks.**
6. **Treating one run as proof.**

## Summary and key takeaways

- Cost = context re-read on every turn x turns, plus retries, plus parallel overhead, plus **your review**.
- Long sessions grow **quadratically**; short focused sessions reset it.
- Measure what you can; fall back to attempts, minutes and diff size.
- Stop early, keep tasks small, parallelise only independent, big work.
- One measurement is an anecdote.

## Further reading

- [M07-01 When one agent isn't enough](../../m07-orchestration/01-when-one-agent-isnt-enough/README.md) for the orchestration tax.
- Your tool's own usage and billing documentation (look up the current page).

## Navigation

**See also:** AI Odyssey [Using hosted LLM APIs](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/15-nlp-llm/06-using-hosted-llm-apis) ([being written; read this until then](../../WHILE_YOU_WAIT.md#hosted-apis)) explains tokens and API usage if you want the inside view of what you are paying for.

Previous: [M08-01 Security](../01-security-and-prompt-injection/README.md) · Module: [M08](../README.md) · Next: [M08-03 Quality risks](../03-quality-risks/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M08](../../study/interview/m08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

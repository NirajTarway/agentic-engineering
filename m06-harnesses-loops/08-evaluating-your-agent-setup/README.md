# M06-08 Evaluating your agent setup: a small benchmark

| | |
|---|---|
| **Objectives** | explain why changes to instructions and workflow should be measured, not trusted; run two setups on the same tasks and compare them fairly; say how much one small benchmark can and cannot show |
| **Prerequisites** | [M05-03](../../m05-spec-context/03-repo-instruction-files/README.md), [M06-01](../01-tests-as-definition-of-done/README.md), [M06-06](../06-loops-and-stop-conditions/README.md) |
| **Time** | about 2 to 3 hours (it needs real agent runs) |
| **Tools** | Python 3.11+, pytest, your agentic editor |

## Why it matters

You have written instruction files, plans, skills and rules. Did they help? The usual answer is "it felt better", and feelings mislead: you remember the vivid failure and the lucky success. If you change your setup (a new rule, a different model, a new workflow) you want evidence that it **helped**, or at least did not hurt. A small benchmark of your own tasks gives you that, at the cost of a few hours.

## Intuition

A gardener who changes the fertiliser on one bed and plants the same seeds in the next bed, then compares the harvest, learns more than one who changes everything and hopes. And a gardener who compares one plant against one plant learns less than they think.

### The picture

Change one thing, run the same tasks again, compare more than one run.

```mermaid
flowchart LR
  T["Fixed tasks with checks"] --> A["Setup A, several runs"]
  T --> B["Setup B: one change, several runs"]
  A --> C["Compare: solved, time, review effort"]
  B --> C
  C --> Q{"Bigger than the noise?"}
  Q -->|yes| K["Keep the change"]
  Q -->|no| N["No claim: more tasks, or leave it"]
```

## Concepts

**A benchmark** is a fixed set of tasks, each with an automatic check, that you can run on different setups. Here: six small tasks on Tally, each with a hidden test.

**Fair comparison.**
- Change **one thing** between setups (the instruction file, the model, the workflow).
- Use the **same tasks** and the **same starting code**, in fresh copies.
- Keep the checks **hidden** from the agent.
- Record the same measures each time: did it **pass**, how many **attempts**, how many **minutes**.
- Count editing the original tests as a failure (M06-06).

**What to measure.** Pass or fail is the main thing. Attempts and time show effort. You can add others: size of the diff, files touched outside the task, whether you had to correct it.

**Noise.** Agents are not deterministic: the same setup can pass a task today and fail it tomorrow. If you run each task once, one task of six is a 17-point swing, so a difference of one or two tasks can easily be luck. To see more, repeat the runs, use more tasks, and look at *which* tasks differ and why. Read the failing runs: the transcripts are the best data.

**Overfitting.** If you tune your instructions until the six tasks pass, you have improved your setup **for those six tasks**. Keep some tasks aside (a held-out set) that you do not tune on, and check them last. The same applies to published benchmarks: they measure what they measure, not your project.

**Be honest in the write-up.** A good evaluation says what was compared, what happened, what you decided, and **how sure you are**. "Setup B looked better on one run of six tasks; I'll repeat before changing anything" is a good result.

**This is a method, not a verdict.** The benchmark is small on purpose, so you can run it. Use it to catch large effects and to make yourself write down what you believe, not to publish.

## Walkthrough (an example; agent output varies)

Tara has an `AGENTS.md` she is proud of, and suspects it matters less than she thinks. She runs the six tasks with no instruction file (label `plain`), then with it (label `rules`), in fresh workspaces. Plain: 5 of 6 passed, 2.3 attempts on average. Rules: 6 of 6, 1.5 attempts. She is tempted to declare victory.

She looks closer. The one task that differed was one where plain's agent edited an existing test file, which counts as a failure, a mistake the rule "put new tests in a new file" prevents. That is plausible and specific. But it is one task, one run. She writes: "Likely helps with test hygiene; not shown to help otherwise; repeat three times before keeping the long version of the file." That is a real, honest conclusion.

## In your tool

The benchmark is tool-neutral: you decide how the agent runs in each workspace. Tools differ in how to set the instruction file (see M05-03) and in how to start a fresh session; use the same method for both setups. **Checked on 2026-12-23:** nothing tool-specific was needed for the runner itself; instruction-file locations are covered in M05-03. Cursor was not checked.

## Common mistakes

1. **Changing several things at once.**
2. **Trusting one run.**
3. **Tuning to the benchmark** until it passes, then believing it generalises.
4. **Letting the agent see the check.**
5. **Using different tasks or starting code** for the two setups.
6. **Ignoring the transcripts**; the reason for a failure matters more than the count.
7. **Skipping the uncertainty section.**

<details>
<summary>Optional deep dive: from six tasks to something sturdier</summary>

To trust a difference you need either a large effect or many runs. Run each task several times and compare the *distribution*; use tasks from your real work; keep a held-out set; and consider blind review of the diffs (someone who does not know which setup produced which). For real decisions with money at stake, treat a small benchmark as a prompt for a bigger test, not the test itself.
</details>

## Summary and key takeaways

- Measure changes to your setup instead of trusting your feeling.
- A **benchmark** = fixed tasks + automatic hidden checks; compare setups on the same tasks, changing **one thing**.
- Record pass, attempts and time; count test edits as failures.
- Agents vary run to run: **one run proves little**.
- Keep some tasks aside; write down how sure you are.

## Further reading

- Simon Willison on agentic engineering patterns: [simonwillison.net/guides/agentic-engineering-patterns](https://simonwillison.net/guides/agentic-engineering-patterns/)
- The AI Odyssey agents lesson, for the background on how agents are built and judged: [05-llms-ai/19-agents](https://github.com/NirajTarway/ai-odyssey/tree/main/05-llms-ai/19-agents) ([being written; read this until then](../../WHILE_YOU_WAIT.md#tools-and-agent-loops))

## Navigation

Previous: [M06-07 Reviewing an agent's work](../07-reviewing-agent-work/README.md) · Module: [M06](../README.md) · Next: [M07 Orchestration](../../m07-orchestration/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M06](../../study/interview/m06.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

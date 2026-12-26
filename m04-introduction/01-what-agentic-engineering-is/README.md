# M04-01 What agentic engineering is, and when vibe coding is fine

| | |
|---|---|
| **Objectives** | define agentic engineering; compare it with vibe coding; place both on the vibe coding → agentic coding → agentic engineering spectrum; explain what changes and what does not when "writing code is cheap now"; decide per task whether to vibe or engineer |
| **Prerequisites** | [M03](../../m03-setup/README.md) (especially [M03-02](../../m03-setup/02-the-same-task-twice/README.md)) |
| **Time** | about 45 to 60 minutes |
| **Tools** | Python 3.11+ (for the lab's check script). No agent needed. |

## Why it matters

In M03-02 you did one task two ways. This lesson answers the question that follows: *should I always take the slow way?* No. Treating every task as high-stakes wastes the main benefit of agents. Treating every task as a throwaway ships bugs. The skill is telling which is which.

## Intuition

A carpenter makes a quick cardboard model of a chair to see if the shape works. The same carpenter does not build a chair for a customer out of cardboard, and does not spend a week making the model out of oak. Both are good carpentry: the **material and care match the stakes**.

### The picture

Match the care to the stakes. Any "yes" moves the task to the right.

```mermaid
flowchart LR
  Q1{"Will anyone else use it?"} -->|no| Q2{"Could a mistake cost money, data or trust, or will a decision rest on it?"}
  Q1 -->|yes| E["Agentic engineering: spec, checks, review"]
  Q2 -->|yes| E
  Q2 -->|no| V["Vibe coding is fine: throw it away after"]
  V -->|"it starts to matter"| E
```

## Concepts

**Vibe coding.** Prompting an AI, accepting what comes back, and judging by whether it seems to work, without reviewing the code. Osmani describes it as going with the vibes and not reviewing the code. It suits prototypes, personal scripts, learning and brainstorming.

**Agentic engineering.** *Agents do scoped implementation, execution and iteration; humans own architecture, specs, verification and production accountability.* IBM puts it as using engineering expertise to orchestrate and oversee AI agents through the software development process. The agent does much of the typing. You decide what to build, how you will know it works, and what ships.

| | Vibe coding | Agentic engineering |
|---|---|---|
| Starting point | an idea and a prompt | a spec, constraints and checks |
| Agent's role | writes whatever is asked | does scoped work, iterates against tests |
| Your role | prompt and accept | own the spec, review every diff, sign off |
| Best fit | prototypes, throwaways, learning | code that is maintained, audited, shipped to customers |

**The spectrum.** IBM describes a spectrum, not two boxes: **vibe coding** (the informal end: fast, prompt-driven) → **agentic coding** (more discipline: agents with defined roles and constraints) → **agentic engineering** (production-grade: system design, reliability, observability and human collaboration). They are not mutually exclusive, and teams often start at the vibe end and move along as stakes and complexity grow. This course teaches the right-hand end, and the judgment to know when you need it.

**"Writing code is cheap now."** Simon Willison's phrase for the biggest shift. Typing code costs little, so:

| What gets cheaper | What does **not** |
|---|---|
| a throwaway prototype | reviewing code |
| trying two approaches and keeping the better one | understanding what the code does |
| a first draft of tests or docs | maintaining it for years |
| exploring an unfamiliar library | being sure it is *good*: correct, tested, simple, documented |

Willison's point is that *delivering* new code is nearly free; delivering **good** code is not. The cost moved from writing to checking.

**Deciding per task.** Ask:

| Question | Points toward "vibe is fine" | Points toward "engineer it" |
|---|---|---|
| Who is hurt if it is wrong? | only me, mildly | customers, money, security, other developers |
| How long will it live? | hours; deleted soon | months or years |
| Who depends on it? | nobody | teammates, users, other projects |
| Can I see right away whether it works? | yes, I'll look at the output | no: wrong answers look right |
| Will a decision rest on it? | no | yes, even if the code is discarded |

Notice the last row: throwaway **code** can still produce an important **decision**. Then the measurement deserves care even if the code does not.

## Walkthrough (an example)

Priya has three requests on Monday morning.

**1. "Mock up three layouts for the settings page so the designer can pick one."** Shown on a call, then deleted. Nobody depends on it; she can see what it looks like. She **vibes it**: one prompt, a quick look, done in 10 minutes. She does not write a spec.

**2. "Fix the invoice rounding bug."** Real customers, real money, and wrong answers look right (an invoice that is 1 cent out does not crash). She **engineers it**: reproduces the bug in a failing test first, asks for a plan, reviews the diff, runs the whole suite. Slower, and she can say why it is right.

**3. "Compare two caching libraries; we'll choose one by Friday."** She will delete the code, so she is tempted to vibe it. But the team will decide on her numbers. She vibes the *code* (a short script), and **engineers the measurement**: same input for both, run several times, results written down with the method. The code is cheap; the conclusion is not.

Her decision each time was about stakes, not about how fast the agent is.

## In your tool

This lesson is about judgment, so there is nothing tool-specific to set up. Whichever editor you use, the same question applies *before* you open it: *vibe or engineer?* Write the answer on the first line of your prompt or notes ("Throwaway: no tests needed" or "Production code: spec first") so the next person, or you next week, can see it.

## Common mistakes

1. **Engineering everything.** A 40-minute process for a one-off rename is not discipline, it is waste.
2. **Vibing something that "starts as a prototype".** Prototypes get promoted. When it gets users, move it to the right on the spectrum (write the spec and tests *then*) or rewrite it.
3. **Judging by how easy the agent made it.** Easy to write is not easy to verify.
4. **Forgetting the decision riding on a throwaway.** Bad measurement leads to a bad choice, even if the code is deleted.
5. **Thinking "cheap code" means "free change".** More code is more to review and maintain.
6. **Treating the choice as permanent.** It is per task, and you can change it as stakes change.

<details>
<summary>Optional deep dive: why is review the bottleneck?</summary>

When one person could type 200 lines a day, review kept pace. If an agent can produce 2,000, review does not scale with it: *you* have to read, understand and be answerable for what you merge (M04-04). Many teams therefore spend the savings on better checks (tests, linters, CI: Module M06) so that most of the checking is automatic and your attention goes where judgment is needed.
</details>

## Summary and key takeaways

- **Agentic engineering:** agents do scoped implementation and iteration; **you** own the spec, the architecture, the verification and what ships.
- **Vibe coding** is fine for throwaways and learning, because the cost of being wrong is small and visible.
- There is a **spectrum**: vibe coding → agentic coding → agentic engineering. Move right as stakes grow.
- **Writing code is cheap; good code is not.** The cost moved to review, understanding and maintenance.
- Decide **per task**, from who is hurt, how long it lives, who depends on it, and whether you can see it is right.

## Further reading

Checked on **2026-12-23** (the pages were read for this lesson; they are living documents and may have changed).

- IBM Think, [What is agentic coding?](https://www.ibm.com/think/topics/agentic-coding) (the spectrum) and [What is agentic engineering?](https://www.ibm.com/think/topics/agentic-engineering)
- Addy Osmani, [Agentic Engineering](https://addyosmani.com/blog/agentic-engineering/)
- Simon Willison, [Writing code is cheap now](https://simonwillison.net/guides/agentic-engineering-patterns/code-is-cheap/) and [Anti-patterns: things to avoid](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/)

## Navigation

Previous: [M03-03 Git as your safety net](../../m03-setup/03-git-as-your-safety-net/README.md) · Module: [M04](../README.md) · Next: [M04-02 The agentic SDLC](../02-the-agentic-sdlc/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M04](../../study/interview/m04.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

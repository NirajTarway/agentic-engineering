# M08-05 Keeping your own skills sharp: avoiding skill atrophy

| | |
|---|---|
| **Objectives** | name the skills that can atrophy (debugging, reading unfamiliar code, design judgement) and why this matters most for juniors; describe the evidence from Anthropic's 2026 study; build habits (predict before you run, a no-agent kata, explain merged changes, read the agent's code, use the agent as a tutor) |
| **Prerequisites** | [M08-04](../04-understanding-code/README.md) |
| **Time** | about 60 to 90 minutes |
| **Tools** | Python 3.11+ and a debugger (`pdb` is enough) |

## Why it matters

This course teaches **you**, not the agent. An agent that does all the typing is a tool that can leave you less able to judge its work. You need debugging, reading and design skills to review what it writes, to notice when it is wrong, and to step in when it is stuck. Skills fade without practice; that is true of any skill.

## Intuition

A pilot who always flies on autopilot is fine until the autopilot fails. Airlines require manual flying practice for exactly that reason: not because autopilot is bad, but because the moment it fails is the moment the skill is needed.

### The picture

How you use the agent decides whether you learn.

```mermaid
flowchart TD
  T["Task"] --> Q{"Do you want to keep this skill?"}
  Q -->|yes| A["Try it yourself first"] --> B["Ask for an explanation, not a solution"] --> C["Compare and redo from memory"]
  Q -->|no| D["Delegate, and still review"]
```

## Concepts

**What can atrophy.** *Debugging* (forming a hypothesis, narrowing it down, reading a stack trace); *reading unfamiliar code* (M08-04); *design judgement* (choosing structure and trade-offs); and fluency with your language and libraries. It matters most for **juniors**, who are still building these skills and have less experience to fall back on, but it affects everyone.

**The evidence (one study, read with care).** Anthropic published a randomized controlled trial of software engineers, mostly junior, learning a Python library they had not used before (Trio, an async library). *Checked on 2026-12-24, from Anthropic's blog post "AI assistance coding skills" only; the arXiv paper (2601.20245, by Judy Hanwen Shen and Alex Tamkin) was not read.* The figures there:
- **52 participants**; the AI-assisted group scored lower on a follow-up quiz: the post's text gives **50% against 67%** for the hand-coding group (its chart shows about 65%) and says the AI group "scored 17% lower"; the difference was statistically significant (Cohen's d = 0.738, p = 0.01).
- The **largest gap was on debugging questions**.
- The AI group was about **two minutes faster** (roughly 23 against 25 minutes), which was **not** statistically significant (p = 0.391).
- **How people used the AI mattered.** Low scorers (under 40%): *AI delegation* (4 people, 39%), *progressive AI reliance* (4 people, 35%) and *iterative AI debugging* (4 people, 24%). High scorers (65% or more): *generation-then-comprehension* (2 people, 86%), *hybrid code-explanation* (3 people, 68%) and *conceptual inquiry* (7 people, 65%).
- **Cautions:** one task, one library, a short session; each pattern group is tiny (2 to 7 people); the quiz measured understanding soon afterwards, not long-term skill. Treat it as a strong hint, not a law. The study suggests that **how** you use an assistant matters: asking for understanding did better than handing over the thinking.

**Habits that keep skills sharp.**
1. **Predict before you run.** Write what you expect, then see. Every run becomes feedback on your mental model.
2. **A weekly no-agent kata.** A small bug or feature by hand, with only tests and a debugger (the lab).
3. **Explain each merged change in your own words**, in the pull request.
4. **Read the code the agent wrote** before you run or merge it (M08-04).
5. **Use the agent as a tutor**: ask *why*, ask for the concept, ask it to quiz you or to challenge your guess, rather than only "write it for me".

## Walkthrough (an example)

Hana notices that she has not stepped through a debugger in months. On Friday she takes a failing test, writes her prediction ("negative numbers and integer division"), steps through with `pdb`, sees `-5 // 100` give `-1` and `-5 % 100` give `95`, fixes the function, and explains it back in her own words. Only then does she ask an agent for its fix, and notes that its version also handled the sign first. Her next kata is already planned.

## In your tool

Nothing is tool-specific. Some tools offer "explain" or "learning" modes that guide rather than answer; whether yours does, and what it does, was **not checked** here.

## Common mistakes

1. **Delegating the thinking as well as the typing.**
2. **Asking the agent to debug every error** before looking yourself.
3. **Merging code you cannot explain.**
4. **Reading one study as proof.**
5. **Practising never**, because "the agent will do it".

## Summary and key takeaways

- Skills you do not use fade; the skills you need to review agents are debugging, reading and design.
- The 2026 study (one library, small groups) points to **how** you use the assistant: understanding beats delegating.
- Keep the loop yours: **predict, debug, explain, read, ask why**.
- A small weekly kata is cheap insurance.
- The student learns, not the agent.

## Further reading

- Anthropic, [AI assistance and coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills) (read on 2026-12-24 for the figures above; look at the current page for any updates)
- The arXiv preprint 2601.20245 (not read for this lesson)

## Navigation

Previous: [M08-04 Understanding code you didn't write](../04-understanding-code/README.md) · Module: [M08](../README.md) · Next: [M08-06 Teams and governance](../06-teams-and-governance/README.md)

Do the [lab](lab/README.md), then [exercises](exercises.md); check yourself with [solutions](solutions.md).

<!-- practise: made by tools/build_study.py -->
**Say it aloud:** [interview questions for M08](../../study/interview/m08.md) · **Repeat:** after a day, a week and a month ([how](../../study/README.md))
<!-- end practise -->

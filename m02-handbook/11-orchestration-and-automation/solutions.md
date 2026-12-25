# Solutions: Chapter 11, Orchestration and automation

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. A good estimate includes briefing, waiting, merge, conflict resolution and review of each result. Many people find parallel pays only for two or three genuinely independent, sizeable parts.
2. If your colleague had questions, the brief is missing an input or a done-when. A brief is a spec in miniature.
3. Approvals belong before things that are irreversible or costly: dependency additions, destructive commands, merge, release. Evidence shown should be small: the diff summary, the test results, the policy being applied.

## Self-check

1. The extra work that coordination creates: briefing, merging, reviewing, switching context. It eats the gain from parallelism.
2. So agents cannot overwrite each other's files, each branch is reviewable alone, and conflicts appear at merge time where you can see and resolve them.

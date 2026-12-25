# Solutions: M07-01

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `ORCHESTRATION.md`

````markdown
| # | Decision (single / sequential / parallel) | Why (at least 10 words) | My time alone (min) | My time with the plan (min, including briefing, merging, reviewing) |
|---|---|---|---|---|
| 1 | single | A five line typo fix in one file is quicker to ask for once than to brief, split or coordinate anything at all. | 10 | 10 |
| 2 | single | The two features are independent in separate files, but at 60 minutes each the briefing, merge and review time is larger than the saving, so one agent does both in turn. | 120 | 120 |
| 3 | sequential | Each step depends on the previous one and the whole is too big for one context, so run one session after another and pass notes between them. | 360 | 330 |
| 4 | sequential | Research comes first and decides what to build, so read and recommend in one session, then implement in a fresh session with the recommendation as input. | 150 | 140 |
| 5 | sequential | Both options change the same lines of cli.py, so running them at the same time guarantees a merge conflict; do one, merge, then the other. | 100 | 100 |

## Break-even
agents=2 break_even_minutes=131
agents=3 break_even_minutes=158

For item 2 the whole job is 120 minutes alone, a little below the 131-minute break-even for two agents: in parallel it would take about 125 minutes, so I would do more coordinating and still finish later.

## How many agents can I supervise?
For me today, about 2 at once, and only when their tasks touch different files. Each extra agent adds a brief to write, a result to review and a merge to do, and switching between them costs attention I do not get back, so past 2 or 3 my review gets shallow.

## My rule of thumb
Default to one agent. Split only when the work is too big for one context (go sequential, with notes) or when parts are independent and each is longer than the break-even; never run two agents on the same lines of code.
````

Items 2 and 4 could also be defended differently: item 2 as parallel if your briefing and review are very cheap (check with `tax.py`), item 4 as two parallel jobs if the library research is split into three. With this answer, `python check.py` shows `17/17 checks passed`.

## Exercise 1
Any honest numbers work. With the defaults (10, 15, 15 minutes) the break-even is 131 minutes for 2 agents and 158 for 3. If your review takes 5 minutes, it falls: try `python tax.py --break-even --agents 2 --review 5`.

## Exercise 2
Signs to split: too big for one context; independent parts in different files; different skills (research, implementation, review). Sign not to split: a small or tightly coupled change, or one where you cannot yet describe the pieces.

## Exercise 3
For example, `python tax.py --task-minutes 240 --agents 2` gives a parallel time below 240 with the default numbers. Another route: `--review 5 --merge 5` brings the break-even for 2 agents down a lot. The lesson: parallel pays off for large independent work, or when coordination is cheap.

## Exercise 4
Compare estimate and reality honestly; the common surprise is that review took longer than expected.

## Exercise 5
Typical log: briefing and review dominate; waiting is small; context switching makes review shallower than for a single agent. Many people find 2 to 3 the practical limit, and fewer when tasks are unfamiliar.

## Self-check
1. The extra work that coordinating agents costs you: briefing, merging, reviewing, switching context.
2. The overhead can exceed the time saved, especially for small tasks.
3. Independent files and decisions; each part long enough to repay its briefing and review.
4. The steps depend on each other, so they cannot run at the same time; splitting by session just gives each step a fresh context.
5. Every result still needs your review; agents multiply output, not your attention.

# Solutions: M06-08

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: an example `EVAL.md`

> **Where these numbers come from.** No agent was used. The `plain` label has all six reference patches applied, and the `rules` label has four of the six (tasks t1 to t4), so that the runner and the checks could be tested. The text below shows how to write the sections; your own numbers will come from real agent runs, and may well be less tidy. The scripted "attempts" (2 and 1) were typed in by me.

````markdown
## What I compared
Two setups, labelled plain and rules, on the same six tasks. The one difference: rules adds a short AGENTS.md (money is whole cents, put new tests in a new file) and plain has no instruction file at all. Everything else, including the model and the prompts, stayed the same.

## Results
plain passed 6/6 tasks with a mean of 2.0 attempts; rules passed 4/6 with a mean of 1.0 attempts. The two failures for rules were t5_totals_by_payer and t6_remove_command.

## Conclusion
I will not adopt or drop the AGENTS.md on this evidence. The instruction file seems to cut the number of attempts, but it also failed two tasks that the plain setup passed, which is the opposite of what I hoped. I will first repeat the six tasks at least three times for each setup, and read the two failing runs to see whether the file misled the agent or the failures were just chance.

## How sure am I?
Not very. This is one run per task per setup, six tasks in all, and a difference of two tasks is well within what repeating the same setup could give: agents are not deterministic, so the same setup might pass or fail a task on another day. The tasks are small and also written by me, so they may not represent real work. I changed only the instruction file, but I also did the plain runs first, and I may have got better at prompting by the second batch. I would repeat the runs several times before trusting any difference.
````

`python bench.py compare plain rules` printed, for this example:

```
task                            plain          rules
t1_negative_format       pass 2x Xm   pass 1x Xm
t2_total_command         pass 2x Xm   pass 1x Xm
t3_empty_file            pass 2x Xm   pass 1x Xm
t4_sorted_list           pass 2x Xm   pass 1x Xm
t5_totals_by_payer       pass 2x Xm   FAIL 1x Xm
t6_remove_command        pass 2x Xm   FAIL 1x Xm
plain: 6/6 passed, Xmean attempts 2.0, Xmean Xminutes 0.2
rules: 4/6 passed, Xmean attempts 1.0, Xmean Xminutes 0.2

Note: 6 tasks, one run each. A difference of one or two tasks can be noise.
```

(The minutes were a few tenths of a minute because nothing was typed by a person, so they are replaced by X here; yours will be real.) With this, `python check.py` shows `9/9 checks passed`.

## Exercise 1
Typical: one agent added the test to the existing test file (which `bench.py` counts as editing the original tests), another created a new file; or one read the whole CLI before editing and the other guessed. Describe what you saw, not what you guessed.

## Exercise 2
Agents are not deterministic, so the same setup can pass or fail on another run. The two setups may also differ in more than one way (the order you ran them in, your own growing skill, the day's model behaviour). With six tasks, one task is 17 percentage points.

## Exercise 3
Expect some variation, perhaps a task that passes in three of four runs. If the same setup varies by one or two tasks, a difference of that size between two setups is not evidence of anything.

## Exercise 4
The check must fail on the unchanged base and pass on your reference solution; run both with `bench.py start` and `finish` to prove it. A check that passes on unchanged code, or that only your solution's exact wording can satisfy, is a bad check.

## Exercise 5
For example, changed lines per run (`git diff --stat` against the base), or "touched files outside the task". Smaller, focused diffs are often a better sign than speed alone.

## Self-check
1. Otherwise you cannot say which change caused the difference.
2. One task is a big share of the total, agents vary run to run, and the tasks may not look like your real work.
3. An agent that can read the check can write code that fits the check, not the task.
4. Editing the tests to pass is the "fake done" of M06-06; it must not count as success.
5. Many more runs, the same direction each time, a plausible reason, and ideally a held-out set of tasks.

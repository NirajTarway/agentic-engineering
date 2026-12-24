# Solutions: M05-02

Your numbers will differ: results vary from run to run. Compare the reasoning.

## Reference change to `src/tally/cli.py` (applied with a small script; the idea is shown)
````python
    sub.add_parser("stats", help="count, total, average and largest")
    ...
    elif args.command == "stats":
        n = len(expenses)
        total = total_cents(expenses)
        print(f"count    {n}")
        print(f"total    {cents_to_dollars(total)}")
        print(f"average  {cents_to_dollars(total // n if n else 0)}")
        if n:
            biggest = max(expenses, key=lambda e: e.amount_cents)  # max keeps the first of equals
            print(f"largest  {cents_to_dollars(biggest.amount_cents)}  {biggest.description}")
        else:
            print("largest  none")
````

## Reference `tests/test_stats.py`
````python
from tally.cli import main


def test_stats_counts_and_total(capsys, tmp_path):
    f = tmp_path / "t.json"
    main(["--file", str(f), "add", "Asha", "Lunch", "4.00"])
    capsys.readouterr()
    main(["--file", str(f), "stats"])
    assert capsys.readouterr().out.splitlines()[:2] == ["count    1", "total    4.00"]
````

## Reference `COST.md` (an example; its numbers come from a scripted walk-through, not a real measured run)
````markdown
# Cost of three ways to do one task

## Prediction (written BEFORE you start)

I expect the long session to use the most tokens because every turn re-reads everything before it, and the focused sessions to use the fewest. I expect parallel workers to finish fastest on the clock but to cost me the most review and merge time for such a small task.

## Results

Example numbers from a scripted walk-through (not a real measured agent run), shown so you can see the shape of a good report.

| Approach | Usage | Attempts | Agent min | Review min | Total min | Source |
|---|---|---|---|---|---|---|
| long session | 610000 | 3 | 22 | 10 | 32 | measured |
| focused sessions | 240000 | 2 | 15 | 8 | 23 | measured |
| parallel workers | 280000 | 2 | 9 | 18 | 27 | estimated |

Total min = Agent min + Review min. **Attempts** = how many tries until the acceptance tests passed.

## Model check

model: long=772500 focused=322500

## What surprised me

The long session was not slower to start but it drifted: by turn 20 it was re-reading a lot of old output and it needed a third attempt. My review time was the same size as the agent time in the long session, and for the parallel workers the review and merge time was larger than the time saved on the clock. Review time was the cost I had not counted.

## Recommendation

Use focused sessions for a task this size: 23 total minutes against 32 for the long session, with fewer attempts and about 40 percent of the tokens, because each small session starts with a short context and ends with a short diff to review. Parallel workers only pay off for work that is much larger or truly independent.
````

## Exercise 1
Context size (every turn re-reads it: keep context focused); retries (stop and re-brief after two failures); parallel agents (each pays its own context: parallelise only independent work); long sessions (end them when a step is done and start fresh with a short summary); using a large model for a trivial step (use a smaller one for easy work, if your tool allows).

## Exercise 2
`python usage_model.py --turns 20` reads 20*4000 + 1500*190 = 365,000. Two 10-turn sessions read 2 * 107,500 = 215,000. A 40-turn session reads 40*4000 + 1500*780 = 1,330,000. Doubling the turns from 20 to 40 multiplies the cost by about 3.6, not 2: cost grows with the square of the turns.

## Exercise 3
Total: 6 + 25 = 31 minutes against 15 + 5 = 20. The slower, smaller diff is cheaper overall. Agent speed is only one term: review time is yours and grows with the size of what you must understand.

## Exercise 4
Signs: the same test fails for a different reason each time; the agent undoes its own earlier fix; its explanations contradict the code or each other; the session is long and the context is full of old output. Then: stop; restate the problem in a fresh session with the failing output and the spec; or debug by hand; or shrink the task.

## Exercise 5
A reasonable rule: at most three attempts or 30 agent minutes per small task; stop after two failures with the same symptom and restart in a fresh session with a written summary; sessions end when their step is done; parallel work only for independent tasks with a merge plan; going over a limit needs the task owner's note in the log; each month review the five most expensive tasks and what could have shortened them.

## Self-check
1. Every turn re-reads the whole conversation, so total input grows with the square of the turns; split work resets it.
2. Your own review (and merge) time.
3. When the pieces depend on each other, or the task is small relative to the briefing, merging and review overhead (the orchestration tax).
4. Attempts, wall-clock minutes, your review minutes, and the size of the diff.
5. Runs vary (the model is not deterministic, and tasks differ), so one sample cannot rank the approaches reliably.

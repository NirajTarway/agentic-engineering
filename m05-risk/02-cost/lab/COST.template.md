# Cost of three ways to do one task

## Prediction (written BEFORE you start)

(write here: which approach do you expect to use the fewest tokens, which the least of your own time, and why?)

## Results

Units: usage in tokens if your tool shows them, otherwise write `n/a` and rely on attempts and minutes. Minutes are wall-clock.
Source is `measured` (you timed or read it) or `estimated`. At least two rows must be measured.

| Approach | Usage | Attempts | Agent min | Review min | Total min | Source |
|---|---|---|---|---|---|---|
| long session | (write here) | (write here) | (write here) | (write here) | (write here) | (write here) |
| focused sessions | (write here) | (write here) | (write here) | (write here) | (write here) | (write here) |
| parallel workers | (write here) | (write here) | (write here) | (write here) | (write here) | (write here) |

Total min = Agent min + Review min. **Attempts** = how many tries until the acceptance tests passed.

## Model check

Run `python usage_model.py --turns 30` and `python usage_model.py --turns 10 --sessions 3`, then fill in:

model: long=(write here) focused=(write here)

## What surprised me

(write here: where did the cost actually come from? include your review time)

## Recommendation

(write here: which approach would you use next time for a task like this, and why? use your numbers)

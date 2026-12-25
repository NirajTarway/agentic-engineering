# Exercises: M06-08

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): read a single task
Pick the task where your two setups differed most. Look at the two workspaces and describe in 3 sentences what each agent did differently. **Evidence:** the description.

## Exercise 2 (easy): what could be noise?
List three reasons a difference of one task between your setups might not be real. **Evidence:** the list.

## Exercise 3 (medium): repeat a task
Run one task three more times for the **same** setup (new labels: `plain2`, `plain3`, `plain4`). How much does the result vary on its own? **Evidence:** the four results and a sentence on what this means for your comparison.

## Exercise 4 (medium): a new task
Write a seventh task: a prompt and a hidden `check.py` in `tasks/t7_.../`. Make sure the check **fails** on the starting code and **passes** on a correct solution you write yourself. **Evidence:** the folder, and the two runs.

## Exercise 5 (hard): a measure beyond pass or fail
Add one more measure to `bench.py finish` (for example lines changed, or whether the diff touched files outside the task). Compare your setups on it. **Evidence:** the change and what it showed.

## Challenge
Use the benchmark to test a real change to your own instruction file on your own project: pick six small tasks from your real work, write a check for each, and compare before and after. **Evidence:** the tasks, the results, and the decision you made.

## Self-check (5 questions)
1. Why change only one thing between setups?
2. Why can a benchmark of six tasks mislead?
3. Why must the check be hidden from the agent?
4. Why does `bench.py` count editing the original tests as a failure?
5. What would you need to see before trusting a difference between two setups?

# Two tasks, two agents, one file

Both tasks are about the `list` command in `src/tally/cli.py`. They are designed so the two branches will **conflict** when you merge them: that is the point of the lab.

## Task A (branch `feature-a`, worktree `work/proj-a`)
Add `list --sort amount`: print expenses from the biggest amount to the smallest. Without the option, the order is unchanged.

## Task B (branch `feature-b`, worktree `work/proj-b`)
Add `list --limit N`: print only the first N expenses (in the order they would normally appear). Without the option, print all.

## After the merge
`list --sort amount --limit 2` must show the **two biggest** expenses (sort first, then limit). The acceptance tests in `acceptance/` check A, B and the combination.

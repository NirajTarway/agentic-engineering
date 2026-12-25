# Solutions: M07-05

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `MERGE_LOG.md`

````markdown
## Plan
The two tasks look independent, but both change the list command in cli.py: A adds an option to its parser and a sorting step, B adds a different option and a limiting step, in the same lines. I expect a conflict in cli.py, and a possible logic problem when both options are used together.

## The conflict
cli.py conflicted in two places: the argument parser lines for list, and the loop that prints the expenses. I kept both options in the parser, and combined the two printing changes into one, sorting first and then limiting, so that sort amount with limit 2 shows the two biggest.

## Integration check
After resolving I ran pytest in work/proj and then the three acceptance files; the combined test checks that sort amount with limit 2 returns the two biggest expenses. All passed, which confirms the order of the two steps is right, not just that the merge compiled.

## Cleanup
I removed both extra worktrees with git worktree remove, and kept the feature-a and feature-b branches for now; I would delete them with git branch -d once the work is reviewed and released.
````

## Lab: the resolved `list` code in `cli.py`

```python
    lst = sub.add_parser("list", help="show all expenses")
    lst.add_argument("--sort", choices=["amount"], help="order by amount, biggest first")
    lst.add_argument("--limit", type=int, help="show only the first N")
    ...
        shown = sorted(expenses, key=lambda x: -x.amount_cents) if args.sort == "amount" else expenses
        shown = shown[: args.limit] if args.limit else shown
        for e in shown:
```

The merge history looks like this (`git log --oneline --graph`):

```
*   <hash> Merge feature-b into main, resolve cli.py: both options, sort then limit
|\  
| * <hash> B: list --limit N
* | <hash> A: list --sort amount
|/  
* <hash> base: Tally
```

With this, `python check.py` shows `19/19 checks passed`.

## Exercise 1
Each worktree is a separate folder with its own checked-out branch but shares one repository, so each agent edits its own files with no risk of overwriting the other, and commits go to different branches. In the same folder, both agents would change the same working files at once, and neither could commit cleanly. `git worktree list` shows three paths (main plus two).

## Exercise 2
(a) good: separate new files (only a registration line may clash). (b) bad: the same function, a guaranteed conflict. (c) good: unrelated files, and a documentation change is cheap to merge, though a task that small may not repay the briefing (M07-01).

## Exercise 3
`acceptance/combined_test.py` fails: with limit first, `--limit 2` takes the first two in insertion order and sorts those, so `big` and `mid` are not both present.

## Exercise 4
Git merges cleanly (different lines), but the program breaks: the call refers to a name that no longer exists. Unit tests (or the import) catch it, which is why you run tests after every merge, not only when git reports a conflict.

## Exercise 5
Rebase gives a straight line of commits and you resolve the conflict once per replayed commit; merge keeps the true shape of the work and a single resolution. Prefer rebase for tidy history of unpublished work, merge when branches are shared or you want the record of parallel work.

## Self-check
1. An extra working folder, linked to the same repository, with its own branch checked out.
2. Commits and review are separated, a bad branch can be dropped, and merges are explicit.
3. They touch different files and share no decisions, and each is long enough to repay the briefing and review.
4. A textually clean merge can still be logically wrong.
5. They keep branches checked out and clutter the repository; `git worktree remove` frees the branch and the folder.

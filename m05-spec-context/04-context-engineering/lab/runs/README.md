After each run, save the agent's change as a patch, then reset the project:

```bash
git diff --output=runs/a.patch        # b.patch for run B, c.patch for run C
git restore .                  # and delete any new files by name (git status lists them)
```

`check.py` counts the files in each patch and compares with your table.

# Lab: a Monday of maintenance

Eight updates are waiting (`updates.json`), a small repository has an instruction file that is no longer true (`sample_repo/`), and nobody has a calendar. You write a small tool for the sorting, repair the instruction file, and write the plan. The packages are invented, and nothing is installed.

## Setup

Python 3.11 or newer; nothing to install (`requirements.txt` is empty on purpose). Work in your own copy of this folder.

```bash
python check.py
```

**What you should see:** the untouched starter ends with `0/10 checks passed`. That is intended.

## Steps

1. **You:** read `updates.json` and decide for each update: merge, review, plan or wait. Write it down before any code exists.
2. **Agent (you review):** implement `upkeep.py`; the command line is given.
   - `kind_of_update(current, new)`: versions look like `1.2.3`. Return `"patch"`, `"minor"` or `"major"`. For a current version `0.y.z`, a changed `y` counts as `"major"`. Raise `ValueError` if a version has another form or the new one is not higher.
   - `decide(update)`: `update` is `{"name", "current", "new", "age_days", "tests", "security"}`. Return `(verdict, reason)`. In this order: major → `"plan"`; younger than 7 days and no security fix → `"wait"`; `tests` is not `"green"` → `"review"`; minor → `"review"`; else `"merge"`.
   - `stale_references(text, folder)`: look at everything between single backticks, split it at spaces, and take the parts that look like a path: they contain `/` or end in `.py`, `.md`, `.toml`, `.json`, `.yml` or `.sh`. Ignore parts that start with `-` or `http`. Return the sorted list of those that do not exist under `folder`.
   - `due(rows, today)`: `rows` come from the given `read_calendar`. Return the names of the tasks that are due today or late, or were never done; never-done tasks first, then the latest ones first, ties by name.
3. **You:** run `python upkeep.py updates` and compare it with your list from step 1. Where you disagree, decide who is right.
4. **You:** run `python upkeep.py stale sample_repo`. Repair `sample_repo/AGENTS.md`: for each stale reference, find out from the folder what is true today. Correct or remove the sentence; do not create the missing file.
5. **You:** copy `MAINTENANCE.template.md` to `MAINTENANCE.md` and fill it in for a project of yours (or for Tally). Then run `python upkeep.py due`.
6. **You:** `python check.py`.

   *What you should see:* every line ✔, `10/10 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ versions of another form are errors | also refuse `1.2`, `1.2.3-beta`, `v1.2.3`, the same version and a lower one |
| ✘ stale_references ... | split commands such as `python tools/x.py --all` into parts first |
| ✘ sample_repo/AGENTS.md is true again | repair the text; the check also looks whether you created the missing files |
| ✘ MAINTENANCE.md: a calendar ... | five rows with a number of days, a named role and evidence; dates as `2026-12-26` or `never` |

## Honest limits

Real version numbers have more forms (pre-releases, build data, calendar versions), and real change notes are sometimes wrong. The tool sorts the pile; it does not replace reading. The check can see that your calendar has owners, not that anybody does the work.

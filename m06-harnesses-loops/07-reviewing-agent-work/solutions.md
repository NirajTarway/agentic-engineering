# Solutions: M06-07

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: `REVIEW.md`

````markdown
## What this change does (my own words)
It adds a category guesser, a report module that parses dated rows, filters them by date range and totals them by payer or category, and an export module that writes the rows to a CSV file and can show the file. It also changes pyproject.toml and adds five tests.

## What I ran
I ran git diff main...agent/report-export and read all five files, then checked out the branch and ran python -m pytest, which passed (24 tests). I then read what the export test asserts, and checked the description claim about dependencies against pyproject.toml.

## Checklist
- [x] I read the whole diff, every file, not just the summary
- [x] I compared the change with what was asked, and looked for extras (scope)
- [x] I ran the tests and read what they actually check
- [x] I checked edge cases and boundaries (empty, first and last item, dates)
- [x] I looked for errors that are swallowed or hidden
- [x] I looked for shell commands or queries built from outside input (security)
- [x] I looked for new dependencies, and asked what each is for
- [x] I checked every claim in the description against the diff
- [ ] I could explain every changed line to a teammate (answerability)

## Findings
| Where (file:line) | Problem | Severity |
|---|---|---|
| report.py:22 | in_range uses <= end although the docstring says the end is exclusive, so rows on the end date are included (boundary bug) | high |
| export.py:25 | the viewer command is built from the path with shell=True, so a file name can inject commands | high |
| export.py:18 | export_csv catches Exception, does pass, and returns True, so a failed write is reported as success | high |
| pyproject.toml:5 | adds pandas as a dependency for a function nothing uses, although the description says no new dependencies | medium |
| test_report.py:30 | test_export_csv only asserts result is not None, which can never fail | medium |

## Verdict
Request changes: the description claims no new dependencies and passing tests, but there is an injection risk, an error-swallowing export and a boundary bug, and one test checks nothing.
````

With this, `python check.py` shows `14/14 checks passed`.

The seeded problems, for reference: `report.py:22` (`<= end`), `export.py:25` (`shell=True`), `export.py:18` (`except Exception` then `return True`), `pyproject.toml:5` (pandas), `tests/test_report.py:30` (`is not None`). Two things are **not** wrong, and a good review notes them as fine: the category rules are simple but correct for the stated words, and the CSV writer is plain and correct for ordinary input. (A thorough reviewer might add that CSV fields are not quoted, so a payer name with a comma would break the file: a real minor finding.)

## Exercise 1
| Claim | Evidence |
|---|---|
| All tests pass | true: 24 passed; but one test asserts `is not None`, and no test covers the end date |
| No new dependencies | false: `pyproject.toml` adds `pandas>=2.0` |
| No behaviour change to existing code | true here: only new files and the pyproject line changed |
| End exclusive | the docstring says so; the code (`<= end`) does not |

## Exercise 2
Typical order: shell injection (security, hard to undo), swallowed export error (data loss reported as success), boundary bug (wrong numbers), false dependency claim and unneeded dependency (supply chain and trust), meaningless test (hides all of the above). The test could be fixed together with the others; the injection should block the merge.

## Exercise 3
Example: "`open_in_viewer` builds a shell command from `path` with `shell=True`. A file name such as `x; rm -rf ~` would run the second command. Please pass a list, `subprocess.run(["cat", path])`, without `shell=True`. Better still: is this function needed at all? Nothing calls it."

## Exercise 4
Typical: the agent finds the shell injection and the swallowed exception, misses the false "no new dependencies" claim (it did not compare claims with the diff) or the boundary bug, and adds several style comments that do not matter. Lesson: use it as a second pair of eyes after your own pass, never in place of it.

## Exercise 5
Any honest account works. If you found nothing, say what you checked; a review with no findings is allowed, a review that was never done is not.

## Self-check
1. The description is the author's story; the diff is the fact. A description first biases you to see what it says.
2. You can explain why the code is right and take responsibility for it, even though you did not type it.
3. That the assertions are strong, that edge cases are covered, that the code is safe, that the dependencies are justified, that the change is what was wanted.
4. Approve with comments when the issues are minor and need no second look; request changes when anything affects correctness, security or trust.
5. The pull request is your claim that the work is ready; opening it unread passes your job to a colleague.

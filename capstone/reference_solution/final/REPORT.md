# Engineering report: import expenses from a CSV file

> **Worked example.** This report was composed for teaching, to show the shape and level of detail expected. The events and the time and usage figures are illustrative, not measurements of a real session; yours must be real.

## Summary

I added `tally import FILE.csv [--dry-run]` to Tally. It reads a CSV of payer, description and amount, checks every row, and imports all rows or none. All eight acceptance criteria in SPEC.md are covered by named tests, the four starter test files are unchanged, and the full suite and the deliverable check pass. The most important things to know: the file is validated completely before anything is saved, amounts with more than two decimals are rejected on purpose, and duplicate detection was left out as a decision, not forgotten.

## What I delegated

The agent drafted the tests for T2 and T3 from my acceptance criteria, then implemented `parse_dollars`, `read_expenses` and the `import` command one task at a time, each in a fresh short session with only SPEC.md, AGENTS.md and the files for that task. The instruction that mattered most was "write the failing test, show me the failure, then implement", and the boundary "do not edit the protected tests".

## What I did myself

I wrote the spec and its acceptance criteria, including the decisions about duplicates, decimals and the byte order mark; I wrote the task list and AGENTS.md; I reviewed every diff and ran the code by hand; I made the merge decision and wrote this report. I kept these because they decide what "right" means and who is accountable.

## Evidence it works

`python -m pytest -q` passes with the 19 starter tests unchanged and 24 new ones. Coverage by criterion: AC1 in test_ac1_valid_file_gives_expenses_in_file_order and test_ac1_import_adds_every_row_and_reports_the_count; AC2 in test_ac2_amount_formats_become_whole_cents; AC3 in test_ac3_every_bad_row_is_reported_with_its_line_number and test_ac3_one_bad_row_means_nothing_is_imported; AC4 in the missing-file and wrong-header tests; AC5 in test_ac5_blank_lines...; AC6 in test_ac6_dry_run_changes_nothing; AC7 in test_ac7_add_and_list_still_work; AC8 in test_ac8_quoted_descriptions.... By hand I ran the command on a sample file and on a file with a bad row. CI runs the same pytest command with read-only permissions.

## What went wrong

First, the agent parsed amounts with float, which would have turned 1.005 into a silently rounded value; I saw `float(` in the diff, asked for Decimal, and added a test for three decimals. Second, the first version of the command saved the good rows before reporting the bad ones, which violated AC3; I noticed it when I read the order of calls in cli.py, wrote the failing test first, and had the agent fix it. A smaller miss of my own: my first acceptance criterion said "fast", which no test could check, so I replaced it with the all-or-nothing rule.

## Cost

Illustrative figures: about 40 minutes on the spec and tasks, 35 on the harness (tests first, CI), 60 with the agent in four short sessions, and 45 on review and the pull request, so about three hours in total, of which review was about a quarter. The agent usage was four sessions and about eleven attempts across both tasks; my tool shows no token counts, so I record attempts and sessions instead.

## What I would do differently

I would write the "all or nothing" criterion earlier, because it shaped the design and I only made it explicit after the first draft. I would add a property test comparing the parser with a Decimal reference before asking the agent for any code, because the float problem is a class of bug, not a one-off. I would also ask the agent for the cause of every failure before accepting a patch, as in M06-04, instead of reading the first suggestion.

## Self-assessment

| Criterion | Max | My score | Reason |
|---|---|---|---|
| Spec quality | 20 | 17 | Testable criteria and explicit non-goals, but one early criterion was vague and the comma-decimal question stays open. |
| Task breakdown and context | 10 | 8 | Small tasks with done-when lines and a clear AGENTS.md, though T1 mixed three things. |
| Harness | 20 | 17 | Tests first, protected tests, safe CI, but no property test and no static checker. |
| Review quality | 20 | 17 | Every diff read and run, two real defects caught, but the checklist was applied after the fact on T5. |
| Evidence and traceability | 15 | 13 | Every criterion named in a test and every commit names a task, but no coverage measurement. |
| Report and reflection | 15 | 12 | Specific and honest about two problems, though the cost figures are rough. |
| **Total** | 100 | 84 | |

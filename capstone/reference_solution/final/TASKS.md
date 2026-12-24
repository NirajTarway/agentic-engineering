# Tasks

## T1: Spec, tasks and agent instructions

Done when: SPEC.md has acceptance criteria AC1 to AC8, TASKS.md and AGENTS.md exist and are committed, and I have read all three against the checklist.

## T2: Parse and validate the CSV (tests first)

Done when: tests/test_import.py covers AC1 to AC5 and AC8 and failed before the code existed; `read_expenses` in src/tally/importer.py makes them pass; the protected tests still pass.

## T3: The import command (tests first)

Done when: tests/test_import_cli.py covers AC1, AC3, AC4, AC6 and AC7 and failed first; the `import` command with `--dry-run` makes them pass; `list` and `add` behave as before.

## T4: Review and pull request

Done when: REVIEW.md has a note for every task and a ticked final review, the whole suite passes locally with the command CI runs, and PULL_REQUEST.md is written.

## T5: Engineering report

Done when: REPORT.md is complete and honest, with evidence for every acceptance criterion and a self-assessment against the rubric.

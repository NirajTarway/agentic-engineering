# Solutions: Chapter 5, Specs and acceptance criteria

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. Typical findings are 5 to 10: units, rounding, empty input, ordering, ties, error behaviour, existing data. The number matters less than the habit of listing them before anyone codes.
2. For example: "Given 10 rows, when the export runs, then the file has 11 lines (header plus rows) and every field containing a comma is wrapped in quotes." The test is: you could write a script that fails.
3. A good non-goal names the temptation: "No currency conversion in this change". It stops scope creep because a diff that touches currency now needs an explanation.

## Self-check

1. A wrong decision costs one sentence to change before work starts; after release it costs a fix, a migration and an apology.
2. That there is a concrete observation (usually a test) that could show the criterion is not met.

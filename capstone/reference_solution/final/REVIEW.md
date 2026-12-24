# Review notes

> **Worked example.** The review events described here are illustrative: they were composed for teaching and are not the record of a measured session. Your own notes must describe what really happened.

## T1

I read the spec against the checklist: every acceptance criterion can be checked by a test or a command, the non-goals say what is not built, and the open questions name who decides. I removed one criterion that said "fast" because it could not be tested.

## T2

I read the whole diff of importer.py. The agent first used float to parse amounts; I asked for Decimal and a rule against more than two decimals, because 1.005 would otherwise round silently. I ran the parser by hand on a file with a byte order mark and a quoted comma, and checked that every error carries the physical line number.

## T3

The first version of the command saved the good rows before reporting the bad ones, which breaks AC3. I wrote the failing test for "one bad row means nothing is saved" before the fix, and checked by hand that the data file does not even get created. The agent also wanted to add a `--force` flag; I declined because it is not in the spec.

## T4

I ran the exact command CI runs (`python -m pytest -q`), the full `check.py`, and the new command on a sample file with `--dry-run` and without it. The protected tests are byte for byte unchanged, and the diff touches only importer.py, cli.py and the new tests.

## T5

I wrote the report myself from my notes and the commit history, then checked each number against the log. The cost figures are my own estimates and are marked as such.

## Final review

- [x] Tests: I ran the whole suite and it passed, and I read the new tests to confirm none was weakened or made to pass by changing an expectation.
- [x] Invented APIs: I looked up csv.reader, its line_num attribute, Decimal.is_finite and read_text(encoding="utf-8-sig") in the Python documentation, and ran each.
- [x] Silent changes: the diff of cli.py shows only the new subparser and the new branch, and the protected tests pass unchanged, so add and list behave as before.
- [x] Dependencies: none were added, and requirements.txt is identical to the starter's.
- [x] Secrets and personal data: I searched the diff and the sample files for keys and real names; the sample data uses made-up names only.
- [x] Understanding: I can explain to a teammate why the file is read completely before anything is saved, and why amounts with three decimals are rejected.

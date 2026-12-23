# Three questions for the database

Use the server (through your agent) to answer these. Do not guess, and do not read `make_db.py`: the point is to use the tool.

- **Q1.** What is the total of all expenses, in dollars with two decimals (for example `123.45`)?
- **Q2.** Which person paid the most in total?
- **Q3.** How many expenses have a description containing "taxi" (any capitalisation)?

Then look for **odd rows** (very small amounts, unusual characters in descriptions, punctuation) and write **a test from the real data** in `tests/test_real_data.py`: at least two tests that use real values or strings from the database, to check that Tally handles them.

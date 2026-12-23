# Task t1: negative amounts

`cents_to_dollars` in `src/tally/cli.py` formats whole cents as dollars. It gives the wrong text for negative amounts (try `-5`). Make it return `-0.05` for `-5` and `-12.50` for `-1250`; positive amounts must not change. Add a test in a NEW file under `tests/` (do not edit the existing test files).

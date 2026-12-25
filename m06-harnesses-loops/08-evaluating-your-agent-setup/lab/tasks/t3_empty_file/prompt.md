# Task t3: an empty data file

If the data file exists but is completely empty (0 bytes), `list` crashes with a traceback. It should treat an empty file as "no expenses yet": exit 0 and print a total of `0.00`. Add a test in a NEW file under `tests/` (do not edit the existing test files).

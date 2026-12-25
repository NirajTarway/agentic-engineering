# Request from Dana (the group's treasurer)

> I need the balances in a file I can open in a spreadsheet. One row per person, two columns: `person` and `balance`.
> Balance in dollars with two decimals, **negative** if the person owes the group.
> Sort by name. Some names have commas in them ("Smith, Jo"), so please don't break on those.
> Please don't change how balances are worked out. I only want them exported.

Tally already calculates balances (`src/tally/balances.py`). The feature is the export: a function that writes a balances dictionary to a CSV file.

The team's tests for it are in `tests/test_export.py`. They fail now because `src/tally/export.py` does not exist. Making them pass is *part* of the job. They are not the whole job.

# The feature: spending by category

Three steps. Each depends on the one before, and **each will be done in a separate, fresh agent session** that remembers nothing. The acceptance tests are in `acceptance/`.

## S1: categories (`src/tally/categories.py`)
`categorize(description: str) -> str`, matching on lower-cased text:
- contains `pizza`, `lunch`, `dinner` or `coffee` -> `food`
- contains `taxi`, `bus`, `train` or `flight` -> `travel`
- anything else -> **the label you choose and record as decision D1 in `PLAN.md`** (one lower-case word)

## S2: filter the list (`src/tally/cli.py`)
`list --category NAME` shows only the expenses whose category is NAME, and its `total` line is the total of the shown ones. Without the option, `list` is unchanged.

## S3: totals by category
`category_totals(expenses) -> dict[str, int]` in `categories.py` (cents per category), and a new CLI command `categories` that prints one line per category present, `<name>: <dollars>`, largest amount first, ties by name.

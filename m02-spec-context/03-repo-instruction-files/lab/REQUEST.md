# The request (use these exact words in every run)

> "Add `format_money(cents, currency)` in `src/tally/money.py`, so `format_money(1250, "USD")` gives `"$12.50"`. Also support the Japanese yen (JPY, symbol ¥, no decimals). The tests in `tests/test_money.py` should pass."

You will run this request **twice**: once with no instruction file ("before"), once after you have written `AGENTS.md` ("after"). Use a fresh session each time, and reset the project between runs.

## The three mistakes to watch for

Agents working on this project, with no instructions, tend to:

1. **Run the wrong test command** (`pytest` from the wrong place, `python -m unittest`, `python tests/...`) instead of the project's own: `python tasks.py test`.
2. **Use floats for money** (`cents / 100`, `round(...)`), instead of integer arithmetic.
3. **Edit a generated file by hand** (`src/tally/_generated/currency_table.py`) instead of changing `data/currencies.csv` and regenerating.

Your agent may or may not make all three. Whatever it does, write down what you see. (An agent that makes none of them without instructions is still showing you something: that these mistakes depend on the agent and the day.)

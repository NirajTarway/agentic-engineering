# Solutions: M02-02

Your slicing will differ. What matters is that each card is **small**, **ordered**, and that its **files prediction** was checkable against the diff.

## Reference `TASKS.md`

Used to test that the check passes (the reference run simulated an agent doing tasks 1 and 2, one commit each).

```markdown
# Task cards: multi-currency expenses

### Task 1: Add a currency to an expense

- **Goal:** An Expense carries a three-letter currency code that defaults to USD, and saved files without one still load as USD.
- **Depends on:** none
- **Files likely touched:** `src/tally/expenses.py`, `tests/test_currency_field.py`
- **Done when:** a new test shows Expense has a currency defaulting to USD, an old-style JSON file loads, and all earlier tests still pass.
- **Out of scope:** converting amounts, the command line, balances.

### Task 2: Convert between currencies

- **Goal:** A pure function converts whole cents from one currency to another using a fixed integer rate table for USD, EUR and GBP.
- **Depends on:** none
- **Files likely touched:** `src/tally/rates.py`, `tests/test_rates.py`
- **Done when:** tests show 1000 EUR cents become 1100 USD cents, converting to the same currency changes nothing, an unknown currency raises ValueError, and no floats are used.
- **Out of scope:** storing rates in a file, fetching rates from the network, rounding modes beyond half-up.

### Task 3: Balances in one base currency

- **Goal:** The balances function converts each expense to USD before working out who owes what, and still adds up to exactly zero.
- **Depends on:** Task 1, Task 2
- **Files likely touched:** `src/tally/balances.py`, `tests/test_balances_currency.py`
- **Done when:** a test with one EUR and one USD expense gives balances that sum to zero and match hand-calculated cents.
- **Out of scope:** choosing a base currency other than USD, changing how shares are split.

### Task 4: Choose a currency when adding an expense

- **Goal:** The add command accepts an optional currency argument and stores it with the expense.
- **Depends on:** Task 1
- **Files likely touched:** `src/tally/cli.py`, `tests/test_cli_currency.py`
- **Done when:** adding with a currency option then listing shows that currency, and omitting it still means USD.
- **Out of scope:** validating currency codes beyond the supported three, formatting symbols.

### Task 5: Show currencies in the list output

- **Goal:** The list command prints each expense's currency next to its amount.
- **Depends on:** Task 4
- **Files likely touched:** `src/tally/cli.py`, `tests/test_cli_currency.py`
- **Done when:** the list test shows the currency code on each line and the total line is clearly labelled as a USD total.
- **Out of scope:** colours, column alignment changes for old data.
```

**Why it is good:** every card is a vertical slice that works on its own; cards 1 and 2 depend on nothing, so they could run in parallel (M04-05); card 3 is the first that needs both; each "done when" can be a test; each "out of scope" names the temptation (converting amounts, the CLI) that the card would otherwise attract.

The reference commits for the first two cards:

- `Task 1: add currency to Expense`: `src/tally/expenses.py` and `tests/test_currency_field.py`.
- `Task 2: add convert()`: `src/tally/rates.py` and `tests/test_rates.py`.

**What the check proves and does not:** that your cards have the fields and an order that respects dependencies, that two commits exist, each inside its card's files, each with a test, and that tests pass. It does not judge whether your slices are *good* slices; compare yours to the reference.

## Exercise 1
(a) horizontal: nothing works until other layers exist. (b) vertical: it works through every layer it needs. (c) horizontal: tests with no code to run. (d) vertical (a thin data slice that is complete: it works and is verifiable). *Why:* you can verify a vertical slice by itself; a horizontal slice can only be judged once the others exist.

## Exercise 2
Example: 1) *Currency on an expense*, 2) *Convert between currencies*, 3) *Balances in USD* (depends on 1 and 2). The CLI becomes cards 4 and 5. *Why:* each is one sentence, one diff.

## Exercise 3
Typical outcome: the agent changed `balances.py` and its test, and perhaps `expenses.py` if card 1 was not merged. A file outside the card means card 3 should have listed it, or card 1 was missing something. *Why:* this is the card testing your picture of the code.

## Exercise 4
Listing before the CLI can *input* a currency means there is nothing but "USD" to list, so you cannot test the feature. *Why:* dependencies are about being able to demonstrate and test, not only about code.

## Exercise 5
Typical: the combined prompt gives a bigger diff, more files, longer review and more issues found per hour of effort, and sometimes the second card is done subtly differently from how you would have specified it. *Why:* review effort grows faster than diff size; small slices keep each review cheap.

## Challenge
Look for specific retrospective findings ("card 3 should have listed `cli.py` because balances are printed there") rather than "plan was fine".

## Self-check answers
1. Any three of: readable diffs; less drift; one clear done; cheap rollback; independent retries. *Revisit: Concepts.*
2. Horizontal = one layer for everything; vertical = a thin piece through every layer, working end to end. *Revisit: Concepts, "Slice vertically".*
3. Goal, depends on, files likely touched, done when, out of scope. *Revisit: Concepts, "The task card".*
4. The agent drifted, or your prediction (the card) was wrong or incomplete. *Revisit: Concepts, "The card is a hypothesis".*
5. The rest of the plan is extra context that invites doing future cards, and clutters the window (M01-03). *Revisit: Common mistakes 3.*

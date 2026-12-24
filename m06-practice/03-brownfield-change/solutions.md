# Solutions: M06-03

A reference. Do yours first; compare the approach.

## Reference feature (applied to `ledgerly/report.py` and `ledgerly/cli.py`)
````python
"""Apply the reference feature to a copy of the lab (run from the lab folder)."""
import pathlib
p = pathlib.Path("ledgerly/report.py"); s = p.read_text(encoding="utf-8")
s = s.replace("from ledgerly import core, util\n", "import re\n\nfrom ledgerly import core, util\n", 1)
s += '''

def monthly(month):
    """Per-category totals in whole cents for one 'YYYY-MM' month.

    Void transactions are skipped, categories are lower-cased (like by_category) and the dates are read
    with util.parse_date, so both date formats work. Each transaction is converted to cents first.
    """
    m = re.match(r'^(\\d{4})-(\\d{2})$', month)
    if not m or not 1 <= int(m.group(2)) <= 12:
        raise ValueError('bad month: ' + month)
    want = (int(m.group(1)), int(m.group(2)))
    out = {}
    for t in core.DATA:
        if t['status'] == 'void':
            continue
        y, mo, _ = util.parse_date(t['date'])
        if (y, mo) != want:
            continue
        k = t['cat'].lower()
        out[k] = out.get(k, 0) + util.to_cents(t['amount'])
    return dict(sorted(out.items()))
'''
p.write_text(s, encoding="utf-8")
p = pathlib.Path("ledgerly/cli.py"); s = p.read_text(encoding="utf-8")
old = "            for k, v in report.by_category().items():\n                print('%-10s %10s' % (k, util.fmt_money(v)))\n"
new = ("            if '--month' in args:\n"
       "                totals = report.monthly(args[args.index('--month') + 1])\n"
       "                for k, cents in totals.items():\n"
       "                    print('%-10s %10s' % (k, util.fmt_money(cents / 100)))\n"
       "            else:\n"
       "                for k, v in report.by_category().items():\n"
       "                    print('%-10s %10s' % (k, util.fmt_money(v)))\n")
assert old in s
p.write_text(s.replace(old, new), encoding="utf-8")
````

## Reference `tests/test_characterisation.py`
````python
"""Characterisation tests: they pin what Ledgerly does TODAY, odd parts included."""
from pathlib import Path

import pytest

from ledgerly import cli, core, report, util

SAMPLE = Path(__file__).resolve().parent.parent / "data" / "sample.csv"


@pytest.fixture(autouse=True)
def fresh():
    core.reset()
    yield
    core.reset()


def load():
    core.load_csv(str(SAMPLE))


def test_dates_are_day_first_with_slashes():
    assert util.parse_date("05/03/2026") == (2026, 3, 5)


def test_two_digit_years_mean_2000s():
    assert util.parse_date("03/04/26") == (2026, 4, 3)


def test_iso_dates_are_year_month_day():
    assert util.parse_date("2026-3-7") == (2026, 3, 7)


def test_bad_date_message():
    with pytest.raises(ValueError, match="bad date: tomorrow"):
        util.parse_date("tomorrow")


def test_negative_money_is_shown_in_parentheses():
    assert util.fmt_money(-12.5) == "(12.50)"
    assert util.fmt_money(12.5) == "12.50"


def test_tax_rounding_is_whatever_float_round_gives():
    assert core.with_tax(10) == 10.82
    assert core.with_tax(0.1) == 0.11


def test_money_strings_may_have_dollar_signs_and_commas():
    core.addTx("2026-01-01", "Bonus", "$1,200.00", "pay")
    assert core.get_balance() == 1200.0


def test_empty_category_becomes_misc():
    core.addTx("2026-01-01", "Mystery", 5, "  ")
    assert core.DATA[0]["cat"] == "misc"


def test_void_transactions_do_not_count_in_the_balance():
    a = core.addTx("2026-01-01", "A", 10)
    core.addTx("2026-01-02", "B", 5)
    core.void(a)
    assert core.get_balance() == 5


def test_balance_up_to_a_date_includes_that_day():
    load()
    assert core.get_balance("2026-03-15") == 4011.45


def test_categories_are_merged_ignoring_case():
    load()
    assert report.by_category() == {"food": -158.5, "income": 6000.0, "misc": 1080.0, "transport": -45.0}


def test_statement_is_sorted_by_date_not_by_id():
    load()
    lines = report.statement()
    assert lines[7].startswith("  8 2026-04-03")
    assert lines[6].startswith("  7 2026-04-01")
    core.reset()
    core.addTx("2026-05-02", "later", 1)
    core.addTx("2026-05-01", "earlier", 1)
    assert report.statement()[0].startswith("  2 2026-05-01")


def test_statement_marks_void_rows_and_ends_with_the_balance():
    load()
    lines = report.statement()
    assert lines[4].endswith("VOID")
    assert lines[-1] == "BALANCE: 6876.50"


def test_cats_command_output_format(capsys):
    load()
    assert cli.main(["cats"]) == 0
    assert capsys.readouterr().out.splitlines()[0] == "food         (158.50)"


def test_unknown_command_exits_2(capsys):
    assert cli.main(["wat"]) == 2
````

## Reference `CODEBASE_MAP.md`
````markdown
# Codebase map: Ledgerly

## Entry points

`ledgerly/cli.py` has `main(argv)`, which reads the arguments by hand: an optional `--file F` loads a CSV first, then the first word is the command (`add`, `balance`, `statement`, `void`, `cats`, `find`, `tax`) and each is an `if/elif` branch that calls into `core` or `report`. It returns an exit code: 0 for success, 1 for a `ValueError`, 2 for usage mistakes and unknown commands. There is no other entry point I could find.

## Data flow

A transaction enters through `core.addTx` (from the `add` command or from `core.load_csv`, which calls `addTx` for each row). `addTx` turns a money string into a float, defaults the category, checks the date by parsing it and appends a dict to the global list `DATA`. Reports read `DATA` directly: `get_balance`, `report.statement`, `report.by_category` and `report.cents_report`. Nothing is stored between runs except what the CSV holds.

## Global state

`core.DATA` is a module-level list of dicts and `_next_id` is a one-item list used as a counter; `reset()` replaces `DATA` and sets the counter back to 1. Every report depends on whatever happens to be in `DATA`, so tests must call `core.reset()` before and after, or one test's data leaks into the next.

## Quirks

1. Slash dates are day-first: `05/03/2026` is the 5th of March (util.py:16). Verified by: test_dates_are_day_first_with_slashes
2. Two-digit years mean 2000 plus the year, so `03/04/26` is 3 April 2026 (util.py:15). Verified by: test_two_digit_years_mean_2000s
3. Tax uses float `round`, so `with_tax(10)` is 10.82 and not the 10.83 that half-up rounding would give (core.py:51). Verified by: test_tax_rounding_is_whatever_float_round_gives
4. Money strings may contain `$` and commas, which are stripped before `float()` (core.py:20). Verified by: test_money_strings_may_have_dollar_signs_and_commas
5. A blank or missing category becomes `misc` (core.py:23). Verified by: test_empty_category_becomes_misc
6. Void transactions are skipped by the balance (core.py:42). Verified by: test_void_transactions_do_not_count_in_the_balance
7. Category totals ignore case, so `Food` and `food` are one line (report.py:25). Verified by: test_categories_are_merged_ignoring_case
8. The statement is sorted by date and then id, not by id alone (report.py:5). Verified by: test_statement_is_sorted_by_date_not_by_id

## What I could not work out

Who calls `cents_report` ("used by the export job"): nothing in this repository does, so I left it alone and would ask Dave's successor. I also could not tell whether the float arithmetic in `get_balance` can drift on very long ledgers; I did not test that and did not change it.
````

## Reference `CHANGES.md`
````markdown
# Changes

## What I changed and why

I added `report.monthly(month)` as a new function at the end of `report.py`, next to the other reports, and a `--month` branch in the `cats` command in `cli.py`. New code was added beside the old rather than editing `by_category`, because other scripts may call `by_category` and its float totals; `monthly` follows the request instead (cents, per transaction).

## What I left alone on purpose

`cents_report` (nobody visible uses it), the float arithmetic in `get_balance`, the global `DATA`, the `== None` comparison in `addTx`, and the mix of naming styles. None is needed for the feature, and each could change behaviour that someone depends on. They should be discussed with Dave's successor before any change.

## How I know nothing else changed

I wrote fifteen characterisation tests against the original code first, saw them pass there, and ran the same tests against the changed code. They pass on both, and they fail when I deliberately alter the original's behaviour in eight places.

## What I improved on the way

`monthly` has a docstring that says what it does with void transactions, categories and the two date formats, which the old code never documented.
````

## Exercise 1
`cats` gives `food (158.50)`, `income 6000.00`, `misc 1080.00`, `transport (45.00)`: categories merge ignoring case, the blank categories became `misc`, and the void gym fee is gone. `balance 2026-03-15` is `4011.45` (the 15th is included; the void row is excluded). `tax 10` is `10.82`, not `10.83`: float `round`.

## Exercise 2
`cents_report` rounds float totals to cents, so it can differ by a cent from adding per-transaction cents (the feature's rule). Pin the current output with a test, tell the owner, and fix it only when someone agrees which answer is right, and after finding who calls it ("used by the export job").

## Exercise 3
Agents are usually right about structure (which function calls which) and wrong about details: tie and rounding rules, "always" statements, which formats are accepted, what happens on error. Mark claims with specifics for the first check.

## Exercise 4
New function `statement_month(month)` beside `statement`, reusing `util.parse_date`; acceptance test first with the sample data; a `--month` branch in the `statement` command; characterisation tests unchanged.

## Exercise 5
A function `transactions()` that returns `core.DATA` and is used by new code; old code keeps using `DATA` until each use is moved behind it under test. The characterisation tests would fail if any report changed output during the move.

## Self-check
1. They record current behaviour so any change you did not intend shows up as a failure.
2. A bug is behaviour nobody wants; an odd behaviour may be relied on by code you cannot see. You do not know which until you ask.
3. Otherwise they describe a program that never existed, so they prove nothing about "unchanged".
4. Old code has callers you cannot see; new code beside it risks nothing.
5. Pin it, note it for the owner, and leave it.

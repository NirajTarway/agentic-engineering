# Feature request (from Dave, who wrote Ledgerly in 2019 and has left the company)

> "Could you add a monthly category report? I want to see where one month's money went. Don't break anything; some of this is used by scripts I can't see."

## What is wanted

1. **`report.monthly(month)`**: `month` is a string `YYYY-MM` (exactly four digits, a dash, two digits, month 01 to 12). It returns a `dict` of **lower-case category -> total in whole cents (int)** for the transactions **dated in that month**, **sorted by category**.
   - Void transactions do not count.
   - The date comes from the transaction as Ledgerly already understands dates (both formats).
   - Each transaction is converted to cents **first** (`util.to_cents`), then added, so that totals are exact.
   - A month with no transactions gives `{}`.
   - A bad month (`"March"`, `"2026-3"`, `"2026-13"`) raises `ValueError("bad month: <the text>")`.
2. **`cats --month YYYY-MM`** on the command line: the same lines as `cats` today (`'%-10s %10s'`, money formatted as Ledgerly formats money elsewhere) but for that month, from the totals of `report.monthly`. A bad month prints `error: bad month: <text>` and exits 1. `cats` **without** `--month` must behave exactly as it does today.

## What must not change

Everything else. "Exactly as it does today" includes the odd parts. If you are not sure whether something is odd or a bug, **pin it with a test and leave it alone**; ask Dave's successor before fixing it.

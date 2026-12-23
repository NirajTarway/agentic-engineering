# Plan (example agent output, for review)

**Goal.** Make `balances()` simpler and faster without changing results.

**Findings.**
1. `balances()` calls `split_by_shares` once per expense with a freshly built `{p: 1 for p in people}` dictionary. That dictionary is the same for every expense.
2. `total_owed()` is a one-liner and does not need to change.
3. `legacy_net()` in `balances.py` has no callers anywhere in the repository and no tests, so it is dead code.

**Steps.**
1. Build the equal-shares dictionary once, outside the loop.
2. Replace the `split_by_shares` call with direct arithmetic: `share = amount_cents / len(people)`, rounded to the nearest cent, to avoid the function call overhead.
3. Delete `legacy_net()` and remove it from `__all__`, since it is unused.
4. Add a small benchmark script under `scripts/` and a new dependency, `numpy`, for the vectorised version.
5. Run the tests.

**Assumptions.**
- Rounding each share with `round()` gives the same totals as before.
- Nothing outside this repository imports from `tally.balances`.

**Questions.** None.

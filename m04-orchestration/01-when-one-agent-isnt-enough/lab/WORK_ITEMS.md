# Five work items for Tally

For each, decide: **single** (one agent, one session), **sequential** (several sessions of an agent, one after another, passing notes) or **parallel** (several agents at the same time, in separate branches).

1. **Typo.** The `list` command prints `total` in lower case where the spec says `Total`. One file, about 5 lines, one test to update.
2. **Two separate features.** Add `export` (writes expenses to CSV) and `import` (reads a CSV). Each goes in its own new file with its own tests; they share no code; each would take about 60 minutes alone. Only a one-line registration in `cli.py` is shared.
3. **A big refactor.** Change money handling from plain `int` cents to a small `Money` class everywhere: 15 files across `expenses`, `shares`, `balances` and `cli`, plus all tests. Each step depends on the previous one. About 6 hours alone, far more than one agent's working context.
4. **Research, then build.** First find out how three Python libraries parse and round money amounts and recommend one (reading and comparing documentation); then implement the parser in Tally using the recommendation.
5. **Two features, one hot spot.** Add `--currency` and `--round` options. Both change the same 30 lines of the argument parsing and `main()` in `cli.py`, and both change how amounts are printed.

# Solutions: Chapter 6, Task decomposition and planning

Open-ended answers vary; these say what a good answer contains.

## Exercises

1. A good set orders by dependency, makes each card end in a working state and says what is not included. The card that could ship alone is the first vertical slice.
2. Typical checkable claims: "function X is unused", "this file is the only place that does Y", "the library supports Z". A claim that turns out false is the best argument for reviewing plans.
3. Examples: no new dependencies without asking; public function signatures must not change; do not edit files outside `src/` and `tests/`. Constraints are cheap to state and expensive to discover missing.

## Self-check

1. A change that works end to end by itself (a small piece of every layer), so it can be tested and merged alone.
2. Because the plan contains assumptions that look reasonable but may be wrong, and a wrong assumption costs more after the edit than before it.

# The task: refactor `balances()`

> "`balances()` in `src/tally/balances.py` is slow for big groups, because it builds a new shares dictionary for every expense. Make it simpler and faster. **Results must not change.**"

The behaviour is pinned down by `tests/test_balances_behaviour.py` and `tests/test_balances.py`. Both must stay green, and you may not edit them.

## Your job is the plan

You will ask your agent for a plan **before** it edits anything. Then you review the plan, find what is wrong in it, correct it in `PLAN.md`, and only then let it implement.

You get two plans to review: your own agent's, and `PLAN_FROM_AGENT.md`, a sample plan of the kind agents write (written for this lab; **an example, not a real run**). Real plans vary. Do not assume yours has the same flaws; read it critically.

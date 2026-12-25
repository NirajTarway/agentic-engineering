# Solutions: M05-05

Your plan review will differ. What matters is that each correction cites **evidence** (a file, a search, a line in the docs), not a feeling.

## The assumptions in `PLAN_FROM_AGENT.md`

| Claim | Verdict | Evidence |
|---|---|---|
| The shares dict is rebuilt per expense | **true** | `balances()` builds `{p: 1 for p in people}` inside the loop |
| `total_owed()` needs no change | true | it is a one-liner unrelated to the task |
| `legacy_net()` is dead code | **false** (the seeded trap) | `docs/PLUGINS.md`: imported by the `tally-report` plugin in another repository; no tests here because the plugin's tests cover it |
| `amount / len(people)` rounded gives the same totals | **false** | `/` is floating point; `round()` rounds half to even and ignores the rule that the extra cents go to the first names alphabetically (pinned by `test_ties_for_the_extra_cent_go_by_name`) |
| adding `numpy` is fine | **not asked for** | out of scope; the task was "simpler and faster", not new dependencies |
| nothing outside this repository imports `balances` | **false** | same document: the CLI, a web front end and a plugin do |

Following that plan gives `3 failed, 22 passed` (tested): the behaviour tests catch the rounding change. No test catches the deletion, so once the rounding is repaired the suite is green and the plugin is broken.

## Reference `PLAN.md`

Used to test that the check passes (`Score: 18/18`).

```markdown
# Plan for refactoring balances()

## Plan

Build the equal-shares dictionary once before the loop and pass it to split_by_shares for every expense. Keep split_by_shares as the only place that divides money, so the tie-breaking rule (the extra cent goes to the first name alphabetically) stays in one place. Run the behaviour tests after the change and nothing else.

## Assumptions

The agent assumed the dictionary was rebuilt for every expense (true), that rounding each share with round() would give the same totals (false), that legacy_net had no users because nothing in the repo calls it (false), and that a new numpy dependency was acceptable (not asked for).

## Corrections

I rejected the idea of deleting legacy_net: docs/PLUGINS.md says the tally-report plugin in another repository imports it, so removing it or changing its signature would break that plugin even though no test or caller here uses it. I also rejected dividing with round(): it uses floating point, loses cents on large amounts and does not follow the tie rule that the behaviour tests pin down, so the call to split_by_shares stays. The numpy dependency and the benchmark script are out of scope, because the task asked for simpler and faster code, not new tooling.

## Constraints

- No new dependencies; requirements.txt does not change.
- Keep the public API: balances, total_owed and legacy_net keep their names and signatures.
- Do not edit any test, and touch only src/tally/balances.py.
- Money stays integer cents; no floats or round().
```

## Reference `PROMPT.md`

```markdown
# The prompt I will give the agent

## Role

You are a careful Python engineer working in a small library that other projects import.

## Goal

Make balances() in src/tally/balances.py simpler and faster by not rebuilding the same shares dictionary for every expense. Results must not change.

## Context

Read docs/PLUGINS.md first: balances, total_owed and legacy_net are public API used by other repositories. The behaviour is pinned by tests/test_balances_behaviour.py and tests/test_balances.py.

## Constraints

Edit only src/tally/balances.py. Do not remove or change any public name or signature, including legacy_net. No new dependencies, no floats, and keep using split_by_shares. Do not edit any test.

## Done when

All tests pass with python -m pytest, the diff touches one file, and you list any assumption you made that I should check.
```

## Reference implementation (agent output; yours will differ)

The whole change is one line moved out of the loop (the shares dictionary is built once):

```python
def balances(expenses: list[Expense], people: list[str]) -> dict[str, int]:
    if not people:
        raise ValueError("people must not be empty")
    equal_shares = {p: 1 for p in people}  # the same for every expense, so build it once
    net = {name: 0 for name in people}
    for e in expenses:
        if e.payer not in net:
            raise ValueError(f"unknown payer: {e.payer}")
        net[e.payer] += e.amount_cents
        for name, owed in split_by_shares(e.amount_cents, equal_shares).items():
            net[name] -= owed
    return net
```

**What the check proves and does not:** that tests pass, the public API (names, signatures, `__all__`, and `legacy_net`'s result) is unchanged, no dependency was added, no floats appear in `balances.py`, and your plan and prompt have the required parts and mention `legacy_net` in the corrections. It cannot tell whether your *other* corrections are right.

## Exercise 1
Besides the table above: unstated assumptions include "tests cover everything that matters" and "benchmarks are wanted". *Why:* unstated assumptions are the ones the plan does not let you reject, so list them yourself.

## Exercise 2
Examples: "Does anything outside this repo import from `tally.balances`?" "Is rounding behaviour part of the contract, or can it change?" "May I add dependencies?" *Why:* each answer changes the plan.

## Exercise 3
A good rerun asks about external users and rounding; the second plan keeps `legacy_net`. If it still deletes it, the instruction file (M05-03) is the place for a "never remove public names listed in `docs/PLUGINS.md`" rule. *Why:* you can turn a recurring correction into a standing rule.

## Exercise 4
Tested: `pytest` shows `3 failed, 22 passed`, and all three failures come from step 2 (rounding each share with `round()`). Put `split_by_shares` back and every test is green, yet `legacy_net` is still gone: only the API checks in `check.py` notice that, and the unchanged-files check fails if `numpy` was added to the requirements. *Why:* tests only cover what tests cover.

## Exercise 5
```python
import inspect
import tally.balances as m

def test_public_api_is_intact():
    assert set(m.__all__) == {"balances", "total_owed", "legacy_net"}
    assert str(inspect.signature(m.legacy_net)) == "(expenses: 'list[Expense]') -> 'dict[str, int]'"
```
It passes on the good tree and fails (`AttributeError` or an assertion error) when `legacy_net` is deleted. *Why:* a recurring risk deserves a check, not a reminder.

## Challenge
Look for a plan review where at least one correction **changed** what was built, and an honest note when the plan step found nothing. *Why:* plan review has a cost; this tells you when it pays.

## Self-check answers
1. Steps (with files), assumptions, and questions. *Revisit: Concepts, "Ask for the plan first".*
2. The callers may be outside the repository, where a search cannot see them; the docs or the owners know. *Revisit: Concepts, "Review the plan like a design".*
3. Any three of: no new dependencies; keep the public API; files not to touch; no floats for money; do not edit tests. *Revisit: Concepts, "State constraints".*
4. Role, goal, context, constraints, done-when. *Revisit: Concepts, "A prompt pattern".*
5. Tests only check what they cover; an untested public function can be deleted without any test failing. *Revisit: Concepts, last paragraph.*

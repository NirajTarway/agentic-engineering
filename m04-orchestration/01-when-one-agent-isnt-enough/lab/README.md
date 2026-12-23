# Lab: decide how to split five jobs, and price the plan

No agent is needed for this lab: the skill is the decision. You will choose single, sequential or parallel for five work items, estimate the time honestly, and use a small calculator to see when parallel agents actually pay off.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
python check.py
```

**What you should see:** `pytest` shows `19 passed`, and `check.py` ends with `1/16 checks passed`.

## Steps

1. **You:** read `WORK_ITEMS.md`. For each item, ask: is it too big for one context? Are the parts independent (different files, no shared decisions)? Do they need different skills (research versus coding)?
2. **You:** run the calculator: `python tax.py --task-minutes 120 --agents 3`. Read `tax.py`: it is twelve lines of arithmetic. Then try other numbers, including your own briefing, merge and review times (`--brief 5 --merge 10 --review 10`).
3. **You:** copy `ORCHESTRATION.template.md` to `ORCHESTRATION.md`. For each item write the decision (start the cell with exactly `single`, `sequential` or `parallel`), the reason, your time alone, and your time with the plan **including** briefing, merging and reviewing.
4. **You:** run `python tax.py --break-even --agents 2` and again with `--agents 3`. Copy both output lines into the Break-even section and say what they mean for item 2.
5. **You:** write how many agents **you** can supervise today, and a rule of thumb for next time.
6. **You:** `python check.py`.
   *What you should see:* every line ✔, `17/17 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ All five items have a decision | the first word of each Decision cell must be single, sequential or parallel |
| ✘ Item N: the decision is defensible | items 1, 3 and 5 have clear answers (a typo; dependent steps too big for one context; two changes to the same lines) |
| ✘ Item N: the reason addresses the real issue | re-read the item and say what is special about it |
| ✘ No parallel plan claims more than a halving | splitting never gives a free ride: briefing, merging and review take time |
| ✘ Break-even lines are copied correctly | copy the exact output of `tax.py --break-even` for 2 and for 3 agents (with the default numbers) |
| ✘ Supervision / rule of thumb | give a number and a reason; write at least the required number of words |

Items 2 and 4 are judgement calls, and the check only requires a reason that addresses them. Your numbers in the time columns are estimates; the check only requires that they are numbers and not fantasies.

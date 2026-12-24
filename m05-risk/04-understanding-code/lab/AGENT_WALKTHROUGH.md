# Walkthrough of `src/tally/settle.py` (as an agent might write it)

> **Sample, for the lab.** This is the kind of explanation an agent gives: fluent and confident. Some claims below are true and some are not. **Do not trust it: check it.** If you have an agent, you may ask it for its own walkthrough instead and number its claims the same way.

`settle.py` works out who should pay whom after a group has shared expenses. It has three stages: share each payment out, add up everyone's balance, then produce transfers.

1. **Sharing out.** `share_out` splits one payment equally among its participants using `split_by_shares`. **[C1]** Any leftover cents go to the first participant in the list, so the order in which you list people matters.
2. **Balances.** `compute_balances` adds, for every person, what they paid minus what they owe. **[C5]** The balances it returns always add up to zero. People who end at exactly zero are left out, so **[C3]** they never appear in any transfer.
3. **Validation.** `validate` rejects bad payments: **[C4]** a payment with an amount of zero or less raises `ValueError`.
4. **Settling.** `settle_up` takes the balances and produces transfers. **[C2]** It returns the minimum possible number of transfers, so you can never do better by hand.
5. **Checking and output.** `verify_plan` confirms the transfers settle everyone; `format_plan` prints lines like `Ben pays Ann 12.50`; `settle_payments` runs the whole pipeline.

The design is clean: money is always whole cents, and every function that returns a dictionary sorts it, so output is deterministic.

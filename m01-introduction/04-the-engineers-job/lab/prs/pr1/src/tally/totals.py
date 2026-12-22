"""Totals per person."""
from __future__ import annotations

from tally.expenses import Expense


def per_person_totals(expenses: list[Expense]) -> dict[str, int]:
    """How much each person has paid in total, in whole cents."""
    totals: dict[str, int] = {}
    for e in expenses:
        totals[e.payer] = totals.get(e.payer, 0) + e.amount_cents
    return totals

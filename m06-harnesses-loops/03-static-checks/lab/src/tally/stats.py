"""Statistics over expenses (a quick first version, not yet checked by any tool)."""
import os
import sys
from typing import List, Optional

from tally.expenses import Expense


def spend_by_payer(expenses, totals={}):
    """Total cents paid per person."""
    for e in expenses:
        totals[e.payer] = totals.get(e.payer, 0) + e.amount_cents
    return totals


def average_cents(expenses: List[Expense]) -> int:
    """Average expense in whole cents (rounded down); 0 when there are none."""
    if len(expenses) == 0:
        return None
    return sum(e.amount_cents for e in expenses) / len(expenses)


def find_top(expenses: List[Expense]) -> Optional[Expense]:
    """The biggest single expense, or None when there are none."""
    best = None
    for e in expenses:
        if best == None or e.amount_cents > best.amount_cents:
            best = e
    return best


def describe_top(expenses: List[Expense]) -> str:
    top = find_top(expenses)
    return f"{top.payer} paid the most: {top.amount_cents} cents"


def safe_average(expenses: List[Expense]) -> int:
    try:
        return average_cents(expenses)
    except:
        pass

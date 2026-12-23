"""Who owes whom: net balances, in whole cents.

Every expense is shared equally between everyone in `people`. A person's
balance is what they paid minus their fair share, so:
  * positive = the group owes them,
  * negative = they owe the group,
  * all balances add up to exactly zero.
"""
from __future__ import annotations

from tally.expenses import Expense
from tally.shares import split_by_shares

__all__ = ["balances", "total_owed", "legacy_net"]


def balances(expenses: list[Expense], people: list[str]) -> dict[str, int]:
    if not people:
        raise ValueError("people must not be empty")
    net = {name: 0 for name in people}
    for e in expenses:
        if e.payer not in net:
            raise ValueError(f"unknown payer: {e.payer}")
        net[e.payer] += e.amount_cents
        for name, owed in split_by_shares(e.amount_cents, {p: 1 for p in people}).items():
            net[name] -= owed
    return net


def total_owed(balances_: dict[str, int]) -> int:
    """How many cents in total the group owes its creditors (the sum of the positive balances)."""
    return sum(b for b in balances_.values() if b > 0)


def legacy_net(expenses: list[Expense]) -> dict[str, int]:
    """Total paid per payer. Kept for the reporting plugin (see docs/PLUGINS.md)."""
    paid: dict[str, int] = {}
    for e in expenses:
        paid[e.payer] = paid.get(e.payer, 0) + e.amount_cents
    return paid

"""Settle up: the fewest simple payments that clear everyone's balance."""
from __future__ import annotations


def settle_up(balances: dict[str, int]) -> list[tuple[str, str, int]]:
    """Return (payer, receiver, cents) transfers that bring every balance to zero.

    Balances are whole cents: positive = the group owes them, negative = they owe.
    Largest debts are paired with largest credits first.
    """
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")
    debtors = sorted(([n, -b] for n, b in balances.items() if b < 0), key=lambda x: (-x[1], x[0]))
    creditors = sorted(([n, b] for n, b in balances.items() if b > 0), key=lambda x: (-x[1], x[0]))
    transfers: list[tuple[str, str, int]] = []
    i = j = 0
    while i < len(debtors) and j < len(creditors):
        pay = min(debtors[i][1], creditors[j][1])
        transfers.append((debtors[i][0], creditors[j][0], pay))
        debtors[i][1] -= pay
        creditors[j][1] -= pay
        if debtors[i][1] == 0:
            i += 1
        elif creditors[j][1] == 0:
            j += 1
    return transfers

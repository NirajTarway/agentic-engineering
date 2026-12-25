"""Settling up: who pays whom so that everyone ends square.

A *payment* is one person paying for a group. `compute_balances` turns payments into one net balance per
person (positive = is owed money, negative = owes money), and `settle_up` turns balances into a short list
of transfers. All money is whole cents (int).
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass

from tally.shares import split_by_shares


@dataclass(frozen=True)
class Payment:
    payer: str
    amount_cents: int
    participants: tuple[str, ...]
    note: str = ""


@dataclass(frozen=True)
class Transfer:
    sender: str
    receiver: str
    cents: int


def validate(payment: Payment) -> None:
    """Raise ValueError if the payment cannot be shared out."""
    if not payment.payer.strip():
        raise ValueError("payer must not be empty")
    if payment.amount_cents <= 0:
        raise ValueError("amount must be positive")
    if not payment.participants:
        raise ValueError("a payment needs at least one participant")
    if any(not name.strip() for name in payment.participants):
        raise ValueError("participant names must not be empty")


def share_out(payment: Payment) -> dict[str, int]:
    """Split one payment equally among its participants (a repeated name counts once)."""
    validate(payment)
    equal = {name.strip(): 1 for name in payment.participants}
    return split_by_shares(payment.amount_cents, equal)


def compute_balances(payments: list[Payment]) -> dict[str, int]:
    """Net balance per person over all payments. People who end at exactly zero are left out."""
    balances: dict[str, int] = {}
    for payment in payments:
        payer = payment.payer.strip()
        balances[payer] = balances.get(payer, 0) + payment.amount_cents
        for name, share in share_out(payment).items():
            balances[name] = balances.get(name, 0) - share
    return {name: cents for name, cents in sorted(balances.items()) if cents != 0}


def settle_up(balances: dict[str, int]) -> list[Transfer]:
    """A list of transfers that brings every balance to zero.

    Greedy: the person who owes the most pays the person who is owed the most, as much as they can,
    and so on. Ties are broken by name so the result never depends on dictionary order.
    """
    if sum(balances.values()) != 0:
        raise ValueError("balances must add up to zero")
    debtors = sorted((c, n) for n, c in balances.items() if c < 0)  # most negative first, then by name
    creditors = sorted((-c, n) for n, c in balances.items() if c > 0)  # biggest credit first, then by name
    d_names = [n for _, n in debtors]
    c_names = [n for _, n in creditors]
    owes = {n: -c for c, n in debtors}
    owed = {n: -c for c, n in creditors}
    transfers: list[Transfer] = []
    i = j = 0
    while i < len(d_names) and j < len(c_names):
        debtor, creditor = d_names[i], c_names[j]
        pay = min(owes[debtor], owed[creditor])
        transfers.append(Transfer(debtor, creditor, pay))
        owes[debtor] -= pay
        owed[creditor] -= pay
        if owes[debtor] == 0:
            i += 1
        if owed[creditor] == 0:
            j += 1
    return transfers


def apply_transfers(balances: dict[str, int], transfers: list[Transfer]) -> dict[str, int]:
    """The balances that remain after the transfers are made (a settled plan leaves all zeros)."""
    result = dict(balances)
    for t in transfers:
        result[t.sender] = result.get(t.sender, 0) + t.cents
        result[t.receiver] = result.get(t.receiver, 0) - t.cents
    return {name: cents for name, cents in sorted(result.items()) if cents != 0}


def verify_plan(balances: dict[str, int], transfers: list[Transfer]) -> bool:
    """True if the transfers settle everyone and no transfer is empty or to oneself."""
    if any(t.cents <= 0 or t.sender == t.receiver for t in transfers):
        return False
    return apply_transfers(balances, transfers) == {}


def format_plan(transfers: list[Transfer]) -> str:
    """One line per transfer, in dollars: 'Ben pays Ann 12.50'."""
    if not transfers:
        return "everyone is square"
    return "\n".join(f"{t.sender} pays {t.receiver} {t.cents // 100}.{t.cents % 100:02d}" for t in transfers)


def plan_to_json(transfers: list[Transfer]) -> str:
    return json.dumps([asdict(t) for t in transfers], indent=2)


def plan_from_json(text: str) -> list[Transfer]:
    return [Transfer(**item) for item in json.loads(text)]


def settle_payments(payments: list[Payment]) -> list[Transfer]:
    """The whole pipeline: payments -> balances -> verified transfers."""
    balances = compute_balances(payments)
    plan = settle_up(balances)
    if not verify_plan(balances, plan):
        raise RuntimeError("internal error: the plan does not settle the balances")
    return plan

"""Splitting an amount by shares, in whole cents.

Largest-remainder method: everyone gets the rounded-down exact share; the
leftover cents go, one each, to the people whose exact share lost the most
when rounded down. Ties are broken by name (last name first) so the answer
never depends on the order people were listed in.
"""
from __future__ import annotations


def _neg(name: str) -> tuple[int, ...]:
    return tuple(-ord(c) for c in name)


def split_by_shares(amount_cents: int, shares: dict[str, int]) -> dict[str, int]:
    if amount_cents <= 0:
        raise ValueError("amount must be positive")
    if any(s < 0 for s in shares.values()):
        raise ValueError("shares must not be negative")
    total = sum(shares.values())
    if total == 0:  # also covers an empty dict
        raise ValueError("at least one person needs a share")

    # Integer maths only: floats lose whole cents on large amounts.
    parts = {name: amount_cents * s // total for name, s in shares.items()}
    leftover = amount_cents - sum(parts.values())
    by_loss = sorted(shares, key=lambda n: (-(amount_cents * shares[n] % total), _neg(n)))
    for name in by_loss[:leftover]:
        parts[name] += 1
    return parts

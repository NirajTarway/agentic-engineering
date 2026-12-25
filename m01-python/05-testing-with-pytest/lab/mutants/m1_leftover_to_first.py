"""MUTANT m1_leftover_to_first: the leftover cents go to the first names in the dict, not to the largest remainders"""
"""Split an amount of whole cents between people by shares."""


def split_by_shares(amount_cents: int, shares: dict[str, int]) -> dict[str, int]:
    """Split `amount_cents` in proportion to `shares`.

    Rules (the spec):
    - the parts always add up to exactly `amount_cents`;
    - each person first gets their share rounded down; the leftover cents go, one each,
      to the people with the largest remainder; ties go to the name that sorts first;
    - a person with 0 shares gets 0;
    - ValueError if amount_cents < 0, if any share is negative, or if all shares are 0 (or there are none).
    """
    if amount_cents < 0:
        raise ValueError("amount must not be negative")
    if any(s < 0 for s in shares.values()):
        raise ValueError("shares must not be negative")
    total = sum(shares.values())
    if total == 0:
        raise ValueError("at least one share must be positive")

    parts = {name: amount_cents * s // total for name, s in shares.items()}
    leftover = amount_cents - sum(parts.values())
    by_remainder = list(shares)
    for name in by_remainder[:leftover]:
        parts[name] += 1
    return parts

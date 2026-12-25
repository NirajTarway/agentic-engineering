"""Plain-text reports."""
from __future__ import annotations

from tally.cli import cents_to_dollars


def balance_lines(balances: dict[str, int]) -> list[str]:
    """One line per person, sorted by name: name left-aligned, amount right-aligned in dollars."""
    return [f"{name:<6}{cents_to_dollars(cents):>8}" for name, cents in sorted(balances.items())]

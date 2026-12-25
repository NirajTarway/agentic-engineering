"""STRETCH (Exercise: challenge). True minimum number of payments.

Two separate groups hide in these balances: [A +5, B -5] and [C +3, D +4, E -7].
The fewest payments is 3 (1 + 2). A simple "biggest debt pays biggest credit" method needs 4.
Do NOT copy this into tests/ unless you are doing the challenge: check.py ignores it.
"""
from tally.settle import settle_up


def test_finds_the_true_minimum_when_groups_settle_separately():
    assert len(settle_up({"A": 5, "B": -5, "C": 3, "D": 4, "E": -7})) == 3

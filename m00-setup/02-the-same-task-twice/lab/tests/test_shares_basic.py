"""The happy path only. It ships RED on purpose: shares.py does not exist yet."""
from tally.shares import split_by_shares


def test_two_to_one():
    assert split_by_shares(3000, {"Asha": 1, "Ben": 2}) == {"Asha": 1000, "Ben": 2000}


def test_equal_shares():
    assert split_by_shares(1000, {"Asha": 1, "Ben": 1}) == {"Asha": 500, "Ben": 500}

import pytest

from tally.shares import split_by_shares


def test_parts_add_up_exactly():
    assert sum(split_by_shares(100, {"a": 1, "b": 1, "c": 1}).values()) == 100


def test_two_to_one():
    assert split_by_shares(3000, {"a": 1, "b": 2}) == {"a": 1000, "b": 2000}


def test_bad_input():
    with pytest.raises(ValueError):
        split_by_shares(100, {"a": 0})

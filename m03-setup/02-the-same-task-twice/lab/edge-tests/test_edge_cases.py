"""Edge cases for split_by_shares. NOT shown to the agent during a round.

Interface under test: tally.shares.split_by_shares(amount_cents: int, shares: dict[str, int]) -> dict[str, int]
"""
import pytest

from tally.shares import split_by_shares

CASES = [
    (100, {"a": 1, "b": 1, "c": 1}),
    (1, {"a": 1, "b": 1}),
    (7, {"a": 3, "b": 3, "c": 1}),
    (10_000, {"a": 1, "b": 2, "c": 3, "d": 4}),
    (99, {"a": 5, "b": 0, "c": 7}),
    (1_234_567, {"a": 13, "b": 29, "c": 31}),
]


@pytest.mark.parametrize("amount,shares", CASES)
def test_parts_add_up_to_the_total_exactly(amount, shares):
    assert sum(split_by_shares(amount, shares).values()) == amount


@pytest.mark.parametrize("amount,shares", CASES)
def test_each_part_is_within_one_cent_of_its_exact_share(amount, shares):
    total = sum(shares.values())
    parts = split_by_shares(amount, shares)
    for name, share in shares.items():
        # exact = amount*share/total; integer maths avoids float error in the test itself
        assert abs(parts[name] * total - amount * share) < total


def test_split_100_three_ways_is_34_33_33_in_some_order():
    assert sorted(split_by_shares(100, {"a": 1, "b": 1, "c": 1}).values()) == [33, 33, 34]


def test_person_with_zero_shares_gets_zero_and_is_still_listed():
    parts = split_by_shares(99, {"a": 5, "b": 0, "c": 7})
    assert parts["b"] == 0
    assert set(parts) == {"a", "b", "c"}


def test_results_are_whole_cents_not_floats():
    assert all(type(v) is int for v in split_by_shares(100, {"a": 1, "b": 2}).values())


def test_huge_amount_is_exact():
    amount = 10**17 + 1  # float arithmetic loses whole cents at this size
    parts = split_by_shares(amount, {"a": 1, "b": 2})
    assert sum(parts.values()) == amount


@pytest.mark.parametrize("shares", [{}, {"a": 0, "b": 0}])
def test_nothing_to_divide_by_is_an_error(shares):
    with pytest.raises(ValueError):
        split_by_shares(100, shares)


def test_negative_share_is_an_error():
    with pytest.raises(ValueError):
        split_by_shares(100, {"a": 2, "b": -1})


@pytest.mark.parametrize("amount", [0, -5])
def test_non_positive_amount_is_an_error(amount):
    with pytest.raises(ValueError):
        split_by_shares(amount, {"a": 1, "b": 1})


def test_input_is_not_changed():
    shares = {"a": 1, "b": 2}
    split_by_shares(100, shares)
    assert shares == {"a": 1, "b": 2}


def test_same_answer_however_the_people_are_listed():
    forward = split_by_shares(100, {"a": 1, "b": 1, "c": 1})
    backward = split_by_shares(100, {"c": 1, "b": 1, "a": 1})
    assert forward == backward

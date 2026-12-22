import pytest

from tally.settle import settle_up


def test_two_people():
    assert settle_up({"Asha": 1000, "Ben": -1000}) == [("Ben", "Asha", 1000)]


def test_one_creditor_two_debtors():
    assert settle_up({"Asha": 2000, "Ben": -500, "Cy": -1500}) == [("Cy", "Asha", 1500), ("Ben", "Asha", 500)]


def test_everyone_square_means_no_payments():
    assert settle_up({"Asha": 0, "Ben": 0}) == []


def test_balances_that_do_not_add_up_are_an_error():
    with pytest.raises(ValueError):
        settle_up({"Asha": 100, "Ben": -50})

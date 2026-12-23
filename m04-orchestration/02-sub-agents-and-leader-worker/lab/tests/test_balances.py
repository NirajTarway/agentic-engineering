import pytest

from tally.balances import balances
from tally.expenses import Expense


def test_two_people_one_expense():
    assert balances([Expense("Asha", "Pizza", 2400)], ["Asha", "Ben"]) == {"Asha": 1200, "Ben": -1200}


def test_balances_always_sum_to_zero_even_with_odd_cents():
    expenses = [Expense("Asha", "Taxi", 1001), Expense("Ben", "Snacks", 500)]
    assert sum(balances(expenses, ["Asha", "Ben", "Cy"]).values()) == 0


def test_unknown_payer_is_an_error():
    with pytest.raises(ValueError):
        balances([Expense("Zed", "Gift", 100)], ["Asha", "Ben"])


def test_no_people_is_an_error():
    with pytest.raises(ValueError):
        balances([], [])

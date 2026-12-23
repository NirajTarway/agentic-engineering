"""Characterisation tests: today's behaviour of balances() and total_owed(), pinned down before a refactor."""
import pytest

from tally.balances import balances, total_owed
from tally.expenses import Expense


def test_three_people_odd_cents_exact_values():
    expenses = [Expense("Asha", "Taxi", 1001), Expense("Ben", "Snacks", 500), Expense("Cy", "Gift", 7)]
    assert balances(expenses, ["Asha", "Ben", "Cy"]) == {"Asha": 497, "Ben": -3, "Cy": -494}


def test_ties_for_the_extra_cent_go_by_name():
    # 100 cents between three: the extra cent goes to the first name alphabetically, whoever paid
    assert balances([Expense("Cy", "Pizza", 100)], ["Cy", "Ben", "Asha"]) == {"Cy": 67, "Ben": -33, "Asha": -34}


def test_order_of_people_does_not_change_amounts():
    expenses = [Expense("Asha", "A", 999), Expense("Ben", "B", 1)]
    one = balances(expenses, ["Asha", "Ben", "Cy"])
    two = balances(expenses, ["Cy", "Ben", "Asha"])
    assert one == two


def test_no_expenses_means_everyone_is_square():
    assert balances([], ["Asha", "Ben"]) == {"Asha": 0, "Ben": 0}


def test_total_owed_adds_up_the_positive_balances():
    assert total_owed({"A": 300, "B": -100, "C": -200}) == 300


def test_unknown_payer_is_still_an_error():
    with pytest.raises(ValueError):
        balances([Expense("Zed", "Gift", 100)], ["Asha"])

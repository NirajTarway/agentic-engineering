from tally.expenses import Expense
from tally.stats import average_cents, describe_top, find_top, spend_by_payer


def sample():
    return [Expense("Asha", "Pizza", 1000), Expense("Ben", "Taxi", 500), Expense("Asha", "Tea", 300)]


def test_spend_by_payer():
    assert spend_by_payer(sample(), {}) == {"Asha": 1300, "Ben": 500}


def test_average_cents():
    assert average_cents([Expense("A", "x", 100), Expense("B", "y", 250)]) == 175


def test_find_top():
    top = find_top(sample())
    assert top is not None and top.description == "Pizza"


def test_describe_top():
    assert describe_top(sample()) == "Asha paid the most: 1000 cents"

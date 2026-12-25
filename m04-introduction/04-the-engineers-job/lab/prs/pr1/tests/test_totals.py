from tally.expenses import Expense
from tally.totals import per_person_totals


def test_empty_list_gives_empty_totals():
    assert per_person_totals([]) == {}


def test_several_expenses_by_the_same_payer_are_added():
    items = [Expense("Asha", "Pizza", 2400), Expense("Ben", "Taxi", 1050), Expense("Asha", "Snacks", 350)]
    assert per_person_totals(items) == {"Asha": 2750, "Ben": 1050}


def test_input_is_not_changed():
    items = [Expense("Asha", "Pizza", 2400)]
    per_person_totals(items)
    assert items == [Expense("Asha", "Pizza", 2400)]

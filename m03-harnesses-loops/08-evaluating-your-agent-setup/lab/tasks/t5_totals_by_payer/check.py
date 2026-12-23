from tally.expenses import Expense, totals_by_payer


def test_totals():
    e = [Expense("Asha", "a", 100), Expense("Ben", "b", 50), Expense("Asha", "c", 25)]
    assert totals_by_payer(e) == {"Asha": 125, "Ben": 50}


def test_empty_and_input_unchanged():
    assert totals_by_payer([]) == {}
    e = [Expense("Asha", "a", 100)]
    totals_by_payer(e)
    assert e == [Expense("Asha", "a", 100)]

import pytest

from tally.expenses import Expense, add_expense, load, save, total_cents


def test_add_expense_returns_new_list():
    original: list[Expense] = []
    updated = add_expense(original, "Asha", "Pizza", 2400)
    assert original == []
    assert updated == [Expense("Asha", "Pizza", 2400)]


def test_rejects_non_positive_amount():
    with pytest.raises(ValueError):
        add_expense([], "Asha", "Pizza", 0)


def test_rejects_empty_payer():
    with pytest.raises(ValueError):
        add_expense([], "  ", "Pizza", 100)


def test_total():
    items = add_expense(add_expense([], "Asha", "Pizza", 2400), "Ben", "Taxi", 1050)
    assert total_cents(items) == 3450


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "t.json"
    items = add_expense([], "Asha", "Pizza", 2400)
    save(path, items)
    assert load(path) == items


def test_load_missing_file_is_empty(tmp_path):
    assert load(tmp_path / "nope.json") == []

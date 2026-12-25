from tally.categories import categorize, category_totals
from tally.cli import main
from tally.expenses import Expense


def sample():
    return [Expense("A", "Pizza", 1000), Expense("B", "Taxi", 500), Expense("C", "Pizza lunch", 250),
            Expense("D", "Gift", 700)]


def test_category_totals():
    other = categorize("Gift")
    assert category_totals(sample()) == {"food": 1250, "travel": 500, other: 700}
    assert category_totals([]) == {}


def test_categories_command(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    for e in sample():
        main(["--file", f, "add", e.payer, e.description, f"{e.amount_cents / 100:.2f}"])
    capsys.readouterr()
    assert main(["--file", f, "categories"]) == 0
    lines = capsys.readouterr().out.strip().splitlines()
    assert lines[0] == "food: 12.50"
    assert lines[1].endswith(": 7.00") and lines[2] == "travel: 5.00"

"""The team's tests for the CSV export (the spec the treasurer agreed to).

Interface: tally.export.export_balances_csv(balances: dict[str, int], path: Path) -> None
Balances are whole cents (positive = the group owes them).
"""
from pathlib import Path

from tally.export import export_balances_csv


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def test_header_then_rows_sorted_by_name(tmp_path):
    out = tmp_path / "b.csv"
    export_balances_csv({"Ben": -1200, "Asha": 1200}, out)
    assert read(out) == "person,balance\nAsha,12.00\nBen,-12.00\n"


def test_cents_are_two_digits_and_negatives_keep_their_sign(tmp_path):
    out = tmp_path / "b.csv"
    export_balances_csv({"A": 5, "B": -5, "C": 0, "D": -1050}, out)
    assert read(out) == "person,balance\nA,0.05\nB,-0.05\nC,0.00\nD,-10.50\n"


def test_names_with_commas_are_quoted(tmp_path):
    out = tmp_path / "b.csv"
    export_balances_csv({"Smith, Jo": 100, "Zed": -100}, out)
    assert read(out) == 'person,balance\n"Smith, Jo",1.00\nZed,-1.00\n'


def test_input_is_not_changed_and_nothing_is_returned(tmp_path):
    balances = {"B": -100, "A": 100}
    assert export_balances_csv(balances, tmp_path / "b.csv") is None
    assert balances == {"B": -100, "A": 100}


def test_empty_balances_gives_only_the_header(tmp_path):
    out = tmp_path / "b.csv"
    export_balances_csv({}, out)
    assert read(out) == "person,balance\n"

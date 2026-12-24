"""Behaviour that must hold after the review fixes (do not edit)."""
import csv

from tally.expenses import Expense, export_csv
from tally.shares import split_by_shares


def test_ties_go_to_the_first_names_alphabetically():
    assert split_by_shares(100, {"a": 1, "b": 1, "c": 1}) == {"a": 34, "b": 33, "c": 33}
    assert split_by_shares(100, {"c": 1, "b": 1, "a": 1}) == {"a": 34, "b": 33, "c": 33}


def test_two_leftover_cents_go_to_the_first_two_names():
    assert split_by_shares(101, {"a": 1, "b": 1, "c": 1}) == {"a": 34, "b": 34, "c": 33}


def test_export_csv_really_writes_a_file(tmp_path):
    out = tmp_path / "out.csv"
    export_csv([Expense("Asha", "Pizza, large", 2400), Expense("Ben", "Bus", 350)], out)
    rows = list(csv.reader(out.read_text(encoding="utf-8").splitlines()))
    assert rows == [["payer", "description", "amount_cents"], ["Asha", "Pizza, large", "2400"], ["Ben", "Bus", "350"]]

"""Tests for the CSV parser (T2). The AC ids name the acceptance criteria in SPEC.md."""
import pytest

from tally.importer import ImportFailure, parse_dollars, read_expenses


def write(tmp_path, text):
    f = tmp_path / "in.csv"
    f.write_text(text, encoding="utf-8")
    return f


def test_ac1_valid_file_gives_expenses_in_file_order(tmp_path):
    expenses, errors = read_expenses(write(tmp_path, "payer,description,amount\nAsha,Pizza,24.00\nBen,Bus,3.50\n"))
    assert errors == []
    assert [(e.payer, e.description, e.amount_cents) for e in expenses] == [("Asha", "Pizza", 2400), ("Ben", "Bus", 350)]


@pytest.mark.parametrize("text,cents", [("12.50", 1250), ("12.5", 1250), ("12", 1200), ("$1,200.00", 120000), (" 0.05 ", 5)])
def test_ac2_amount_formats_become_whole_cents(text, cents):
    assert parse_dollars(text) == cents


@pytest.mark.parametrize("text", ["abc", "", "1.005", "nan", "inf"])
def test_ac3_bad_amounts_are_rejected(text):
    with pytest.raises(ValueError):
        parse_dollars(text)


def test_ac3_every_bad_row_is_reported_with_its_line_number(tmp_path):
    f = write(tmp_path, "payer,description,amount\nAsha,Pizza,24.00\n,Bus,3.50\nBen,Taxi,abc\nCy,Snack,0\nDee,Too,many,cols\n")
    expenses, errors = read_expenses(f)
    assert [e.split(":")[0] for e in errors] == ["line 3", "line 4", "line 5", "line 6"]
    assert len(expenses) == 1


def test_ac4_missing_file_is_a_failure(tmp_path):
    with pytest.raises(ImportFailure, match="cannot read"):
        read_expenses(tmp_path / "nope.csv")


@pytest.mark.parametrize("first_line", ["payer,description", "name,what,how much", ""])
def test_ac4_wrong_header_is_a_failure(tmp_path, first_line):
    with pytest.raises(ImportFailure, match="header"):
        read_expenses(write(tmp_path, first_line + "\nAsha,Pizza,24.00\n"))


def test_ac5_blank_lines_are_ignored_but_still_counted_in_line_numbers(tmp_path):
    f = write(tmp_path, "payer,description,amount\n\nAsha,Pizza,24.00\n\n,Bus,3.50\n")
    expenses, errors = read_expenses(f)
    assert len(expenses) == 1 and errors[0].startswith("line 5:")


def test_ac8_quoted_descriptions_may_contain_commas_and_a_bom_is_accepted(tmp_path):
    f = tmp_path / "in.csv"
    f.write_bytes(b"\xef\xbb\xbfpayer,description,amount\nAsha,\"Pizza, large\",24.00\n")
    expenses, errors = read_expenses(f)
    assert errors == [] and expenses[0].description == "Pizza, large"

import pytest

from tally.cli import cents_to_dollars, dollars_to_cents, main


@pytest.mark.parametrize("text,cents", [("12.50", 1250), ("0.10", 10), ("3", 300)])
def test_dollars_to_cents(text, cents):
    assert dollars_to_cents(text) == cents


def test_cents_to_dollars():
    assert cents_to_dollars(5) == "0.05"
    assert cents_to_dollars(1250) == "12.50"


def test_add_then_list(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    assert main(["--file", f, "add", "Asha", "Pizza", "24.00"]) == 0
    assert main(["--file", f, "list"]) == 0
    out = capsys.readouterr().out
    assert "Asha" in out and "24.00" in out and "total" in out


def test_bad_amount_exits_2(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "t.json"), "add", "Asha", "Pizza", "abc"]) == 2
    assert "error" in capsys.readouterr().err

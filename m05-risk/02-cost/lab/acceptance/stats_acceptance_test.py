"""Acceptance tests for the `stats` command (do not edit)."""
from tally.cli import main


def run(capsys, tmp_path, *args):
    f = tmp_path / "t.json"
    code = main(["--file", str(f), *args])
    return code, capsys.readouterr().out


def add(capsys, tmp_path, payer, what, amount):
    assert run(capsys, tmp_path, "add", payer, what, amount)[0] == 0


def test_stats_on_empty_file(capsys, tmp_path):
    code, out = run(capsys, tmp_path, "stats")
    assert code == 0
    assert out.splitlines() == ["count    0", "total    0.00", "average  0.00", "largest  none"]


def test_stats_with_expenses(capsys, tmp_path):
    add(capsys, tmp_path, "Asha", "Lunch", "4.00")
    add(capsys, tmp_path, "Ben", "Dinner", "8.00")
    add(capsys, tmp_path, "Chen", "Bus", "0.50")
    code, out = run(capsys, tmp_path, "stats")
    assert code == 0
    assert out.splitlines() == ["count    3", "total    12.50", "average  4.16", "largest  8.00  Dinner"]


def test_largest_tie_picks_the_first(capsys, tmp_path):
    add(capsys, tmp_path, "Asha", "First", "5.00")
    add(capsys, tmp_path, "Ben", "Second", "5.00")
    assert "largest  5.00  First" in run(capsys, tmp_path, "stats")[1]

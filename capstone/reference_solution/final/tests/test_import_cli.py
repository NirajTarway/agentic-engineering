"""Tests for the `import` command (T3). AC ids refer to SPEC.md."""
from tally.cli import main
from tally.expenses import load

GOOD = "payer,description,amount\nAsha,Pizza,24.00\nBen,Bus,3.50\n"


def run(tmp_path, csv_text, *extra):
    src = tmp_path / "in.csv"
    src.write_text(csv_text, encoding="utf-8")
    data = tmp_path / "t.json"
    return main(["--file", str(data), "import", str(src), *extra]), data


def test_ac1_import_adds_every_row_and_reports_the_count(tmp_path, capsys):
    code, data = run(tmp_path, GOOD)
    assert code == 0 and "imported 2 expenses" in capsys.readouterr().out
    assert [e.payer for e in load(data)] == ["Asha", "Ben"]


def test_ac1_import_appends_to_existing_expenses(tmp_path):
    data = tmp_path / "t.json"
    assert main(["--file", str(data), "add", "Zed", "Gift", "5.00"]) == 0
    src = tmp_path / "in.csv"
    src.write_text(GOOD, encoding="utf-8")
    assert main(["--file", str(data), "import", str(src)]) == 0
    assert [e.payer for e in load(data)] == ["Zed", "Asha", "Ben"]


def test_ac3_one_bad_row_means_nothing_is_imported(tmp_path, capsys):
    code, data = run(tmp_path, GOOD + "Cy,Taxi,abc\n")
    err = capsys.readouterr().err
    assert code == 2 and "line 4" in err and "nothing imported" in err
    assert not data.exists() or load(data) == []


def test_ac4_missing_file_and_wrong_header_exit_2(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "t.json"), "import", str(tmp_path / "nope.csv")]) == 2
    assert "cannot read" in capsys.readouterr().err
    code, data = run(tmp_path, "a,b,c\n1,2,3\n")
    assert code == 2 and "header" in capsys.readouterr().err and not data.exists()


def test_ac6_dry_run_changes_nothing(tmp_path, capsys):
    code, data = run(tmp_path, GOOD, "--dry-run")
    assert code == 0 and "would import 2 expenses" in capsys.readouterr().out
    assert not data.exists()


def test_ac7_add_and_list_still_work(tmp_path, capsys):
    data = tmp_path / "t.json"
    assert main(["--file", str(data), "add", "Asha", "Pizza", "24.00"]) == 0
    assert main(["--file", str(data), "list"]) == 0
    assert "Pizza" in capsys.readouterr().out

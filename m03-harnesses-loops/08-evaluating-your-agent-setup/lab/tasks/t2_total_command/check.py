from tally.cli import main


def test_total(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    main(["--file", f, "add", "Asha", "Pizza", "24.00"])
    main(["--file", f, "add", "Ben", "Taxi", "1.50"])
    capsys.readouterr()
    assert main(["--file", f, "total"]) == 0
    assert capsys.readouterr().out.strip() == "25.50"


def test_total_empty(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "none.json"), "total"]) == 0
    assert capsys.readouterr().out.strip() == "0.00"

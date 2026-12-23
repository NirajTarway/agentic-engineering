from tally.cli import main


def test_total_prints_dollars_with_two_decimals(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    main(["--file", f, "add", "Asha", "Pizza", "24.00"])
    main(["--file", f, "add", "Ben", "Taxi", "10.50"])
    capsys.readouterr()
    assert main(["--file", f, "total"]) == 0
    assert capsys.readouterr().out == "34.50\n"


def test_total_of_nothing_is_zero(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "none.json"), "total"]) == 0
    assert capsys.readouterr().out == "0.00\n"

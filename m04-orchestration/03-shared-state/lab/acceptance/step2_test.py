from tally.cli import main


def setup(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    for payer, desc, amt in (("A", "Pizza", "10.00"), ("B", "Taxi", "5.00"), ("C", "Pizza lunch", "2.50")):
        main(["--file", f, "add", payer, desc, amt])
    capsys.readouterr()
    return f


def test_filter(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    assert main(["--file", f, "list", "--category", "food"]) == 0
    out = capsys.readouterr().out
    assert "Pizza" in out and "Taxi" not in out and "12.50" in out


def test_no_option_unchanged(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    main(["--file", f, "list"])
    out = capsys.readouterr().out
    assert "Taxi" in out and "17.50" in out

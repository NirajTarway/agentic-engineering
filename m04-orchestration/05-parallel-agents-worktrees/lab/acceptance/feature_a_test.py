from tally.cli import main


def setup(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    for payer, desc, amt in (("A", "small", "1.00"), ("B", "big", "30.00"), ("C", "mid", "5.00"), ("D", "tiny", "0.50")):
        main(["--file", f, "add", payer, desc, amt])
    capsys.readouterr()
    return f


def names(capsys):
    return [ln.split()[-1] for ln in capsys.readouterr().out.splitlines() if ln.strip() and not ln.startswith("total")]


def test_sort_by_amount(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    assert main(["--file", f, "list", "--sort", "amount"]) == 0
    assert names(capsys) == ["big", "mid", "small", "tiny"]


def test_default_order_unchanged(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    main(["--file", f, "list"])
    assert names(capsys) == ["small", "big", "mid", "tiny"]

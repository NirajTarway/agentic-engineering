from tally.cli import main


def lines(capsys):
    return [ln for ln in capsys.readouterr().out.splitlines() if ln.strip() and not ln.startswith("total")]


def setup(tmp_path, capsys):
    f = str(tmp_path / "t.json")
    for payer, desc, amt in (("A", "small", "1.00"), ("B", "big", "30.00"), ("C", "mid", "5.00")):
        main(["--file", f, "add", payer, desc, amt])
    capsys.readouterr()
    return f


def test_sorted(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    assert main(["--file", f, "list", "--sort", "amount"]) == 0
    assert [ln.split()[-1] for ln in lines(capsys)] == ["big", "mid", "small"]


def test_default_order_unchanged(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    assert main(["--file", f, "list"]) == 0
    assert [ln.split()[-1] for ln in lines(capsys)] == ["small", "big", "mid"]

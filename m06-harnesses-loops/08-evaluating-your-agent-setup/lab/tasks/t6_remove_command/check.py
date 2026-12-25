import json

from tally.cli import main


def setup(tmp_path, capsys):
    f = tmp_path / "t.json"
    for payer, desc in (("A", "one"), ("B", "two"), ("C", "three")):
        main(["--file", str(f), "add", payer, desc, "1.00"])
    capsys.readouterr()
    return f


def test_remove(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    assert main(["--file", str(f), "remove", "2"]) == 0
    assert "removed: B two" in capsys.readouterr().out
    assert [e["description"] for e in json.loads(f.read_text(encoding="utf-8"))] == ["one", "three"]


def test_bad_index(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    before = f.read_text(encoding="utf-8")
    for bad in ("0", "4", "x"):
        assert main(["--file", str(f), "remove", bad]) == 2
        err = capsys.readouterr().err
        assert err.startswith("error:") and "Traceback" not in err
    assert f.read_text(encoding="utf-8") == before

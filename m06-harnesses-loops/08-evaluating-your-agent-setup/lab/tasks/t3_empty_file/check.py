from tally.cli import main


def test_empty_file(tmp_path, capsys):
    f = tmp_path / "t.json"
    f.write_text("", encoding="utf-8")
    assert main(["--file", str(f), "list"]) == 0
    assert "0.00" in capsys.readouterr().out

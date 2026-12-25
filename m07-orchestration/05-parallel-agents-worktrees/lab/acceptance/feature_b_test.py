from feature_a_test import names, setup
from tally.cli import main


def test_limit(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    assert main(["--file", f, "list", "--limit", "2"]) == 0
    assert names(capsys) == ["small", "big"]


def test_no_limit_shows_all(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    main(["--file", f, "list"])
    assert len(names(capsys)) == 4

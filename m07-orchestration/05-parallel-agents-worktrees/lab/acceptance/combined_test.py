from feature_a_test import names, setup
from tally.cli import main


def test_two_biggest(tmp_path, capsys):
    f = setup(tmp_path, capsys)
    assert main(["--file", f, "list", "--sort", "amount", "--limit", "2"]) == 0
    assert names(capsys) == ["big", "mid"]

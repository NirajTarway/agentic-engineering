import pytest

from tally.cli import main


def test_version_flag_prints_the_version_and_exits_cleanly(capsys):
    with pytest.raises(SystemExit) as exit_info:
        main(["--version"])
    assert exit_info.value.code == 0
    assert "tally 0.1.0" in capsys.readouterr().out

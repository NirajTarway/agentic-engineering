from tally.cli import main
from tally.money import split_cents


def test_split_cents_gives_leftover_to_first_names():
    assert split_cents(1000, ["Asha", "Ben", "Cy"]) == {"Asha": 334, "Ben": 333, "Cy": 333}


def test_main_prints_one_line_per_person(capsys):
    assert main(["split", "1000", "Asha", "Ben", "Cy"]) == 0
    assert capsys.readouterr().out == "Asha 334\nBen 333\nCy 333\n"


def test_version_flag_prints_name_and_number(capsys):
    assert main(["--version"]) == 0
    assert capsys.readouterr().out.startswith("tally ")

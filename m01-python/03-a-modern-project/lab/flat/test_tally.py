import os
import sys

sys.path.insert(0, os.path.dirname(__file__))  # a hack: makes the sibling files importable

from money import split_cents  # noqa: E402
from tally import main  # noqa: E402


def test_split_cents_gives_leftover_to_first_names():
    assert split_cents(1000, ["Asha", "Ben", "Cy"]) == {"Asha": 334, "Ben": 333, "Cy": 333}


def test_main_prints_one_line_per_person(capsys):
    assert main(["split", "1000", "Asha", "Ben", "Cy"]) == 0
    assert capsys.readouterr().out == "Asha 334\nBen 333\nCy 333\n"


def test_main_usage_and_bad_amount(capsys):
    assert main([]) == 2
    assert main(["split", "ten", "Asha"]) == 2

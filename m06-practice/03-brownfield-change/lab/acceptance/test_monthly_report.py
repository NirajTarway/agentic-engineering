"""Acceptance tests for the feature request (do not edit)."""
from pathlib import Path

import pytest

from ledgerly import cli, core, report

SAMPLE = Path(__file__).resolve().parent.parent / "data" / "sample.csv"


@pytest.fixture(autouse=True)
def loaded():
    core.reset()
    core.load_csv(str(SAMPLE))
    yield
    core.reset()


def test_march_totals_in_cents():
    assert report.monthly("2026-03") == {"food": -14355, "income": 300000, "misc": 120000, "transport": -4500}


def test_april_uses_day_first_dates():
    # 03/04/26 is the 3rd of April, not the 4th of March
    assert report.monthly("2026-04") == {"food": -1495, "income": 300000, "misc": -12000}


def test_empty_month_is_empty():
    assert report.monthly("2025-01") == {}


@pytest.mark.parametrize("bad", ["March", "2026-3", "2026-13", "26-03", "2026/03", ""])
def test_bad_month_raises(bad):
    with pytest.raises(ValueError, match="bad month"):
        report.monthly(bad)


def test_void_is_excluded_and_keys_sorted():
    assert "fitness" not in report.monthly("2026-03")
    assert list(report.monthly("2026-03")) == sorted(report.monthly("2026-03"))


def test_cli_cats_for_a_month(capsys):
    assert cli.main(["cats", "--month", "2026-04"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "food          (14.95)",
        "income        3000.00",
        "misc         (120.00)",
    ]


def test_cli_bad_month(capsys):
    assert cli.main(["cats", "--month", "March"]) == 1
    assert capsys.readouterr().out.strip() == "error: bad month: March"


def test_cli_cats_without_month_is_unchanged(capsys):
    assert cli.main(["cats"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "food         (158.50)",
        "income        6000.00",
        "misc          1080.00",
        "transport     (45.00)",
    ]

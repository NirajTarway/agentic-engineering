from tally.expenses import export_csv


def test_export_csv_exists():
    assert callable(export_csv)

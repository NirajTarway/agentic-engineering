import logging
from dataclasses import FrozenInstanceError, is_dataclass

import pytest

from ledgerlab.ledger import Entry, Kind, find, format_entry, largest, load_entries, parse_entry, total


def test_entry_is_a_frozen_dataclass_and_kind_an_enum():
    assert is_dataclass(Entry)
    entry = Entry("Asha", Kind.EXPENSE, 1250)
    with pytest.raises(FrozenInstanceError):
        entry.cents = 5  # type: ignore[misc]
    assert Kind("expense") is Kind.EXPENSE
    assert Kind("payment") is Kind.PAYMENT


def test_parse_entry():
    assert parse_entry("Asha,expense,12.50") == Entry("Asha", Kind.EXPENSE, 1250)
    assert parse_entry(" Ben , payment , 3 ") == Entry("Ben", Kind.PAYMENT, 300)
    assert parse_entry("Cy,expense,0.5") == Entry("Cy", Kind.EXPENSE, 50)
    assert parse_entry("") is None
    assert parse_entry("# a comment") is None


def test_parse_entry_rejects_unknown_kind():
    with pytest.raises(ValueError):
        parse_entry("Asha,gift,5")


def test_load_entries(tmp_path):
    f = tmp_path / "ledger.txt"
    f.write_text("# header\nAsha,expense,10\n\nBen,payment,4.25\n", encoding="utf-8")
    assert load_entries(f) == [Entry("Asha", Kind.EXPENSE, 1000), Entry("Ben", Kind.PAYMENT, 425)]


def test_load_entries_missing_file_logs_a_warning(tmp_path, caplog):
    with caplog.at_level(logging.WARNING):
        assert load_entries(tmp_path / "nope.txt") == []
    assert "nope.txt" in caplog.text


def test_total_counts_only_expenses_and_is_an_int():
    entries = [Entry("Asha", Kind.EXPENSE, 1000), Entry("Ben", Kind.PAYMENT, 400), Entry("Cy", Kind.EXPENSE, 250)]
    assert total(entries) == 1250
    assert isinstance(total(entries), int)
    assert total([]) == 0


def test_find_and_largest():
    entries = [Entry("Asha", Kind.EXPENSE, 1000), Entry("Ben", Kind.PAYMENT, 4000)]
    assert find(entries, "Ben") == entries[1]
    assert find(entries, "Zed") is None
    assert largest(entries) == entries[1]
    assert largest([]) is None


def test_format_entry():
    assert format_entry(Entry("Asha", Kind.EXPENSE, 1250)) == "Asha: expense 12.50"
    assert format_entry(Entry("Ben", Kind.PAYMENT, 5)) == "Ben: payment 0.05"

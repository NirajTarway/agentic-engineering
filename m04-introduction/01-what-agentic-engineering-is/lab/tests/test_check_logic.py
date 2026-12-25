"""Tests for the check script's own parsing (the harness is code too)."""
from check import factor_section, parse_decisions, word_count


def test_parses_em_dash_hyphen_and_colon():
    text = "T1: vibe — a demo nobody keeps\nT2: Engineer - it moves money\nT3. vibe: only my laptop"
    got = parse_decisions(text)
    assert got[1] == ("vibe", "a demo nobody keeps")
    assert got[2] == ("engineer", "it moves money")
    assert got[3] == ("vibe", "only my laptop")


def test_ignores_other_lines_and_last_answer_wins():
    got = parse_decisions("# My decisions\nT4: vibe — first\nrandom text\nT4: engineer — changed my mind")
    assert got == {4: ("engineer", "changed my mind")}


def test_word_count_ignores_placeholder():
    assert word_count("(write here)") == 0
    assert word_count("three real words") == 3


def test_factor_section_found_and_stops_at_next_heading():
    text = "## The one factor that decides it for me\nstakes matter most\n## Other\nignored"
    assert factor_section(text).strip() == "stakes matter most"
    assert factor_section("no such heading") is None

# Solutions: M01-05

## A reference test suite

The reference `tests/test_splitter.py` has: a fixture (`three_equal`), a parametrized table of known splits (equal split; the odd cent goes to the first name, also when the dict order is reversed; largest remainder; zero share; zero amount; one person), a loop proving the parts add up for every amount from 0 to 199, a huge-amount test (`10**18 - 1` between shares 1 and 2: the parts add up and the first is `333333333333333333`), and a parametrized `pytest.raises(ValueError)` test for a negative amount, a negative share, all-zero shares and no shares. `tests/test_cli.py` has a `tmp_path` fixture file, tests for reading shares (comments and blanks skipped) and printing sorted parts (`capsys`), and error exits (1 for bad input or a missing file, 2 for wrong arguments).

### `tests/test_splitter.py`

```python
import pytest

from tallysplit.splitter import split_by_shares


@pytest.fixture
def three_equal() -> dict[str, int]:
    return {"a": 1, "b": 1, "c": 1}


@pytest.mark.parametrize(
    "amount, shares, expected",
    [
        (300, {"a": 1, "b": 1, "c": 1}, {"a": 100, "b": 100, "c": 100}),
        (100, {"a": 1, "b": 1, "c": 1}, {"a": 34, "b": 33, "c": 33}),
        (100, {"c": 1, "b": 1, "a": 1}, {"a": 34, "b": 33, "c": 33}),  # the order people are listed in is irrelevant
        (101, {"a": 1, "b": 2}, {"a": 34, "b": 67}),  # a loses .67 of a cent, b loses .33: a gets the leftover
        (100, {"a": 1, "b": 0}, {"a": 100, "b": 0}),
        (0, {"a": 1, "b": 2}, {"a": 0, "b": 0}),
        (7, {"a": 3}, {"a": 7}),
    ],
)
def test_known_splits(amount, shares, expected):
    assert split_by_shares(amount, shares) == expected


def test_parts_always_add_up(three_equal):
    for amount in range(200):
        assert sum(split_by_shares(amount, three_equal).values()) == amount


def test_huge_amounts_stay_exact():
    amount = 10**18 - 1
    parts = split_by_shares(amount, {"a": 1, "b": 2})
    assert sum(parts.values()) == amount
    assert parts["a"] == 333333333333333333


@pytest.mark.parametrize("amount, shares", [(-1, {"a": 1}), (100, {"a": 2, "b": -1}), (100, {"a": 0, "b": 0}), (100, {})])
def test_bad_input_raises(amount, shares):
    with pytest.raises(ValueError):
        split_by_shares(amount, shares)
```

### `tests/test_cli.py`

```python
import pytest

from tallysplit.cli import main, read_shares


@pytest.fixture
def shares_file(tmp_path):
    path = tmp_path / "shares.txt"
    path.write_text("# who pays\nBen 1\n\nAsha 2\n", encoding="utf-8")
    return path


def test_read_shares_skips_comments_and_blanks(shares_file):
    assert read_shares(shares_file) == {"Ben": 1, "Asha": 2}


def test_prints_parts_sorted_by_name(shares_file, capsys):
    assert main([str(shares_file), "300"]) == 0
    assert capsys.readouterr().out == "Asha 200\nBen 100\n"


def test_errors_have_exit_codes(shares_file, tmp_path, capsys):
    assert main([str(shares_file), "abc"]) == 1
    assert main([str(tmp_path / "missing.txt"), "100"]) == 1
    assert main([]) == 2
    assert "usage" in capsys.readouterr().err
```

Tested: that suite is 17 tests, passes on the real code, and kills all five mutants (m1: 1 test fails; m2: 2; m3: 1, only the huge amount; m4: 2; m5: 1). `python check.py` reaches 16/16. The starter, with only `test_basic.py`, scores 2/16 and every mutant survives.

Two things to notice:

- **m3 (float division) is invisible until the amount is huge.** Every ordinary amount is exact in a float. Only `10**18 - 1` breaks it. This is what "test the boundary values" means for numbers: check the largest value you promise to support.
- **m2 and m5 are invisible without `pytest.raises`.** They are *missing validation*. A suite with no tests for invalid input never notices that validation was removed.

## Reference `TEST_NOTES.md`

> **The hardest mutant.** Mutant m3, the float arithmetic one. Every ordinary test passed against it, because floats are exact for small numbers. Only a test with an amount near ten to the eighteen made the parts stop adding up, so I added `test_huge_amounts_stay_exact`.
>
> **A test I rejected or fixed.** An agent first wrote a test that compared the output to the same arithmetic written out again in the test, which can only agree with itself. I replaced it with fixed, hand-checked expected values in the parametrize table.
>
> **What my tests cannot tell me.** They do not prove that the tie-break rule is what the users wanted, or that the command line behaves well on very large files; they only prove the code does what the spec says for the cases I thought of.

## Exercise answers

1. pytest shows the `assert` line, then `where` lines with the value of each side (`assert {...} == {...}`), and a diff of the two. Typical: you read the diff, not the whole traceback.
2. A tautology kills **zero** mutants: it passes on the real code *and* on every mutant. That is the signature of a test that cannot fail.
3. Example: `[:leftover + 1]` hands out one cent too many, so the parts no longer add up. Tested: this mutant is easy to kill: 11 of the 17 tests in the reference suite fail (even 300 cents between three equal shares gets a stray cent). A subtler mutant of your own (say, one that only misbehaves on ties) is a better exercise: if yours survives, the missing test is an exact-value test at a tie.
4. Typical agent suites have several *useful* tests, a few *redundant* ones (the same case with different names), and one or two that mirror the code. The mutants you invent are the better judge: the ones it misses show its blind spots.
5. Sketch: `for amount in range(501): for shares in TABLES: parts = split_by_shares(amount, shares); assert sum(parts.values()) == amount and min(parts.values()) >= 0`. It cannot kill m1 or m4: they give the leftover cents to the wrong people, but the parts still add up. It kills m3 only if you include a huge amount. It does kill a mutant such as "leftover given to everyone", which a few examples can miss. The honest lesson: a property is *another* way to look, not a replacement for exact examples.

## Self-check

1. pytest rewrites plain `assert` statements to show both sides, so no helper methods are needed.
2. `parametrize` for one behaviour over many input rows; a fixture for set-up (a file, an object) that several tests share.
3. Without it, a test meant to check an error can pass when no error happens at all. `pytest.raises` fails the test if the error is not raised (and fails it if a different error is).
4. A copy of the code with one deliberate bug. If it survives (all tests pass), your suite has a hole exactly where the bug is.
5. It can only agree with the code, so it cannot catch an error in the formula itself.

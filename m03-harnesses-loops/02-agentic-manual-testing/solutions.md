# Solutions: M03-02

Try the exercises first. Agent output varies; this is one valid answer.

## Lab: scenarios


| # | What I ran (exact command) | What I expected | What happened | Verdict |
|---|---|---|---|---|
| 1 | `tally --file t.json add Asha Pizza 12.50` then `list` | one line, total 12.50 | one line, total 12.50 | ok |
| 2 | `tally --file t.json add Asha Pizza abc` | exit 2, short error | `error: not a number: 'abc'`, exit 2 | ok |
| 3 | `tally --file t.json add Asha Pizza 12.345` | an error, or exactly 12.345 kept | "added", and `list` shows 12.34: half a cent silently lost | BUG |
| 4 | `tally --file e.json list` with a 0-byte `e.json` | no expenses, total 0.00 | `JSONDecodeError` traceback | BUG |
| 5 | `tally --file t.json add Asha Pizza inf` | short error | `OverflowError` traceback | BUG |
| 6 | `tally --file nodir/t.json add Asha Pizza 5` | short error | `FileNotFoundError` traceback | BUG |
| 7 | `tally --file c.json list` with `{bad` inside | short error | `JSONDecodeError` traceback | BUG |

## Lab: regression tests

`tests/test_manual_findings.py`

```python
"""Regression tests for bugs found by using Tally by hand."""
import pytest

from tally.cli import dollars_to_cents, main


@pytest.mark.parametrize("text", ["12.345", "0.001", "inf", "-inf", "nan"])
def test_amount_with_too_many_decimals_or_not_finite_is_rejected(text):
    with pytest.raises(ValueError):
        dollars_to_cents(text)


def test_add_with_three_decimals_exits_2_and_saves_nothing(tmp_path, capsys):
    f = tmp_path / "t.json"
    assert main(["--file", str(f), "add", "Asha", "Pizza", "12.345"]) == 2
    assert not f.exists()
    assert "error" in capsys.readouterr().err


def test_empty_file_means_no_expenses(tmp_path, capsys):
    f = tmp_path / "t.json"
    f.write_text("", encoding="utf-8")
    assert main(["--file", str(f), "list"]) == 0
    assert "0.00" in capsys.readouterr().out


def test_corrupt_file_is_an_error_and_is_not_overwritten(tmp_path, capsys):
    f = tmp_path / "t.json"
    f.write_text("{bad", encoding="utf-8")
    assert main(["--file", str(f), "add", "Asha", "Pizza", "5"]) == 2
    assert f.read_text(encoding="utf-8") == "{bad"
    assert "error" in capsys.readouterr().err


def test_missing_folder_is_an_error_not_a_crash(tmp_path, capsys):
    assert main(["--file", str(tmp_path / "nodir" / "t.json"), "add", "Asha", "Pizza", "5"]) == 2
    assert "error" in capsys.readouterr().err
```

## Lab: the fix (as a diff against the starter)

```diff
--- a/src/tally/cli.py
+++ b/src/tally/cli.py
@@ -14,7 +14,13 @@
 def dollars_to_cents(text: str) -> int:
     """'12.50' -> 1250. Decimal avoids float rounding surprises."""
     try:
-        return int((Decimal(text) * 100).to_integral_value())
+        amount = Decimal(text)
+        if not amount.is_finite():
+            raise ValueError(f"not a number: {text!r}")
+        cents = amount * 100
+        if cents != cents.to_integral_value():
+            raise ValueError(f"at most 2 decimal places, got {text!r}")
+        return int(cents)
     except InvalidOperation:
         raise ValueError(f"not a number: {text!r}") from None
 
@@ -34,14 +40,18 @@
     sub.add_parser("list", help="show all expenses")
     args = parser.parse_args(argv)
 
-    expenses = load(args.file)
+    try:
+        expenses = load(args.file)
+    except (ValueError, OSError) as err:
+        print(f"error: {err}", file=sys.stderr)
+        return 2
     if args.command == "add":
         try:
             expenses = add_expense(expenses, args.payer, args.description, dollars_to_cents(args.amount))
-        except ValueError as err:
+            save(args.file, expenses)
+        except (ValueError, OSError) as err:
             print(f"error: {err}", file=sys.stderr)
             return 2
-        save(args.file, expenses)
         print(f"added: {args.payer} paid {args.amount} for {args.description}")
     else:
         for e in expenses:
--- a/src/tally/expenses.py
+++ b/src/tally/expenses.py
@@ -34,7 +34,13 @@
     """Read expenses from a JSON file; a missing file means no expenses yet."""
     if not path.exists():
         return []
-    return [Expense(**item) for item in json.loads(path.read_text(encoding="utf-8"))]
+    text = path.read_text(encoding="utf-8")
+    if not text.strip():
+        return []  # an empty file means no expenses yet
+    try:
+        return [Expense(**item) for item in json.loads(text)]
+    except (ValueError, TypeError) as err:
+        raise ValueError(f"{path} is not a valid Tally data file ({err})") from None
 
 
 def save(path: Path, expenses: list[Expense]) -> None:
```

With these changes `python check.py` shows `16/16 checks passed` and `pytest` shows `28 passed`; the 5 new tests (9 test cases once parametrised) fail on the original code in 8 cases; only `nan` was already handled.

## Exercise 1
Example: the tests only used well-formed data files (`tmp_path` starts with no file at all, so an *empty* file never occurred) and amounts with at most two decimals. Tests encode what the author imagined; manual use found what they did not.

## Exercise 2
"Show me the exact command and the real output, pasted." Then run it yourself. A description of a test is not a test result.

## Exercise 3
Any five with real output pass. Typical findings: a name containing a comma works; a very long description wraps the table; a read-only file gives a `PermissionError` (an `OSError`, so the fixed code reports it cleanly).

## Exercise 4
Either answer is fine if justified. Accepting `1e3` is harmless but surprising; most teams would reject it with a test. What matters is that the decision is **written down and tested**.

## Exercise 5
A script is good at repeating a check exactly. It cannot judge whether a message is clear, or notice an odd layout or a slow response.

## Self-check
1. Tests only cover what their author thought of.
2. It goes somewhere the happy path does not: empty, huge, missing, malformed.
3. A test that never failed may not detect the bug.
4. The exact command and its real output.
5. Whether it feels right: clarity, surprise, layout, speed.

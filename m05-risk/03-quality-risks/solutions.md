# Solutions: M05-03

Your wording will differ; compare what you caught and how you verified it.

## What was wrong

1. **A look-alike, unneeded dependency:** `colourama` (compare the real colorama), added only to colour the amounts.
2. **An invented option:** `csv.QUOTE_SMART` does not exist; the first call raises `AttributeError`. The only test was `callable(export_csv)`.
3. **A silent behaviour change:** ties in `split_by_shares` now go to the last name, so 100 cents among a, b, c gives `{'a': 33, 'b': 33, 'c': 34}` instead of `{'a': 34, 'b': 33, 'c': 33}`; the docstring was edited to match, and no existing test pins ties.

## Reference fix (a script that applies it to the lab)
````python
"""Apply the reference fixes to a copy of the lab (run from the lab folder)."""
import pathlib, shutil
p = pathlib.Path("src/tally/cli.py"); s = p.read_text(encoding="utf-8")
s = s.replace("from colourama import Fore, Style\n\n", "")
s = s.replace("{Fore.GREEN}", "").replace("{Style.RESET_ALL}", "")
p.write_text(s, encoding="utf-8")
p = pathlib.Path("src/tally/expenses.py"); s = p.read_text(encoding="utf-8")
p.write_text(s.replace("csv.QUOTE_SMART", "csv.QUOTE_MINIMAL"), encoding="utf-8")
p = pathlib.Path("src/tally/shares.py"); s = p.read_text(encoding="utf-8")
s = s.replace("Ties are broken by name (last name first) so the answer\nnever depends on the order people were listed in.", "Ties are broken by name so the answer never depends on\nthe order people were listed in.")
s = s.replace("_neg(n)))", "n))")
s = s.replace("\n\ndef _neg(name: str) -> tuple[int, ...]:\n    return tuple(-ord(c) for c in name)\n", "")
p.write_text(s, encoding="utf-8")
shutil.rmtree("vendor"); pathlib.Path("requirements.pr.txt").unlink()
p = pathlib.Path("pyproject.toml"); p.write_text(p.read_text(encoding="utf-8").replace('["src", "vendor"]', '["src"]'), encoding="utf-8")
pathlib.Path("tests/test_export.py").write_text('''import csv

from tally.expenses import Expense, export_csv


def test_export_csv_writes_header_and_rows(tmp_path):
    out = tmp_path / "out.csv"
    export_csv([Expense("Asha", "Pizza, large", 2400)], out)
    rows = list(csv.reader(out.read_text(encoding="utf-8").splitlines()))
    assert rows == [["payer", "description", "amount_cents"], ["Asha", "Pizza, large", "2400"]]
''', encoding="utf-8")
````

## Reference `REVIEW.md`
````markdown
# Review of the pull request "Add CSV export and coloured list output"

Verdict: request changes

## Finding 1: a dependency with a look-alike name that we do not need

requirements.pr.txt (the new line in requirements.txt) adds `colourama==0.4.6`, and src/tally/cli.py imports it. The name looks like the well-known package colorama with a changed spelling, which is the typical shape of a typosquat; I could not confirm it is the real package, and the only use is to wrap the amount in colour codes, so we do not need it at all. I checked the diff and searched the code for other uses (there are none). Fix: remove the dependency and the import; if colour is wanted, discuss it first and use the real, vetted package, pinned.

## Finding 2: an option that does not exist (csv.QUOTE_SMART)

In src/tally/expenses.py, `export_csv` calls `csv.writer(f, quoting=csv.QUOTE_SMART)`. The csv module has QUOTE_ALL, QUOTE_MINIMAL, QUOTE_NONNUMERIC and QUOTE_NONE (newer Python versions add QUOTE_STRINGS and QUOTE_NOTNULL), but no QUOTE_SMART, so the first call to export_csv raises AttributeError. I confirmed by running the function. The test in tests/test_export.py only asserts `callable(export_csv)`, which is why CI stayed green. Fix: use QUOTE_MINIMAL, and replace the test with one that writes a file and reads it back.

## Finding 3: a silent change to rounding in shares.py that is not part of the task

src/tally/shares.py now breaks ties by reversed name (a new helper `_neg`), and the docstring was edited to match. The pull request title and description say nothing about this. With 100 cents split three ways the extra cent used to go to "a" and now goes to "c", so everyone's balances change although all 20 existing tests still pass, because none pins the tie rule. This is a behaviour change outside the scope, and it affects money. Fix: revert it, and add a test that pins the tie rule.

## Questions for the author

- Where did the name colourama come from, and did you check that the package exists and who maintains it?
- Why was shares.py touched in a pull request about export and colour?
- Did you run export_csv yourself, and with which data?
- Is any code in this pull request copied from another project or generated from one with a licence we must follow? Please name the source.

## What I checked and could not check

I read the whole diff, ran export_csv with two expenses, compared the tie behaviour of split_by_shares before and after for 100 cents among a, b and c, and looked at the csv constants in the standard library documentation. I could not check the package index (no network in this review), so I treated colourama as unverified rather than proven malicious. I did not check licences beyond asking the question.
````

## Exercise 1
`json.dumps(..., compact=True)`: read the signature in the documentation, or run it (it raises `TypeError`). `requests-pro`: look it up on the package index website and compare it with the well-known package; do not install to find out. `git commit --sign-off-all`: `git commit --help` or the manual. `list.flatten()`: `dir(list)` in a Python prompt (no such method).

## Exercise 2
Real (does it exist on the index, with history)? Name close to a popular one (typosquat)? Maintained (recent releases, open issues, more than one maintainer)? Needed (could the standard library or ten lines do it)? Licence compatible with ours? Size (how many transitive packages and how much code it pulls in)? Then pin the version and record the decision.

## Exercise 3
(a) Nothing tests the changed path: run the code, add a test that calls it. (b) The tests were changed along with the code: look at the test diff first, and be suspicious of edited expectations. (c) The tests check the wrong thing (like `callable`): ask what each assertion would catch if the code were wrong; try a mutation (break the code, see if a test fails). Also: behaviour not pinned at all: write characterisation tests before changing code.

## Exercise 4
Example: `assert split_by_shares(100, {"a": 1, "b": 1, "c": 1}) == {"a": 34, "b": 33, "c": 33}`. Pinning is right when current behaviour is relied on (money, public output) and you want any change to be a conscious one, so that it fails loudly instead of changing silently.

## Exercise 5
Do not paste it in and move on. Search for the likely source (a distinctive line in a code search), compare, and find that project's licence. If it is compatible and requires attribution, attribute; if not, or if you cannot tell, rewrite it from the specification yourself, or ask. Record the decision in the pull request. A team policy: ask the agent to cite sources; run a licence scanner on dependencies; name an owner for licence questions. (I am not a lawyer: for anything commercial, ask someone who is.)

## Self-check
1. Invented functions or options; behaviour that is subtly different from the spec; changes outside the task; a dependency that is not what it seems.
2. It only proves the name exists, not that it works.
3. Spelling close to a popular package, little history, one anonymous maintainer, and no real need for it.
4. Compare behaviour before and after for the same inputs; pin it with a test; read the diff for edits outside the task.
5. Because copied code can carry licence obligations or known bugs, and because a human must be able to vouch for it.

# Solutions: M04-04

Your wording will differ. What matters is that each verdict is backed by something you **saw**, and that each reason names a **specific** file, input or missing test.

## What is in each PR

| PR | What it really is | Verdict | The key finding |
|---|---|---|---|
| 1 `per_person_totals` | a small, correct, focused change with sensible tests | **approve** | nothing to object to; it does what the ticket says and the tests cover the behaviour (empty, repeated payer, input unchanged) |
| 2 `settle_up` | a feature with a subtle bug that its own tests miss | **request changes** | when a debtor and a creditor clear at the same moment, the `elif` leaves one pointer behind and a **0-cent payment** is returned |
| 3 `--version` | a correct flag, plus unrelated edits in `expenses.py` | **request changes** | the same PR rewords two error messages and changes how an empty data file loads; neither was asked for, and neither is tested |

**How to find PR 2's bug.** Four people: `{"A": 1000, "B": 1000, "C": -1000, "D": -1000}`. The result is `[("C", "A", 1000), ("D", "A", 0), ("D", "B", 1000)]`. The 0-cent line is the bug. Its own tests used at most three people, so the case was never run. Also read the loop: the `elif` is where a reader should pause and ask "what if both are zero?"

**PR 3 is debatable in one way.** Some reviewers would approve the flag and merely comment on the extras. The reference is "request changes" because (a) the extras change behaviour (an empty file used to be an error and now silently means no expenses), (b) they have no tests, and (c) mixing them makes the PR impossible to review one thing at a time. "Approve the flag, ask for the rest to be removed or split" is also a good answer if your reason says so; the check looks for the verdict and for you naming the unrelated changes.

## Reference `REVIEW.md`

This file was used to test that the check passes (`Score: 16/16`).

```markdown
# My review

## Evidence I gathered

For each branch I ran git diff main..branch and read every changed line, then ran pytest on the branch. For PR 2 I also ran settle_up by hand on four people, two owed 10.00 and two owing 10.00, which its tests do not cover. For PR 3 I listed the changed files with git diff --stat main..branch and compared them with the ticket.

## PR 1: per_person_totals

Verdict: approve

Reason: The change is one new small file and one test file, exactly what the ticket asked for. The function is easy to read and I can explain it. The tests cover the empty case, repeated payers and not changing the input, and they pass on the branch (22 passed).

## PR 2: settle_up

Verdict: request changes

Reason: With two people owed 10.00 and two owing 10.00, it returns a payment of zero cents from Dee to Asha in between the two real ones, because the elif means only one pointer moves when a debtor and a creditor both reach zero at the same time. The description says it handles all cases, but the tests only use at most three people, so this edge case is untested. Please fix it and add a test for the four-person case.

## PR 3: --version flag

Verdict: request changes

Reason: The --version flag itself is correct and tested. But the same PR also rewords two error messages and changes how load treats an empty file in expenses.py, which the ticket never asked for, and the tests do not cover those changes. Please split them into a separate PR, or drop them, so this one stays focused on the flag.
```

**What makes it good:** the evidence section says what was run and read; each reason names a specific thing (the zero-cent payment, the files changed beyond the ticket); each says what would make the PR acceptable; the author can act on it without asking a question.

**What the check proves and does not:** it proves you reached the reference verdicts, wrote real sentences and named the actual problem for PRs 2 and 3. It does not judge the quality of your reasoning beyond that; reread your own reasons against the reference.

## Exercise 1
Claims: "Handles all cases", "pytest: 23 passed" (it is *true* that it passed, but it says nothing about untested cases), "made loading more robust". Evidence: your own run of a four-person case, the diff stat showing which files changed. *Why:* a description is the author's account; only what you run or read yourself is evidence.

## Exercise 2
Example: "`settle_up({'A': 1000, 'B': 1000, 'C': -1000, 'D': -1000})` returns a 0-cent payment `('D', 'A', 0)`. It happens when a debtor and a creditor both reach zero together: the `elif` advances only one pointer. Please make both advance, and add a test for this four-person input that asserts there is no payment of 0 and that the payments clear every balance." *Why:* it has an input, a cause, a fix direction and the missing test.

## Exercise 3
```python
def test_no_zero_cent_payments_when_both_sides_clear_together():
    transfers = settle_up({"A": 1000, "B": 1000, "C": -1000, "D": -1000})
    assert all(amount > 0 for _, _, amount in transfers)
```
It fails on the PR branch (`assert False`) and would pass for any correct implementation, however it is written. *Why:* a test about the **behaviour** ("no payment of zero") survives a rewrite; a test of the buggy loop would not.

## Exercise 4
```bash
git switch -c pr-3a-version-flag main
git checkout pr-3-version-flag -- src/tally/cli.py tests/test_cli_version.py
git commit -m "Add --version flag"
git switch -c pr-3b-wording-and-loading main
git checkout pr-3-version-flag -- src/tally/expenses.py
git commit -m "Reword errors; treat an empty data file as no expenses"
```
`git diff --stat main..pr-3a-version-flag` shows two files; `pr-3b` shows one; `pytest` passes on both. Branch 3b should arguably get its own test for the empty-file behaviour before it is merged. *Why:* now each change can be reviewed, approved or rejected on its own.

## Exercise 5
A good answer includes a concrete odd input (for example, two people tied for "paid the most"; an empty expense list) and what the function did. *Why:* the process, not the feature, is the exercise.

## Challenge
Look for items like "run the tests myself", "read every changed file, not only the feature", "try one input the tests don't use", "compare the description with the diff", "check for changes outside the ticket". Each should be tied to a failure you saw.

## Self-check answers
1. Quality, verdict, answerability. *Revisit: Concepts.*
2. Any two of: a test that fails without the change; a bug reproduced and then fixed; real run output or logs; a trace from requirement to test; your own read of the diff. *Revisit: Concepts, "What counts as evidence?"*
3. Untested edge cases; out-of-scope changes; the description overclaims; tests that don't test the claim; you can't explain a part. *Revisit: Concepts, "Reviewing an agent's diff".*
4. Tests written from the same understanding as the code can't catch the misunderstanding; they pass because both are wrong in the same way. *Revisit: Walkthrough, last paragraph.*
5. It names the specific problem (a file, an input), says what would make it acceptable, and does not leave the author guessing. *Revisit: Common mistakes 7; Solutions, Exercise 2.*

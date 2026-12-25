# Lab: from one vague sentence to a checkable spec

The request is one sentence: *"Let people settle up with as few payments as possible."* You will write the spec, turn three criteria into tests **yourself**, let an agent implement against the spec, and then find out how well your spec held up against reference tests you have not seen.

Read `REQUEST.md` first.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
git init -b main && git add -A && git commit -m "baseline"
pytest
```

**What you should see:** `19 passed`.

### Hide the reference tests

The reference tests in `holdout/` must stay **out of the agent's sight**, as in M03-02. Move the folder next to the project and commit:

```bash
mv holdout ../tally-holdout              # macOS/Linux/Git Bash
Move-Item holdout ..\tally-holdout       # Windows PowerShell
git add -A && git commit -m "hide reference tests"
```

> **Risk note.** The agent edits files in step 5. Work on a branch (`git switch -c settle-up`), keep approvals on ask-first, and never let it edit anything in `tests/` that you wrote.

## Steps

1. **You:** copy `SPEC.template.md` to `SPEC.md`. Write a goal, scope, non-goals, inputs and outputs, rules and edge cases. Ask yourself what "few" means, what to do with bad input, whether a zero balance can appear in a payment, and what happens when two people clear at the same moment. Where the request is silent, **decide** and write it down.
2. **You:** write at least **six acceptance criteria**, at least four in *Given / when / then* form, each checkable by a test.
3. **You:** copy `MY_TESTS.template.py` to `tests/test_my_spec.py` and replace the placeholder with **three real tests** for three of your criteria. They should fail now (`pytest` reports `No module named 'tally.settle'`).
4. **You:** commit the spec and your tests. This is the contract.
5. **Agent:** give it `SPEC.md` and ask it to implement `settle_up` in `src/tally/settle.py` so that **your tests pass**. Ask for a plan first; answer its questions in `SPEC.md` (not only in the chat). It must not edit any test.
   *What you should see:* a new `src/tally/settle.py`, your three tests green.
6. **You:** review the diff against your spec, one criterion at a time. Is every criterion satisfied by the code, even those you did not write a test for?
7. **You:** now bring the reference tests back: copy `../tally-holdout/test_reference.py` into `tests/` and run `pytest`. If some fail, **do not edit the reference tests**. Ask: which criterion was missing or unclear in my spec? Add it to `SPEC.md`, add a test of your own for it, and have the agent fix the code.
8. **You:** `pytest`, then `python check.py`.
   *What you should see:* `Score: 13/13`.

Do not copy `holdout/test_stretch_minimal.py` into `tests/` unless you are doing the challenge in `exercises.md`: it asks for something a simple method cannot do.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ all tests pass | read the first failing test's name: it says which behaviour your spec did not pin down |
| ✘ ...unchanged | something edited a protected file; or you have not yet copied `test_reference.py` into `tests/` |
| ✘ SPEC.md section | each heading needs real sentences (the check says how many words) |
| ✘ at least 6 acceptance criteria | numbered items of 6+ words; the placeholder line does not count |
| ✘ Given/When/Then | four criteria need the words *given*, *when* and *then* |
| ✘ tests/test_my_spec.py | three test functions, each with an `assert` or `pytest.raises` |

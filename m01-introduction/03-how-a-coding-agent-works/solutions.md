# Solutions: M01-03

Your runs will differ from these. What matters is that your observations are **concrete** (names, inputs, outputs) and that you can say **what you would change in the prompt or spec**.

## Example runs

**These four files were written by hand to illustrate the kinds of variation that happen. They are not recorded agent runs.** Your agent's runs will look different, and may agree with each other more (or less). They were used to test that the check passes (`Score: 13/13`).

`runs/run1.py`: a Decimal-based version.

```python
"""Convert money text typed by a person into whole cents."""
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation


def parse_amount(text: str) -> int:
    cleaned = text.strip().replace("$", "").replace(",", "").strip()
    if not cleaned:
        raise ValueError("empty amount")
    try:
        value = Decimal(cleaned)
    except InvalidOperation:
        raise ValueError(f"not an amount: {text!r}") from None
    if not value.is_finite():
        raise ValueError(f"not an amount: {text!r}")
    return int((value * 100).to_integral_value(rounding=ROUND_HALF_UP))
```

`runs/run2.py`: a float-based version.

```python
def parse_amount(text: str) -> int:
    t = text.strip().lstrip("$")
    return int(round(float(t) * 100))
```

`runs/run3.py`: a regex version.

```python
import re

_PATTERN = re.compile(r"^\$?\s*(-?)(\d+(?:[.,]\d{1,2})?)$")


def parse_amount(text: str) -> int:
    m = _PATTERN.match(text.strip())
    if not m:
        raise ValueError(f"cannot read amount: {text!r}")
    sign, number = m.groups()
    whole, _, frac = number.replace(",", ".").partition(".")
    cents = int(whole) * 100 + int(frac.ljust(2, "0") or 0)
    return -cents if sign else cents
```

`runs/run4_overloaded.py`: a version that swallows errors, as a stand-in for a run that lost part of the request.

```python
def parse_amount(text: str) -> int:
    try:
        return int(round(float(text.strip().replace("$", "")) * 100))
    except ValueError:
        return 0
```

The comparison table `check.py` printed for these files:

```text
  input       run1              run2              run3              run4_overloaded
  '1,000.50'  100050            ValueError        ValueError        0
  '12,50'     125000            ValueError        1250              0
  '-5'        -500              -500              -500              -500
  '1e3'       100000            100000            ValueError        100000
  '3.456'     346               346               ValueError        346
  '$ 3'       300               300               300               300
```

## Reference `OBSERVATIONS.md`

```markdown
# Observations

## Run 1

The agent read the project, then wrote a Decimal-based parse_amount in a new file. It stripped the dollar sign and removed every comma, and it rounds extra decimals half-up. It also added two tests of its own that I did not ask for.

## Run 2

A much shorter answer: a three-line function using float and round, with no checks for bad input beyond what float raises. It passes the clear cases, but I would not trust floats for money, and it reads like it never looked at the rest of the project.

## Run 3

The agent used a regular expression and wrote a comment explaining it. It treats a comma followed by two digits as a decimal comma, so 12,50 gives 1250 cents, and it rejects things like 1e3 and 3.456 that the other runs accept.

## Overloaded run

With the long facilities report pasted in first, the agent produced a function that wraps everything in try and except and returns 0 for bad input. That breaks the rule that abc must raise ValueError, and it never mentioned the report. It seems to have lost the details of the request.

## What varied

The structure (Decimal, float or regex), the choice of whether 12,50 is twelve dollars fifty or twelve thousand and fifty dollars, the handling of three decimals and of scientific notation, and the amount of extra work such as comments and unrequested tests. Same prompt, three quite different programs.

## What stayed the same

All three normal runs passed the four clear cases and rejected abc and the empty string. Every run understood the dollar sign and the leading space. The core idea of turning text into integer cents was identical.

## What I keep and why

I keep run 1, the Decimal version, but I have to decide what a comma means and fix it, because 12,50 silently becoming 125000 cents is dangerous. I would write that decision into the spec before asking again, and I would not accept run 4 at all.
```

**What makes it good:** it names the *approach* of each run, the *specific input* where they disagree, and what the author **decided** and would write into the spec. It does not claim the overload *caused* run 4's behaviour; one sample cannot show that.

**What the check proves and does not:** that the tests pass for the version you kept, that every run file loads and defines `parse_amount`, and that each section has real sentences. It cannot judge your conclusions.

## Exercise 1
Example: Read: *the request and the project files*; Plan: *"I'll add amounts.py and a test"*; Act: *write_file amounts.py*; Observe: *pytest output*; Repeat: *fix a failing case*. *Why:* seeing your own run as a loop shows where a wrong early step would propagate.

## Exercise 2
For `12,50`: run 1 read it as 125000 (comma removed), run 3 as 1250. A good choice is to reject it unless the spec says otherwise, because a silent wrong amount is worse than an error. *Why:* where the spec is silent, choose the failure that is visible.

## Exercise 3
A better prompt names the cases: "A comma followed by exactly three digits is a thousands separator; any other comma is an error; negative amounts are allowed; more than two decimals raise ValueError." If the runs now agree on every probe, the spec carried the information. If they still differ, find which sentence was ambiguous. *Why:* variation shrinks where the spec is explicit.

## Exercise 4
Six runs show a pattern at most. For a real conclusion you would need many more runs per condition, and a fixed scoring method (M03-08). *Why:* the randomness that causes variation also causes lucky and unlucky samples.

## Exercise 5
Typical: after several unrelated tasks, early rules ("always add a test") are followed less. Fix: restate the rule in a project instruction file (M02-03) rather than the chat, or start a fresh session per task. *Why:* an instruction file is re-read at the start of every session; a chat message is only one item among thousands of lines.

## Challenge
Look for guides that are actionable ("run the tests yourself and read the summary line") and tied to one of your own runs, not generic cautions.

## Self-check answers
1. Read, plan, act (with a tool), observe, repeat. *Revisit: Concepts, "The loop".*
2. The limited amount of text the model considers at once. Early instructions are forgotten or diluted; unrelated text steals focus; it repeats itself. *Revisit: Concepts, "The context window".*
3. The model chooses among likely outputs with some randomness, and the context differs slightly each run. *Revisit: Concepts, "Why output varies".*
4. Any three of: invented APIs, overconfidence, silent scope creep, guessing unstated requirements, drifting in long sessions. *Revisit: Concepts, "Strengths and weaknesses".*
5. Run the tests yourself and read the result; read the diff; check it did not weaken or skip tests. *Revisit: Common mistakes 4; M03-06.*

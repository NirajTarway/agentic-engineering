# Lab: a no-agent kata

You will fix a small Tally bug **by hand**, with only the tests and a debugger, and keep a learning log. Then (optionally) you compare your fix with an agent's. The point is not to avoid agents; it is to keep the skill of finding a bug yourself, so that you can tell when the agent is wrong.

**The rule of the kata:** no agent, no web search for the answer, until your fix passes. Looking up Python's documentation for `divmod` or `//` is fine.

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate      Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python check.py
```

**What you should see:** `pytest` ends with `4 failed, 23 passed`, and `check.py` ends with `2/12 checks passed`.

## Steps

1. **You:** run `pytest` and read the four failures. Copy `LEARNING_LOG.template.md` to `LEARNING_LOG.md` and write your **Prediction** *before* you open any source file: what is probably wrong?
2. **You:** find the bug. Use a debugger or `breakpoint()` (`python -m pytest -x --pdb` stops at the first failure) and look at the values inside `cents_to_dollars`. Notice which of the eight cases already pass, and ask why. Write the **Debugging trail** as you go.
3. **You:** fix `cents_to_dollars` in `src/tally/cli.py`. Money stays in whole cents: no floats, no true division. Do not edit `tests/test_negative_money.py`.
4. **You:** `pytest` passes? Write **Root cause**, **My fix** and **Explain it back** (to a teammate, without code).
5. **You (optional, only now):** give your agent the failing tests, in a fresh copy, and compare its fix with yours in **Agent comparison**. Same idea? Did it touch the tests? Did it keep integers? If you do not use an agent, write "no agent used" and what you would check.
6. **You:** write **Next week's kata**: one small thing you will do by hand, and how you will know it went well.
7. **You:** `python check.py`.
   *What you should see:* every line ✔, `12/12 checks passed`.

## If the check fails

| Line | Meaning |
|---|---|
| ✘ the kata's tests are unchanged | you edited the tests: restore them and fix the code |
| ✘ the fix also works for amounts the tests do not list | your fix handles the listed cases only: try -2, -101, -123456789 yourself |
| ✘ money stays in whole cents | you used a float or `/`: use `divmod` or `//` and `%` on the absolute value |
| ✘ 'Root cause' ... names the real reason | explain what `//` and `%` do with negative numbers |

## Honest limits

One kata does not keep a skill: the habit does (see the lesson). The check can confirm your fix and that the log's headings are filled in; it cannot tell whether you really worked without an agent. That part is honour: nobody is being graded.

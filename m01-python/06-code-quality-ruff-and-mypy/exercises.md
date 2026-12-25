# Exercises: M01-06

1. **See each tool alone.** Introduce one defect of each kind into a scratch copy: an unused variable (lint), a badly spaced line (format), `return "x"` in a function declared `-> int` (types). Evidence: which of `ruff check`, `ruff format --check` and `mypy` catches which, and which does not (a table).
2. **Change a rule on purpose.** Turn on `select = ["ALL"]` in a scratch copy and run ruff. Evidence: the number of findings, three rules you would *keep*, three you would *turn off* with a reason each. Why is "ALL" a poor default for a team?
3. **Read an automatic fix.** Run `python -m ruff check --fix` on a scratch copy and `git diff` (or compare folders). Evidence: one fix that is obviously safe, and one you would want to read twice.
4. **Review an agent's setup.** Ask an agent: "Set up linting, formatting and type checking for this project." Evidence: its config, with every line that *turns something off* highlighted, and your verdict on each (acceptable with a reason, or not).
5. **Challenge: a rule worth adding.** Pick one ruff rule family beyond the six (for example `SIM`, `C4`, `PT` for pytest style, or `S` for security smells). Enable it on the lab package, count the findings, fix or justify each. Evidence: the rule family, the findings, your decisions, and whether you would keep it.

## Self-check

1. What does each of linter, formatter and type checker catch that the others do not?
2. Why choose rule families explicitly instead of trusting the defaults?
3. What are the three honest answers to a finding? Name one dishonest one.
4. Why must `checks.py` exit non-zero on failure, and how do you *prove* it does?
5. Why is "all checks pass" not enough to trust an agent's setup?

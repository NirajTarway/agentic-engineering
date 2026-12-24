# Exercises: M05-04

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): three levels
Ask for (or write) explanations of `compute_balances` at three levels: one sentence; for a new teammate; line by line. What does each level help with?

## Exercise 2 (medium): fix an explanation
Take the sample's wrong claim C2 and rewrite it so that it is true and still useful, with the counterexample as evidence.

## Exercise 3 (medium): make a small change
Without the agent, change `settle_up` so that ties between equal debtors are broken by name **descending**. Predict which tests and which quiz answers change before you run anything. Then run, and compare.

## Exercise 4 (medium): comprehension debt
Your team merged 15 agent-written pull requests this month and each was reviewed by "looks fine". Explain what comprehension debt is, how you would measure it (hint: ask each person to explain a module they did not write, without tools), and one habit that keeps it small.

## Exercise 5 (hard): a walkthrough for a bigger module
Pick a module of 300+ lines in a project you know. Plan a *linear walkthrough* in layers (entry points, data shapes, the main flow, the edge cases) and name three claims you would verify by running code.

## Self-check
1. What is comprehension debt, and why does it grow quietly?
2. Why verify an explanation by running code?
3. What kinds of claims are most often wrong?
4. Why answer the quiz without the agent?
5. How is "I can explain it" different from "I can change it safely"?

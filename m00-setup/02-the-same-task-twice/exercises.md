# Exercises: M00-02

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): rewrite a vague criterion
Turn each into a checkable criterion: (a) "Rounding should be handled well." (b) "Bad input should be OK." (c) "It should be fast." **Evidence:** three sentences in `EX1.md`, each a statement a test could prove true or false (for (c), say what number you would measure).

## Exercise 2 (easy): read your round 1 diff
Open the diff from your `vibe` branch. List every line you would question in a review. **Evidence:** `EX2.md` with the line, the question, and whether a hidden test caught it.

## Exercise 3 (medium): a fourth edge case
Name an edge case the 23 hidden tests do *not* cover (look at the inputs: what about a name that is an empty string? a share that is a float, or a boolean?). Write the criterion and a failing test for it in `tests/test_my_edge.py`. **Evidence:** the test, run once and failing, then passing after the fix.

## Exercise 4 (medium): swap the tie rule
Change your spec so leftover cents go to the *first person listed* instead of by name. What does that do to the "however the people are listed" criterion? **Evidence:** a paragraph in `EX4.md` naming which criterion now conflicts and what you would pick, and why.

## Exercise 5 (hard): let the tests argue back
Ask the agent to write the criteria and tests **from your round 1 code**. Compare them to your round 2 spec. **Evidence:** a table with what each caught that the other missed. Explain why tests derived from code are a weaker check.

## Challenge
Repeat the experiment on a different small feature of your choice in a project of yours (a copy): a vibe round and an engineered round, a holdout you write *before* round 1 and don't show the agent. **Evidence:** a `COMPARE.md` with the same rows and an honest conclusion, including a case where the quick round was enough.

## Self-check (5 questions)
1. What is an acceptance criterion, and what makes "works well" not one?
2. Why keep hidden tests away from the agent?
3. 100 cents split three equal ways: what must the three parts add up to, and why does `round()` on each part fail?
4. In the engineered round, who decides who pays the extra cent?
5. Round 1 passed all your visible tests. Name two things you can still not say about the code.

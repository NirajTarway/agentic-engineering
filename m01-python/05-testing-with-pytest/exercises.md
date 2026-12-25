# Exercises: M01-05

1. **Read a failure.** Change one expected value in one of your tests so it is wrong, run it, and read pytest's output. Evidence: the part of the output that shows both sides of the comparison. Put the value back.
2. **A tautology.** Write a test for `split_by_shares` that can *never* fail (hint: compute the expected value with the same formula). Run it against all five mutants. Evidence: the test, and how many mutants it killed. Then delete it.
3. **Your own mutant.** Make a sixth mutant: copy `splitter.py` to `mutants/m6_....py` with *one* small bug of your choosing (for example `by_remainder[:leftover]` becomes `by_remainder[:leftover + 1]`). Does your suite catch it? Evidence: the mutant, and the result. If it survives, write the test.
4. **Review an agent's tests.** Ask an agent to write tests for a small function of yours (not Tally). Evidence: for each test, one of *useful*, *redundant* or *can't fail*, with a reason; and which mutant of your own making it missed.
5. **Challenge: a property.** Instead of examples, test a promise over many inputs: for every amount from 0 to 500 and every share table in a list of ten you choose, the parts add up to the amount and no part is negative. Use a loop or `parametrize`. Evidence: the test, and a mutant it kills that your example tests did not (build one if needed). (The library `hypothesis` automates this idea; you do not need it.)

## Self-check

1. Why does `assert` need no special methods like `assertEqual`?
2. When do you use `parametrize`, and when a fixture?
3. What does `with pytest.raises(ValueError):` protect against?
4. What is a mutant, and what does it mean if one survives?
5. Why is a test that recomputes the expected value with the code's own formula weak?

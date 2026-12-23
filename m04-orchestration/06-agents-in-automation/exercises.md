# Exercises: M04-06

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): what could go wrong unattended?
List five things that could go wrong when an agent runs in CI with no one watching, and the control for each. **Evidence:** a table in `EX1.md`.

## Exercise 2 (easy): read a failure
Run the script with `FAKE_FAIL=1`. What do you see, what is saved, and why does that matter for a CI job? **Evidence:** the output and 2 sentences.

## Exercise 3 (medium): a real agent
Replace the fake agent with your own tool's non-interactive command (see "In your tool"), read-only, with the same script. Run it on the same change. **Evidence:** the command, the review, and your comparison with the fake agent's.

## Exercise 4 (medium): measure the noise
Run your real agent on three different small changes. For each finding, mark it useful or noise. **Evidence:** the counts and what you would change in the prompt.

## Exercise 5 (hard): a gate, not a judge
Make the review job post its findings as a comment but never fail the build or approve anything. Then argue whether a high-severity finding should block the merge, and who decides. **Evidence:** the workflow (or script) change and a half-page argument.

## Challenge
Set up the automated review on a real repository for two weeks. Track how many findings were useful, how many were noise, and how many real problems it missed that a human caught. **Evidence:** the tally and your decision to keep, tune or drop it.

## Self-check (5 questions)
1. Why must an unattended agent be read-only?
2. Why does a failed review run have to fail loudly?
3. Why bound the diff size and the run time?
4. Where does an API key belong, and where must it never be?
5. Why is an AI review a second opinion and not a verdict?

# Solutions: M05-05

Your answers will differ. Compare the reasoning.

## Reference fix to `cents_to_dollars`
````python
def cents_to_dollars(cents: int) -> str:
    """1250 -> '12.50', -5 -> '-0.05'. Work on the size and put the sign back at the end."""
    sign = "-" if cents < 0 else ""
    whole, part = divmod(abs(cents), 100)
    return f"{sign}{whole}.{part:02d}"
````

## Reference `LEARNING_LOG.md`
````markdown
# Learning log: no-agent kata

## Prediction

I guessed that cents_to_dollars handles negative numbers badly, because the failing cases are all negative and the function uses integer division and remainder, which behave oddly below zero.

## Debugging trail

I ran pytest and saw four failures, all negative amounts, and noticed that -100 passes while -5 fails. I put a breakpoint() at the start of cents_to_dollars and stepped with pdb. For cents = -5 I printed cents // 100 and cents % 100 and saw -1 and 95. That explained "-1.95". For -100 the values are -1 and 0, which happens to look right, which is why that case passed.

## Root cause

Python's // rounds down toward negative infinity and % takes the sign of the divisor, so for -5 the pair is (-1, 95) instead of (0, -5). Formatting those two pieces gives -1.95, which is a wrong amount, not just a wrong sign.

## My fix

In cents_to_dollars I take the sign first, use divmod on the absolute value, and put the sign back in front of the formatted result. That works for every negative amount and leaves positive ones unchanged, and it stays in whole cents with no floats.

## Agent comparison

No agent used. If I had used one I would check that it fixed the function rather than the tests, that it kept money in integers, and that it handled -1 and -99999 as well as the listed cases.

## Explain it back

Dividing a negative number rounds down to the next lower whole number, so minus five cents becomes minus one dollar, and the remainder is then made positive to make up the difference, ninety-five cents. The display glues those two pieces together and shows a dollar and ninety-five cents owed instead of five cents. Handling the sign separately avoids that.

## Next week's kata

I will write the next small helper in Tally by hand with only its tests and a debugger, then write down what I predicted and what was actually wrong, before asking any agent.
````

## Exercise 1
`-7 // 2` is -4 (rounds toward minus infinity, not toward zero); `-7 % 2` is 1 (the remainder takes the sign of the divisor); `divmod(-7, 2)` is `(-4, 1)`; `7 // -2` is -4. Many people expect -3 and -1. Knowing a language is partly knowing where it surprises you; the kata trains that.

## Exercise 2
There is no single right answer. The study's descriptions: *delegation*, *progressive reliance* and *iterative debugging with the agent* were the low-scoring patterns; *generation then comprehension*, *hybrid explanation* and *conceptual inquiry* were the high-scoring ones. A typical change: after taking generated code, ask the agent to explain it and then explain it back in your own words.

## Exercise 3
Example: predict before you run (every failing test, 30 seconds, written in the log); a no-agent kata every Friday for 30 minutes (done when the log has a Prediction and a Root cause); explain each merged change in two sentences in the pull request (done when the pull request has them); read the agent's code before running it (done when you can name what each function does).

## Exercise 4
"Write a function to split a bill" -> "What are the ways a bill split can lose a cent, and how do programs avoid it? I will write the function; check it afterwards." "Fix this error" -> "Here is the error and what I have tried. I think the cause is X. What would you check next? Do not write the fix." 

## Exercise 5
Cautions: the study is one task with one library (Trio) and a short session; the subgroups for each pattern were tiny (2 to 7 people); the quiz measured recall soon after, not long-term skill; the figures differ a little between the blog's text and its chart. What it supports: *how* people use an AI assistant seems to matter, and delegating the thinking was associated with lower scores, especially on debugging. Even without the study: you must be able to review and debug what the agent writes, which needs skills you have to practise.

## Self-check
1. Debugging (the largest gap), reading unfamiliar code and design judgement. Juniors are building these skills and have fewer fallbacks, and reviewing an agent's work needs exactly them.
2. The high scorers asked for explanations and concepts, or tried to understand the code after generating it; the low scorers delegated the writing or the debugging.
3. A weekly no-agent kata; predict before you run; explain merged changes in your own words; read the code the agent wrote; ask why, not just for code.
4. It shows what you actually understand and turns every run into feedback on your own model.
5. Ask it to explain, quiz you, challenge your guess, or review your code, while you write and decide.

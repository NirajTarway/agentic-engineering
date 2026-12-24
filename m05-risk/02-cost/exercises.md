# Exercises: M05-02

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): sources of cost
List four things that make an agent session cost more, and one thing you can do about each.

## Exercise 2 (easy): the quadratic
With `usage_model.py` defaults, how many input tokens does a 20-turn session read? Two 10-turn sessions? A 40-turn session? What happens to the cost of a long session when its turns double?

## Exercise 3 (medium): the hidden cost
A run costs the agent 6 minutes and produces a 400-line diff you need 25 minutes to review. Another approach takes the agent 15 minutes and produces a 60-line diff you review in 5. Which is cheaper in total? What does this say about "the agent is fast"?

## Exercise 4 (medium): when to stop
You are on attempt four of the same failing test, each time with a slightly different fix. List three signs that you should stop and what you do instead (M03-06 can help).

## Exercise 5 (hard): a budget
Write a one-page budget rule for your team: per-task limits (attempts, minutes, context size), what triggers a stop and a restart, who may approve going over, and what you measure each month. Use no money figures.

## Self-check
1. Why does a long session cost more than the same work split up?
2. What is the cost people forget to count?
3. When does parallelism not pay (M04-01)?
4. What can you track when your tool shows no token counts?
5. Why is one run per approach not a benchmark?

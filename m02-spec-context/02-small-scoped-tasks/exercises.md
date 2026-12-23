# Exercises: M02-02

Do the [lab](lab/README.md) first.

## Exercise 1 (easy): horizontal or vertical?
Classify each as a horizontal or vertical slice, and say why: (a) "write all database code for the feature"; (b) "a user can add an expense in EUR and see it listed"; (c) "write all the tests first"; (d) "store the currency on an expense and prove old files still load". **Evidence:** `EX1.md`.

## Exercise 2 (easy): shrink a card
Take this card and split it into three: *"Add currency support: data, conversion, balances and CLI."* **Evidence:** `EX2.md`, three cards in the lab's format.

## Exercise 3 (medium): card 3
Write the card for "balances in one base currency" **in detail** and give it to your agent in a fresh session (do not merge unless you want to). Compare the files it touched with the card. **Evidence:** the card, `git diff --stat`, and a note: drift, or was the card wrong?

## Exercise 4 (medium): reorder
Swap the order of your cards 4 and 5 (CLI input and list output) and say what breaks, or what becomes impossible to test. **Evidence:** `EX4.md`.

## Exercise 5 (hard): measure the cost of size
Take one of your later cards. Do it twice with your agent: once as the card, once as part of a bigger prompt that includes the card **and** the next card. **Evidence:** a table with diff size, files touched, time to review, and number of problems you found; one sentence on which approach you would use for work you must be able to explain.

## Challenge
Plan a feature from one of your own projects as 5 to 7 cards, run the first **three** with an agent, and write a retrospective: where did the plan hold, where did a diff leave its card, and how would you change the cards. **Evidence:** `TASKS.md`, three commits, `RETRO.md`.

## Self-check (5 questions)
1. Give three reasons small tasks work better with agents.
2. What is the difference between a vertical and a horizontal slice?
3. Name the five fields of a task card.
4. A diff touches a file the card did not list. What are the two possible explanations?
5. Why is the agent given only the current card?

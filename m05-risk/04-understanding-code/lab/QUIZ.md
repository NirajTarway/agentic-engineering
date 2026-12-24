# Quiz: answer without the agent

Answer from your understanding of `src/tally/settle.py`. Predict first; you may **run the code afterwards** to learn why you were right or wrong. Do not ask an agent for the answers. Write your answers in `answers.txt`, one per line, like `1: B`.

**Q1.** `compute_balances([Payment("Ben", 100, ("Cy", "Ann", "Ben"))])`: what is Ann's balance in cents?
A) -33  B) -35  C) -34  D) 0

**Q2.** `compute_balances([Payment("Dee", 90, ("Ann", "Ben", "Cy"))])`: Dee paid but is not a participant. What is Dee's balance?
A) 60  B) 0  C) it raises an error  D) 90

**Q3.** `compute_balances([Payment("Ann", 100, ("Ben", "Ben", "Ann"))])`: what is Ben's balance in cents?
A) -50  B) -33  C) -67  D) -100

**Q4.** `settle_up({"x": 5, "y": 3, "z": 3, "p": -6, "q": -5})`: how many transfers does it return?
A) 4  B) 3  C) 5  D) 2

**Q5.** `settle_up({"a": 10, "b": -4})`: what happens?
A) one transfer of 4  B) it returns an empty list  C) it raises `ValueError`  D) one transfer of 10

# Practice page

**Open [index.html](index.html) in a browser.** GitHub shows only its source, so download or clone the repository first and double-click the file. Nothing to install, no network needed, nothing is sent anywhere; your progress stays in your browser.

- **Decisions:** 48 cards, six for each module from M03 to M10. A short situation, three options, and a reason for each of them after you have chosen. Cards you got wrong wait under *To repeat*. Keys: 1, 2, 3 and Enter.
- **Simulators:** the cost of a long session (M08-02), one agent or several (M07-01), the review queue (M06-07, M08-04). The first two also show their formula as a 3D surface that you can turn. They calculate with the formulas shown under each picture. They are not measurements.

**How to use it:** decide before you read the reasons, and say your reason aloud. If you disagree with the card, write down what would have to be different in the situation: that is often the better exercise. In a group: show the situation, let everybody hold up one, two or three fingers, and let two people with different answers explain.

**Maintainers:** the cards are in `cards/*.json`, the page in `template.html`, the formulas in `formulas.js`. Run `python tools/build_practice.py` after a change, and `node practice/test_formulas.mjs` for the formulas.

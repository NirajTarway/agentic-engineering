// node study/src/test_cards.mjs
import assert from "node:assert";
import { answer, DAY, isDue, queue } from "./cards.js";
let s = answer(undefined, true, 0);
assert.deepEqual(s, { level: 1, due: DAY });
s = answer(s, true, DAY);
assert.deepEqual(s, { level: 2, due: 8 * DAY });
s = answer(s, true, 0);
assert.equal(s.due, 30 * DAY);
assert.equal(answer(s, true, 0).level, 3, "stays at a month");
s = answer(s, false, 5);
assert.deepEqual(s, { level: 0, due: 5 }, "forgotten: again today");
assert.ok(isDue(undefined, 0) && isDue(s, 5) && !isDue({ level: 1, due: 10 }, 9));
const cards = ["new", "known", "forgotten"].map((id) => ({ id }));
assert.deepEqual(queue(cards, { known: { level: 1, due: 10 }, forgotten: { level: 0, due: 1 } }, 5).map((c) => c.id), ["forgotten", "new"]);
console.log("ok   flashcard logic");

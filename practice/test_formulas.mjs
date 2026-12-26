// node practice/test_formulas.mjs: the simulators against numbers worked out by hand (and in the labs).
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const code = readFileSync(new URL("./formulas.js", import.meta.url), "utf8");
const f = new Function(code + "; return {sessionTokens, tokensWithFreshStarts, elapsedMinutes, bestAgents, reviewQueue, project, surface};")();

// the numbers of lesson M08-02: one session of 30 turns, and three of 10
assert.equal(f.sessionTokens(30, 4000, 1500), 772500);
assert.equal(f.tokensWithFreshStarts(30, 4000, 1500, 10), 322500);
assert.equal(f.tokensWithFreshStarts(30, 4000, 1500, 30), 772500);
assert.equal(f.tokensWithFreshStarts(25, 4000, 1500, 10), 107500 + 107500 + 35000);
assert.equal(f.sessionTokens(0, 4000, 1500), 0);
// the numbers of lesson M07-01: with the defaults two agents break even only above 131 minutes
assert.ok(f.elapsedMinutes(130, 2, 10, 15, 15) >= 130 && f.elapsedMinutes(131, 2, 10, 15, 15) < 131);
assert.equal(f.elapsedMinutes(600, 4, 10, 15, 15), 40 + 150 + 45 + 60);
assert.equal(f.bestAgents(600, 10, 15, 15), 4);
assert.equal(f.bestAgents(60, 10, 15, 15), 1);
// 8 changes a day, 30 minutes each, 3 hours: 6 are reviewed, 2 more wait every day
assert.deepEqual(f.reviewQueue(8, 30, 3, 3), [2, 4, 6]);
assert.deepEqual(f.reviewQueue(6, 30, 3, 3), [0, 0, 0]);
assert.equal(f.reviewQueue(8, 30, 3).length, 20);
// 3D: the middle stays in the middle, a full turn changes nothing, from above height disappears
const near = (a, b) => a.forEach((v, i) => assert.ok(Math.abs(v - b[i]) < 1e-9, `${a} is not ${b}`));
near(f.project([0.5, 0.5, 0.5], 33, 20), [0, 0, 0]);
near(f.project([0.2, 0.9, 0.4], 10, 20), f.project([0.2, 0.9, 0.4], 370, 20));
near(f.project([1, 0.5, 0.5], 0, 0), [0.5, 0, 0]);
near(f.project([0.5, 0.5, 1], 0, 0), [0, -0.5, 0]);
near(f.project([0.3, 0.3, 0], 25, 90).slice(0, 2), f.project([0.3, 0.3, 1], 25, 90).slice(0, 2));
const s = f.surface([15, 600], [1, 4], (x, y) => f.elapsedMinutes(x, y, 10, 15, 15));
assert.deepEqual(s, { z: [[15, 600], [148.75, 295]], max: 600 });
console.log("ok   practice formulas");

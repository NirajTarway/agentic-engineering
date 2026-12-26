// The three simulators' formulas. Tested by practice/test_formulas.mjs; built into index.html by tools/build_practice.py.

// M08-02: every turn reads the whole session again. The same model as usage_model.py in that lab.
function sessionTokens(turns, start, grow) {
  return turns * start + (grow * turns * (turns - 1)) / 2;
}

// The same work, with a fresh session after every `fresh` turns.
function tokensWithFreshStarts(turns, start, grow, fresh) {
  const full = Math.floor(turns / fresh), rest = turns % fresh;
  return full * sessionTokens(fresh, start, grow) + sessionTokens(rest, start, grow);
}

// M07-01: your elapsed minutes. The same model as tax.py in that lab; one agent alone takes the task itself.
function elapsedMinutes(task, agents, brief, merge, review) {
  if (agents === 1) return task;
  return brief * agents + task / agents + merge * (agents - 1) + review * agents;
}

function bestAgents(task, brief, merge, review, most = 8) {
  let best = 1;
  for (let n = 2; n <= most; n++) {
    if (elapsedMinutes(task, n, brief, merge, review) < elapsedMinutes(task, best, brief, merge, review)) best = n;
  }
  return best;
}

// M06-07, M08-04: changes waiting for a review at the end of each day.
function reviewQueue(perDay, minutesEach, hoursPerDay, days = 20) {
  const capacity = (hoursPerDay * 60) / minutesEach, waiting = [];
  let q = 0;
  for (let d = 0; d < days; d++) {
    q = Math.max(0, q + perDay - capacity);
    waiting.push(q);
  }
  return waiting;
}

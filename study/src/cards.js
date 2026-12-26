// When does a card come back? Kept apart from the page so that study/src/test_cards.mjs can test it.
export const DAYS = [0, 1, 7, 30]; // level 0: again today; then after a day, a week, a month
export const DAY = 24 * 60 * 60 * 1000;
export function answer(old, knew, now) {
  const level = knew ? Math.min((old ? old.level : 0) + 1, DAYS.length - 1) : 0;
  return { level, due: now + DAYS[level] * DAY };
}
export function isDue(state, now) {
  return !state || state.due <= now;
}
// due cards first (those you forgot before new ones), then nothing: a card that is not due stays away
export function queue(cards, states, now) {
  const due = cards.filter((c) => isDue(states[c.id], now));
  return [...due.filter((c) => states[c.id]), ...due.filter((c) => !states[c.id])];
}

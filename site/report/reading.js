// A reading from its 9 digits. The cartridge's QR code carries the same (src/qr.inc, tools/qr.py): three by
// chance, and the three stones, 00 to 68, by their places in the three rows. Each digit after the third has the
// scrambled one before it and the one three before added, less the tens. That keeps a link from being read at a
// glance. It is not a lock: whoever has the link can open it.
import D from "./data.js";

const ten = (v) => ((v % 10) + 10) % 10;
export const bags = D.bags;
export const rune = (n) => ({ number: n, ...D.runes[n] });
export const bagOf = (n) => D.bags.findIndex((b) => n >= b.first && n < b.first + b.count);

// three different stones from one bag?
const drawn = (hand) => hand.length === 3 && new Set(hand).size === 3 && bagOf(hand[0]) >= 0 && hand.every((n) => bagOf(n) === bagOf(hand[0]));

export function link(hand, key = [0, 0, 0].map(() => Math.floor(Math.random() * 10))) {
  const out = [...key];
  for (const v of hand.flatMap((n) => [Math.floor(n / 10), n % 10])) out.push(ten(v + out.at(-1) + out.at(-3)));
  return out.join("");
}

// the three stones, or null if no cartridge could have drawn them
export function parse(t) {
  if (typeof t !== "string" || !/^\d{9}$/.test(t)) return null;
  const c = [...t].map(Number), p = c.slice(3).map((v, i) => ten(v - c[i + 2] - c[i]));
  const hand = [0, 2, 4].map((i) => p[i] * 10 + p[i + 1]);
  return drawn(hand) ? hand : null;
}

// What it says: { bag, parts: [{ place, rune, at, of, says }] }
export function tell(t) {
  const hand = parse(t), bag = bagOf(hand[0]), { first, count } = D.bags[bag];
  return { bag, parts: hand.map((n, i) => ({ place: D.places[i], rune: rune(n), at: n - first + 1, of: count, says: D.runes[n].says[i] })) };
}

// The web page's readings against the cartridge's Python, and the shelf that keeps them.
//   node tests/test_report.mjs [HOW MANY READINGS]
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { parse, tell, link } from "../site/report/reading.js";
import { put, take, back, read, merge, pack, MOST } from "../site/report/shelf.js";

const root = join(dirname(fileURLToPath(import.meta.url)), ".."), same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
let ok = true;
const say = (good, text) => { ok &&= good; console.log((good ? "  ok    " : "  FAIL  ") + text); };
const flat = (s) => s.toUpperCase();

const cases = JSON.parse(execFileSync("python3", ["tools/web_data.py", "--cases", process.argv[2] || "3000"], { cwd: root, maxBuffer: 1 << 28 }));
const wrong = cases.filter((c) => {
  const t = tell(c.code), parts = t.parts;
  return !(same(parse(c.code), c.hand) && link(c.hand, c.key) === c.code && t.bag === c.bag && same(parts.map((p) => flat(p.rune.name)), c.names)
    && same(parts.map((p) => `${p.at} OF ${p.of}`), c.where) && same(parts.map((p) => flat(p.says)), c.says) && parts.every((p) => p.rune.old && p.rune.now && p.rune.lines.length));
});
say(!wrong.length, `${cases.length} readings: the bag, the three stones, their places in the row and their words ${wrong.slice(0, 2).map((c) => c.code)}`);
const three = [23, 0, 7];
say(["", cases[0].code.slice(1), cases[0].code + "0", "abc", null, 5, link([1, 1, 2]), link([1, 2, 30]), link([1, 2, 69]), link([70, 71, 72])].every((t) => !parse(t)), "links no cartridge could make are refused: a stone twice, two bags, no such stone");
say(new Set(Array.from({ length: 50 }, () => link(three))).size > 30 && Array.from({ length: 50 }, () => link(three)).every((t) => same(parse(t), three)), "the same stones make a different link each time, and it reads back the same");

const box = { m: {}, getItem(k) { return this.m[k] ?? null; }, setItem(k, v) { this.m[k] = String(v); } }, valid = (t) => !!parse(t);
const a = put(box, "t", { code: cases[0].code, asked: " Cake? " }), b = put(box, "t", { code: cases[1].code });
say(same(read(box, "t").map((r) => r.id), [b.id, a.id]) && a.asked === "Cake?", "saved readings are listed, the newest first");
put(box, "t", { ...a, asked: "More cake?" });
say(read(box, "t").length === 2 && read(box, "t").find((r) => r.id === a.id).asked === "More cake?", "saving again changes the one there");
const file = pack("t", read(box, "t"), (r) => tell(r.code)), gone = take(box, "t", a.id);
say(gone && read(box, "t").length === 1, "one is deleted");
back(box, "t", gone);
say(read(box, "t").length === 2 && read(box, "t")[1].id === a.id, "and put back where it was");
take(box, "t", a.id);
say(same(merge(box, "t", file, valid), { added: 1, had: 1, bad: 0 }) && read(box, "t").length === 2, "the archive brings it back, and nothing twice");
const evil = JSON.stringify({ reports: [{ id: 5, code: a.code }, { id: "x", code: "1111111" }, { id: "y", code: a.code, asked: "n".repeat(500), extra: "<b>" }, { id: "z" }, null] });
const got = merge(box, "t", evil, valid), y = read(box, "t").find((r) => r.id === "y");
say(got.added === 1 && got.bad === 4 && y.asked.length <= MOST && !("extra" in y), "an archive's bad lines are left out");
let threw = 0;
for (const t of ["not a file", "{}", "[]"]) try { merge(box, "t", t, valid); } catch { threw++; }
say(threw === 3, "a file that is not an archive is refused");
box.m.t = "broken{";
say(read(box, "t").length === 0, "storage that cannot be read is an empty shelf");
process.exit(ok ? 0 : 1);

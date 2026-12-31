// report.html: the digits after the # become the cartridge's reading, and readings are kept on a shelf in the browser.
import { parse, tell, link, rune, bags } from "./reading.js";
import * as shelf from "./shelf.js";

const KEY = "runon-2600-readings", $ = (id) => document.getElementById(id), SVG = "http://www.w3.org/2000/svg";
const valid = (t) => !!parse(t);
let box = null, shown = null;               // shown: { id, code, asked }
try { box = window.localStorage; } catch { /* a browser may refuse */ }

function el(tag, text, props) {             // text is always text: a question may hold anything
  const e = document.createElement(tag);
  if (text) e.textContent = text;
  return Object.assign(e, props);
}
function shape(tag, at) {
  const e = document.createElementNS(SVG, tag);
  for (const k in at) e.setAttribute(k, at[k]);
  return e;
}
function say(text, label, act) {
  const n = $("notice");
  n.replaceChildren(document.createTextNode(text));
  if (label) n.append(Object.assign(el("button", label, { type: "button" }), { onclick: () => { n.hidden = true; act(); } }));
  n.hidden = false;
}
const inside = (r) => tell(r.code).parts.map((p) => p.rune.name).join(", ");

// ---------------------------------------------------------------- the pictures
// A rune is straight strokes on a grid 7 across and 13 down, the cartridge's own (tools/runes.py).
function cut(r, made, small) {
  const s = shape("svg", { viewBox: "0 0 100 150", class: `piece ${made}`, role: "img", "aria-label": `The rune ${r.name}, on a piece of ${made}` });
  s.append(shape("rect", { x: 3, y: 3, width: 94, height: 144, rx: { stone: 34, wood: 6, bone: 20 }[made], class: "body" }));
  for (const line of r.lines) s.append(shape("polyline", { points: line.map(([x, y]) => `${(23 + x * 9).toFixed(1)},${(24 + y * 8.5).toFixed(1)}`).join(" "), class: "cut" }));
  if (small) s.setAttribute("aria-hidden", "true");
  return s;
}

// ---------------------------------------------------------------- the reading
function part(p, i, made) {
  const s = el("section", "", { className: `pair part-${i + 1}` }), d = el("div"), r = p.rune;
  d.append(el("h2", p.place), el("h3", `${r.name}: ${r.means[0].toLowerCase() + r.means.slice(1)}`), el("p", p.says, { className: "says" }), el("p", r.old), el("p", r.now),
    el("p", `It stood for ${r.letter}, and is number ${p.at} of the ${p.of} in its row.`, { className: "small" }));
  if (r.misused) d.append(el("p", "Hate groups have used this shape as a badge. Here it is a letter with a name.", { className: "small" }));
  s.append(cut(r, made), d);
  return s;
}
function draw() {
  const r = shown;
  $("big").href = "https://runon.retroverse.studio/" + (r ? "#" + r.code : "");
  $("report").hidden = !r;
  $("howto").hidden = !!r;
  if (!r) return;
  const t = tell(r.code), bag = bags[t.bag], mine = t.parts.map((p) => p.rune.number);
  $("title").textContent = r.asked || "Your reading";
  document.title = `${r.asked || "Your reading"}: RUNON for the Atari 2600`;
  $("asked").value = r.asked || "";
  $("bag").textContent = `Three pieces of ${bag.made}, from the bag of ${bag.name.replace("The", "the")}.`;
  $("parts").replaceChildren(...t.parts.map((p, i) => part(p, i, bag.made)));
  $("rowname").textContent = bag.name;
  $("about").textContent = bag.about + " Yours are marked.";
  $("row").replaceChildren(...Array.from({ length: bag.count }, (_, i) => {
    const n = bag.first + i, at = mine.indexOf(n), li = el("li", "", { className: at < 0 ? "" : `mine part-${at + 1}` });
    li.append(cut(rune(n), bag.made, true), el("span", rune(n).name));
    if (at >= 0) li.append(el("small", t.parts[at].place));
    return li;
  }));
  $("sharing").hidden = $("copying").hidden = false;
  $("copied").textContent = "";
}

// ---------------------------------------------------------------- the shelf
function stock() {
  const all = box ? shelf.read(box, KEY).filter((r) => r && valid(r.code)) : [];
  $("none").hidden = all.length > 0;
  $("export").disabled = !all.length;
  $("list").replaceChildren(...all.map((r) => {
    const li = el("li"), d = el("div"), a = el("a", r.asked || inside(r), { href: "#" + r.code });
    a.onclick = (e) => { e.preventDefault(); open(r); };
    d.append(a, el("small", (r.asked ? inside(r) + ". " : "") + "Saved " + new Date(r.saved).toLocaleDateString()));
    const b = el("button", "Delete", { type: "button" });
    b.setAttribute("aria-label", "Delete " + (r.asked || inside(r)));
    b.onclick = () => {
      const gone = shelf.take(box, KEY, r.id);
      if (shown && shown.id === r.id) shown.id = null;
      stock();
      if (gone) say(`Deleted: ${r.asked || inside(r)}`, "Undo", () => { shelf.back(box, KEY, gone); if (shown && !shown.id && shown.code === r.code) shown.id = r.id; stock(); });
    };
    li.append(d, b);
    return li;
  }));
  return all;
}
function open(r) {
  shown = { ...r };
  history.pushState(null, "", "#" + r.code);
  $("notice").hidden = true;
  draw();
  scrollTo(0, 0);
  $("title").focus({ preventScroll: true });
}
function fromLink() {
  const t = location.hash.slice(1);
  shown = null;
  $("notice").hidden = true;
  if (/^\d+$/.test(t)) {
    if (valid(t)) shown = (box && shelf.read(box, KEY).find((r) => r.code === t)) || { id: null, code: t, asked: "" };
    else say("That link does not hold a reading this page knows. Try pointing the camera at the code again.");
  }
  draw();
}

$("keep").onsubmit = (e) => {
  e.preventDefault();
  try {
    shown = shelf.put(box, KEY, { ...shown, asked: $("asked").value });
    draw();
    stock();
    say("Saved on this device.");
  } catch { say("This browser will not store anything for this page, so the reading cannot be saved. You can still print it, or keep the link."); }
};
$("print").onclick = () => print();

// ---------------------------------------------------------------- stones of your own
bags.forEach((b, i) => $("which").append(el("option", `${b.name}, ${b.count} runes`, { value: i })));
function choices() {
  const b = bags[+$("which").value];
  $("three").replaceChildren(...["How it is", "The snag", "To try"].map((place, k) => {
    const l = el("label", place), c = el("select"), show = el("span", "", { className: "peep" });
    for (let i = 0; i < b.count; i++) c.append(el("option", `${rune(b.first + i).name} (${rune(b.first + i).letter})`, { value: b.first + i }));
    c.selectedIndex = k;
    c.onchange = () => { show.replaceChildren(cut(rune(+c.value), b.made, true)); $("notice").hidden = true; };
    c.onchange();
    l.append(c, show);
    return l;
  }));
}
$("which").onchange = choices;
choices();
$("lay").onsubmit = (e) => {
  e.preventDefault();
  const hand = [...$("three").querySelectorAll("select")].map((c) => +c.value);
  if (new Set(hand).size < 3) {
    say("Two of those are the same stone, and there is only one of each in a bag.");
    $("notice").scrollIntoView({ block: "center" });
    return;
  }
  open({ id: null, code: link(hand), asked: "" });
};

// ---------------------------------------------------------------- the archive
$("export").onclick = () => {
  const a = el("a", "", { download: `runon-readings-${new Date().toISOString().slice(0, 10)}.json` });
  a.href = URL.createObjectURL(new Blob([shelf.pack(KEY, stock(), (r) => tell(r.code))], { type: "application/json" }));
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 10000);
};
$("import").onclick = () => $("file").click();
$("file").onchange = async () => {
  const f = $("file").files[0];
  $("file").value = "";
  if (!f) return;
  try {
    const n = shelf.merge(box, KEY, await f.text(), valid);
    stock();
    say(`${n.added} added` + (n.had ? `, ${n.had} already here` : "") + (n.bad ? `, ${n.bad} could not be read` : "") + ".");
  } catch { say("That file is not an archive from this page, or the browser will not store it. Nothing was changed."); }
};
$("copy").onclick = () => {
  const address = location.origin + location.pathname + "#" + shown.code, tell = (t) => { $("copied").textContent = t; };
  if (!navigator.clipboard) return tell("Copy the address at the top of the browser.");
  navigator.clipboard.writeText(address).then(() => tell("Copied."), () => tell("Copy the address at the top of the browser."));
};
addEventListener("hashchange", fromLink);
addEventListener("popstate", fromLink);
fromLink();
stock();

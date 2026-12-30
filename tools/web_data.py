"""What the web page needs to give the cartridge's own readings, and the longer words.

    python3 tools/web_data.py                       writes site/report/data.js
    python3 tools/web_data.py --cases 300           readings and what is right for them, for tests/test_report.mjs

The short words are the cartridge's, from the files it is built from. It has only capitals; the page has small letters
too. The longer ones are in words/runes.txt.
"""
import json, os, random, re, sys

import data, qr, runes

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NAMES = r"\b(i|king frodi|frodi|loki|tyr|ing|normans)\b"
# Hate groups have taken up these shapes, so each says so, and says what it is here.
MISUSED = {"home", "elk", "madr", "yr", "tir", "sowilo", "sol"}
BAGS = [("The Elder Futhark", "stone", "The oldest row we know of, 24 runes, from before the Vikings. It is named after its first six letters. No poem about it survives, and its names were worked out by scholars from the later rows."),
        ("The Younger Futhark", "wood", "The row the Vikings used. The language had more sounds by then, and they managed with fewer letters: 16. A Norwegian poem and an Icelandic one have a verse for each."),
        ("The Anglo-Saxon runes", "bone", "The row used in England, which grew longer as English changed. These are the 29 in the Old English rune poem, which has a verse for each.")]


def small(text):
    """A capital at the start of each sentence, for I, and for names"""
    t = re.sub(NAMES, lambda m: m[0].title(), text.lower())
    return re.sub(r"(^|[.?!] |: |^\")([a-z])", lambda m: m[1] + (m[2].upper() if m[1] != ": " else m[2]), t)


def longer():
    """-> for each rune in order, (what its name meant, what to do with it)"""
    row, out = None, {}
    for line in open(os.path.join(ROOT, "words", "runes.txt"), encoding="ascii"):
        line = line.strip()
        if line.startswith("["):
            row = line[1:-1]
        elif line and line[0] != "#":
            name, old, now = [p.strip() for p in line.split("|")]
            assert (row, name) not in out and old.endswith((".", "?")) and now.endswith((".", "?")), line
            out[row, name] = old, now
    assert list(out) == [(r[0], r[2]) for r in runes.RUNES], set(out) ^ {(r[0], r[2]) for r in runes.RUNES}
    return list(out.values())


def everything():
    more, says = longer(), data.readings()
    out = []
    for i, (row, shape, name, letter, means) in enumerate(runes.RUNES):
        r = {"name": name.title(), "letter": letter.lower(), "means": small(means), "lines": runes.SHAPES[shape], "says": [small(t) for t in says[i]], "old": more[i][0], "now": more[i][1]}
        if shape in MISUSED:
            r["misused"] = True
        out.append(r)
    lens = [len(r) for _, r in runes.ROWS]
    return {"places": [p.capitalize() for p in data.PLACES], "bags": [{"name": n, "made": m, "about": a, "first": sum(lens[:i]), "count": lens[i]} for i, (n, m, a) in enumerate(BAGS)], "runes": out}


def cases(count):
    rng, out = random.Random(5), []
    for _ in range(count):
        s = rng.randrange(3)
        first, n = sum(len(r) for _, r in runes.ROWS[:s]), len(runes.ROWS[s][1])
        hand, key = [first + v for v in rng.sample(range(n), 3)], [rng.randrange(10) for _ in range(3)]
        out.append({"code": qr.message(hand, key), "key": key, "hand": hand, "bag": s, "names": [runes.RUNES[i][2] for i in hand],
                    "where": [data.place(i).split(", ")[1].strip() for i in hand], "says": [data.readings()[i][p] for p, i in enumerate(hand)]})
    return out


if __name__ == "__main__":
    if sys.argv[1:2] == ["--cases"]:
        print(json.dumps(cases(int(sys.argv[2]))))
    else:
        with open(os.path.join(ROOT, "site", "report", "data.js"), "w") as f:
            f.write("// Made by tools/web_data.py from the cartridge's own words, and words/runes.txt. Do not edit.\nexport default "
                    + json.dumps(everything(), ensure_ascii=False, indent=0) + ";\n")

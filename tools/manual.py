"""The three tables of runes in MANUAL.md, the three rows on the front page, and a picture of each rune, from the tables that the cartridge is made from.

    python3 tools/manual.py             writes site/img/rune-*.svg, the tables between the manual's markers,
                                       and the rows between the ones in site/index.html
"""
import os, re

import runes, web_data

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MADE = {"ELDER": ("#b4b2ac", 34), "YOUNGER": ("#a26b35", 6), "SAXON": ("#ded0a4", 20)}      # stone, wood and bone


def picture(row, shape):
    fill, r = MADE[row]
    cuts = "".join(f'<polyline points="{" ".join(f"{23 + x * 9:g},{24 + y * 8.5:g}" for x, y in line)}"/>' for line in runes.SHAPES[shape])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 150"><rect x="3" y="3" width="94" height="144" rx="{r}" fill="{fill}"/>'
            f'<g fill="none" stroke="#5a0a06" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">{cuts}</g></svg>\n')


def main():
    path = os.path.join(ROOT, "MANUAL.md")
    text, more, tables = open(path).read(), web_data.longer(), {}
    for (row, shape, name, letter, means), (old, _) in zip(runes.RUNES, more):
        f = f"rune-{row.lower()}-{name.lower()}.svg"
        open(os.path.join(ROOT, "site", "img", f), "w").write(picture(row, shape))
        t = tables.setdefault(row, ["| | Rune | Letter | What the name meant, and what its verse says |", "| --- | --- | --- | --- |"])
        t.append(f'| <img src="site/img/{f}" alt="" width="40" height="60"> | {name.title()} | {letter.lower()} | {old} |')
    for row, t in tables.items():
        text, n = re.subn(rf"(<!-- {row} -->\n).*?(<!-- end -->)", lambda m: m[1] + "\n" + "\n".join(t) + "\n\n" + m[2], text, flags=re.S)
        assert n == 1, row
    open(path, "w").write(text)


def rows():
    """The three rows on the front page. Each opens by itself, and shuts the others."""
    path, out = os.path.join(ROOT, "site", "index.html"), []
    for k, ((row, rs), (name, _, _)) in enumerate(zip(runes.ROWS, web_data.BAGS)):
        out.append(f'    <details name="row"{"" if k else " open"}><summary>{name}<span>{len(rs)} runes</span></summary>\n    <ul>')
        for i, (_, n, letter, means) in enumerate(rs):
            out.append(f'      <li><img src="img/rune-{row.lower()}-{n.lower()}.svg" width="60" height="90" alt="" loading="lazy">'
                       f'<b>{n.title()}</b>{i + 1}. {letter.lower()}<i>{web_data.small(means)}</i></li>')
        out.append("    </ul></details>")
    text = open(path).read()
    text, n = re.subn(r"(<!-- runes -->\n).*?(<!-- /runes -->)", lambda m: m[1] + "\n".join(out) + "\n" + m[2], text, flags=re.S)
    assert n == 1
    open(path, "w").write(text)


if __name__ == "__main__":
    main()
    rows()

"""The three tables of runes in MANUAL.md, and a picture of each rune, from the tables that the cartridge is made from.

    python3 tools/manual.py             writes site/img/rune-*.svg, and the tables between the manual's markers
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


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""A poster of the three rows of runes.

    python3 tools/poster.py OUT_DIR

Writes, in OUT_DIR:
  runon-poster-a3.pdf     all 69, each with its name, its letter and what the name means, and how to do it with pebbles. A3, and it
                          prints well at A2
  poster-small.jpg        a small one for the web page

The strokes, the names and the meanings are the cartridge's, from tools/runes.py, and the headings are in its own lettering.
Every rune has its name and its place in its row, as everywhere else in this project.
Chrome makes the PDF, so every stroke stays sharp at any size. Needs Pillow, pypdf, Chrome and pdftoppm.
"""
import base64, io, os, subprocess, sys, tempfile

from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

import runes, title
from how import glyph
from manual import MADE
from palette import rgb
from web_data import BAGS, small

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
SITE = "runon-2600.retroverse.studio"
NIGHT, PAPER, SOFT, GOLD = "#0b1a1c", "#f3ead6", "#a9b8ac", "#f0b45c"
NAME = ["#90fc90", "#80e880", "#75e7c2", "#65b7d9", "#6f9ae8"]           # the title's northern lights, for its five letters
BLURB = {"ELDER": "The oldest row, from before the Vikings. No poem about it survives, so its names were worked out from the later ones.",
         "YOUNGER": "The Vikings' row. Fewer letters for more sounds, and they managed. Two old poems have a verse for each.",
         "SAXON": "The English row. These are the 29 in the Old English poem, which has a verse for each."}
CARE = ("Runes were letters, and people wrote their names with them. Hate groups wear some of them as badges. This is not that. "
        "A question mark means that scholars are not sure either.")
STEPS = [("ASK", "Think of a question. One that begins with what or how is best."),
         ("SHAKE", "Paint one row on flat pebbles, and put them in a sock."),
         ("DRAW", "Take out three without looking, one at a time."),
         ("READ", "How it is. The snag. Something to try. You do the joining up.")]


def dots(rows, colour, dot):
    """Rows of # and . as an SVG, each dot `dot` mm wide"""
    w, h = len(rows[0]), len(rows)
    path = "".join(f"M{x} {y}h1v1h-1z" for y, r in enumerate(rows) for x, c in enumerate(r) if c == "#")
    return (f'<svg width="{w * dot:.3f}mm" height="{h * dot * 8 / 7:.3f}mm" viewBox="0 0 {w} {h}" preserveAspectRatio="none" '
            f'shape-rendering="crispEdges"><path fill="{colour}" d="{path}"/></svg>')


def line(text):
    """A line in the cartridge's lettering, 5 rows, the letters set close together"""
    return [".".join(p) for p in zip(*map(glyph, text))]


def piece(row, shape):
    fill, r = MADE[row]
    cuts = "".join(f'<polyline points="{" ".join(f"{23 + x * 9:g},{24 + y * 8.5:g}" for x, y in ln)}"/>' for ln in runes.SHAPES[shape])
    return (f'<svg viewBox="0 0 100 150"><rect x="3" y="3" width="94" height="144" rx="{r}" fill="{fill}"/>'
            f'<g fill="none" stroke="#5a0a06" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">{cuts}</g></svg>')


def squirrel():
    """The title screen's picture, without the name, as the console colours it"""
    top, g = title.NAME_ROW + 13, title.picture(5)
    im = Image.new("RGB", (title.W, title.H - top))
    for y in range(top, title.H):
        for x, v in enumerate(g[y]):
            im.putpixel((x, y - top), rgb((title.HUE if v else title.BACK)[title.ZONE[y]]))
    f = io.BytesIO()
    im.save(f, "PNG")
    return f'<img class="s" src="data:image/png;base64,{base64.b64encode(f.getvalue()).decode()}">'


def fonts():
    out = ""
    for weight, f in ((400, "alegreya-sans-latin-400-normal"), (700, "alegreya-sans-latin-700-normal")):
        with open(os.path.join(ROOT, "site", "fonts", f + ".woff2"), "rb") as b:
            out += f"@font-face {{ font-family:'Alegreya Sans'; font-weight:{weight}; src:url(data:font/woff2;base64,{base64.b64encode(b.read()).decode()}); }}"
    return out


def poster():
    body = ""
    for (row, rs), (name, made, _) in zip(runes.ROWS, BAGS):
        cells = "".join(f'<div class="r">{piece(row, shape)}<b>{n.title()}</b><span>{i + 1}. {letter.lower()}</span><i>{small(means)}</i></div>'
                        for i, (shape, n, letter, means) in enumerate(rs))
        cells += {"YOUNGER": squirrel(), "SAXON": f'<p class="w">{CARE}</p>'}.get(row, "")
        body += f'<section class="{row.lower()}"><div class="t">{dots(line(name.upper()), GOLD, .95)}<p>{BLURB[row]}</p></div><div class="g">{cells}</div></section>'
    how = "".join(f"<div>{dots(line(t), GOLD, .8)}<p>{p}</p></div>" for t, p in STEPS)
    title = "".join(dots(glyph(ch), c, 3) for ch, c in zip("RUNON", NAME))
    return f"""<style>{fonts()} @page {{ size:297mm 420mm; margin:0; }} body {{ margin:0; }} svg {{ display:block; }} p {{ margin:0; }}
main {{ width:297mm; height:420mm; background:{NIGHT}; color:{PAPER}; font:400 4.1mm/1.25 'Alegreya Sans'; display:flex; flex-direction:column; align-items:center; justify-content:space-between; box-sizing:border-box; padding:11mm 13mm 8mm; overflow:hidden; -webkit-print-color-adjust:exact; }}
.n {{ display:flex; gap:3mm; }}
section {{ width:100%; }} .t {{ display:flex; align-items:center; justify-content:space-between; gap:9mm; margin-bottom:4mm; }} .t svg {{ flex:none; }} .t p {{ max-width:140mm; text-wrap:balance; }}
.g {{ display:grid; grid-template-columns:repeat(12,1fr); gap:3.6mm 1mm; }}
.r {{ display:flex; flex-direction:column; align-items:center; text-align:center; line-height:1.12; }}
.r svg {{ width:12.6mm; margin-bottom:1.3mm; }} .r b {{ font-size:3.8mm; }} .r span {{ color:{SOFT}; font-size:3.3mm; }} .r i {{ font-size:3.5mm; }}
.h {{ display:grid; grid-template-columns:repeat(4,1fr); gap:7mm; width:100%; }} .h p {{ margin-top:2.2mm; }}
.t p {{ text-align:right; }}
.younger .g {{ grid-auto-flow:row; }} .younger .r:nth-child(n+9) {{ grid-row:2; }} .s {{ grid-column:9 / 13; grid-row:1 / 3; width:86mm; height:50.5mm; justify-self:end; align-self:center; border-radius:2mm; image-rendering:pixelated; }}
.w {{ grid-column:7 / 13; align-self:center; color:{SOFT}; text-wrap:balance; }}
footer {{ display:flex; flex-direction:column; align-items:center; gap:2.6mm; }}</style>
<main><div class="n">{title}</div>{body}<div class="h">{how}</div>
<footer>{dots(line("IT IS FOR FUN. IT PREDICTS NOTHING."), PAPER, .5)}{dots(line(SITE.upper()), GOLD, .5)}</footer></main>"""


def chrome(html, out):
    with tempfile.TemporaryDirectory() as d:
        page = os.path.join(d, "page.html")
        with open(page, "w") as f:
            f.write('<!doctype html><meta charset="utf-8">' + html)
        for go in (1, 2, 3):                                # a busy computer can make it give up, or be slow to close
            if os.path.exists(out):
                os.remove(out)
            try:
                subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={d}/profile{go}",
                                f"--print-to-pdf={out}", "file://" + page], check=True, capture_output=True, timeout=60)
            except subprocess.SubprocessError:
                pass
            if subprocess.run(["pdfinfo", out], capture_output=True).returncode == 0:       # it is written, and whole
                return
        sys.exit("Chrome did not write the poster")


def main(out):
    out = os.path.abspath(out)
    os.makedirs(out, exist_ok=True)
    pdf = os.path.join(out, "runon-poster-a3.pdf")
    chrome(poster(), pdf)
    made = PdfWriter(clone_from=PdfReader(pdf))             # Chrome rounds the page up, which leaves a white line at the edge
    for page in made.pages:
        wide, high = 297 * 72 / 25.4, 420 * 72 / 25.4
        top = float(page.mediabox.top)
        page.mediabox = page.cropbox = RectangleObject((0, top - high + .1, wide - .1, top))
    made.write(pdf)
    got = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    assert int(got.split("Pages:")[1].split()[0]) == 1, got
    big = os.path.join(out, "poster-big")
    subprocess.run(["pdftoppm", "-singlefile", "-scale-to-x", "1400", "-scale-to-y", "-1", "-png", pdf, big], check=True)
    im = Image.open(big + ".png").convert("RGB")
    im.resize((700, round(im.height / 2)), Image.LANCZOS).save(os.path.join(out, "poster-small.jpg"), quality=85)
    if "--keep" not in sys.argv:
        os.remove(big + ".png")
    print(f"the poster in {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1])

"""The drawings in the book. The strokes, the names and the words are the cartridge's own, from tools/ and words/."""
import base64, io, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import runes
import web_data

DATA = web_data.everything()
ROWS = [name for name, _ in runes.ROWS]
FIRST = {row: b["first"] for row, b in zip(ROWS, DATA["bags"])}
COUNT = {row: b["count"] for row, b in zip(ROWS, DATA["bags"])}
FILL = {"ELDER": ("#c3c1ba", "#8f8d86", 34), "YOUNGER": ("#b98449", "#8a5c2b", 6), "SAXON": ("#eadfb9", "#b9a976", 20)}
CUT, INK, SOFT = "#5a0a06", "#22201c", "#7b7466"


def rune(row, name):
    """One rune's words, by its row and its name"""
    return next(r for r in DATA["runes"][FIRST[row]:FIRST[row] + COUNT[row]] if r["name"].lower() == name.lower())


def svg(w, h, body, wide, cls="fig"):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" style="width:{wide}mm" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def stone(row, lines=(), x=0, y=0, size=1, turn=0):
    """A stone, a piece of wood or a piece of bone, 100 by 150, with a rune cut in it"""
    fill, edge, r = FILL[row]
    cuts = "".join(f'<polyline points="{" ".join(f"{23 + a * 9:g},{24 + b * 8.5:g}" for a, b in ln)}"/>' for ln in lines)
    grain = "".join(f'<path d="M4 {k}Q50 {k + (-1) ** k * 5} 96 {k}" stroke="{edge}" stroke-width="1.3" fill="none" opacity=".45"/>' for k in range(15, 145, 19)) if row == "YOUNGER" else ""
    return (f'<g transform="translate({x} {y}) scale({size}) rotate({turn} 50 75)"><rect x="3" y="3" width="94" height="144" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="2.4"/>{grain}'
            f'<g fill="none" stroke="{CUT}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">{cuts}</g></g>')


picture = lambda row, r, wide=15: svg(100, 150, stone(row, r["lines"]), wide, "stone")


def entry(row, k, badges=True):
    """A rune's third of a page. It always has its name and its place in its row."""
    r = DATA["runes"][FIRST[row] + k]
    see = ' <span class="see">Page @badges@ is about this shape as well.</span>' if r.get("misused") else ""
    a, b, c = r["says"]
    return (f'<div class="rune">{picture(row, r, 17.5)}<div><h3>{r["name"]} <small>{r["letter"]}, {k + 1} of {COUNT[row]}: {low(r["means"])}</small></h3>'
            f'<p>{r["old"]}{see}</p><p>{r["now"]}</p>'
            f'<table class="says"><tr><th>How it is</th><td>{a}</td></tr><tr><th>The snag</th><td>{b}</td></tr><tr><th>To try</th><td>{c}</td></tr></table></div></div>')


def low(t):
    """`The god Tyr` in the middle of a line"""
    return t[0].lower() + t[1:]


def sheet(row, wide):
    """The whole row, to copy"""
    cells = "".join(f'<div>{picture(row, r, wide)}<b>{r["name"]}</b><span>{k + 1}. {r["letter"]}</span></div>' for k, r in enumerate(DATA["runes"][FIRST[row]:FIRST[row] + COUNT[row]]))
    return f'<div class="sheet {row.lower()}">{cells}</div>'


def hand(row, names):
    """Three stones with what they say, each in its place"""
    out = ""
    for k, (n, place) in enumerate(zip(names, ("How it is", "The snag", "To try"))):
        r = rune(row, n)
        out += f'<tr><td>{picture(row, r, 13.5)}</td><th>{place}<small>{r["name"]}, {low(r["means"])}</small></th><td>{r["says"][k]}</td></tr>'
    return f'<table class="hand">{out}</table>'


def spelt(row, names):
    """A word that was really cut, letter by letter, and every letter with its name"""
    return '<div class="spelt">' + "".join(f'<div>{picture(row, rune(row, n), 12)}<b>{rune(row, n)["letter"]}</b><span>{n}</span></div>' for n in names) + "</div>"


def places():
    """Where the three go"""
    body = "".join(stone("ELDER", x=20 + k * 150, y=6) + f'<text x="{70 + k * 150}" y="188" font-size="24" text-anchor="middle">{t}</text><text x="{70 + k * 150}" y="92" font-size="38" text-anchor="middle" fill="{SOFT}">{k + 1}</text>'
                   for k, t in enumerate(("How it is", "The snag", "To try")))
    return svg(440, 200, body, 84)


def grain():
    """Why there are no level strokes: a cut along the grain is lost in it"""
    wood = lambda x: f'<rect x="{x}" y="4" width="200" height="104" rx="6" fill="#b98449" stroke="#8a5c2b" stroke-width="2"/>' + "".join(f'<path d="M{x + 3} {k}Q{x + 100} {k + (-1) ** k * 4} {x + 197} {k}" stroke="#7d5226" stroke-width="2" fill="none" opacity=".7"/>' for k in range(14, 106, 11))
    cut = lambda d: f'<path d="{d}" stroke="{CUT}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    a = wood(4) + "".join(cut(d) for d in ("M45 22V92", "M45 27L82 46", "M45 48L82 67", "M125 22V92", "M125 24L165 60"))
    b = wood(236) + "".join(f'<path d="{d}" stroke="#8a4b22" stroke-width="3.4" fill="none"/>' for d in ("M262 36H330", "M262 69H330", "M356 47H420")) + "".join(cut(d) for d in ("M262 36V92", "M388 47V92"))
    t = lambda x, s: f'<text x="{x}" y="128" font-size="13" text-anchor="middle">{s}</text>'
    return svg(440, 134, a + b + t(104, "across the grain, and it shows") + t(336, "along the grain, and it is gone"), 108)


def runner(k):
    """The squirrel from the side, running to the right along y = 0, about 20 long and 13 high. Two pictures: stretched, and gathered up"""
    red, dark, pale = "#a8481c", "#7c3110", "#f3dcc0"
    leg = lambda *d: "".join(f'<path d="{p}" stroke="{c}" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for p, c in d)
    if k:
        legs = leg(("M7.6 -3.4L9.4 -1.2L11 -.7", dark), ("M13.6 -3.6L12 -1.6L13.2 -.7", dark), ("M6.8 -3.2L8 -1L9.6 -.7", red), ("M14 -3.4L13.4 -1.4L14.8 -.7", red))
    else:
        legs = leg(("M6.8 -3L4.4 -1.8L2.6 -.9", dark), ("M14.2 -3.4L16.6 -2L18.2 -.9", dark), ("M7.4 -2.8L5.6 -1.2L4 -.7", red), ("M13.6 -3.2L15.4 -1.4L17 -.7", red))
    lift = -.9 if k else 0
    tail = "M6.6 -4.4C3.6 -3.6 1.2 -5 1.4 -8C1.5 -10.6 3.6 -12.6 5.6 -12C7.3 -11.5 7.2 -9.6 5.8 -9.4C4.8 -9.2 4.9 -7.6 7.4 -6.6Z" if k else "M6.6 -3.8C3 -2.8 -.4 -4 -1.2 -6.8C-1.9 -9.4 -.4 -11.4 1.6 -11.2C3.4 -11 3.6 -9.2 2.4 -8.8C1.6 -8.4 2.6 -6.8 7 -6.2Z"
    return (f'<path d="{tail}" fill="{dark}" transform="translate(0 {lift})"/>{legs}<g transform="translate(0 {lift})"><path d="M5.6 -4.2C5.8 -6.6 8.4 -7.4 10.8 -7C13 -6.7 14.6 -7.4 15.4 -8.2L15.6 -11L16.8 -9.2C18.4 -8.9 19.6 -7.6 20.2 -6.6C19.8 -5.7 18 -5.4 16.6 -5.4C15.8 -3.6 14.4 -2.5 12.4 -2.4L8 -2.2C6.4 -2.2 5.5 -3 5.6 -4.2Z" fill="{red}"/>'
            f'<path d="M16.4 -5.4C15.6 -3.8 14.4 -2.9 12.6 -2.7L11 -2.8C13.2 -3.4 14.8 -4.4 15.4 -5.6Z" fill="{pale}"/><circle cx="17.7" cy="-7.7" r=".5" fill="#1b0d05"/></g>')


def climber(n, last):
    """The squirrel in the corner of page n, on its tree. Flick forwards and it goes up, and backwards and it comes down."""
    s = .56
    t = max(0, min(1, (n - 3) / (last - 6)))
    y = 186 - t * 168                                   # its middle, in mm down the page
    right = n % 2 == 1
    x = 148 - 5.2 if right else 5.2                     # the side of the trunk that it runs on
    turn = f"translate({x} {y + 10 * s:.2f}) rotate(-90) scale({s})" if right else f"translate({x} {y - 10 * s:.2f}) rotate(90) scale({s})"
    trunk = 148 - 5.2 if right else 0
    bark = "".join(f'<path d="M{trunk + .9 + (k * 7 % 5) * .75:.2f} {k * 6.3 + 1:.1f}v{2.2 + k % 3:.1f}" stroke="#8b6f4c" stroke-width=".35"/>' for k in range(34))
    return f'<svg class="tree" viewBox="0 0 148 210"><rect x="{trunk}" y="-1" width="5.2" height="212" fill="#cdb591"/>{bark}<g transform="{turn}">{runner(n // 2 % 2)}</g></svg>'


def lights(w=148, h=210):
    """The back: the night, the northern lights, and one blank piece from each bag"""
    out = f'<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07161c"/><stop offset="1" stop-color="#0b2620"/></linearGradient><filter id="b" filterUnits="userSpaceOnUse" x="-30" y="0" width="210" height="210"><feGaussianBlur stdDeviation="5"/></filter></defs><rect width="{w}" height="{h}" fill="url(#n)"/>'
    for k, (c, y) in enumerate((("#1d8a5a", 52), ("#2f9f8e", 66), ("#3a62a8", 82))):
        p = "L".join(f"{x} {y + 13 * math.sin(x / 21 + k * 1.1) + x * .12:.1f}" for x in range(4, 146, 4))
        out += f'<path d="M{p}" stroke="{c}" stroke-width="13" fill="none" opacity=".5" filter="url(#b)"/>'
    for k in range(60):
        out += f'<circle cx="{(k * 47.3) % 140 + 4:.1f}" cy="{(k * 31.7) % 118 + 4:.1f}" r="{.22 + (k % 4) * .09:.2f}" fill="#eef3e6"/>'
    for row, x, y, a in (("ELDER", 40, 140, -14), ("YOUNGER", 64, 146, 6), ("SAXON", 88, 141, 17)):
        out += stone(row, x=x, y=y, size=.2, turn=a)
    return svg(w, h, out, w, "whole")


def painting(name, wide=1344):
    """One of the trailer's paintings, for the top of a page"""
    from PIL import Image
    im = Image.open(os.path.join(ROOT, "art", name + ".png")).convert("RGB")
    f = io.BytesIO()
    im.resize((wide, round(im.height * wide / im.width)), Image.LANCZOS).save(f, "JPEG", quality=84, optimize=True)
    return f'<img class="top" alt="" src="data:image/jpeg;base64,{base64.b64encode(f.getvalue()).decode()}">'

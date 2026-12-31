"""The beginner's book: how to make a bag of runes and read them, and what runes were really for.

    python3 book/make.py [--keep]      writes site/runon-book.pdf (84 pages of A5) and site/print/book-small.jpg

The words are in pages.py and the drawings in draw.py. The runes, their names and what they say come from tools/ and
words/, so the book and the cartridge cannot disagree. Needs Pillow, pypdf, Chrome (set CHROME to its path if it is
elsewhere), pdftotext and pdftoppm. It fails if a page does not fit, if any words are missing from the PDF, or if a rune
is shown without its name. --keep writes the PDF to /tmp/runon-book.pdf even if a page does not fit, to look at.
"""
import base64, html, io, os, re, subprocess, sys, tempfile

from PIL import Image
from pypdf import PdfReader, PdfWriter

import draw, pages

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site", "runon-book.pdf")
FONTS = os.path.join(ROOT, "site", "fonts")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
PAGES = 84


def curl(t):
    """Straight quotes in the files, printers' quotes on the page. Tags are left alone."""
    parts = re.split(r"(<[^>]+>)", t)
    for k in range(0, len(parts), 2):
        shut = k and parts[k - 1].startswith("</")      # a quote straight after </i> ends what was said
        p = re.sub(r'([\s(])"' if shut else r'(^|[\s(])"', r"\1“", parts[k]).replace('"', "”").replace("'", "’")
        # a short sum stays on one line
        parts[k] = re.sub(r"(?<![\d,.])\d[\d,.]*(?: [+×=−÷] \d[\d,.]*){1,5}", lambda m: m[0].replace(" ", "\u00a0"), p)
    return "".join(parts)


def book():
    out = pages.book()
    at = {i: n + 1 for n, (i, _, _) in enumerate(out)}
    assert len(at) == len(out)
    contents = '<ul class="contents">' + "".join(f'<li><a href="#{i}"><span>{t}</span><i></i><b>{at[i]}</b></a></li>' for i, t in pages.CONTENTS) + "</ul>"
    body = "".join(f'<section class="{c}" id="{i}" data-n="{at[i]}">{"" if c in ("cover", "back") else draw.climber(at[i], PAGES)}{curl(t.replace("@CONTENTS@", contents))}</section>\n' for i, c, t in out)
    return out, at, re.sub(r"@(\w+)@", lambda m: f'<a href="#{m[1]}">{at[m[1]]}</a>', body)


def b64(b, kind):
    return f"data:{kind};base64," + base64.b64encode(b if isinstance(b, bytes) else open(b, "rb").read()).decode()


CSS = """
@page { size: 148mm 210mm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-print-color-adjust: exact; }
body { font: 11.2pt/15.2pt 'AS', sans-serif; color: #22201c; --ink: #17675a; --pale: #eef2ea; --line: #d3d6c8; }
section { width: 148mm; height: 210mm; padding: 16mm 17mm 19mm; break-after: page; position: relative; overflow: hidden; }
section:last-child { break-after: auto; }
section::after { content: attr(data-n); position: absolute; bottom: 9mm; left: 0; right: 0; text-align: center; font: 9.5pt 'LL'; color: #7b7466; }
.tree, .whole { position: absolute; inset: 0; width: 148mm; height: 210mm; }
h1, h2, h3 { font-family: 'LL', serif; font-weight: 400; color: var(--ink); }
h2 { font-size: 20.5pt; line-height: 25pt; margin-bottom: 3mm; } h3 { font-size: 12.8pt; line-height: 17pt; margin: 3.4mm 0 .6mm; }
p { margin-bottom: 2.3mm; } a { color: inherit; text-decoration: none; } p a { text-decoration: underline; text-decoration-color: #9cc3b8; text-underline-offset: 2px; }
.part { color: #7b7466; font-size: 11pt; margin: -2.4mm 0 3.4mm; }
ul, ol { margin: 0 0 2.4mm 5.6mm; } li { margin-bottom: 1.1mm; } ul { list-style: none; } ul li { position: relative; }
ul:not([class]) > li::before, ul.steps > li::before { content: ''; position: absolute; left: -4.6mm; top: 2mm; width: 1.5mm; height: 1.5mm; border-radius: 50%; background: var(--ink); }
ul.steps li, ol li { margin-bottom: 1.9mm; }
table { border-collapse: collapse; } td, th { text-align: left; vertical-align: top; }
.plain { width: 100%; margin: 1.5mm 0 3.2mm; font-size: 10.6pt; line-height: 13.6pt; } .plain td, .plain th { border-bottom: .25mm solid var(--line); padding: 1.1mm 2.5mm 1.1mm 0; } .plain th { color: var(--ink); white-space: nowrap; }
.fig { display: block; max-width: 100%; margin: 2mm auto 3mm; } .fig text { font-family: 'AS'; fill: #22201c; } .stone { display: block; flex: none; }
.rune { display: flex; gap: 5mm; margin-bottom: 7mm; } .rune:last-child { margin-bottom: 0; } .rune .stone { margin-top: 1mm; height: 26.3mm; } .rune h3 { margin: 0 0 .5mm; font-size: 14pt; } .rune h3 small { font: 10.2pt 'AS'; color: #7b7466; }
.rune p { font-size: 11pt; line-height: 14pt; margin-bottom: 1.3mm; } .see { color: #7b7466; }
.says { width: 100%; background: var(--pale); font-size: 10.8pt; line-height: 13.6pt; } .says th { width: 19.5mm; color: var(--ink); font-weight: 400; padding: .45mm 0 .45mm 2mm; } .says td { padding: .45mm 1.5mm .45mm 0; } .says tr:first-child > * { padding-top: 1mm; } .says tr:last-child > * { padding-bottom: 1mm; }
.sheet { display: grid; grid-template-columns: repeat(6, 1fr); gap: 5mm 1mm; margin-top: 4mm; } .sheet div { text-align: center; line-height: 11.6pt; } .sheet .stone { margin: 0 auto 1mm; } .sheet b { display: block; font-size: 9.7pt; } .sheet span { font-size: 9pt; color: #7b7466; }
.sheet.younger { grid-template-columns: repeat(4, 1fr); gap: 5.4mm 2mm; } .sheet.saxon { gap: 3.6mm 1mm; margin-top: 2.5mm; }
.hand { width: 100%; margin: 2mm 0 4mm; } .hand td, .hand th { vertical-align: middle; padding: 2.2mm 3mm 2.2mm 0; border-bottom: .25mm solid var(--line); } .hand td:first-child { width: 18mm; } .hand th { width: 33mm; color: var(--ink); font: 12.5pt/15pt 'LL'; } .hand small { display: block; font: 9.8pt/12pt 'AS'; color: #7b7466; }
.spelt { display: flex; gap: 4mm; justify-content: center; margin: 2.5mm 0 3mm; text-align: center; } .spelt .stone { margin: 0 auto .8mm; } .spelt b, .spelt span { display: block; line-height: 12.4pt; } .spelt span { font-size: 9.4pt; color: #7b7466; }
.divide { padding-top: 98mm; } .divide .top { position: absolute; left: 0; top: 0; width: 148mm; height: 84.6mm; }
.cover, .back { padding: 0; } .cover::after, .back::after, .mine::after { content: none; } .cover img { position: absolute; inset: 0; width: 148mm; height: 210mm; display: block; }
.cover p { position: absolute; left: 0; right: 0; text-align: center; font-family: 'LL'; color: #fff3d6; text-shadow: 0 0 2mm #04211c, 0 0 1mm #04211c; } .cover .name { top: 3.2mm; font-size: 41pt; line-height: 44pt; color: #ffd48a; } .cover .sub { top: 18.4mm; font-size: 15pt; line-height: 19pt; } .cover .by { bottom: 0; height: 14mm; margin: 0; padding-top: 4mm; font-size: 14pt; line-height: 17pt; background: #14100c; text-shadow: none; }
.mine { display: flex; align-items: center; text-align: center; } .mine > div { width: 100%; } .line { border-bottom: .3mm solid #b9a976; height: 13mm; margin: 0 6mm 8mm; } .mine .line + h2 { margin-top: 12mm; }
.contents { margin: 0; } .contents li { margin: 0 0 3.2mm; } .contents li a { display: flex; align-items: baseline; gap: 2mm; font-size: 12pt; } .contents li i { flex: 1; border-bottom: .3mm dotted #a9b8ac; } .contents li b { color: var(--ink); }
.tale p { margin-bottom: 2.1mm; }
.people { width: 100%; margin: 2mm 0 3mm; } .people td, .people th { border: .25mm solid #c4cbb8; } .people th { color: var(--ink); font-size: 9.6pt; padding: .8mm 1.5mm; } .own .people td { height: 11.6mm; } .own .people th:first-child { width: 16mm; } .own .people th:nth-child(3) { width: 34mm; } .own.one .people td { height: 8.4mm; }
.own .yours th:first-child { width: 30mm; } .finder { display: grid; grid-template-columns: repeat(3, 1fr); gap: 4mm; } .finder h3 { margin: 0 0 1.5mm; } .finder div div { display: flex; gap: 1.2mm; font-size: 9.6pt; line-height: 12.4pt; margin-bottom: 1mm; white-space: nowrap; } .finder span { color: #7b7466; font-size: 8.4pt; flex: 1; } .finder i { font-style: normal; color: var(--ink); } .finder a { text-decoration: none; }
.three td, .three th { font-size: 10.2pt; } dl.words dt { color: var(--ink); font-weight: 700; margin-top: 1.4mm; } .fine { font-size: 9.6pt; line-height: 12.8pt; } #about p { margin-bottom: 1.8mm; font-size: 10.4pt; line-height: 13.6pt; } #sources .fine { margin-bottom: 1.9mm; }
"""


def jpeg(im, quality=86):
    out = io.BytesIO()
    im.convert("RGB").save(out, "JPEG", quality=quality, optimize=True)
    return out.getvalue()


def cover():
    """The painting from the box, cut to the shape of the page"""
    im = Image.open(os.path.join(ROOT, "art", "box.png")).convert("RGB")
    w = round(im.height * 148 / 210)
    x = (im.width - w) // 2 - 12
    return jpeg(im.crop((x, 0, x + w, im.height)), 90)


def page(body):
    put = lambda i, t: re.subn(rf'(id="{i}" data-n="\d+">)', lambda m: m[1] + t, body, count=1)[0]
    body = put("cover", f'<img src="{b64(cover(), "image/jpeg")}" alt=""><p class="name">RUNON</p><p class="sub">Shaking things up</p><p class="by">A book for beginners</p>')
    body = put("back", draw.lights())
    face = lambda name, path, more="": f"@font-face {{ font-family: '{name}'; src: url({b64(path, 'font/woff2')}); {more} }}\n"
    mine = os.path.join(HERE, "fonts")
    css = face("LL", os.path.join(FONTS, "limelight-latin-400-normal.woff2")) + "".join(face("AS", os.path.join(FONTS, f"alegreya-sans-latin-{w}-normal.woff2"), f"font-weight: {w};") for w in (400, 700))
    css += face("AS", os.path.join(mine, "alegreya-sans-latin-400-italic.woff2"), "font-style: italic;")
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>RUNON: shaking things up, a book for beginners</title><style>{css}{CSS}</style></head><body>{body}</body></html>'


plain = lambda t: re.sub(r"[\s-]+", "", html.unescape(re.sub("<[^>]+>", "", t)))


def main():
    out, at, body = book()
    with tempfile.TemporaryDirectory() as tmp:
        src, new = os.path.join(tmp, "b.html"), os.path.join(tmp, "b.pdf")
        # a page that is too long is found by looking, as the page itself would hide it
        spill = """<script>document.fonts.ready.then(() => { for (const s of document.querySelectorAll('section')) { if (s.matches('.cover, .back')) continue; const b = s.getBoundingClientRect(), foot = b.bottom - 53, side = b.right - 55; let low = 0, wide = 0; for (const e of s.querySelectorAll('*')) { if (e.closest('.tree, .top')) continue; const r = e.getBoundingClientRect(); low = Math.max(low, r.bottom); wide = Math.max(wide, r.right); } if (low > foot || wide > side) document.title += ` | ${s.id} ${Math.round(low - foot)} ${Math.round(wide - side)}`; } });</script>"""
        text = page(body)
        open(src, "w", encoding="utf8").write(text.replace("</body>", spill + "</body>"))
        run = lambda *a: subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp}/p", *a, "file://" + src], check=True, capture_output=True, text=True, timeout=170).stdout
        title = re.search(r"<title>(.*?)</title>", run("--dump-dom", "--virtual-time-budget=4000"))[1]
        if " | " in title:
            print("These stick out (down and to the side, in dots):" + title.split("|", 1)[1])
            if "--keep" not in sys.argv:
                sys.exit(1)
        open(src, "w", encoding="utf8").write(text)
        run("--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={new}")
        if "--keep" in sys.argv:
            open("/tmp/runon-book.pdf", "wb").write(open(new, "rb").read())
        said = [plain(p) for p in subprocess.run(["pdftotext", new, "-"], capture_output=True, text=True, check=True).stdout.split("\f")[:-1]]
        if len(said) != PAGES or len(out) != PAGES:
            sys.exit(f"{len(said)} pages in the PDF and {len(out)} written, not {PAGES}")
        for n, (i, c, t) in enumerate(out):
            for s in re.findall(r"<(?:p|h2|h3|dd|li)(?: [^>]*)?>(.*?)</(?:p|h2|h3|dd|li)>", re.sub(r"@(\w+)@", lambda m: str(at.get(m[1], "")), curl(t)), flags=re.S):
                for part in re.split(r"(?<=[.!?]) ", re.sub("<[^>]+>", "", s)):
                    if plain(part) not in said[n]:
                        sys.exit(f"Not on page {n + 1}, {i}: {part}")
        w = PdfWriter(clone_from=PdfReader(new))
        w.page_layout = "/TwoPageRight"             # opens as a book: the cover, and then two pages at a time
        for p in w.pages:                           # Chrome rounds the paper up to 420 points and the ink down to 559 pixels, which leaves a white line
            p.mediabox.right = p.cropbox.right = 559 * .75
        w.write(OUT)
        subprocess.run(["pdftoppm", "-r", "150", "-f", str(PAGES), "-l", str(PAGES), "-png", "-singlefile", OUT, tmp + "/edge"], check=True)
        edge = Image.open(tmp + "/edge.png").convert("L")
        if max(edge.getpixel((edge.width - 2, edge.height // 2)), edge.getpixel((edge.width // 2, edge.height - 2))) > 60:
            sys.exit("The colour does not reach the edge of the page: something sticks out")
        print(f"{os.path.relpath(OUT, ROOT)}: {PAGES} pages, {os.path.getsize(OUT) / 1e6:.1f} MB")
        open_book(at["elder"], tmp)


def open_book(n, tmp):
    """The picture of the open book, for the page of things to print"""
    subprocess.run(["pdftoppm", "-r", "130", "-f", str(n), "-l", str(n + 1), "-png", OUT, tmp + "/o"], check=True)
    a, b = [Image.open(os.path.join(tmp, f)).convert("RGB").resize((700, 993), Image.LANCZOS) for f in sorted(os.listdir(tmp)) if f.startswith("o-")]
    m = Image.new("RGB", (1400, 993))
    m.paste(a, (0, 0)), m.paste(b, (700, 0))
    for x in range(-30, 30):                        # the fold
        s = m.crop((700 + x, 0, 701 + x, 993))
        m.paste(s.point(lambda v: int(v * (0.82 + 0.18 * abs(x) / 30))), (700 + x, 0))
    m.resize((1000, 709), Image.LANCZOS).save(os.path.join(ROOT, "site", "print", "book-small.jpg"), quality=84)


if __name__ == "__main__":
    main()

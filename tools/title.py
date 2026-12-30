"""The title screen: a squirrel in the bag of stones, under the northern lights.

    python3 tools/title.py OUTDIR               the pictures, their colours and the words, for src/title.inc
    python3 tools/title.py OUT.png [SCALE]      a look at every picture, in its colours

In the old Norse stories a squirrel, Ratatoskr, runs up and down the great ash tree with messages. This one looks after the
bag. There is no rune in the picture, because a rune is never shown here without its name.

96 dots by 63 rows, and then two lines of words. The rows are in zones, ZONE. Each has a colour for the
drawing, HUE, and one for what is behind it, BACK. The drawing is smooth shapes, eight times too big and then made
smaller, with the fine points put in dot by dot.
"""
import os, sys

from PIL import Image, ImageDraw

W, H, ASPECT, BIG = 96, 63, 1.17, 8             # a dot is narrower than a row is high
MID = 48                                        # the middle of the bag
RIM = 37                                        # the row of the bag's mouth
DOWN = {"up": 0, "low": 9, "gone": 40}          # how far it has ducked into the bag


def draw(eyes="open", at="up", paw="rim"):
    im = Image.new("L", (W * BIG, H * BIG), 0)
    d = ImageDraw.Draw(im)
    k = DOWN[at]

    def poly(pts, on=1):                        # x from the middle, in rows; y in rows
        d.polygon([((MID + x * ASPECT) * BIG, y * BIG) for x, y in pts], fill=255 * on)

    def oval(x, y, rx, ry, on=1):
        d.ellipse([(MID + (x - rx) * ASPECT) * BIG, (y - ry) * BIG, (MID + (x + rx) * ASPECT) * BIG, (y + ry) * BIG], fill=255 * on)

    def line(pts, wide, on=1):
        pts = [((MID + x * ASPECT) * BIG, y * BIG) for x, y in pts]
        d.line(pts, fill=255 * on, width=int(wide * BIG), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = wide * BIG / 2
            d.ellipse([x - r, y - r, x + r, y + r], fill=255 * on)
    # the tail, up behind it and curled over at the top
    oval(14.4, 23.6 + k, 6.2, 7.0)
    oval(11.4, 33 + k, 5.4, 8.5)
    oval(19.6, 21.4 + k, 3.6, 4.4)
    line([(17.2, 27.4 + k), (14.2, 26.0 + k), (14.0, 22.6 + k), (16.4, 20.8 + k)], 1.2, 0)
    # the ears, with their tufts, and the head: a dark line parts it from the tail
    oval(-3.4, 27.2 + k, 10.2, 7.8, 0)
    for s in (-1, 1):
        oval(-3.4 + s * 5.6, 21.6 + k, 2.3, 3.4)
        line([(-3.4 + s * 6.2, 19.6 + k), (-3.4 + s * 7.0, 15.6 + k)], 1.1)
    oval(-3.4, 26.2 + k, 7.8, 5.8)
    oval(-3.4, 29.2 + k, 8.9, 5.2)
    oval(-3.4, 37 + k, 6.6, 6)
    out = im.resize((W, H), Image.BOX).point(lambda v: 255 * (v > 127))
    px = out.load()
    for y in range(RIM, H):                     # it is in the bag
        for x in range(W):
            px[x, y] = 0

    def dots(x, y, art):                        # "#" is lit, "-" is dark, "." is left alone
        for j, r in enumerate(art.split()):
            for i, ch in enumerate(r):
                if ch != "." and 0 <= x + i < W and 0 <= y + j < H:
                    px[x + i, y + j] = 255 * (ch == "#")
    # The console shows every other line of a strip, so a thing one row high is half gone: the eyes are big.
    if at != "gone":
        for ex in (MID - 12, MID - 1):
            if eyes == "shut":
                dots(ex, 26 + k, "----- -----")
            else:
                dots(ex, 23 + k, ".---. ----- ----- ----- ----- .---.")
                dots(ex + (1 if eyes == "open" else 3), 24 + k, "## ##")
        if at == "up":                          # its nose, and two teeth
            dots(MID - 6, 29, ".----. ..--..")
            dots(MID - 6, 31, ".-##-. .-##-. ..--..")
    bag(px)
    # its paws on the rim, or one of them holding up a stone with nothing on it
    if at != "gone":
        for x in ((MID - 15, MID + 6) if paw == "rim" else (MID + 6,)):
            dots(x, RIM - 2, "--------- -#######- -#######- -##-#-##- ---------")
    if paw == "stone":
        dots(MID - 28, 19, "...######... ..########.. .##########. .##########. .##########. .##########. ..########.. ...######...")
        dots(MID - 24, 27, "-####- -####- .####. .#####. ..##### ..#####. ...##### ....##### ....##### .....####")
    for x, y in ((8, 20), (24, 17), (84, 34), (90, 19), (14, 33)):
        dots(x, y, ".#. ### .#." if (x + len(eyes) + len(at)) % 3 else "... .#. ...")
    return out


def bag(px):
    """The bag, in front of whatever is in it, and the stones on the ground"""
    for y in range(RIM, 57):
        t = y - RIM
        half = 16 + (t in (1, 2)) if t < 4 else (12, 12, 14, 16, 18, 20, 21, 22, 23, 23, 24, 24, 24, 23, 22, 20)[t - 4]
        for x in range(MID - half - 1, MID + half + 1):         # a dark edge, against the tail
            px[x, y] = 255 * (MID - half <= x < MID + half)
    for x in range(MID - 17, MID + 17):         # the mouth's lower edge, with its folds, and the cord
        px[x, RIM + 3] = px[x, RIM + 3] and 255 * (x % 6 != 3)
    for x in range(MID - 12, MID + 12):
        px[x, RIM + 5] = 0
    for x0, y0, x1, y1 in ((-7, 44, -12, 53), (-1, 44, -2, 50), (5, 44, 7, 54), (10, 45, 15, 51)):       # creases
        for y in range(y0, y1):
            x = MID + round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
            px[x, y] = px[x + 1, y] = 0
    for x0, wide in ((3, 11), (17, 8), (66, 9), (78, 13)):
        for j, inset in enumerate((2, 1, 0, 0, 1)):
            for x in range(x0 + inset, x0 + wide - inset):
                px[x, 57 + j] = 255


LETTERS = {                                     # 13 by 12, the family's
    "R": "###########.. ############. ###.......### ###.......### ###......###. ###########.. ##########... ###...###.... ###....###... ###.....###.. ###......###. ###.......###",
    "U": "###.......### ###.......### ###.......### ###.......### ###.......### ###.......### ###.......### ###.......### ###.......### ###.......### .###########. ..#########..",
    "N": "###.......### ####......### #####.....### ######....### ###.###...### ###..###..### ###...###.### ###....###### ###.....##### ###......#### ###.......### ###.......###",
    "O": "..#########.. .###########. ###.......### ###.......### ###.......### ###.......### ###.......### ###.......### ###.......### ###.......### .###########. ..#########..",
}
NAME, NAME_ROW = "RUNON", 2
ZONE = [0] * 4 + [1] * 2 + [2] * 2 + [3] * 2 + [4] * 2 + [5] * 3 + [6 + i // 3 for i in range(24)] + [14 + i // 3 for i in range(18)] + [20] * 6
HUE = [0xCE, 0xCC, 0xBC, 0xAC, 0x9A, 0x8A]      # the name, like the northern lights
HUE += [0x3E, 0x3C, 0x3C, 0x3A, 0x3A, 0x3A, 0x38, 0x38]            # stars, and the squirrel
HUE += [0xFC, 0xFA, 0xF8, 0xF8, 0xF6, 0xF6]     # the bag, lit from above,
HUE += [0x0C]                                   # and stones
BACK = [0] * 6 + [0xC0, 0xC0, 0xB0, 0xB0, 0xA0, 0xA0, 0x90, 0x90, 0x90, 0x80, 0x80, 0x80, 0xD0, 0xD0, 0xD2]          # the sky, and the grass
SCENE = 6                                       # the first zone under the name: after fire a rainbow runs through these
# The two lines of words: white tells, over yellow for what the stick and fire do.
SAY = [("THREE STONES FROM A BAG", "FIRE: BEGIN"), ("A SQUIRREL HAS THE BAG.", "DOWN: HOW IT WORKS"), ("RUNES WERE LETTERS.", "FIRE: BEGIN"), ("ASK IT SOMETHING.", "DOWN: HOW IT WORKS")]
PICTURES = [("open", "up", "rim"), ("shut", "up", "rim"), ("aside", "up", "rim"), ("open", "low", "rim"), ("open", "gone", "rim"), ("open", "up", "stone")]
LOOKS = [(0, 150), (1, 7), (0, 90), (2, 60), (0, 40), (1, 6), (0, 9), (1, 6), (0, 60), (3, 6), (4, 70), (3, 50), (0, 50), (5, 130), (1, 6)]


def picture(n):
    im = draw(*PICTURES[n])
    for i, ch in enumerate(NAME):
        for y, row in enumerate(LETTERS[ch].split()):
            for x, v in enumerate(row):
                if v == "#":
                    im.putpixel((7 + i * 17 + x, NAME_ROW + y), 255)
    return [[int(im.getpixel((x, y)) > 0) for x in range(W)] for y in range(H)]


def main(out):
    from data import bytes_, centred, chars
    from ink import DOES, TELLS, does
    assert len(ZONE) == H and len(HUE) == len(BACK) == max(ZONE) + 1
    lines = sorted({t for two in SAY for t in two})
    assert all(does(b) and not does(a) for a, b in SAY)
    head = "; Made by tools/title.py. Do not edit.\n"

    def table(name, vals):
        return (name + "\n" if name else "") + bytes_(vals)
    for n in range(6):
        g = picture(n)                          # a strip of 8 dots is 63 bytes, the bottom row first, and one over: four to a page
        with open(os.path.join(out, f"title_pic{n}.inc"), "w") as f:
            f.write(head + "".join(table("", [sum(v << (7 - i) for i, v in enumerate(r[k:k + 8])) for r in reversed(g)] + [0]) for k in range(0, W, 8)))
    with open(os.path.join(out, "title_zone.inc"), "w") as f:
        f.write(head + f"TI_ZONES = {len(HUE)}\nTI_SCENE = {SCENE}\n" + table("", ZONE[::-1]))
    with open(os.path.join(out, "title_say.inc"), "w") as f:
        f.write(head + f"TI_SAYS = {len(SAY)}\nTI_LINES = {len(lines)}\nTI_TELLS = ${TELLS:02X}\nTI_DOES = ${DOES:02X}\nTI_LOOKS = {len(LOOKS)}\n" + table("TiHue", HUE) + table("TiBack", BACK) + table("TiLook", [a for a, _ in LOOKS])
                + table("TiLong", [b for _, b in LOOKS]) + table("TiUpper", [lines.index(a) for a, _ in SAY])
                + table("TiLower", [lines.index(b) for _, b in SAY]) + "TiWords\n" + "".join(bytes_(chars(centred(t))) for t in lines))


def look(path, scale=3):
    from palette import rgb
    im = Image.new("RGB", (3 * 100, 2 * 70))
    for n in range(6):
        for y, row in enumerate(picture(n)):
            for x, v in enumerate(row):
                im.putpixel((n % 3 * 100 + x, n // 3 * 70 + y), rgb((HUE if v else BACK)[ZONE[y]]))
    im.resize((int(im.width * 1.71 * scale), im.height * 2 * scale), 0).save(path)


if __name__ == "__main__":
    look(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 3) if sys.argv[1].endswith(".png") else main(sys.argv[1])

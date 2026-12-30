"""The three rows of runes: each rune's name, sound, meaning, and the strokes it is made of.

    python3 tools/runes.py SHEET.png        draw them all on one sheet, at both sizes

A rune is straight strokes, made to be cut in wood. They are drawn here on a grid 7 across and 13 down, x 0-6 and
y 0-12, and turned into two pictures: 16 dots by 24 for the stone you have just drawn, and 8 by 16 for three stones
side by side. The shapes were checked by eye against a typeface that has all of them.

Order and names: the Elder row as on the Vadstena bracteate, with the usual reconstructed names. The Younger row in its
long-branch form, with the names in the Norwegian and Icelandic poems. The Anglo-Saxon runes are the 29 of the Old
English rune poem, in its order. A question mark is a meaning that scholars are not sure of.
"""
import sys

S1, S3 = ((1, 0), (1, 12)), ((3, 0), (3, 12))               # a stem at the left, and one in the middle
SHAPES = {
    "feoh": [S1, ((1, 5), (5, 0)), ((1, 9), (6, 3))],
    "ur": [((1, 12), (1, 0), (5, 4), (5, 12))],
    "thorn": [S1, ((1, 3), (5, 6), (1, 9))],
    "ansuz": [S1, ((1, 0), (5, 4)), ((1, 4), (5, 8))],
    "rad": [((1, 12), (1, 0), (5, 3), (1, 6), (5, 12))],
    "kauna": [((5, 2), (1, 6), (5, 10))],
    "gift": [((0, 0), (6, 12)), ((6, 0), (0, 12))],
    "wynn": [S1, ((1, 0), (5, 3), (1, 7))],
    "hagalaz": [S1, ((5, 0), (5, 12)), ((1, 4), (5, 8))],
    "need": [S3, ((0, 4), (6, 8))],
    "ice": [S3],
    "jera": [((3, 1), (0, 4), (3, 7)), ((3, 5), (6, 8), (3, 11))],
    "yew": [S3, ((3, 0), (6, 3)), ((3, 12), (0, 9))],
    "perth": [((5, 1), (6, 0)), ((1, 0), (1, 12)), ((1, 0), (4, 3), (6, 1)), ((1, 12), (4, 9), (6, 11))],
    "elk": [S3, ((0, 0), (3, 5), (6, 0))],
    "sowilo": [((5, 0), (1, 3), (5, 6), (1, 9), (5, 12))],
    "tir": [S3, ((0, 4), (3, 0), (6, 4))],
    "birch": [((1, 0), (1, 12), (5, 9), (1, 6), (5, 3), (1, 0))],
    "horse": [((0, 12), (0, 0), (3, 4), (6, 0), (6, 12))],
    "man": [((0, 12), (0, 0), (6, 6)), ((6, 12), (6, 0), (0, 6))],
    "lake": [S1, ((1, 0), (5, 4))],
    "ingwaz": [((3, 2), (6, 6), (3, 10), (0, 6), (3, 2))],
    "home": [((0, 12), (6, 4), (3, 0), (0, 4), (6, 12))],
    "day": [((0, 0), (0, 12), (6, 0), (6, 12), (0, 0))],
    # the Younger row's own
    "oss": [S3, ((0, 2), (6, 6)), ((0, 6), (6, 10))],
    "kaun": [S1, ((1, 7), (6, 1))],
    "hagall": [S3, ((0, 3), (6, 9)), ((6, 3), (0, 9))],
    "ar": [S3, ((0, 8), (6, 4))],
    "sol": [((1, 0), (1, 7), (5, 4), (5, 12))],
    "madr": [S3, ((0, 0), (0, 3), (3, 6), (6, 3), (6, 0))],
    "yr": [S3, ((0, 12), (0, 9), (3, 6), (6, 9), (6, 12))],
    # and the Anglo-Saxon runes'
    "os": [((0, 0), (0, 12)), ((0, 0), (3, 3), (6, 0)), ((0, 4), (3, 7), (6, 4))],
    "cen": [S1, ((1, 6), (5, 12))],
    "haegl": [S1, ((5, 0), (5, 12)), ((1, 2), (5, 5)), ((1, 6), (5, 9))],
    "ger": [S3, ((3, 2), (6, 6), (3, 10), (0, 6), (3, 2))],
    "ing": [((0, 0), (6, 7), (1, 12)), ((6, 0), (0, 7), (5, 12))],
    "ac": [((0, 0), (0, 12)), ((0, 0), (3, 3), (6, 0)), ((0, 5), (4, 9))],
    "yr2": [((0, 12), (0, 0), (6, 4), (6, 12)), ((3, 7), (3, 12))],
    "ear": [S3, ((0, 0), (1.5, 3), (3, 0), (4.5, 3), (6, 0))],
}
# shape, name, the letter it stood for, what the name means
ELDER = [
    ("feoh", "FEHU", "F", "CATTLE"), ("ur", "URUZ", "U", "WILD OX"), ("thorn", "THURISAZ", "TH", "GIANT"), ("ansuz", "ANSUZ", "A", "A GOD"),
    ("rad", "RAIDO", "R", "THE RIDE"), ("kauna", "KAUNA", "K", "A SORE?"), ("gift", "GEBO", "G", "GIFT"), ("wynn", "WUNJO", "W", "JOY"),
    ("hagalaz", "HAGALAZ", "H", "HAIL"), ("need", "NAUDIZ", "N", "NEED"), ("ice", "ISAZ", "I", "ICE"), ("jera", "JERA", "J", "HARVEST"),
    ("yew", "EIHWAZ", "EI", "YEW TREE"), ("perth", "PERTHO", "P", "NOT KNOWN"), ("elk", "ALGIZ", "Z", "ELK?"), ("sowilo", "SOWILO", "S", "SUN"),
    ("tir", "TIWAZ", "T", "THE GOD TYR"), ("birch", "BERKANAN", "B", "BIRCH"), ("horse", "EHWAZ", "E", "HORSE"), ("man", "MANNAZ", "M", "PERSON"),
    ("lake", "LAGUZ", "L", "WATER"), ("ingwaz", "INGWAZ", "NG", "THE GOD ING"), ("home", "OTHALA", "O", "FAMILY LAND"), ("day", "DAGAZ", "D", "DAY"),
]
YOUNGER = [
    ("feoh", "FE", "F", "WEALTH"), ("ur", "UR", "U", "DRIZZLE"), ("thorn", "THURS", "TH", "GIANT"), ("oss", "OSS", "O", "RIVER MOUTH"),
    ("rad", "REID", "R", "RIDING"), ("kaun", "KAUN", "K", "A SORE"), ("hagall", "HAGALL", "H", "HAIL"), ("need", "NAUD", "N", "NEED"),
    ("ice", "IS", "I", "ICE"), ("ar", "AR", "A", "GOOD YEAR"), ("sol", "SOL", "S", "SUN"), ("tir", "TYR", "T", "THE GOD TYR"),
    ("birch", "BJARKAN", "B", "BIRCH"), ("madr", "MADR", "M", "PERSON"), ("lake", "LOGR", "L", "WATER"), ("yr", "YR", "R", "YEW"),
]
SAXON = [
    ("feoh", "FEOH", "F", "WEALTH"), ("ur", "UR", "U", "WILD OX"), ("thorn", "THORN", "TH", "THORN"), ("os", "OS", "O", "MOUTH"),
    ("rad", "RAD", "R", "RIDING"), ("cen", "CEN", "C", "TORCH"), ("gift", "GYFU", "G", "GIFT"), ("wynn", "WYNN", "W", "JOY"),
    ("haegl", "HAEGL", "H", "HAIL"), ("need", "NYD", "N", "NEED"), ("ice", "IS", "I", "ICE"), ("ger", "GER", "Y", "HARVEST"),
    ("yew", "EOH", "EO", "YEW TREE"), ("perth", "PEORTH", "P", "NOT KNOWN"), ("elk", "EOLHX", "X", "SEDGE"), ("sol", "SIGEL", "S", "SUN"),
    ("tir", "TIR", "T", "GUIDING STAR"), ("birch", "BEORC", "B", "BIRCH"), ("horse", "EH", "E", "HORSE"), ("man", "MANN", "M", "PERSON"),
    ("lake", "LAGU", "L", "THE SEA"), ("ing", "ING", "NG", "THE HERO ING"), ("home", "ETHEL", "OE", "HOME"), ("day", "DAEG", "D", "DAY"),
    ("ac", "AC", "A", "OAK"), ("ansuz", "AESC", "AE", "ASH TREE"), ("yr2", "YR", "Y", "A BOW?"), ("hagall", "IOR", "IO", "BEAVER? EEL?"),
    ("ear", "EAR", "EA", "THE EARTH?"),
]
ROWS = [("ELDER", ELDER), ("YOUNGER", YOUNGER), ("SAXON", SAXON)]
RUNES = [(row, *r) for row, runes in ROWS for r in runes]


def near(px, py, a, b, sx, sy):
    """How far a point is from a stroke, with a dot's own shape taken into account"""
    ax, ay, bx, by = a[0] * sx, a[1] * sy, b[0] * sx, b[1] * sy
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return ((px - ax - t * dx) ** 2 + (py - ay - t * dy) ** 2) ** 0.5


def large(shape):
    """16 dots by 24, each about square on a television"""
    g = [[False] * 16 for _ in range(24)]
    for line in SHAPES[shape]:
        for a, b in zip(line, line[1:]):
            for y in range(24):
                for x in range(16):
                    if near(x - 1.5, y - 1, a, b, 2, 21 / 12) <= 1.05:
                        g[y][x] = True
    return g


def small(shape):
    """8 dots by 16, a line one dot thick"""
    g = [[False] * 8 for _ in range(16)]
    for line in SHAPES[shape]:
        for (ax, ay), (bx, by) in zip(line, line[1:]):
            n = 60
            for i in range(n + 1):
                x, y = ax + (bx - ax) * i / n, ay + (by - ay) * i / n
                g[min(15, int(y * 15 / 12 + .5))][min(7, int(x + .5))] = True
    return g


def sheet(path):
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.load_default(13)
    im = Image.new("RGB", (15 * 100 + 20, 6 * 175 + 20), (12, 12, 14))
    d = ImageDraw.Draw(im)
    at = 0
    for row, runes in ROWS:
        for i, (shape, name, letter, means) in enumerate(runes):
            x0, y0 = 10 + (i % 15) * 100, 10 + (at + i // 15) * 175
            d.rounded_rectangle((x0, y0, x0 + 94, y0 + 128), 10, fill=(150, 146, 138))
            for g, ox, w, h in ((large(shape), 6, 3.4, 4.6), (small(shape), 65, 3.4, 4.6)):
                for y, r in enumerate(g):
                    for x, v in enumerate(r):
                        if v:
                            d.rectangle((x0 + ox + x * w, y0 + 8 + y * h, x0 + ox + (x + 1) * w - .5, y0 + 8 + (y + 1) * h - .5), fill=(20, 14, 12))
            d.text((x0 + 2, y0 + 130), f"{i + 1} {name}", font=f, fill="white")
            d.text((x0 + 2, y0 + 146), f"{letter}: {means.lower()}", font=f, fill=(180, 180, 180))
        at += (len(runes) + 14) // 15
    im.save(path)


for _row, _runes in ROWS:
    assert len({r[0] for r in _runes}) == len(_runes) == len({r[1] for r in _runes}), _row

if __name__ == "__main__":
    sheet(sys.argv[1])

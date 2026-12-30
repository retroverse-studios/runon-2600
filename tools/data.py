"""Make the cartridge's pictures, words and tables, in build/gen/.

    python3 tools/data.py OUTFOLDER

say.inc      slice 1: the lines of small words, in halves of 12 cells
names.inc    slice 2: each rune's name and meaning, half a line each
pic.inc      slice 3: a stone and the bag in each of the three places, and each rune's letter and place in its row
fine.inc     slice 4: the runes 16 dots by 24, and the three numbers on the bags
carve0-2.inc slices 5 to 7: a stone with a rune cut in it, in each of the three places
words0-4.inc slices 8 to 12: the readings
tables.inc   what the program looks up
colours.inc  the colour of each line of the picture, in the fixed slice
qr_*.inc     the QR code's tables, from tools/qr.py
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from font import cells  # noqa: E402
from ink import DOES, TELLS, does  # noqa: E402
import qr, runes  # noqa: E402, E401

HERE = os.path.dirname(os.path.abspath(__file__))
IN_SLICE = 42                       # blocks of 48 bytes in a slice
ROWS, LINES = 23, 92                # a stone is 23 rows of four lines
RUNE_AT, RUNE_ROWS = 4, 16          # and its rune is in 16 of them
SLOT_AT = (0, 2, 4)                 # a place's three bytes of the playfield's six
LEFT = (1, 14, 27)                  # and its first dot, of 40
FINE_TOP = 10                       # lines above the fine rune, whose rows are three lines each
FORMS = list(runes.SHAPES)
PLACES = ("HOW IT IS", "THE SNAG", "TO TRY")
BLUE, ORANGE, GREEN = 0x9A, 0x3A, 0xCA
PLACE_INK = (BLUE, ORANGE, GREEN)

BAG = """
..##.##.##.. .##########. .##########. ..########.. ...######... ............ ...######... ..########.. .##########. .##########. ############ ############
############ ############ ############ ############ ############ ############ ############ ############ .##########. .##########. ..###..###..
""".split()                         # the empty row is its cord
NUMBERS = {"1": "..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.", "2": ".###. #...# ....# ...#. ..#.. .#... #####", "4": "...#. ..##. .#.#. #..#. ##### ...#. ...#.",
           "6": ".###. #.... #.... ####. #...# #...# .###.", "9": ".###. #...# #...# .#### ....# ....# .###."}

# The pages of small words: five lines each. A half may be the stone's own: $E0 its name, $E1 its meaning, $E2 its letter
# and place, $E3 to $E6 its reading, and $F0 to $F5 the names and meanings of all three.
PAGES = [
    ("ELDER", ["THE ELDER FUTHARK", "24 RUNES, THE OLDEST", "FROM BEFORE THE VIKINGS", "LEFT, RIGHT: OTHER BAGS", "FIRE: THIS BAG"]),
    ("YOUNGER", ["THE YOUNGER FUTHARK", "16 RUNES, THE VIKINGS'", "WITH TWO OLD POEMS", "LEFT, RIGHT: OTHER BAGS", "FIRE: THIS BAG"]),
    ("SAXON", ["THE ANGLO-SAXON RUNES", "29 RUNES, FROM ENGLAND", "WITH A VERSE FOR EACH", "LEFT, RIGHT: OTHER BAGS", "FIRE: THIS BAG"]),
    ("BAG0", ["THINK OF A QUESTION.", "THE FIRST STONE SAYS", ("HOW IT IS", BLUE), "", "HOLD FIRE: SHAKE THE BAG"]),
    ("BAG1", ["", "THE SECOND STONE SAYS", ("WHERE THE SNAG IS", ORANGE), "", "HOLD FIRE: SHAKE THE BAG"]),
    ("BAG2", ["", "THE THIRD STONE SAYS", ("SOMETHING TO TRY", GREEN), "", "HOLD FIRE: SHAKE THE BAG"]),
    ("SHAKE", ["", "", "", "", "LET GO TO DRAW A STONE"]),
    ("BLANK", ["", "", "", "", ""]),
    ("READ0", [(0, 0xE2, BLUE), (0xE0, 0xE1, TELLS), (0xE3, 0xE4, TELLS), (0xE5, 0xE6, TELLS), "FIRE: THE SECOND STONE"]),
    ("READ1", [(1, 0xE2, ORANGE), (0xE0, 0xE1, TELLS), (0xE3, 0xE4, TELLS), (0xE5, 0xE6, TELLS), "FIRE: THE THIRD STONE"]),
    ("READ2", [(2, 0xE2, GREEN), (0xE0, 0xE1, TELLS), (0xE3, 0xE4, TELLS), (0xE5, 0xE6, TELLS), "FIRE: ALL THREE"]),
    ("AGAIN0", [(0, 0xE2, BLUE), (0xE0, 0xE1, TELLS), (0xE3, 0xE4, TELLS), (0xE5, 0xE6, TELLS), "LEFT, RIGHT: THE OTHERS"]),
    ("AGAIN1", [(1, 0xE2, ORANGE), (0xE0, 0xE1, TELLS), (0xE3, 0xE4, TELLS), (0xE5, 0xE6, TELLS), "LEFT, RIGHT: THE OTHERS"]),
    ("ALL", [(0xF0, 0xF1, BLUE), (0xF2, 0xF3, ORANGE), (0xF4, 0xF5, GREEN), "LEFT, RIGHT: READ ONE", "FIRE: GO ON"]),
]
PAGES += [(f"END{i}", PAGES[-1][1][:3] + ["THAT IS YOUR READING.", f"< {t} >"]) for i, t in enumerate(("SEND TO MY PHONE", "READ IT AGAIN", "PICK A NEW BAG"))]


def centred(text):
    t = cells(text)
    assert len(t) <= 24, text
    return (" " * ((24 - len(t)) // 2) + t).ljust(24)


def half(text):
    t = cells(text)
    assert len(t) <= 12, text
    return t.ljust(12)


def name(i):
    return half(runes.RUNES[i][2])


def means(i):
    return half(runes.RUNES[i][4])


def place(i):
    """Its letter, and which it is in its row, to the right"""
    row, letter = runes.RUNES[i][0], runes.RUNES[i][3]
    mates = [r for r in range(len(runes.RUNES)) if runes.RUNES[r][0] == row]
    t = f"{letter}, {mates.index(i) + 1} OF {len(mates)}"
    assert len(t) <= 12, t
    return t.rjust(12)


def wrap(text):
    """In two lines of 24 cells"""
    out = [""]
    for w in text.split():
        t = (out[-1] + " " + w).strip()
        if len(cells(t)) > 24:
            out.append(w)
        else:
            out[-1] = t
    assert len(out) <= 2, f"too long: {text}"
    return [cells(t).ljust(24) for t in (out + [""])[:2]]


def readings():
    """For each rune in order, its three readings"""
    row, out = None, {}
    for line in open(os.path.join(HERE, "..", "words", "readings.txt"), encoding="ascii"):
        line = line.strip()
        if line.startswith("["):
            row = line[1:-1]
        elif line and line[0] != "#":
            n, *three = [p.strip() for p in line.split("|")]
            assert len(three) == 3 and (row, n) not in out, line
            out[row, n] = three
    want = [(r[0], r[2]) for r in runes.RUNES]
    assert list(out) == want, set(out) ^ set(want)
    said = [t for three in out.values() for t in three]
    assert len(set(said)) == len(said), "two readings are the same"
    return [out[k] for k in want]


# ---------------------------------------------------------------- the picture
def field(dots, slot):
    """Twelve dots, True or False, in place `slot`, as the playfield's three bytes from SLOT_AT[slot]"""
    six = [0] * 7
    for i, v in enumerate(dots):
        if v:
            x = LEFT[slot] + i
            h, x = (0, x) if x < 20 else (3, x - 20)
            b, bit = (0, 4 + x) if x < 4 else (1, 11 - x) if x < 12 else (2, x - 12)
            six[h + b] |= 1 << bit
    at = SLOT_AT[slot]
    assert not any(v for i, v in enumerate(six) if not at <= i < at + 3)
    return six[at:at + 3]


def stone_row(r):
    inset = 3 if r in (0, ROWS - 1) else 1 if r in (1, 2, ROWS - 2, ROWS - 3) else 0
    return [inset <= x < 12 - inset for x in range(12)]


def bag_row(r, pose):
    """The bag, and the bag leaning: the top half a dot one way and the bottom the other"""
    dots = [c == "#" for c in BAG[r]]
    if pose:
        dots = [False] + dots[:-1] if r < 6 else dots[1:] + [False] if r > 15 else dots
    return dots


def carved_row(form, r):
    dots = stone_row(r)
    if RUNE_AT <= r < RUNE_AT + RUNE_ROWS:
        for x, v in enumerate(runes.small(form)[r - RUNE_AT]):
            if v:
                dots[2 + x] = False
    return dots


def number(text):
    g = [[False] * 16 for _ in range(24)]
    for i, ch in enumerate(text):
        for y, row in enumerate(NUMBERS[ch].split()):
            for x, c in enumerate(row):
                if c == "#":
                    for yy in (0, 1):
                        g[7 + y * 2 + yy][2 + i * 7 + x] = True
    return g


def fine(i):
    """The large picture i: a rune, or after them the numbers 24, 16 and 29"""
    return runes.large(FORMS[i]) if i < len(FORMS) else number(("24", "16", "29")[i - len(FORMS)])


def colours(row):
    """Stone, wood and bone: lit from above, with a grain of its own, the lowest line first"""
    hue, top, grain = ((0x00, 12, "0010010100100001"), (0x20, 10, "0001100011100110"), (0xF0, 14, "0000000100000010"))[row]
    out = []
    for y in range(LINES):              # from the top
        v = top - (0 if 2 < y < 34 else 2 if y < 62 else 4 if y < 82 else 6) - 2 * int(grain[(y + y // 16 * 5) % 16])
        out.append(hue | max(2, v))
    return out[::-1]


# ---------------------------------------------------------------- the files
def bytes_(vals):
    return "".join("        .byte " + ",".join(f"${v:02X}" for v in vals[i:i + 16]) + "\n" for i in range(0, len(vals), 16))


def chars(text):
    return [ord(c) for c in text]


def main(out):
    def put(fname, text):
        with open(os.path.join(out, fname), "w") as f:
            f.write("; made by tools/data.py. Do not edit.\n" + text)
    halves = [half(p) for p in PLACES]
    codes, inks = [], []

    def code(h):
        if h not in halves:
            halves.append(h)
        return halves.index(h)
    for _, lines in PAGES:
        for ln in lines:
            if isinstance(ln, tuple) and len(ln) == 3:
                a, b, c = ln
            else:
                text, c = ln if isinstance(ln, tuple) else (ln, DOES if does(ln) else TELLS)
                t = centred(text)
                a, b = code(t[:12]), code(t[12:])
            codes += [a, b]
            inks.append(c)
    assert len(halves) < 0xE0
    put("say.inc", "Halves\n" + "".join(bytes_(chars(h)) for h in halves))
    n = len(runes.RUNES)
    put("names.inc", "Names\n" + "".join(bytes_(chars(name(i))) for i in range(n)) + "Means\n" + "".join(bytes_(chars(means(i))) for i in range(n)))
    pic = "Blocks\n"
    for row_of in (stone_row, lambda r: bag_row(r, 0), lambda r: bag_row(r, 1)):
        for s in range(3):
            planes = [field(row_of(r), s) for r in range(ROWS)]
            pic += bytes_([p[k] for k in range(3) for p in planes])
    put("pic.inc", pic + "Where\n" + "".join(bytes_(chars(place(i))) for i in range(n)))
    data = ""
    for i in range(len(FORMS) + 3):
        g = fine(i)
        data += bytes_([sum(0x80 >> b for b in range(8) if r[half_ * 8 + b]) for half_ in (0, 1) for r in g])
    put("fine.inc", "FinePics\n" + data)
    blocks = []
    for f in FORMS:
        for s in range(3):
            planes = [field(carved_row(f, r), s) for r in range(RUNE_AT, RUNE_AT + RUNE_ROWS)]
            blocks.append([p[k] for k in range(3) for p in planes])
    for k in range(3):
        put(f"carve{k}.inc", "".join(bytes_(b) for b in blocks[k * IN_SLICE:(k + 1) * IN_SLICE]))
    assert len(blocks) <= 3 * IN_SLICE
    said = [wrap(t) for three in readings() for t in three]
    for k in range(5):
        put(f"words{k}.inc", "".join(bytes_(chars(a + b)) for a, b in said[k * IN_SLICE:(k + 1) * IN_SLICE]))
    assert len(said) <= 5 * IN_SLICE
    lens = [len(r) for _, r in runes.ROWS]
    t = "".join(f"PG_{p} = {i}\n" for i, (p, _) in enumerate(PAGES))
    t += "PageCodes\n" + bytes_(codes) + "PageInks\n" + bytes_(inks) + "FormOf\n" + bytes_([FORMS.index(r[1]) for r in runes.RUNES])
    t += "Count\n" + bytes_(lens) + "First\n" + bytes_([sum(lens[:i]) for i in range(3)]) + f"F_NUMBER = {len(FORMS)}\n"
    for h, op in (("Lo", "<"), ("Hi", ">")):
        t += f"Block{h}\n" + "".join(f"        .byte {op}(Blocks+{i * ROWS * 3})\n" for i in range(9))
        t += f"By48{h}\n" + "".join(f"        .byte {op}($F000+{i * 48})\n" for i in range(IN_SLICE))
    put("tables.inc", t)
    put("colours.inc", "".join(f"Colour{r}\n" + bytes_(colours(r)) for r in range(3)))
    qr.tables(out)
    put("sizes.inc", f"LINES = {LINES}\nROWS = {ROWS}\nRUNE_AT = {RUNE_AT}\nRUNE_ROWS = {RUNE_ROWS}\nFINE_TOP = {FINE_TOP}\nIN_SLICE = {IN_SLICE}\n")


if __name__ == "__main__":
    main(sys.argv[1])

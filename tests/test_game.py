"""Check the cartridge against the tables it was made from.

    python3 tests/test_game.py            (after make)
    JOBS=4 python3 tests/test_game.py     (four games at once; the default is one for each processor, up to eight)

Drives the ROM with the joystick in the kit's cycle-exact 6507. The runes and the readings first: no two shapes in a bag
alike, and every reading in its two lines. Then whole readings, as a player would: every one of the 69 stones in each
of the three places, with the cloth, the fine rune and the words compared with tools/data.py's. The draw: a copy of
the program's random numbers in Python says which stone must come, a number that is no stone is thrown back, and so is
one already out. What next, the QR code, compared square by square with tools/qr.py, and the way back from it. Then buttons at random; and the checks every kit cartridge owes: every frame 262 lines, no stray
read or write, the stack clear of the variables.
"""
import os, random, sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [os.path.join(ROOT, "kit", "tools"), os.path.join(ROOT, "tools")]
import data, qr, runes                          # noqa: E402, E401
from font import G, uncells                     # noqa: E402
from labtest import Lab, report                 # noqa: E402

GLYPH = {tuple(rows): ch for ch, rows in G.items()}
ROM, SYM = (os.path.join(ROOT, "build", "runon." + e) for e in ("bin", "sym"))
PICK, BAG, SHAKE, STONE, CUT, READ, ALL, END = range(8)
TITLE, CODE, HOW, GAME = range(4)                # the rooms
COUNT = [len(r) for _, r in runes.ROWS]
FIRST = [sum(COUNT[:i]) for i in range(3)]
SAYS = data.readings()
PAGES = {name: [ln[0] if isinstance(ln, tuple) else ln for ln in lines] for name, lines in data.PAGES}


def stir(v):
    """One frame of the program's random numbers"""
    for _ in range(11):
        v = v >> 1 ^ (0x80200003 if v & 1 else 0)
    return v


def seed_for(low5, rng):
    """A number that the next frame turns into one ending in these five bits"""
    while True:
        v = rng.getrandbits(32) | 1
        if stir(v) & 31 == low5:
            return v


class Game(Lab):
    def __init__(self):
        super().__init__(ROM, SYM)
        self.quick()
        self.bad = []
        self.frames(60)
        self.enter()

    def enter(self):
        """From the title to the bags, without the wait for its light to go: tests/test_title.py goes in by its door"""
        assert self.z("room") == TITLE
        for name, v in (("state", PICK), ("nextroom", GAME)):
            self.m.ram[self.sym[name] & 0x7F] = v
        self.until(self.still)

    def quick(self):
        """Jump over the lines of the cloth, 76 cycles each, and the rows of words, 152, whatever is drawn, but for one frame in
        25, which is run in full to see that the jumps land where the kernel does. The kit's waits for the timer
        are cut short by whole turns of their loop. BIORON's."""
        m, step, top, end, line, last = self.m, self.m.step, *(self.sym[n] & 0xFFFF for n in ("NuS", "HiOff", "ClLine", "ClEnd"))
        due, fixed = [None], m.rom[-2048:]
        waits = {0xF800 + i for i in range(2040) if fixed[i:i + 4] == b"\xAD\x84\x02\x30" and fixed[i + 5:i + 7] == b"\xD0\xF9"}
        assert len(waits) == 2, "the kit's two waits for the timer"

        def quick():
            if m.pc == top and due[0] is None:
                due[0] = m.clk + (m.y + 1) * 152 + 2
                if self.n % 25:
                    m.clk, m.pc, m.a, m.y = due[0], end, 0, 0xFF
                    due[0] = None
            elif m.pc == end:
                assert m.clk == due[0] or due[0] is None, "the rows did not take 152 cycles each"
                due[0] = None
            elif m.pc == line and due[0] is None:
                due[0] = -(-(m.clk + 3) // 76) * 76 + (data.LINES - 1) * 76 + 58
                if self.n % 25:
                    m.clk, m.pc, m.a, m.y = due[0], last, 0, 0xFF
                    due[0] = None
            elif m.pc == last:
                assert m.clk == due[0] or due[0] is None, f"the cloth's lines did not take 76 cycles each: {m.clk - due[0]}"
                due[0] = None
            elif m.pc in waits:
                left = m._timer_expires_at() - m.clk
                if m.t_armed and left > 300:
                    m.clk += (left - 200) // 9 * 9
            step()
        m.step = quick

    def until(self, what, limit=900):
        for _ in range(limit):
            if what():
                return
            self.frame()
        raise AssertionError(f"a test has lost its way in state {self.z('state')}")

    def still(self):
        """Nothing left to draw"""
        return self.z("room") == GAME and not self.z("clearing") and self.z("front") and not (self.z("rowsto") or self.z("twice") or self.z("halves")) and self.z("fineat") >= 24

    def want(self, good, what):
        if not good and len(self.bad) < 8:
            self.bad.append(what)

    # -------------------------------------------------------------- what is on the screen
    def lines(self):
        lit = self.picture()
        out = []
        for row in range(50, 80, 6):
            cell = [tuple("".join("#" if (c * 4 + i, row + r) in lit else "." for i in range(4)) for r in range(5)) for c in range(24)]
            out.append(uncells("".join(GLYPH.get(c, "~") for c in cell)))
        return out

    def cloth(self, bank=None):
        """The 40 by 92 playfield, top line first, as sets of lit dots"""
        ram = self.m.e3ram[bank or self.z("front")]
        out = []
        for y in reversed(range(data.LINES)):
            six = [ram[b * 128 + y] for b in range(6)]
            line = set()
            for x in range(40):
                h, i = (0, x) if x < 20 else (3, x - 20)
                b, bit = (0, 4 + i) if i < 4 else (1, 11 - i) if i < 12 else (2, i - 12)
                if six[h + b] >> bit & 1:
                    line.add(x)
            out.append(line)
        return out

    def rune(self):
        """The two sprites, top line first, 16 dots a line"""
        ram = self.m.e3ram[self.z("front")]
        return [[bool((ram[768 + y] << 8 | ram[896 + y]) >> (15 - x) & 1) for x in range(16)] for y in reversed(range(data.LINES))]

    # -------------------------------------------------------------- what should be
    def expect(self, kinds, fine, words, where):
        """kinds: for each place, None, "bag", ("cut", form) or "blank". fine: (picture, place) or None"""
        self.until(self.still)
        want = []
        for r in range(data.ROWS):
            dots = set()
            for s, k in enumerate(kinds):
                if k:
                    row = data.bag_row(r, 0) if k == "bag" else data.stone_row(r) if k == "blank" else data.carved_row(k[1], r)
                    dots |= {data.LEFT[s] + x for x, v in enumerate(row) if v}
            want += [dots] * 4
        self.want(self.cloth() == want, f"{where}: the cloth")
        g = [[False] * 16 for _ in range(data.LINES)]
        if fine:
            for k, row in enumerate(data.fine(fine[0])):
                for y in range(3):
                    g[data.FINE_TOP + k * 3 + y] = row
            self.want(self.z("spot") == fine[1], f"{where}: the fine rune is in place {self.z('spot')}")
        self.want(self.rune() == g, f"{where}: the fine rune")
        got = [" ".join(t.split()) for t in self.lines()]
        words = [" ".join(t.split()) for t in words]
        self.want(got == words, f"{where}: says {got}, not {words}")

    def stones(self, upto, blank=None):
        return [None if i >= upto else "blank" if i == blank else ("cut", runes.RUNES[self.hand[i]][1]) for i in range(3)]

    def reading(self, at, drawn, where):
        i = self.hand[at]
        page = f"READ{at}" if drawn < 3 or at == 2 else f"AGAIN{at}"
        words = [data.PLACES[at] + " " + data.place(i), runes.RUNES[i][2] + " " + runes.RUNES[i][4], *map(uncells, data.wrap(SAYS[i][at])), PAGES[page][4]]
        self.expect(self.stones(drawn, at), (data.FORMS.index(runes.RUNES[i][1]), at), words, f"{where}, {data.PLACES[at]}, {runes.RUNES[i][0]} {runes.RUNES[i][2]}")

    # -------------------------------------------------------------- the player
    def bag(self, s):
        """At the three bags: choose bag s"""
        self.until(lambda: self.z("state") == PICK and self.still())
        while self.z("set") != s:
            self.press("R")
        self.until(self.still)

    def draw(self, low5, rng):
        """Shake, and let go with the next random number ending so. The state after it."""
        self.until(lambda: self.z("state") == BAG and self.still())
        for _ in range(30):
            self.frame(fire=True)
        self.want(self.z("state") == SHAKE, "the bag is not shaken while fire is held")
        self.aim(low5, rng)

    def aim(self, low5, rng):
        v, base = seed_for(low5, rng), self.sym["rnd"] & 0x7F
        for i in range(4):
            self.m.ram[base + i] = v >> 8 * i & 255
        self.frame()

    def play(self, s, hand, rng, looks=True):
        """A whole reading: three stones of bag s, by their places in its row, from the three bags on the cloth"""
        self.bag(s)
        self.hand = [FIRST[s] + h for h in hand]
        where = f"bag {s}"
        if looks:
            self.expect(["bag"] * 3, (len(data.FORMS) + s, s), PAGES[data.PAGES[s][0]], where)
        self.press(fire=True)
        for n in range(3):
            self.until(lambda: self.z("state") == BAG)
            if looks:
                self.expect(self.stones(n)[:n] + ["bag"] + [None] * (2 - n), None, PAGES[f"BAG{n}"], f"{where}, stone {n}")
            self.draw(hand[n], rng)
            self.want(self.z("state") == STONE and self.z("stone", n) == self.hand[n], f"{where}: stone {self.z('stone', n)}, not {self.hand[n]}")
            self.until(lambda: self.z("state") == READ)
            self.reading(n, n + 1, where)
            self.press(fire=True)
        self.want(self.z("state") == ALL, f"{where}: not all three")
        if looks:
            self.all_three(where)

    def next(self, choice, where):
        """What next?"""
        words = [runes.RUNES[i][2] + " " + runes.RUNES[i][4] for i in self.hand] + PAGES[f"END{choice}"][3:]
        self.want(self.z("state") == END and self.z("at") == choice, f"{where}: state {self.z('state')}, choice {self.z('at')}")
        self.expect(self.stones(3), None, words, f"{where}, what next, {choice}")

    def code(self, where):
        """The QR code, against tools/qr.py, and back to the reading. The three digits by chance are read off it."""
        self.until(lambda: self.z("room") == CODE and not self.z("clearing") and self.z("qready") and self.z("qstep") == self.sym["QS_DONE"], 300)
        self.frame()
        n = qr.SIZES[qr.VERSION][0]
        shown, found = bytes(self.m.e3ram[self.sym["RAM_QR"]][:6 * n]), ""
        for spots in qr.path(qr.VERSION):           # the bits, off the picture
            for y, x in spots:
                k, bit = qr.strip(qr.VERSION, x)
                found += str(int(bool(shown[k * n + n - 1 - y] & bit) != ((y + x) % 2 == 0)))
        key = [int(ch) for ch in f"{int(found[len(qr.FIXED) + 14:][:10], 2):03d}"]
        text = qr.message(self.hand, key)
        self.want(qr.reading(text) == self.hand and shown == bytes(qr.picture(qr.VERSION, qr.runon(text))), f"{where}: the QR code for {self.hand}")

    def all_three(self, where):
        words = [runes.RUNES[i][2] + " " + runes.RUNES[i][4] for i in self.hand] + PAGES["ALL"][3:]
        self.expect(self.stones(3), None, words, f"{where}, all three")


def owed(g):
    """What finish() would say, as problems"""
    out = []
    g.finish(out)
    return g.bad + [t for ok, t in out if not ok], g.n


def readings(job):
    """Some whole readings, one after another"""
    s, hands, seed = job
    rng, g = random.Random(seed), Game()
    for i, hand in enumerate(hands):
        g.play(s, hand, rng, looks=i == 0)
        g.press(fire=True)
        g.next(0, f"bag {s}")
        g.press(fire=True)
        g.code(f"bag {s}")
        g.press(**({"fire": True} if i % 2 else {"stick": "LRUD"[i % 4]}))
        g.next(0, f"bag {s}, back from the code")
        g.press("L")
        g.press(fire=True)
        g.want(g.z("state") == PICK, "a new bag")
    return owed(g)


def ways(s):
    """The stick, back and forward through three stones; RESET and SELECT from everywhere; and what is thrown back"""
    rng, g = random.Random(50 + s), Game()
    n = COUNT[s]
    g.play(s, [0, n // 2, n - 1], rng)
    for stick, at in (("R", 0), ("R", 1), ("R", 2), ("R", None), ("L", 2), ("L", 1), ("L", 0), ("L", None)):
        g.press(stick)
        if at is None:
            g.want(g.z("state") == ALL, f"{stick} past the end does not go to all three")
            g.all_three("back at")
        else:
            g.reading(at, 3, f"by the stick {stick}")
    g.press("R")
    g.press(fire=True)
    g.all_three("by fire")
    g.press(fire=True)
    for stick, at in ("R", 1), ("R", 2), ("R", 0), ("L", 2), ("L", 1):
        g.press(stick)
        g.next(at, f"by the stick {stick}")
    g.press(fire=True)
    g.reading(0, 3, "again")
    g.press("L")
    g.press(fire=True)
    for target in (END, PICK, BAG, SHAKE, STONE, CUT, READ, ALL):       # from each of them, to the title or the bags
        for how in ("reset", "select"):
            if target != END or how == "select":
                g.until(lambda: g.z("state") == PICK and g.still())
            for _ in range(1500):
                if g.z("state") == target:
                    break
                g.frame(fire=g.z("clock") < 30 if g.z("state") == SHAKE else g.n % 8 < 3)      # hold it to shake, and press it to go on
            g.want(g.z("state") == target, f"never came to state {target}")
            g.press(**{how: True})
            if how == "reset":
                g.until(lambda: g.z("room") == TITLE, 9)
                g.enter()
            g.want(g.z("state") == PICK and g.z("drawn") == 0, f"{how} in state {target} goes to {g.z('state')}")
            g.expect(["bag"] * 3, (len(data.FORMS) + s, s), PAGES[data.PAGES[s][0]], f"after {how} in state {target}")
    # every number from 0 to 31: the first stone is that one, or it is thrown back and the bag shaken on
    for v in range(32):
        g.until(lambda: g.z("state") == PICK and g.still())
        g.press(fire=True)
        g.draw(v, rng)
        if v < n:
            g.want(g.z("state") == STONE and g.z("stone") == FIRST[s] + v, f"{v} draws {g.z('stone')}")
        else:
            g.want(g.z("state") == SHAKE and g.z("drawn") == 0, f"{v} is no stone and was not thrown back")
        g.press(select=True)
    # and a stone that is out does not come again
    a, b = rng.sample(range(n), 2)
    g.until(lambda: g.z("state") == PICK and g.still())
    g.press(fire=True)
    g.draw(a, rng)
    for out, low in ([a], b), ([a, b], None):
        g.until(lambda: g.z("state") == READ and g.still())
        g.press(fire=True)
        g.draw(out[0], rng)
        for v in out[1:]:
            g.want(g.z("state") == SHAKE, "a stone came out twice")
            g.aim(v, rng)
        g.want(g.z("state") == SHAKE, "a stone came out twice")
        if low is not None:
            g.aim(low, rng)
            g.want(g.z("state") == STONE and g.z("stone", 1) == FIRST[s] + low, "the second stone")
    return owed(g)


def anything(seed):
    """Buttons at random"""
    rng, g = random.Random(seed), Game()
    while g.n < 2600:
        stick, fire = rng.choice(["", "", "L", "R", "U", "D"]), rng.random() < .5
        for _ in range(rng.choice((1, 2, 5, 12, 40))):
            g.frame(stick, fire, reset=rng.random() < .002, select=rng.random() < .002)
        if g.z("room") == GAME and g.z("state") >= READ:
            n = g.z("drawn")
            hand = [g.z("stone", i) for i in range(n)]
            s = g.z("set")
            g.want(1 <= n <= 3 and len(set(hand)) == n and all(FIRST[s] <= h < FIRST[s] + COUNT[s] for h in hand), f"stones {hand} from bag {s}")
    g.frames(60)
    return owed(g)


def shapes():
    bad = []
    for row, rs in runes.ROWS:
        for size in (runes.small, runes.large):
            pics = [size(r[0]) for r in rs]
            for i, a in enumerate(pics):
                for j in range(i):
                    d = sum(x != y for p, q in zip(a, pics[j]) for x, y in zip(p, q))
                    if d < (6 if size is runes.small else 18):
                        bad.append(f"{row}: {rs[i][1]} and {rs[j][1]} differ in {d} dots")
    return bad


def job(j):
    return j[0](j[1])


if __name__ == "__main__":
    results = [(not (b := shapes()), "69 runes, and no two in a bag look alike" + "".join("; " + x for x in b[:5]))]
    said = [t for three in SAYS for t in three]
    results.append((len(said) == 207 and all(data.wrap(t) for t in said), "207 readings, each its own and in its two lines"))
    jobs, rng = [], random.Random(3)
    for s, n in enumerate(COUNT):               # each stone once in each place
        order = rng.sample(range(n), n)
        hands = [(order[i], order[(i + 1) % n], order[(i + 2) % n]) for i in range(n)]
        jobs += [(readings, (s, hands[i:i + 5], 10 * s + i)) for i in range(0, n, 5)]
    first = len(jobs)
    jobs += [(ways, s) for s in range(3)] + [(anything, 7 + i) for i in range(5)]
    with ProcessPoolExecutor(int(os.environ.get("JOBS", min(8, os.cpu_count() or 1)))) as pool:
        done = list(pool.map(job, sorted(jobs, key=lambda j: j[0] is readings)))    # the longest first
    done = done[8:] + done[:8]
    for name, part in (("every stone in every place: the cloth, the rune, the words and the QR code", done[:first]),
                       ("the stick, what next, RESET and SELECT; every number from 0 to 31; no stone twice", done[first:first + 3]),
                       ("buttons at random", done[first + 3:])):
        bad = [b for p, _ in part for b in p]
        results.append((not bad, f"{name} ({sum(n for _, n in part):,} frames)" + "".join("\n          " + b for b in bad[:8])))
    report(results)

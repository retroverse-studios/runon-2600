"""The title: the squirrel, the words, and the ways in and out.

    python3 tests/test_title.py     (after make) about a minute

Every frame of it that is looked at is one of the six pictures of tools/title.py, dot by dot and colour by colour, from
what the display chip is sent and when. All six are seen, and all the words. Fire and RESET begin.
"""
import os, sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "kit", "tools"), os.path.join(HERE, "..", "tools")]
from labtest import Lab, report                         # noqa: E402
from test_game import BAG, Game, PICK, READ, ROM, SHAKE, SYM  # noqa: E402
import title                                            # noqa: E402
from ink import DOES, TELLS                             # noqa: E402

GRP0, GRP1, COLUP0, COLUP1, COLUBK = 0x1B, 0x1C, 0x06, 0x07, 0x09
LINES = sorted({t for two in title.SAY for t in two})
PICS = [["".join(map(str, r)) for r in title.picture(n)] for n in range(6)]


class Title(Lab):
    def __init__(self):
        super().__init__(ROM, SYM)

    def until(self, what, limit=900):
        for _ in range(limit):
            if what():
                return
            self.frame()
        raise AssertionError(f"a test has lost its way in room {self.z('room')}, state {self.z('state')}")

    def said(self):
        """the two lines of words"""
        return tuple(LINES[(self.z(name) + 256 * self.z(name, 1) - self.sym["TiWords"]) // 24] for name in ("one", "two"))

    def lit(self):
        self.until(lambda: self.z("room") == 0 and not self.z("clearing") and self.z("tlight") == len(title.HUE), 200)

    def shown(self):
        """-> the 63 rows of dots, and each row's two colours, of one frame"""
        lines, write, m = {}, self.m.write, self.m

        def spy(addr, v):
            if not addr & 0x1080:
                lines.setdefault(m.clk // 76, []).append((m.clk % 76, addr & 0x3F, v))
            write(addr, v)
        m.write = spy
        self.frame()
        del m.write
        rows = [w for _, w in sorted(lines.items())]
        rows = [([(c, r, v) for c, r, v in w if r in (GRP0, GRP1)], [(c, v) for c, r, v in w if r in (COLUP0, COLUP1, COLUBK)]) for w in rows]
        rows = [w for w in rows if len(w[0]) == 6][:126]
        assert len(rows) == 126, len(rows)
        assert {tuple((c, r) for c, r, _ in g) for g, _ in rows[::2]} == {((22, GRP0), (29, GRP1), (40, GRP0), (47, GRP1), (50, GRP0), (57, GRP1))}
        assert {tuple((c, r) for c, r, _ in g) for g, _ in rows[1::2]} == {((10, GRP0), (17, GRP1), (43, GRP0), (50, GRP1), (53, GRP0), (60, GRP1))}
        dots, ink = [], []
        for (a, tint), (b, none) in zip(rows[::2], rows[1::2]):
            assert [c for c, _ in tint] == [3, 10, 13] and tint[1][1] == tint[2][1] and not none
            dots.append("".join(f"{x:08b}{y:08b}" for (_, _, x), (_, _, y) in zip(a, b)))
            ink.append((tint[1][1], tint[0][1]))
        return dots, ink


def waits(_):
    """It waits: the pictures, their colours and the words, for as long as it takes to say everything twice."""
    g, out, seen, says = Title(), [], set(), []
    g.lit()
    hue = [(title.HUE[z], title.BACK[z]) for z in title.ZONE]
    while g.n < 2300:
        dots, ink = g.shown()
        n = g.z("tslice") - g.sym["SL_MENU"]
        assert dots == PICS[n] and ink == hue, (g.n, n)
        seen.add(n)
        if not g.z("whalf"):
            a, b = g.said()
            assert [g.z("zc", i) for i in (2, 3, 4)] == [TELLS, TELLS, DOES]
            if (a, b) not in says[-1:]:
                says.append((a, b))
    out.append((seen == set(range(6)), f"six pictures of the squirrel, each as it is drawn, in its own colours: {sorted(seen)}"))
    k = len(title.SAY)
    out.append((says[:2 * k] == title.SAY * 2, f"and the words take turns: {says[:k]}"))
    g.finish(out)
    return out


def ways(by_fire):
    """In by fire and by RESET, through the light; and RESET from the game comes back, with the same bag chosen."""
    g, out, bags = Title(), [], []
    for turn in range(2):
        g.lit()
        for s in "LRUS":
            g.press(**({"select": True} if s == "S" else {"stick": s}))
        assert g.z("room") == 0 and g.z("nextroom") & 0x80 and not g.z("tmode")     # these do nothing here
        dark = set()
        g.press(**({"fire": True} if by_fire else {"reset": True}))
        for f in range(200):
            if g.z("nextroom") != 0xFF or g.z("room"):
                break
            if f % 5 == 0:
                dots, ink = g.shown()
                assert dots in PICS
                dark.add(len({z for z, two in zip(title.ZONE, ink) if two == (0, 0)}))
            else:
                g.frame()
        assert min(dark) == 0 and max(dark) > 15 and len(dark) > 3, dark
        g.until(lambda: g.z("state") == PICK and g.z("room") == 3 and not g.z("clearing") and g.z("front") and not g.z("rowsto"))
        bags.append(g.z("set"))
        g.press("R")
        g.frames(20)
        g.press(reset=True)
        g.until(lambda: g.z("room") == 0)
    out.append((bags == [0, 1], f"{'fire' if by_fire else 'RESET'} begins, the light goes out from the top, and RESET comes back, with the bag still chosen: {bags}"))
    g.finish(out)
    return out


def alone(part):
    """Left alone before the first stone, the title comes back after two minutes. A shake, and a reading, wait."""
    g, out = Title(), []
    g.bad = []
    Game.quick(g)               # it is two minutes: most frames jump over the lines of the picture
    g.lit()
    g.press(fire=True)
    g.until(lambda: g.z("state") == PICK and g.z("room") == 3 and g.z("front") and not g.z("rowsto"))
    if part:
        g.press(fire=True)
        g.until(lambda: g.z("state") == BAG and not (g.z("rowsto") or g.z("twice")))
    if part == 2:
        for _ in range(60):
            g.frame(fire=True)
        assert g.z("state") == SHAKE
        g.until(lambda: g.z("state") == READ)
    n = g.n
    while g.z("room") and g.n < n + 8200:
        g.frame()
    took = (g.n - n) / 60
    out.append((112 < took < 125 if part < 2 else g.z("room") != 0, ("at the three bags, the title is back after two minutes", "at the first bag, unshaken, too", "and a reading waits")[part] + f" ({took:.0f} seconds)"))
    g.finish(out)
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(6) as pool:
        jobs = [pool.submit(waits, 0)] + [pool.submit(ways, k) for k in range(2)] + [pool.submit(alone, k) for k in range(3)]
        report([r for j in jobs for r in j.result()])

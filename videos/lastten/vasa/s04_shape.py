"""Why a ship stands up, and why this one hardly did.  The drawing is a schematic; its water, its lean and the place of the push are computed
(``compute.section`` floated upright and leaning), and she rights herself and goes over by the same arithmetic."""

from functools import lru_cache

from manim import ManimColor

from videos.lastten.vasa.common import *

PUSH = "#8EE3AE"                    # the water's push: pale green, beside the weight's amber
WATER, UNIT, PIVOT = -0.58, 0.49, 2.9           # the water line in the frame, units to a metre, and the height in the ship she is drawn turning about


# ------------------------------------------------------------------------------------------------------------------- the arithmetic
def outline(wide: float = 1.0) -> np.ndarray:
    return C.section(4) * [wide, 1.0]


@lru_cache(None)
def floated(heel: float, wide: float = 1.0):
    """Water height over the keel, the middle of the drowned part and its outline, for a hull ``wide`` times as broad (all from ``compute``)."""
    p = C.turn(outline(wide), heel)
    whole = C.centroid(C.under(outline(wide), C.DRAUGHT))[0]
    lo, hi = p[:, 1].min(), p[:, 1].max()
    for _ in range(18):
        mid = (lo + hi) / 2
        if C.centroid(C.under(p, mid))[0] < whole:
            lo = mid
        else:
            hi = mid
    part = C.under(p, (lo + hi) / 2)
    return (lo + hi) / 2, C.centroid(part)[1], part


@lru_cache(None)
def lever_table():
    h = np.arange(0.0, 181.0, 3.0)
    return h, np.array([-floated(float(x))[1][0] for x in h])


def lever(heel: float, kg: float) -> float:
    """Metres from the weight out to the push: above zero it stands on the low side and rights her."""
    h, out = lever_table()
    return float(np.sign(heel) * np.interp(abs(heel), h, out) - kg * np.sin(np.radians(heel)))


def say(vo, en: str, zh: str) -> str:
    """A mark on a few words of the line, in the language being filmed (the kit alone would only guess where they fall in the Chinese)."""
    if ZH and en not in vo.marks:
        said, n = "", []
        for k, w in enumerate(vo.utt.words):
            bare = "".join(c for c in w.text if c.isalnum())
            said += bare
            n += [k] * len(bare)
        vo.marks[en] = n[said.rindex(zh)]
    return en


def ease(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------------------------------------------------------------- the picture
class Hull(A.Section):
    """The section of ``art``, turned about a point low in the ship, so that a low weight stays where it is and a high one swings out."""

    def __init__(self, at=(0.0, WATER), u=UNIT, guns=False, ports=False):
        super().__init__(at, u, guns=guns)
        if not ports:
            self.remove(self.ports)
        self.wide = 1.0
        p = C.section()                                                     # the inside of the planking, an even thickness all round
        d = np.roll(p, -1, axis=0) - np.roll(p, 1, axis=0)
        n = np.c_[-d[:, 1], d[:, 0]] / np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]
        q = p + 0.40 * n
        q = q[(np.abs(q[:, 0]) > 0.12) & (q[:, 1] < 11.15) & (np.sign(q[:, 0]) == np.sign(p[:, 0]))]
        mid = len(q) // 2
        q = np.r_[q[:mid], [[q[mid - 1, 0], 11.2], [q[mid, 0], 11.2]], q[mid:]]
        self.hull[1].set_points_as_corners([self._pt(c) for c in np.r_[q, q[:1]]])
        self.metres = {m: (m.points[:, :2] - self.at[:2]) / u + [0, C.DRAUGHT] for m in self.family_members_with_points()}
        self.looks = {m: (m.get_fill_opacity(), m.get_stroke_opacity()) for m in self.metres}
        self.pose(0.0)

    def pose(self, heel, lower=0.0):
        self.heel = heel
        self.level, self.b, self.part = floated(round(float(abs(heel)), 1), round(self.wide, 3))
        for m, q in self.metres.items():
            m.points = self.place(q)
        return self

    def frame(self, q) -> np.ndarray:
        """Metres in level axes (from the keel) to the frame."""
        q = np.atleast_2d(q)
        out = np.zeros((len(q), 3))
        out[:, 0] = self.at[0] + self.u * (q[:, 0] + PIVOT * np.sin(np.radians(self.heel)))
        out[:, 1] = self.at[1] + self.u * (q[:, 1] - self.level)
        return out

    def place(self, q) -> np.ndarray:
        q = np.asarray(q, float)
        out = self.frame(C.turn(np.atleast_2d(q) * [self.wide, 1.0], self.heel))
        return out if q.ndim == 2 else out[0]

    def push(self):
        return self.frame(np.array(self.b) * [1 if self.heel >= 0 else -1, 1])[0]

    def drowned(self):
        return self.frame(self.part * [1 if self.heel >= 0 else -1, 1])

    def show(self, k):
        for m, (f, s) in self.looks.items():
            m.set_fill(opacity=f * k)
            m.set_stroke(opacity=s * k)


def poly(points, fill, opacity=1.0, stroke=None, sw=0.0) -> VMobject:
    m = VMobject(fill_color=fill, fill_opacity=opacity, stroke_color=stroke or fill, stroke_width=sw)
    p = np.asarray(points, float)
    m.set_points_as_corners([*p, p[0]])
    return m


def ring(k: int, z0: float, z1: float) -> np.ndarray:
    """One side of the ship between two heights, as thick as it is drawn (metres)."""
    p = C.section()
    p = p[(p[:, 0] * k > 0) & (p[:, 1] >= z0) & (p[:, 1] <= z1)]
    p = p[np.argsort(p[:, 1])]
    return np.r_[p, (p - [0.42 * k, 0.0])[::-1]]


def specks(points, r=0.036) -> np.ndarray:
    """Small round grains, all in one shape."""
    a = np.linspace(0, 2 * np.pi, 7)
    c = np.c_[np.cos(a), np.sin(a), 0 * a] * r
    p = np.stack([c[:-1], c[:-1] * 2 / 3 + c[1:] / 3, c[:-1] / 3 + c[1:] * 2 / 3, c[1:]], 1).reshape(-1, 3)
    return (np.asarray(points)[:, None, :] + p[None]).reshape(-1, 3)


class Sheet(VGroup):
    """A fixed number of shapes that are given new outlines on every frame.  (A group whose members are replaced while an animation runs is
    filmed twice, as it was and as it is.)"""

    def __init__(self, n: int):
        super().__init__(*[VMobject() for _ in range(n)])

    def fill_with(self, drawn):
        new = [q for m in drawn for q in m.get_family() if len(q.points)]
        assert len(new) <= len(self.submobjects), len(new)
        for k, slot in enumerate(self.submobjects):
            if k >= len(new):
                slot.points = np.zeros((0, 3))
                continue
            q = new[k]
            slot.points, slot.fill_rgbas, slot.stroke_rgbas, slot.stroke_width = q.points, q.fill_rgbas, q.stroke_rgbas, q.stroke_width
            slot.sheen_direction, slot.sheen_factor, slot.joint_type, slot.cap_style = q.sheen_direction, q.sheen_factor, q.joint_type, q.cap_style


def dashes(points, colour, sw, n=70, opacity=1.0) -> VMobject:
    """A dashed line as one shape."""
    p = np.asarray(points, float)
    d = DashedVMobject(VMobject().set_points_as_corners(p if len(p) == 2 else [*p, p[0]]), num_dashes=n)
    m = VMobject(stroke_color=colour, stroke_width=sw, stroke_opacity=opacity, fill_opacity=0)
    m.points = np.concatenate([q.points for q in d])
    return m


class Water(Sheet):
    """Deep water across the whole frame, its line always level.  ``front`` False: what is behind the ship; True: the thin veil before her."""

    MOTES = np.random.default_rng(21).random((60, 3))

    def __init__(self, front: bool, y: float = WATER):
        super().__init__(9)
        self.front, self.y, self.t, self.k = front, y, 0.0, 1.0
        self.draw(0)
        self.add_updater(lambda m, dt: m.draw(dt))

    def draw(self, dt):
        self.t += dt
        x = np.linspace(-7.6, 7.6, 70)
        t = self.t
        if not self.front:
            far = self.y + 0.10 + 0.03 * np.sin(2.3 * x - 0.8 * t) + 0.02 * np.sin(4.1 * x + 1.1 * t)
            near = self.wave(x, t)
            a = poly([*np.c_[x, far, 0 * x], [7.6, -4.4, 0], [-7.6, -4.4, 0]], "#2F6C87", 0.55)
            b = poly([*np.c_[x, near, 0 * x], [7.6, -4.4, 0], [-7.6, -4.4, 0]], "#1C4E68", 1.0)
            b.set_fill(["#2A6A86", "#143E55", "#0A2130"], 1.0)
            b.sheen_direction = DOWN
            rays = VGroup(*[poly([[c + s, self.y - 0.1, 0], [c + s + w, self.y - 0.1, 0], [c + s + 1.7 * w - 0.8, -4.4, 0], [c + s - 0.9 - 0.4 * w, -4.4, 0]], "#9FD8E8", 0.035)
                            for c, w, s in ((q, v, 0.35 * np.sin(0.23 * t + q)) for q, v in ((-5.6, 0.8), (-3.4, 0.5), (0.6, 0.9), (3.2, 0.6), (5.7, 0.9)))])
            air = poly([[-7.6, self.y + 4.4, 0], [7.6, self.y + 4.4, 0], [7.6, self.y, 0], [-7.6, self.y, 0]], "#000000")      # light over the water
            air.fill_rgbas = np.array([[0.16, 0.30, 0.38, 0.0], [0.17, 0.31, 0.39, 0.10], [0.25, 0.42, 0.50, 0.42]])
            air.sheen_direction = DOWN
            motes = VMobject(fill_color="#BFE6F0", fill_opacity=0.38, stroke_width=0)             # specks that drift in the water: it is never still
            q, wide = self.MOTES, 15.4
            motes.points = specks(np.c_[(q[:, 0] * wide + (0.10 + 0.10 * q[:, 2]) * t) % wide - wide / 2, self.y - 0.4 - 3.2 * q[:, 1] + 0.10 * np.sin(0.5 * t + 9 * q[:, 2]), 0 * q[:, 0]], 0.026)
            drawn = [air, a, b, rays, motes]
        else:
            near = self.wave(x, t)
            line = VMobject(stroke_color=A.SEA_LINE, stroke_width=3.2).set_points_as_corners(np.c_[x, near, 0 * x])
            veil = poly([*np.c_[x, near, 0 * x], [7.6, -4.4, 0], [-7.6, -4.4, 0]], "#1D5C78", 0.34)
            drawn = [veil, line]
        self.fill_with(drawn)
        if self.k < 1:
            for m in self.family_members_with_points():
                m.fill_rgbas = m.fill_rgbas * [1, 1, 1, self.k]
                m.stroke_rgbas = m.stroke_rgbas * [1, 1, 1, self.k]

    def wave(self, x, t):
        return self.y + 0.030 * np.sin(1.7 * x + 1.1 * t) + 0.016 * np.sin(3.9 * x - 1.7 * t)


class Rig(VGroup):
    """The ship on her water, with the two forces.  Everything is a number that ``to`` moves while the scene goes on: ``shown``, ``kg``, ``lean``
    (where a hand would hold her; ``free`` lets her go), the growth of each arrow, the glow of each part."""

    START = dict(water=0.0, shown=0.0, kg=2.1, lean=0.0, tint=0.0, gather=0.0, lit=0.0, drops=0.0, weight=0.0, push=0.0, plumb=0.0, middle=0.0, gap=0.0, turn=0.0, wind=0.0, rock=0.35,
                 guns=0.0, beams=0.0, small=0.0, shade=0.0, wide=1.0, long=1.45, guides=0.0, ghost=0.0, strip=0.0, second=0.0, risen=0.0, bare=0.0, spread=0.0, was=0.0, x=0.0)

    def __init__(self, hull: Hull, **start):
        super().__init__()
        self.hull, self.time, self.moves, self.free, self.heel, self.speed, self.stiff, self.damp = hull, 0.0, {}, False, 0.0, 0.0, 0.45, 0.5
        for k, v in {**self.START, **start}.items():
            setattr(self, k, v)
        self.sea, self.veil = Water(False), Water(True)
        for w in (self.sea, self.veil):
            w.clear_updaters()
        rng = np.random.default_rng(11)
        p = []
        while len(p) < 150:                                                     # grains of the ship's weight: their middle is the point they gather into
            q = np.array([rng.uniform(-5.6, 5.6), rng.uniform(0.3, 11.0)])
            half = np.interp(q[1], *zip(*[(b, a) for a, b in C.HALF]))
            if abs(q[0]) < half - 0.15 and rng.random() < np.exp(-q[1] / 1.5):
                p.append(q)
        self.grains, self.late = np.array(p) + [0, 2.1] - np.mean(p, 0), rng.random(150)
        w = []
        while len(w) < 90:
            q = np.array([rng.uniform(-5.6, 5.6), rng.uniform(0.3, C.DRAUGHT - 0.1)])
            if abs(q[0]) < np.interp(q[1], *zip(*[(b, a) for a, b in C.HALF])) - 0.15:
                w.append(q)
        self.wet, self.wlate = np.array(w), rng.random(90)
        self.labels, self.x = None, float(hull.at[0])
        self.behind, self.over = Sheet(3), Sheet(90)
        self.redraw()
        self.add_updater(lambda m, dt: m.advance(dt))

    def to(self, over: float = 0.6, **goals):
        for k, v in goals.items():
            self.moves[k] = (self.time, max(over, 1e-3), getattr(self, k), v)
        return self

    def let_go(self, stiff=0.45, damp=0.5):
        self.free, self.stiff, self.damp, self.speed = True, stiff, damp, 0.0

    def hold(self):
        self.free, self.lean, self.speed = False, self.heel, 0.0
        self.moves.pop("lean", None)

    def advance(self, dt):
        n = max(1, int(np.ceil(dt * 120)))
        for _ in range(n if dt > 0 else 0):
            h = dt / n
            self.time += h
            for k, (t0, over, a, b) in list(self.moves.items()):
                x = (self.time - t0) / over
                setattr(self, k, a + (b - a) * float(ease(x)))
                if x >= 1:
                    del self.moves[k]
            if self.free:
                self.speed += np.degrees(-self.stiff * lever(self.heel, self.kg)) * h - (self.damp + 0.25 * max(0.0, self.heel - 75)) * self.speed * h     # on her side the sea holds her
                self.heel += self.speed * h
            else:
                self.heel = self.lean + self.rock * np.sin(1.25 * self.time)
        self.sea.t = self.veil.t = self.time
        self.redraw()

    # what is drawn on every frame
    def redraw(self):
        s = self.hull
        s.kg, s.wide, s.at[0] = self.kg, self.wide, self.x
        s.pose(self.heel)
        s.show(self.shown)
        if self.bare > 0:
            for m in s.decks:
                m.set_fill(opacity=self.shown * (1 - self.bare)).set_stroke(opacity=self.shown * (1 - self.bare))
        self.sea.k = self.veil.k = self.water
        self.sea.draw(0)
        self.veil.draw(0)
        self.w, self.p = s.weight(), s.push()
        over, body = [], s.place(outline(1.0))
        if self.second > 0:
            q = s.frame(outline(12.9 / 11.7))                                   # the next ship: 1.2 metres broader on the gun decks
            over = [poly(q, "#D9C7A2", 0.10 * self.second), dashes(q, "#E8D9B8", 4, 70, self.second)]
            if self.risen > 0:
                p = outline(12.9 / 11.7)
                over.insert(1, poly(s.frame(C.under(p, 11.2 * self.risen)), "#B98A57", 0.85 * self.second))
        self.behind.fill_with(over)
        over = VGroup()
        if self.shade > 0:
            over.add(poly(body, "#05080C", 0.62 * self.shade))
        if self.tint > 0:
            k = 1 - 0.985 * ease(self.gather * 1.25)
            over.add(poly(self.w + (body - self.w) * k, AMBER, 0.42 * self.tint))
            if self.gather < 1:
                g = ease(self.gather * 1.7 - 0.7 * self.late)[:, None]
                m = VMobject(fill_color=AMBER, fill_opacity=0.95 * self.tint, stroke_width=0)
                m.points = specks(s.place(self.grains) * (1 - g) + self.w * g)
                over.add(m)
        if self.lit > 0:
            over.add(poly(s.drowned(), PUSH, 0.40 * self.lit, PUSH, 3.5).set_stroke(opacity=0.9 * self.lit))
            if 0 < self.drops < 1:
                g = ease(self.drops * 1.7 - 0.7 * self.wlate)[:, None]
                m = VMobject(fill_color="#C9F5D8", fill_opacity=0.95, stroke_width=0)
                m.points = specks(s.place(self.wet) * (1 - g) + self.p * g)
                over.add(m)
        if self.beams > 0:
            glow = VGroup(*[poly(s.place(ring(k, C.DRAUGHT, 11.3)), RED, 0.80 * self.beams) for k in (-1, 1)])
            for m in s.decks[3:]:
                glow.add(poly(m.points[::4], "#FF8A5C", 0.92 * self.beams))
            over.add(glow)
        if self.guns > 0:
            for m in s.guns:
                over.add(m.copy().set_fill(AMBER if m.get_fill_color().to_hex().upper() == "#B08A3E" else "#C97F2A", self.guns).set_stroke(opacity=self.guns))
        if self.small > 0:
            over.add(poly(s.drowned(), A.SEA_LINE, 0.16 * self.small, INK, 5).set_stroke(opacity=self.small))
        if self.strip > 0:
            for k in (-1, 1):                                                         # 42 centimetres: 21 on either side
                q = C.section()
                q = q[q[:, 0] * k > 0.4]
                q = q[np.argsort(q[:, 1])]
                over.add(poly(s.place(np.r_[q + [0.03 * k, 0], (q * [1 - 0.42 / 11.7, 1] - [0.05 * k, 0])[::-1]]), AMBER, self.strip))
        over.add(*self.forces())
        self.over.fill_with(over)
        if len(self.submobjects) != 5 or self.submobjects[2] is not s:
            self.submobjects = [self.sea, self.behind, s, self.veil, self.over]

    def forces(self):
        out, (wx, wy, _), (px, py, _) = [], self.w, self.p
        if self.wind > 0:
            for k, (y, x0) in enumerate(((3.15, 6.3), (2.62, 5.6), (2.05, 6.4))):
                a = (self.time * 1.1 + 0.31 * k) % 1.0
                x = np.linspace(x0, x0 - 2.3, 24)
                c = VMobject(stroke_color="#C6DCE8", stroke_width=5).set_points_smoothly(np.c_[x, y + 0.10 * np.sin(2.2 * x + k), 0 * x])
                piece = VMobject(stroke_color="#C6DCE8", stroke_width=5).pointwise_become_partial(c, max(0, 1.35 * a - 0.35), min(1, 1.35 * a))
                out.append(piece.set_stroke(opacity=0.75 * self.wind))
        if self.middle > 0:
            a, b = self.hull.place((0, 0.1)), self.hull.place((0, 11.0))
            out.append(dashes([a, b], INK, 2.4, 26, 0.5 * self.middle))
        if self.plumb > 0:
            out.append(Line([wx, 3.3, 0], [wx, 3.3 - 7.0 * self.plumb, 0], color=INK, stroke_width=3).set_stroke(opacity=0.9))
        if self.was > 0:                                              # where the push stood when she was narrower
            _, b, _ = floated(round(float(self.heel), 1), 1.0)
            x = self.hull.frame(b)[0, 0]
            out.append(dashes([[x, py + self.long + 0.45, 0], [x, py - 0.55, 0]], PUSH, 3.5, 11, 0.9 * self.was))
        if self.spread > 0:                                                      # broader on both sides
            q = self.hull.drowned()
            for k, x in ((-1, q[:, 0].min()), (1, q[:, 0].max())):
                y = WATER - 0.55
                out += [Line([x + 0.22 * k, y, 0], [x + 0.78 * k, y, 0], color=INK, stroke_width=8).set_stroke(opacity=self.spread),
                        poly([[x + 0.76 * k, y + 0.2, 0], [x + 0.76 * k, y - 0.2, 0], [x + 1.12 * k, y, 0]], INK, self.spread)]
        if self.guides > 0:
            out += [Line([x, 3.1, 0], [x, -3.05, 0], color=c, stroke_width=2.2).set_stroke(opacity=0.85 * self.guides) for x, c in ((wx, AMBER), (px, PUSH))]
        if self.gap > 0 and abs(wx - px) > 0.02:
            rights = (px - wx) * np.sign(self.heel or 1) < 0
            y0, y1 = min(wy - self.long, py) + 0.05, max(py + self.long, wy) - 0.05
            out.append(poly([[wx, y0, 0], [px, y0, 0], [px, y1, 0], [wx, y1, 0]], PUSH if rights else RED, (0.30 if rights else 0.50) * self.gap))
        dots = []
        for at, up, col, k in ((self.w, False, AMBER, self.weight), (self.p, True, PUSH, self.push)):
            if k > 0:
                a = A.arrow(at, up, col, max(0.40, self.long * k), 0.18)
                a[2].scale(1.25 * min(1, 2 * k))
                a[2].set_stroke("#0B0E14", 3)
                a[:2].set_opacity(min(1, max(0, 2.5 * k - 0.4)))
                dots.append(a[2])
                out += [a[0], a[1]]
        out += dots                                                 # when the two are in line, neither point hides behind the other's arrow
        if self.turn != 0:                                          # which way the pair turns her: a bent arrow over her deck
            back = self.turn > 0
            c, mid = self.hull.place((0, PIVOT)), 90 + self.heel
            r = self.hull.u * (11.2 - PIVOT) + 0.42
            a0, a1 = (mid + 15, mid - 15) if back else (mid - 15, mid + 15)
            col = PUSH if back else RED
            th = np.radians(np.linspace(a0, a1, 24))
            arc = VMobject(stroke_color=col, stroke_width=11).set_points_smoothly(np.c_[c[0] + r * np.cos(th), c[1] + r * np.sin(th), 0 * th][:-2])
            e, d = np.array([np.cos(th[-3]), np.sin(th[-3]), 0]), (1 if a1 > a0 else -1)
            tan = np.array([-e[1], e[0], 0]) * d
            tip = c + r * e
            out += [arc.set_stroke(opacity=abs(self.turn)), poly([tip + 0.23 * e, tip - 0.23 * e, tip + 0.46 * tan], col, abs(self.turn))]
        if self.labels:
            out += self.labels(self)
        return out


def tag(rig, text, colour, side, x, at, k):
    """A word at the edge of the picture and a thin line from it to its point."""
    y = at[1] + 0.66 * np.exp(-((at[1] - WATER + 0.02) / 0.42) ** 2)                 # the word itself never lies across the water line
    m = text.copy().move_to([x, y, 0], aligned_edge=RIGHT if side < 0 else LEFT).set_opacity(k)
    a = [x + 0.15 * -side, y, 0]
    b = [at[0] + 0.24 * side, at[1], 0]
    return [Line(a, b, color=colour, stroke_width=2.2).set_stroke(opacity=0.75 * k), m]


# -------------------------------------------------------------------------------------------------------------- p1: the page, the dividers
def dividers(a, b, long: float = 1.75) -> VGroup:
    """A pair of iron dividers standing on two points."""
    a, b = np.array(a, float), np.array(b, float)
    top = (a + b) / 2 + UP * np.sqrt(max(long ** 2 - (np.linalg.norm(b - a) / 2) ** 2, 0.1))
    g = VGroup()
    for q in (a, b):
        d = (top - q) / np.linalg.norm(top - q)
        n = np.array([-d[1], d[0], 0])
        g.add(poly([q, q + d * 0.55 + n * 0.035, top + n * 0.07, top - n * 0.07, q + d * 0.55 - n * 0.035], "#4A4F58", 1, "#22252B", 1.5))
    g.add(Circle(0.15, fill_color="#6B717C", fill_opacity=1, stroke_color="#22252B", stroke_width=2).move_to(top), Dot(top, 0.045, color="#22252B"))
    return g


def glance(p: VGroup, looks, seed: int = 0):
    """Someone sitting still: breathing, eyes going from place to place, a blink now and then.  ``looks``: (seconds, dx, dy)."""
    p.t = 0.0
    home, tall, base = [e.get_center() - p.get_center() for e in p.eyes], [e.height for e in p.eyes], p.get_center().copy()
    s = p.height / 3.0

    def upd(m, dt):
        m.t += dt
        lift = 0.016 * np.sin(1.5 * m.t + seed)
        m.move_to(base + UP * lift)
        x = y = 0.0
        for t0, dx, dy in looks:
            k = float(ease((m.t - t0) / 0.25))
            x, y = x + (dx - x) * k, y + (dy - y) * k
        shut = 0.15 if (m.t + 0.9 * seed) % 3.7 > 3.58 else 1.0
        for e, h, q in zip(m.eyes, tall, home):
            e.stretch_to_fit_height(h * shut).move_to(m.get_center() + q + s * np.array([x, y, 0]))
    p.add_updater(upd)
    return p


# -------------------------------------------------------------------------------------------------------------- k5: the two decks, close
DECK_U, DECK_Y = 1.25, -3.05


def deck_at(x, z):
    return np.array([DECK_U * x, DECK_Y + DECK_U * (z - C.DRAUGHT), 0.0])


def beam(z: float, thick: float, tone=(A.OAK_LIGHT, "#7A4B2B"), seed=0, dim=1.0, scale=1.0) -> VGroup:
    """One deck beam from side to side with its two knees; ``z`` is the top of the beam (metres), ``thick`` its depth."""
    half = float(np.interp(z, *zip(*[(b, a) for a, b in C.HALF]))) - 0.40
    k0 = 0.55 + 1.35 * thick
    rng = np.random.default_rng(seed)
    g = VGroup()
    for k in (-1, 1):                                                     # a knee: grown crooked, bolted under the beam and to the side
        c = [deck_at(k * half, z - thick), deck_at(k * (half - k0 * 1.15), z - thick)]
        bend = [deck_at(k * (half - k0 * 1.15 + k0 * 1.0 * np.sin(a)), z - thick - k0 * 1.05 * (1 - np.cos(a))) for a in np.linspace(0, np.pi / 2, 12)]
        end = [deck_at(k * half, z - thick - k0 * 1.45), deck_at(k * (half - 0.42 * k0), z - thick - k0 * 1.45)]
        g.add(poly([c[0], *bend, end[1], end[0]], A.OAK, 1, A.OAK_DARK, 2.5))
        g.add(*[Dot(deck_at(k * (half - 0.20 * k0), z - thick - k0 * q), 0.045, color="#3A2416") for q in (0.35, 0.80, 1.22)])
    m = poly([deck_at(-half, z - thick), deck_at(half, z - thick), deck_at(half, z), deck_at(-half, z)], A.OAK_LIGHT, 1, A.OAK_DARK, 2.5)
    m.set_fill(["#C69363", "#9C6A40"], 1.0)
    m.sheen_direction = DOWN
    g.add(m)
    for _ in range(5):
        y = z - thick * rng.uniform(0.15, 0.88)
        x = np.sort(rng.uniform(-half + 0.2, half - 0.2, 2))
        g.add(Line(deck_at(x[0], y), deck_at(x[1], y + rng.uniform(-0.01, 0.01)), color=A.OAK_DARK, stroke_width=1.6, stroke_opacity=0.55))
    if dim < 1:
        for q in g.family_members_with_points():
            q.set_color(ManimColor(A.OAK_DARK).interpolate(ManimColor("#120D0A"), 1 - dim)).set_stroke("#0E0A08", 1.5)
    if scale != 1:
        g.scale(scale, about_point=[0, 0.4, 0])
    return g


DECKS = (5.55, 7.95, 10.15)                                 # tops of the beams of the three decks
NEEDED, BUILT = 0.24, 0.50                                      # their depth in the drawing, metres (schematic: no such figures were published)


class Shape(StoryScene):
    def construct(self):
        self.chapter("2", "By eye", "凭眼力", shots.yard_frames)
        self.mark("music:yard")
        self.page_and_eye()
        self.two_points()
        self.leaning()
        self.vasa()
        self.beams()
        self.wider()
        self.stone()

    # ------------------------------------------------------------------------------------------------------------------- p1
    def page_and_eye(self):
        x0 = -2.35
        sheet = A.page(7.6, 6.7, fold=False).move_to([0, 0, 0])
        sheet.remove(sheet[2])                                              # (a stain would pass for something drawn)
        pen, ink = A.quill(1.9), A.INKBROWN
        pen.nib = np.array([-0.05, -0.18, 0]) * 1.9 / 1.8

        def carry(to):
            pen.shift(np.array(to) - pen.nib)
            pen.nib = np.array(to, float)

        def follow(line):
            pen.clear_updaters()
            pen.add_updater(lambda m: carry(line.get_end()) if len(line.points) else None)

        def lift(to, over):
            """The pen goes to another place on the page, a little off the paper on the way."""
            pen.clear_updaters()
            was, to = pen.nib.copy(), np.array(to, float)
            return UpdateFromAlphaFunc(pen, lambda m, a: carry(was + (to - was) * a + UP * 0.25 * np.sin(np.pi * a)), run_time=over)
        # p1 [B12 B13] shipyard, frames
        with self.voiceover("There was no drawing of the Vasa, and no calculation. <bookmark mark='a'/>A master shipwright was given the main measurements. The rest came from "
                            "proportions he had learned, and from his eye.") as vo:
            self.wait(0.35)
            self.hush(0.42, 0.5)
            self.play(FadeIn(sheet, shift=UP * 0.5), run_time=0.9)
            self.creep(0.0035)
            carry([-0.6, 0.55, 0])
            pen.t = 0.0

            def hover(m, dt):                                                      # it hangs over the empty page, and writes nothing
                m.t += dt
                carry([-0.6 + 0.30 * np.sin(1.1 * m.t), 0.55 + 0.14 * np.sin(1.9 * m.t), 0])
            pen.add_updater(hover)
            self.play(FadeIn(pen), run_time=0.4)
            self.wait(max(0.1, vo.until("a") - 0.45))
            man = A.person("old", h=5.6, facing=-1)
            man.move_to([4.55, -4.35, 0], aligned_edge=DOWN)
            glance(man, [(0, -0.05, -0.03), (1.3, 0.0, 0.0), (2.0, -0.06, 0.02), (3.4, -0.07, 0.02), (5.6, -0.04, -0.05)], 1)

            def measured(y, half, en, zh):
                g = VGroup(Line([x0 - half, y, 0], [x0 + half, y, 0]), Line([x0 - half, y - 0.16, 0], [x0 - half, y + 0.16, 0]), Line([x0 + half, y - 0.16, 0], [x0 + half, y + 0.16, 0]))
                return g.set_stroke(ink, 5), T(en, zh, 40, ink).move_to([x0, y + 0.46, 0])
            keel, kw = measured(1.95, 3.15, "the keel", "龙骨")
            broad, bw = measured(-0.90, 1.95, "the breadth", "船宽")
            self.play(FadeIn(man, shift=LEFT * 0.4), sheet.animate.shift(RIGHT * x0), lift(keel[0].get_start(), 0.8), run_time=0.8)
            vo.wait_until(say(vo, "was given", "只有几个"))
            self.mark("hit:quill")
            follow(keel[0])
            self.play(FadeIn(keel[1]), Create(keel[0]), FadeIn(kw), run_time=0.7)
            self.play(FadeIn(keel[2]), lift(broad[0].get_start(), 0.25), run_time=0.25)
            follow(broad[0])
            self.play(FadeIn(broad[1]), Create(broad[0]), FadeIn(bw), run_time=0.6)
            pen.clear_updaters()
            self.play(FadeIn(broad[2]), FadeOut(pen, shift=UR * 0.4), run_time=0.3)
            vo.wait_until(say(vo, "The rest", "其余的"))
            step = 6.3 / 4
            feet = ValueTracker(0.0)
            pair = VGroup()

            def walk(m):
                n = min(int(feet.get_value()), 3)
                k = ease(feet.get_value() - n)
                a = np.array([x0 - 3.15 + step * n, 1.95, 0])                       # the foot that stands; the other swings round it
                b = a + RIGHT * step * (-np.cos(np.pi * k)) if n else a + RIGHT * step * k
                m.become(dividers(a, b if np.linalg.norm(b - a) > 0.05 else a + RIGHT * 0.05, 1.22))
            pair.add_updater(walk)
            walk(pair)
            marks = [Dot([x0 - 3.15 + step * k, 1.95, 0], 0.065, color=RED) for k in range(1, 4)]
            go = max(1.4, vo.until(say(vo, "and from his eye", "靠自己的眼力"), 1.4) - 0.55)
            self.play(FadeIn(pair), FadeOut(kw), run_time=0.3)
            self.play(feet.animate.set_value(4.0), LaggedStart(*[FadeIn(d, scale=0.5) for d in marks], lag_ratio=0.9), run_time=go, rate_func=linear)
            pair.clear_updaters()
            u = 1.95 / 5.85
            p = C.section()
            n = len(p) // 2
            left, right = p[n:], p[:n]
            to_page = lambda q: np.c_[x0 + u * q[:, 0], -0.90 + u * (q[:, 1] - 5.4), 0 * q[:, 0]]  # noqa: E731
            curve = VMobject(stroke_color=ink, stroke_width=6).set_points_as_corners(to_page(np.r_[left, right]))
            self.mark("hit:quill")
            carry(curve.get_start())
            self.play(FadeIn(pen, shift=DL * 0.3), FadeOut(pair, shift=UP * 0.2), FadeOut(bw), run_time=0.25)
            follow(curve)
            self.play(Create(curve), run_time=max(1.0, vo.remaining(1.0)), rate_func=smooth)
            pen.clear_updaters()
        self.wait(0.35)
        # the line he drew by eye is the ship of what follows
        s = Hull()
        big = VMobject(stroke_color=A.OAK_LIGHT, stroke_width=6).set_points_as_corners(s.place(np.r_[left, right]))
        self.film(None, dissolve=0.9)
        man.clear_updaters()
        self.play(*[FadeOut(m) for m in (sheet, man, pen, keel, broad, *marks)], curve.animate.become(big), self.camera.frame.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=1.0)
        self.level()
        self.curve = curve

    # ------------------------------------------------------------------------------------------------------------------- p2
    def two_points(self):
        rig = self.rig = Rig(Hull())
        rig.tw = rig.tp = 0.0
        weight, push = T("weight", "重心", 44, AMBER, bold=True), T("push", "浮力", 44, PUSH, bold=True)
        rig.labels = lambda r: (tag(r, weight, AMBER, 1, 4.05, r.w, r.tw) if r.tw > 0 else []) + (tag(r, push, PUSH, -1, -4.05, r.p, r.tp) if r.tp > 0 else [])
        note = self.note = T("(schematic)", "（示意图）", 22, SOFT)
        self.pin()
        # p2 [physics] section from ASTERN; amber arrow down from the weight, green arrow up from the middle of the drowned part; in line
        self.mark("music:reckoning")
        with self.voiceover("Here is what he had no way to calculate. <bookmark mark='a'/>A ship's weight pulls down as if all of it sat at one point. <bookmark mark='b'/>The "
                            "water pushes up through another, the middle of the part that is under the surface. <bookmark mark='c'/>When she is upright, the two are in line.") as vo:
            self.remove(self.curve)
            self.add(rig, self.curve)
            rig.to(0.8, water=1.0)
            self.play(FadeIn(note), run_time=0.6)
            rig.to(0.9, shown=1.0)
            self.play(FadeOut(self.curve), run_time=1.0)
            vo.wait_until("a")
            rig.to(0.45, tint=1.0)
            at = vo.until(say(vo, "as if", "合在一个点上"))
            self.wait(at)
            rig.to(1.5, gather=1.0)
            self.wait(1.05)
            rig.to(0.8, weight=1.0, tw=1.0)
            vo.wait_until("b")
            rig.to(0.5, lit=1.0, shade=1.0, tint=0.0)
            self.wait(max(0.3, vo.until(say(vo, "the middle of", "合在另一个点上")) - 0.1))
            rig.to(1.5, drops=1.0)
            self.wait(1.05)
            rig.to(0.8, push=1.0, tp=1.0)
            vo.wait_until("c")
            rig.to(0.8, plumb=1.0, shade=0.0, lit=0.45)
        self.wait(0.5)

    def pin(self):
        """Keep the small note in the corner of what the camera sees."""
        fr = self.camera.frame
        self.note.add_updater(lambda m: m.move_to(fr.get_corner(DR) + [-0.55, 0.37, 0], aligned_edge=RIGHT))

    # ------------------------------------------------------------------------------------------------------------------- p3
    def leaning(self):
        rig = self.rig
        # p3 [physics] 25 degrees; push dot slides; low weight rights her; weight lifted, passes the push, she goes over (schematic)
        with self.voiceover("When she leans, the push moves out towards the low side. <bookmark mark='a'/>As long as it is further out than the weight, it turns her upright again. "
                            "<bookmark mark='b'/>But the higher the weight sits, the further it swings out too. <bookmark mark='c'/>And once the weight is further out than the "
                            "push, the same two forces turn her over.") as vo:
            rig.to(0.4, plumb=0.0, wind=1.0, middle=1.0, rock=0.0)
            self.wait(0.25)
            rig.to(max(1.8, vo.until("a") - 0.7), lean=25.0)
            vo.wait_until("a")
            assert lever(25, rig.kg) > 1.4                                      # the push stands clear on the low side
            rig.to(0.6, gap=1.0, wind=0.0)
            self.wait(max(0.5, vo.until(say(vo, "it turns her", "就会把船托回来")) - 0.45))
            rig.to(0.45, turn=1.0)
            self.wait(0.45)
            rig.let_go(1.1, 2.0)
            self.wait(0.7)
            rig.to(0.6, gap=0.0, turn=0.0)
            vo.wait_until("b")
            rig.to(1.4, kg=4.4)                                                 # upright, the weight is lifted; then she leans, and it swings out
            self.wait(max(1.2, vo.until(say(vo, "the further it", "船歪的时候")) - 0.15))
            rig.hold()
            rig.to(0.4, wind=1.0)
            rig.to(1.5, lean=25.0)
            self.wait(0.7)
            rig.to(0.6, gap=1.0)
            vo.wait_until("c")
            assert lever(25, 4.4) > 0.6 and lever(25, 8.5) < -0.9
            rig.to(max(1.2, vo.until(say(vo, "the same two", "还是这两个力")) - 0.6), kg=8.5)
            self.wait(max(0.6, vo.until(say(vo, "the same two", "还是这两个力")) - 0.2))
            rig.to(0.45, turn=-1.0, wind=0.0)
            self.wait(max(0.4, vo.until(say(vo, "turn her over", "却会把船压翻")) - 0.9))
            self.mark("hit:timber")
            rig.to(0.6, tw=0.0, tp=0.0)
            rig.let_go(0.30, 0.25)
            vo.wait_until(say(vo, "turn her over", "却会把船压翻"))
            rig.to(1.2, turn=0.0, gap=0.0)
        self.wait(1.3)
        assert rig.heel > 45                                                # on her side, by the arithmetic alone
        rig.to(0.5, shown=0.0, weight=0.0, push=0.0, lit=0.0, middle=0.0)
        self.wait(0.5)

    # ------------------------------------------------------------------------------------------------------------------- p4
    def vasa(self):
        rig = self.rig
        rig.hull = Hull((-2.3, WATER), guns=True, ports=True)
        rig.hold()
        rig.moves.clear()
        rig.lean, rig.heel, rig.shown, rig.kg, rig.long, rig.rock = 0.0, 0.0, 0.0, 5.9, 0.66, 0.0
        rig.labels, rig.x = None, -2.3
        rig.redraw()
        assert 0.02 < lever(8, 5.9) < 0.09                                 # a hair, and still on the side that rights her
        # p4 [H19 H20] same section, weight high, thin gap; guns light up as two thin rows; then beams and high sides glow, small body outlined
        with self.voiceover("In the Vasa the weight sat too high, and very little was left to bring her back. <bookmark mark='a'/>All her guns together were only about a twentieth "
                            "of it. <bookmark mark='b'/>The trouble was the ship herself. Above the water, she was too tall and too heavily built. Below it, she was too small.") as vo:
            rig.to(0.5, shown=1.0)
            who = T("Vasa", "瓦萨号", 40, "#E3B684", bold=True).move_to([-0.15, -2.75, 0], aligned_edge=LEFT)
            self.play(FadeIn(who), run_time=0.4)
            rig.to(0.6, weight=1.0, push=1.0)
            rig.to(2.0, lean=8.0)
            self.wait(max(0.4, vo.until(say(vo, "and very little", "能把它托回来")) - 1.4))
            rig.to(0.6, guides=1.0, gap=1.0, rock=1.2)
            glass = self.lens(rig, [4.15, 1.05, 0], 1.70)
            words = T("", "所剩无几", 44, bold=True) if ZH else lines("very little", "to bring her back", size=40, bold=True, align=ORIGIN)
            words.move_to([4.15, -1.62, 0])
            self.play(FadeIn(glass), run_time=0.6)
            self.play(FadeIn(words, shift=UP * 0.12), run_time=0.5)
            vo.wait_until("a")
            rig.to(0.5, guns=1.0, shade=1.0, weight=0.0, push=0.0, guides=0.0, gap=0.0, rock=0.3)
            glass.clear_updaters()
            bar = VGroup(*[D.rrect(0.62, 0.62, 0.07, "#4A3A2A", "#7E6248", 2) for _ in range(20)]).arrange_in_grid(4, 5, buff=0.13).move_to([4.15, 1.15, 0])
            self.play(FadeOut(glass), FadeOut(words), FadeOut(who), LaggedStart(*[FadeIn(b) for b in bar], lag_ratio=0.03), run_time=0.7)
            one = bar[0]
            frac = T("1/20", None, 84, AMBER, bold=True).move_to([4.15, -1.55, 0])
            self.wait(max(0.1, vo.until(say(vo, "a twentieth", "二十分之一")) - 0.15))
            self.play(one.animate.set_fill(AMBER).set_stroke("#FFE0A0", 3), FadeIn(frac, shift=UP * 0.12), run_time=0.45)
            vo.wait_until("b")
            rig.to(0.6, guns=0.0, shade=0.0, beams=1.0, rock=1.0)
            self.play(FadeOut(frac), FadeOut(one), LaggedStart(*[b.animate.set_fill(A.OAK) for b in bar[1:]], lag_ratio=0.02), run_time=0.6)
            self.wait(max(0.2, vo.until(say(vo, "Above the water", "水上的部分")) - 0.35))
            self.play(FadeOut(bar[1:]), run_time=0.35)
            x = 1.55
            tall = VGroup(Line([x, WATER + 0.12, 0], [x, WATER + 6.4 * UNIT - 0.05, 0]), Line([x - 0.16, WATER + 0.12, 0], [x + 0.16, WATER + 0.12, 0]),
                          Line([x - 0.16, WATER + 6.4 * UNIT - 0.05, 0], [x + 0.16, WATER + 6.4 * UNIT - 0.05, 0])).set_stroke(RED, 6)
            big, up = (74, 0.12) if ZH else (60, 0.0)
            t1, t2 = T("too tall", "太高", big, bold=True).move_to([2.15, 1.75 + up, 0], aligned_edge=LEFT), T("too heavy", "太重", big, bold=True).move_to([2.15, 0.65 - up, 0], aligned_edge=LEFT)
            self.play(Create(tall), run_time=0.6)
            self.wait(max(0.05, vo.until(say(vo, "too tall", "太高")) - 0.1))
            self.play(FadeIn(t1, shift=RIGHT * 0.15), run_time=0.4)
            self.wait(max(0.05, vo.until(say(vo, "too heavily", "太重")) - 0.1))
            self.play(FadeIn(t2, shift=RIGHT * 0.15), run_time=0.4)
            vo.wait_until(say(vo, "Below it", "水下的部分"))
            rig.to(0.5, small=1.0, beams=0.45)
            low = VGroup(Line([x, WATER - 0.12, 0], [x, WATER - 4.8 * UNIT, 0]), Line([x - 0.16, WATER - 0.12, 0], [x + 0.16, WATER - 0.12, 0]),
                         Line([x - 0.16, WATER - 4.8 * UNIT, 0], [x + 0.16, WATER - 4.8 * UNIT, 0])).set_stroke(A.SEA_LINE, 6)
            self.play(Create(low), run_time=0.5)
            t3 = T("too small", "太小", big, bold=True).move_to([2.15, -1.95, 0], aligned_edge=LEFT)
            self.play(FadeIn(t3, shift=RIGHT * 0.15), run_time=0.4)
        self.wait(0.5)
        self.gone = VGroup(tall, low, t1, t2, t3)

    def lens(self, rig, at, r):
        """The gap between the two pulls, twelve times as large as beside it."""
        g = Sheet(24)
        c = np.array(at, float)
        push, weight = T("push", "浮力", 26, PUSH, bold=True), T("weight", "重心", 26, AMBER, bold=True)

        def draw(m):
            w = 12 * (rig.w[0] - rig.p[0])
            mid = (rig.w + rig.p) / 2
            xs = (c[0] - w / 2, c[0] + w / 2)
            y = lambda x: np.sqrt(max(r * r - (x - c[0]) ** 2, 0)) - 0.05  # noqa: E731
            strip = poly([[xs[0], c[1] - y(xs[0]), 0], [xs[1], c[1] - y(xs[1]), 0], [xs[1], c[1] + y(xs[1]), 0], [xs[0], c[1] + y(xs[0]), 0]], PUSH, 0.30)
            rows = VGroup(*[Line([x, c[1] - y(x), 0], [x, c[1] + y(x), 0], color=k, stroke_width=9) for x, k in zip(xs, (PUSH, AMBER))])
            heads = VGroup(poly([[xs[0] - 0.24, c[1] + 0.25, 0], [xs[0] + 0.24, c[1] + 0.25, 0], [xs[0], c[1] + 0.75, 0]], PUSH),
                           poly([[xs[1] - 0.24, c[1] - 0.25, 0], [xs[1] + 0.24, c[1] - 0.25, 0], [xs[1], c[1] - 0.75, 0]], AMBER))
            q = np.array([mid[0], c[1], 0])
            small = Circle(0.24, stroke_color="#C9B483", stroke_width=4).move_to([q[0], mid[1], 0])
            tie = [Line(small.get_center() + 0.24 * np.array([np.cos(a), np.sin(a), 0]), c + r * np.array([np.cos(b), np.sin(b), 0]), color="#C9B483", stroke_width=2, stroke_opacity=0.5)
                   for a, b in ((1.45, 1.75), (-1.45, -2.25))]
            disc = Circle(r, fill_color="#0D1A24", fill_opacity=0.97, stroke_width=0).move_to(c)
            rim = Circle(r, stroke_color="#C9B483", stroke_width=9).move_to(c)
            push.move_to([xs[0] - 0.17, c[1] - 0.22, 0], aligned_edge=RIGHT)                 # each word on its own side of the gap, clear of the arrowheads
            weight.move_to([xs[1] + 0.17, c[1] + 0.22, 0], aligned_edge=LEFT)
            m.fill_with([*tie, small, disc, strip, rows, heads, push, weight, rim])
        draw(g)
        g.add_updater(draw)
        return g

    # ------------------------------------------------------------------------------------------------------------------- k5
    def beams(self):
        rig = self.rig
        near = Hull((0, DECK_Y), DECK_U, guns=True, ports=True)
        near.remove(near.decks, near.guns, near.submobjects[1])
        inner = poly(near.place(np.c_[np.sign(C.section()[:, 0]) * np.maximum(np.abs(C.section()[:, 0]) - 0.42, 0), C.section()[:, 1]]), "#19120E", 1, A.OAK_DARK, 3)
        far = VGroup(*[beam(z, BUILT, seed=9, dim=d, scale=k) for k, d in ((0.72, 0.30), (0.85, 0.55)) for z in DECKS])
        size = ValueTracker(BUILT)
        front = Sheet(48)

        def grow(m):
            m.fill_with([beam(z, size.get_value(), seed=k) for k, z in enumerate(DECKS)])
        grow(front)
        guns = near.guns
        for k, m in enumerate(guns):
            m.shift(UP * DECK_U * 0.03)
        by_deck = [VGroup(*guns[:len(guns) // 2]), VGroup(*guns[len(guns) // 2:])]
        sea = VGroup(Water(False, DECK_Y), Water(True, DECK_Y))
        ports = near.ports
        near.remove(ports)
        shot = VGroup(sea[0], near, inner, far, ports, front, sea[1])
        for w in sea:
            w.suspend_updating()
        self.mark("music:yard")
        # k5 [B10] two decks of heavy beams; Hocker named on screen
        with self.voiceover("Why so heavy? Fred Hocker, the archaeologist who led the measuring, has an explanation. <bookmark mark='a'/>The builder had never made a ship with two "
                            "full decks of guns. So he played safe, Hocker thinks, <bookmark mark='b'/>and made those decks heavier than they needed to be.") as vo:
            rig.clear_updaters()
            spot = rig.hull.place((0, 7.3))
            self.play(FadeOut(self.gone, run_time=0.35), rig.animate(run_time=1.15).scale(DECK_U / UNIT, about_point=spot).shift([-spot[0], 0.07 - spot[1], 0]), FadeIn(shot, rate_func=lambda t: ease(1.6 * t - 0.6), run_time=1.15))
            # (a run_time given to play itself would replace those of its parts: the words must be gone before the ship grows over them)
            self.remove(rig)
            for w in sea:
                w.resume_updating()
            self.bring_to_front(self.note)
            self.creep(0.003)
            # the timbers are measured, point by point
            rng = np.random.default_rng(3)
            spots = []
            for z in DECKS:
                half = 5.0
                for x in np.linspace(-half, half, 46):
                    spots += [deck_at(x, z - rng.uniform(0, 0.03)), deck_at(x + 0.1, z - BUILT + rng.uniform(0, 0.03))]
            spots = np.array(spots)
            order = spots[:, 0] / 12.6 + 0.5 + rng.uniform(-0.03, 0.03, len(spots))
            pts = VMobject(fill_color="#DDF1FF", fill_opacity=0.95, stroke_width=0)
            pts.k = 0.0

            def measure(m, dt):
                m.k += dt / 3.8
                on = spots[order < m.k]
                m.points = specks(on, 0.030) if len(on) else np.zeros((0, 3))
            pts.add_updater(measure)
            self.add(pts)
            who = VGroup(T("Fred Hocker", "弗雷德·霍克", 54, bold=True), T("archaeologist", "考古学家", 34, SOFT)).arrange(DOWN, buff=0.2).move_to([0, -1.25, 0])
            self.wait(max(0.1, vo.until(say(vo, "Fred Hocker", "弗雷德")) - 0.1))
            self.play(FadeIn(who, shift=UP * 0.12), run_time=0.6)
            vo.wait_until("a")
            one, two = T("one deck", "一层", 48, AMBER, bold=True).move_to([0, -1.25, 0]), T("two", "两层", 48, AMBER, bold=True).move_to([0, 1.60, 0])
            pts.clear_updaters()
            out = by_deck
            for d in out:
                for m in d:
                    side = 1 if m.get_center()[0] > 0 else -1
                    m.side = side
                    m.shift(LEFT * side * 0.9)
            self.play(FadeOut(who), FadeOut(pts), run_time=0.4)
            self.add(out[0])
            self.play(*[FadeIn(m, shift=RIGHT * 0.9 * m.side) for m in out[0]], FadeIn(one), run_time=0.9)
            self.wait(max(0.05, vo.until(say(vo, "two full", "两层炮")) - 0.2))
            self.play(*[FadeIn(m, shift=RIGHT * 0.9 * m.side) for m in out[1]], FadeIn(two), run_time=0.9)
            self.wait(max(0.05, vo.until(say(vo, "So he played", "霍克认为")) - 0.15))
            front.add_updater(grow)
            need = VGroup(*[DashedVMobject(poly([deck_at(-4.95, z - NEEDED), deck_at(4.95, z - NEEDED), deck_at(4.95, z), deck_at(-4.95, z)], "#000", 0, INK, 3.5), num_dashes=90) for z in DECKS[:2]])
            wn = T("needed", "需要的厚度", 44, bold=True).move_to([0, 0.05, 0])
            self.play(size.animate.set_value(NEEDED), FadeOut(one), FadeOut(two), run_time=0.8)
            self.play(FadeIn(need), FadeIn(wn, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("b")
            extra = always_redraw(lambda: VGroup(*[poly([deck_at(-4.95, z - size.get_value()), deck_at(4.95, z - size.get_value()), deck_at(4.95, z - NEEDED), deck_at(-4.95, z - NEEDED)],
                                                        AMBER, 0.75) for z in DECKS[:2]]))
            self.add(extra, need)
            wb = T("built", "造出来的厚度", 56, AMBER, bold=True).move_to([0, -0.25, 0])
            self.mark("hit:timber")
            self.play(size.animate.set_value(BUILT), FadeOut(wn, shift=DOWN * 0.3), run_time=0.9)
            self.play(FadeIn(wb, shift=UP * 0.1), run_time=0.5)
        self.wait(0.6)
        front.clear_updaters()
        self.sweep()
        self.level()
        self.creep(0)

    # ------------------------------------------------------------------------------------------------------------------- p5
    def wider(self):
        rig = self.rig = Rig(Hull((0.0, WATER)), kg=4.2, long=1.35, rock=0.4)
        note = self.note
        self.mark("music:reckoning")
        # p5 [B16 B17 B36 Q26] width dimension opens 42 cm; Äpplet's outline behind her
        with self.voiceover("A wider ship stands more firmly, and the museum that keeps the Vasa today thinks that Hein Jacobsson had his doubts. <bookmark mark='a'/>He built her "
                            "forty-two centimetres wider than the measurements he was given. <bookmark mark='b'/>And he had begun to build the next large ship, the Äpplet, more "
                            "than a metre wider still, before the Vasa had even sailed.") as vo:
            assert floated(16.0, 1.3)[1][0] < floated(16.0)[1][0] - 0.5          # broader, the push stands further out
            rig.lean = 16.0
            self.add(rig)
            self.pin()
            rig.to(0.5, water=1.0, shown=1.0, weight=1.0, push=1.0, gap=1.0)
            self.play(FadeIn(note), run_time=0.5)
            self.wait(0.15)
            rig.to(0.3, spread=1.0, was=1.0)
            rig.to(1.5, wide=1.3)
            self.wait(2.3)
            rig.to(1.5, lean=0.0, gap=0.0, was=0.0)                                     # and she comes back up
            rig.to(0.5, spread=0.0)
            self.wait(0.8)
            rig.to(0.45, weight=0.0, push=0.0)                                          # (upright, one would hide the other)
            self.wait(max(0.5, vo.until(say(vo, "thinks that", "海因")) - 0.75))
            rig.to(1.1, x=-2.6, wide=1.0, rock=0.25)
            self.wait(0.45)
            man = A.person("builder", h=4.0, facing=-1).move_to([4.15, -1.72, 0], aligned_edge=DOWN)
            glance(man, [(0, 0.0, 0.0), (1.2, -0.06, -0.03), (2.6, 0.03, -0.05), (4.5, -0.06, -0.02), (8.0, 0.0, 0.0), (10.0, -0.06, -0.02)], 2)
            back = D.rrect(3.5, 4.3, 0.06, "#2C2119", "#2C2119", 0).move_to([4.15, 0.46, 0])
            back.set_fill(["#4A3728", "#1E1712"], 1.0)
            back.sheen_direction = DOWN
            rim = VGroup(D.rrect(3.5, 4.3, 0.06, "#000000", A.OAK, 13, 0), D.rrect(3.32, 4.12, 0.03, "#000000", A.OAK_DARK, 3, 0)).move_to(back)
            name = T("Hein Jacobsson", "海因·雅各布松", 40, bold=True).move_to([4.15, -2.25, 0])
            self.play(FadeIn(back), FadeIn(man), FadeIn(rim), run_time=0.7)
            self.play(FadeIn(name, shift=UP * 0.1), run_time=0.4)
            vo.wait_until("a")
            y, h, cx = 2.78, 5.85 * UNIT, -2.6
            hg, hw = h * (1 - 0.42 / 11.7), h * 12.9 / 11.7
            vo.wait_until(say(vo, "He built her", "比交给他的"))
            rig.to(0.4, bare=1.0)
            given = VGroup(Line([cx - hg, y, 0], [cx + hg, y, 0]), *[Line([cx + k * hg, y - 0.15, 0], [cx + k * hg, y + 0.15, 0]) for k in (-1, 1)]).set_stroke(BLUE, 6)
            asked = T("the breadth he was given", "原定的船宽", 32, BLUE).move_to([cx, y + 0.42, 0])
            more = VGroup(*[Line([cx + k * hg, y, 0], [cx + k * h, y, 0]) for k in (-1, 1)]).set_stroke(AMBER, 14)
            self.play(Create(given), FadeIn(asked), run_time=0.4)
            vo.wait_until(say(vo, "forty-two centimetres", "四十二厘米"))
            rig.to(0.6, strip=1.0)
            rule = self.ruler([cx, 0.20, 0])
            plus = T("+ 42 cm", "+42 厘米", 72, AMBER, bold=True).move_to([cx, 1.25, 0])
            self.play(FadeIn(plus, shift=UP * 0.1), FadeIn(more), run_time=0.45)
            self.play(FadeIn(rule[0]), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(t) for t in rule[1:]], lag_ratio=0.05), run_time=0.8)
            vo.wait_until("b")
            rig.to(0.5, strip=0.0)
            vasa = T("Vasa", "瓦萨号", 44, "#D9A871", bold=True).move_to([cx, -1.55, 0])
            self.play(*[FadeOut(m) for m in (plus, rule, given, more, asked)], FadeIn(vasa), run_time=0.4)
            self.wait(max(0.05, vo.until(say(vo, "to build", "艘大船")) - 0.1))
            rig.to(0.7, second=1.0)
            apple = T("the Äpplet", "苹果号", 44, "#EBDDBF", bold=True).move_to([cx, 3.03, 0])
            self.wait(max(0.1, vo.until(say(vo, "the Äpplet", "苹果号")) - 0.2))
            rig.to(max(2.0, vo.remaining() + 0.3), risen=0.72)                          # she is already being planked, from the keel up
            self.play(FadeIn(apple, shift=DOWN * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.until(say(vo, "more than a metre", "还要宽一米多")) - 0.1))
            yy = WATER + 0.6 * UNIT
            ends = VGroup(*[Line([cx + k * h, yy, 0], [cx + k * hw, yy, 0]) for k in (-1, 1)]).set_stroke(AMBER, 16)
            by = lines(("more than", "还要宽"), ("1 m wider", "一米多"), size=48, color=AMBER, bold=True, align=ORIGIN).move_to([cx, 1.02, 0])
            self.play(FadeIn(by, shift=UP * 0.1), Create(ends), run_time=0.5)
        self.wait(0.4)

    def ruler(self, at) -> VGroup:
        """A workman's rule, 42 centimetres of it marked off."""
        w = 4.2
        x0, y = at[0] - w / 2, at[1]
        g = VGroup(D.rrect(w + 0.3, 0.52, 0.04, "#C79A62", A.OAK_DARK, 2).move_to(at))
        g.add(*[Line([x0 + w * k / 42, y + 0.26, 0], [x0 + w * k / 42, y + 0.26 - (0.34 if k % 10 == 0 else 0.24 if k % 5 == 0 else 0.14), 0], color="#2B1A10", stroke_width=2.6 if k % 5 == 0 else 1.6)
                for k in range(0, 43, 1)])
        return g

    # ------------------------------------------------------------------------------------------------------------------- p6
    def stone(self):
        self.film(shots.afloat, dissolve=0.8)
        self.sweep(run_time=0.6)
        # p6 [-] Vasa afloat, high; a boat of stones
        with self.voiceover("For the Vasa it was too late for that. <bookmark mark='a'/>All that was left was stone.") as vo:
            vo.wait_until("a")
            self.hush(0.30, 0.5)
            heap, rng = VGroup(), np.random.default_rng(8)
            for j, (n, y, dark) in enumerate(((17, -1.75, 0.45), (16, -2.45, 0.22), (17, -3.2, 0.0), (16, -3.95, 0.0))):         # from the back of the heap to the front
                for i in range(n):
                    x = (i - (n - 1) / 2) * 0.94 + rng.uniform(-0.08, 0.08)
                    q = A.stone(0.66, int(rng.integers(1000))).move_to([x, y - 0.012 * x * x + rng.uniform(-0.07, 0.07), 0])
                    if dark:
                        q.add(q[0].copy().set_fill("#0B0E14", dark).set_stroke("#0B0E14", 2))
                    heap.add(q)
            last = A.stone(0.85, 12).move_to([0.1, -1.2, 0])
            self.play(FadeIn(heap, shift=UP * 0.3), run_time=max(0.3, vo.until(say(vo, "stone", "石头")) - 0.45))
            self.play(FadeIn(last, shift=DOWN * 4.8, rate_func=lambda t: t * t), run_time=0.45)
            self.mark("hit:clunk")
        self.creep(0.006)
        self.wait(1.2)
        self.film(None, dissolve=0.8)
        self.sweep()

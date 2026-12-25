from manim import CapStyleType, ImageMobject, LineJointType, ManimColor, MoveToTarget, interpolate_color
from scipy.ndimage import convolve, gaussian_filter

from explainer.lastten import ship as S
from explainer.voiceover import find_words
from videos.lastten.vasa.common import *

WATER, SHOAL, COAST, SHORE = "#143C52", "#3E7C92", "#40382E", "#9A8660"      # the map: deep water, water over the shoals, land and its edge


# ------------------------------------------------------------------------------------------------------------ small helpers of this scene
def cue(vo, en: str, zh: str):
    """Wait for a few words of the line, in the language being filmed (they become a mark like any bookmark)."""
    if en not in vo.marks:
        if ZH:
            said, at, k = [w.text for w in vo.utt.words], "".join(w.text for w in vo.utt.words).index(zh), 0
            while len("".join(said[:k + 1])) <= at:
                k += 1
            vo.marks[en] = k
        else:
            vo.marks[en] = find_words(en, [w.text for w in vo.utt.words])
    vo.wait_until(en)


def alive(p, seed: int = 0):
    """Somebody who breathes, blinks and looks about a little."""
    p.t, p.k = 1.7 * seed, 1.0
    face = next(i for i, m in enumerate(p.submobjects) if hasattr(m, "eyes"))
    head = p.submobjects[face][0]
    place = (p.eyes.get_center() - head.get_center()) / head.width                    # eyes are set from the head each time, so nothing adds up
    rng = np.random.default_rng(seed)
    p.blinks, p.looks = 2.0 + np.cumsum(rng.uniform(2.2, 4.4, 40)), rng.uniform(-1, 1, 60)

    def upd(m, dt):
        head = m.submobjects[face][0]                                                 # his own: manim moves people by way of copies
        m.t += dt
        k = 1 + 0.007 * np.sin(1.7 * m.t)
        m.stretch(k / m.k, 1, about_edge=DOWN)
        m.k = k
        shut = bool(np.any((m.t > m.blinks) & (m.t < m.blinks + 0.13)))
        for e in m.eyes:
            e.stretch_to_fit_height(e.width * (0.19 if shut else 1.333))
        i, f = int(m.t / 1.9), min(1.0, (m.t / 1.9) % 1 * 5)
        look = 0.045 * ((1 - f) * m.looks[i % 60] + f * m.looks[(i + 1) % 60])
        m.eyes.move_to(head.get_center() + (place + RIGHT * look) * head.width)
    p.add_updater(upd)
    return p


def glow(w: float, h: float, color: str, strength: float = 0.5) -> ImageMobject:
    """A soft pool of light."""
    y, x = np.mgrid[-1:1:90j, -1:1:90j]
    a = np.clip(np.exp(-2.6 * (x * x + y * y)) - np.exp(-2.6), 0, 1) * strength
    c = np.array([int(color[i:i + 2], 16) for i in (1, 3, 5)])
    m = ImageMobject(np.dstack([np.broadcast_to(c, (90, 90, 3)), a * 255]).astype(np.uint8))
    m.set_resampling_algorithm(3)
    return m.stretch_to_fit_width(w).stretch_to_fit_height(h)


def swell(n: int = 120, seed: int = 1, w: float = 15.0, h: float = 8.6, size: float = 0.24, rate: float = 1.0) -> VMobject:
    """Small waves all over a map, never still."""
    rng = np.random.default_rng(seed)
    nx = int(np.ceil(np.sqrt(n * w / h)))
    ny = int(np.ceil(n / nx))
    gx, gy = np.meshgrid(np.linspace(-w / 2, w / 2, nx), np.linspace(-h / 2, h / 2, ny))
    at = np.c_[gx.ravel(), gy.ravel()] + rng.uniform(-0.3, 0.3, (gx.size, 2))
    ph = rng.uniform(0, 6.28, len(at))
    m = VMobject(stroke_color="#8FC7DC", stroke_width=2.2, stroke_opacity=0.34)
    m.t, m.rough = 0.0, 1.0

    def draw(m, dt=0.0):
        m.t += dt * rate
        s = size * (0.75 + 0.25 * np.sin(0.9 * m.t + ph)) * (0.6 + 0.4 * m.rough)
        up = 0.30 * s * (0.8 + 0.6 * np.sin(1.3 * m.t + 2 * ph)) * m.rough
        x, y = at[:, 0] + 0.10 * np.sin(0.7 * m.t + ph), at[:, 1] + 0.04 * np.cos(0.9 * m.t + ph)
        z = np.zeros_like(x)
        a = np.stack([np.c_[x - s, y, z], np.c_[x - 0.6 * s, y + up, z], np.c_[x - 0.4 * s, y + up, z], np.c_[x, y, z]], 1)
        b = np.stack([np.c_[x, y, z], np.c_[x + 0.4 * s, y + up, z], np.c_[x + 0.6 * s, y + up, z], np.c_[x + s, y, z]], 1)
        m.points = np.stack([a, b], 1).reshape(-1, 3)
    draw(m)
    m.add_updater(draw)
    return m


def sea_map(u: float, centre, n: int = 120, size: float = 0.24) -> VGroup:
    """The Baltic in warm land and deep water, with waves on it."""
    land = A.baltic(u, centre)
    shoals = VGroup(*[land.copy().set_fill(opacity=0).set_stroke(SHOAL, w, 0.13) for w in (42, 26, 12)])
    for m in shoals.family_members_with_points():
        m.joint_type = LineJointType.ROUND
    land.set_fill(COAST, 1).set_stroke(SHORE, 2, 1)
    waves = swell(n, size=size)
    g = VGroup(Rectangle(width=16, height=9.4, fill_color=WATER, fill_opacity=1, stroke_width=0), shoals, waves, land)
    g.chart, g.waves = land.chart, waves
    return g


def frame_of(p, s: float, crown=None, tall: float = 3.1) -> VGroup:
    """A portrait in an oak frame; ``p`` is a person ``3 s`` high."""
    w, h = 2.36 * s, tall * s
    base = p.get_bottom()[1]
    x = 0.0
    back = Rectangle(width=w, height=h, fill_color="#2B231D", fill_opacity=1, stroke_width=0).move_to([x, base + h / 2, 0])
    light = VGroup(*[Circle(r * s, fill_color="#8A6A42", fill_opacity=0.09, stroke_width=0).move_to([x, 0.45 * s, 0]) for r in (1.15, 0.98, 0.82, 0.66)])
    shade = D.rrect(w + 0.42 * s, h + 0.42 * s, 0.05 * s, "#000000", "#000000", 0, 0.45).move_to(back).shift(RIGHT * 0.08 + DOWN * 0.11)
    rim = D.rrect(w + 0.36 * s, h + 0.36 * s, 0.05 * s, A.OAK, A.OAK_DARK, 2.5).move_to(back)
    bead = Rectangle(width=w + 0.08 * s, height=h + 0.08 * s, fill_color="#C9A23A", fill_opacity=1, stroke_width=0).move_to(back)
    g = VGroup(shade, rim, bead, back, light, p)
    if crown is not None:
        g.add(crown)
    g.person, g.rim = p, rim
    return g


def monarch(which: str, h: float, seed: int) -> VGroup:
    """A king with his crown on.  Sigismund is the older cousin: grey, in Polish crimson.  Neither is a likeness."""
    s = h / 3
    if which == "sweden":
        p = A.person("king", 0, h, 1)
        c = A.crown(0.94 * s)
    else:
        p = A.person("admiral", 2, h, -1)
        p.remove(*p.submobjects[-5:])                                               # no hat under a crown
        tones = {"#26324F": "#5E2028", "#2D7DB8": "#E8E3D6", "#5A3B22": "#8D8375"}
        for m in p.family_members_with_points():
            for a, b in tones.items():
                if m.get_fill_opacity() and m.get_fill_color().to_hex().upper() == a:
                    m.set_fill(b)
                if m.get_stroke_width() and m.get_stroke_color().to_hex().upper() == a:
                    m.set_stroke(b)
        c = A.crown(0.94 * s, "#C9CED6")
    c.move_to([0, 1.23 * s, 0])
    p.add(c)                                                                         # it moves as he breathes
    return frame_of(alive(p, seed), s, tall=3.35)


def named(pic, rows, buff: float = 0.2, size: float = 32) -> VGroup:
    """Name and office under a portrait."""
    a, b = T(*rows[0], size, bold=True), T(*rows[1], 28, "#C9C2B2")
    x, y = pic.get_center()[0], pic.get_bottom()[1] - buff
    t = VGroup(a.move_to([x, y, 0], aligned_edge=UP), b.move_to([x, y - 0.47, 0], aligned_edge=UP))      # even, whatever hangs below a line
    t.set_stroke("#0B0E14", 6, 0.85, background=True)
    return t


def follow(m, path, start: float, long: float, rock: float = 0.05, size: float = 1.0):
    """A small ship that sails along ``path``: out of sight until ``start``, there after ``long`` seconds."""
    home, m.t = m.copy(), 0.0
    m.set_opacity(0)

    def upd(m, dt):
        m.t += dt
        a = np.clip((m.t - start) / long, 0, 1)
        o = min(1.0, a * 14, (1 - a) * 14)
        m.become(home.copy().scale(size).rotate(rock * np.sin(1.9 * m.t + start), about_point=ORIGIN).shift(path.point_from_proportion(float(a)) + UP * 0.03 * np.sin(2.3 * m.t + start)))
        m.set_opacity(max(o, 0))
    m.add_updater(upd)
    return m


def camp(at) -> VGroup:
    """Tents under blue and yellow pennants, which fly."""
    x, y = at[0], at[1]
    g = VGroup()
    for k, (dx, dy, s) in enumerate(((0.62, 0.16, 0.8), (-0.10, 0.10, 0.9), (0.28, -0.18, 1.0), (1.02, -0.14, 0.92))):
        p = np.array([x + dx, y + dy, 0])
        pole = Line(p + UP * 0.3 * s, p + UP * 0.82 * s, color="#CDBB95", stroke_width=2.4)
        tent = VGroup(D.solid(Polygon(p + s * np.array([-0.33, -0.16, 0]), p + s * np.array([0, 0.38, 0]), p + s * np.array([0.33, -0.16, 0])), A.LINEN, 1, "#6D604B", 1.5),
                      D.solid(Polygon(p + s * np.array([-0.08, -0.16, 0]), p + s * np.array([0, 0.24, 0]), p + s * np.array([0.09, -0.16, 0])), "#5E5140"))
        flag = VMobject(fill_color=("#3D8CC4", "#E3B341")[k % 2], fill_opacity=1, stroke_width=0)
        flag.t, flag.o = 0.9 * k, 1.0

        def fly(m, dt, top=p + UP * 0.82 * s, s=s):
            m.t += dt
            q = np.linspace(0, 1, 7)
            wave = 0.05 * q * np.sin(5.0 * m.t - 5 * q)
            hi = [top + s * np.array([0.44 * a, w - 0.10 * a, 0]) for a, w in zip(q, wave)]
            lo = [top + s * np.array([0.44 * a, w - 0.24 + 0.12 * a, 0]) for a, w in zip(q, wave)]
            m.set_points_as_corners([*hi, *lo[::-1], hi[0]])
        fly(flag, 0)
        flag.add_updater(fly)
        g.add(VGroup(pole, tent, flag))
    return g


def bob(m, seed: float = 0.0, up: float = 0.05):
    """Riding on a slow swell."""
    m.t, m.was = seed, 0.0

    def upd(m, dt):
        m.t += dt
        y = up * np.sin(1.5 * m.t)
        m.shift(UP * (y - m.was))
        m.was = y
    m.add_updater(upd)
    return m


def ripple(w: float, seed: float = 0.0) -> VMobject:
    """The bit of water a small ship stands in."""
    m = VMobject(stroke_color=A.SEA_LINE, stroke_width=3.5, stroke_opacity=0.9)
    m.set_points_smoothly([np.array([a, 0.05 * np.sin(5 * a + seed), 0]) for a in np.linspace(-w / 2, w / 2, 13)])
    return m


# ----------------------------------------------------------------------------------------------- the storm at Domesnäs
class Squadron(VGroup):
    """Fifteen ships on their way out of the Gulf of Riga; ``begin`` gives the times at which ten of them are lost."""

    # where they are in the frame: a long loose column, its head already round the cape
    SPOTS = ((2.88, -2.30), (3.55, -1.45), (2.20, -1.58), (2.92, -0.72), (3.72, -0.42), (1.98, -0.62), (1.22, -0.14), (2.98, 0.40), (3.80, 0.76), (2.08, 0.42),
             (1.22, 0.78), (3.22, 1.52), (2.22, 1.50), (-1.20, 0.46), (-2.15, 0.92))

    def __init__(self):
        super().__init__()
        self.t, self.homes, self.spots = 0.0, [], []
        self.lost = [6, 9, 3, 10, 5, 12, 7, 2, 4, 0]
        self.when = {k: 1e9 for k in range(15)}
        for k in range(15):
            m = A.hullmark(0.33, "#B57A48").flip(UP, about_point=ORIGIN)
            self.homes.append(m.copy())
            self.spots.append(np.array([*self.SPOTS[k], 0]))
            self.add(m)
        self.add_updater(Squadron.sail)
        self.sail(0)

    def begin(self, a: float, b: float):
        """From now: ten go, one after the other, between ``a`` and ``b`` seconds."""
        for k, w in zip(self.lost, np.linspace(a, b, len(self.lost))):
            self.when[k] = self.t + w

    def gone(self) -> int:
        return sum(self.t >= w for w in self.when.values())

    def sail(self, dt):
        self.t += dt
        for k in range(15):
            h, m = self.homes[k], self[k]
            p = (self.t - self.when[k]) / 1.1
            way = min(self.t, self.when[k])                                         # a ship that is lost stays where it was
            at = self.spots[k] + np.array([-0.035, 0.012, 0]) * way + UP * 0.05 * np.sin(1.8 * self.t + 1.3 * k)
            q = float(np.clip(p, 0, 1))
            q = q * q * (3 - 2 * q)
            m.become(h.copy().rotate(0.09 * np.sin(1.6 * self.t + k) * (1 - q) + 1.25 * q, about_point=ORIGIN).shift(at + DOWN * 0.16 * q))
            m.set_opacity(max(0.0, 1 - 1.02 * q) * min(1.0, self.t / 0.8))


class Weather(ImageMobject):
    """A bank of dark cloud that comes over the map from the west, with rain under it."""

    def __init__(self, seed: int = 3):
        rng = np.random.default_rng(seed)
        h, w = 150, 520
        a = sum(gaussian_filter(rng.standard_normal((h, w)), s, mode="wrap") * s * k for s, k in ((22, 1.0), (10, 0.7), (4, 0.35)))
        a = (a - a.mean()) / a.std()
        x = np.linspace(0, 1, w)
        edge = np.clip((1 - x) / 0.42, 0, 1) ** 1.1                                       # thin where it begins
        al = np.clip((0.60 + 0.17 * a) * edge, 0, 0.86)
        tone = np.clip(0.55 + 0.16 * a, 0.25, 1)[..., None] * np.array([44, 54, 68])
        super().__init__(np.dstack([tone, al * 255]).astype(np.uint8))
        self.set_resampling_algorithm(3)
        self.stretch_to_fit_height(11).stretch_to_fit_width(34).move_to([-23.5, 0, 0])


def rain(n: int = 150, seed: int = 5) -> VMobject:
    rng = np.random.default_rng(seed)
    x, y, v = rng.uniform(-8.5, 9.5, n), rng.uniform(-5, 5, n), rng.uniform(7, 10, n)
    m = VMobject(stroke_color="#A9C2CF", stroke_width=1.6, stroke_opacity=0.0)
    m.t = 0.0

    def fall(m, dt):
        m.t += dt
        yy = (y - v * m.t + 5) % 10 - 5
        xx = (x + 0.42 * v * m.t + 8.5) % 18 - 8.5
        a = np.c_[xx, yy, 0 * xx]
        d = np.array([0.42, -1, 0]) * 0.36
        m.points = np.stack([a, a + d / 3, a + 2 * d / 3, a + d], 1).reshape(-1, 3)
        m.set_stroke(opacity=0.26 * min(1, m.t / 1.6))
    fall(m, 0)
    m.add_updater(fall)
    return m


# --------------------------------------------------------------------------------------------- the ship they talk about, and the one they measured
CUT = -0.3                                                                       # where the story joins a new piece in: a station between two ports
U, WATERLINE = 0.205, -0.78                                                      # frame units to a metre; where the water would be


def seen(p, yaw: float = 0.0, pitch: float = 0.0, gap: float = 0.0) -> np.ndarray:
    """Points of the ship (metres) in the frame, seen from the side with her bow to the right, or turned and from a little above; ``gap`` holds the two halves apart."""
    p = np.asarray(p, float)
    x = p[..., 0] + np.where(p[..., 0] > CUT, gap / 2, -gap / 2) / U
    a, b = np.radians(yaw), np.radians(pitch)
    X = x * np.cos(a) - p[..., 1] * np.sin(a)
    Y = x * np.sin(a) + p[..., 1] * np.cos(a)
    z = p[..., 2] * np.cos(b) + Y * np.sin(b)
    far = 1 - 0.006 * Y * np.sin(a)
    return np.stack([U * X * far - 0.05, U * z * far + WATERLINE, 0 * X], -1)


class Story(VGroup):
    """The hull from the side, drawn in strips, so that it can be taken away as the survey passes; ``blue`` is what the story adds."""

    def __init__(self):
        super().__init__()
        e = 1e-3
        cuts = np.unique(np.r_[np.linspace(-23.99, CUT, 17), np.linspace(CUT, 23.99, 17), S.STEPS])
        self.pieces = []                                                           # (mobject, points in metres, station, opacity)
        for a, b in zip(cuts[:-1], cuts[1:]):
            x = np.linspace(a + e, b - e, 5)
            q = np.linspace(0, 1, 26)
            rail = S.top(x)
            edge = lambda st, rl: S.hull(np.full(26, st), -4.3 + (rl + 4.3) * q)  # noqa: E731
            loop = np.concatenate([S.hull(x, -4.3), edge(b - e, rail[-1]), S.hull(x[::-1], rail[::-1]), edge(a + e, rail[0])[::-1]])
            self._add(loop, (a + b) / 2, A.OAK, 1, A.OAK, 1.2)
            lo, hi = -4.3, -0.1                                                          # tarred below the water
            self._add(np.concatenate([S.hull(x, lo), S.hull(np.full(12, b - e), np.linspace(lo, hi, 12)), S.hull(x[::-1], hi), S.hull(np.full(12, a + e), np.linspace(hi, lo, 12))]),
                      (a + b) / 2, A.OAK_DARK, 0.85, None, 0)
            for q0, q1, _ in S.WALES:
                self._add(np.concatenate([S.hull(x, q0), S.hull(x[::-1], q1)]), (a + b) / 2, "#4A2E1B", 0.9, None, 0)
            for q0 in (1.9, 3.75, 5.3):
                self._line(S.hull(x, q0), (a + b) / 2, "#6B4426", 1.3)
            self._line(S.hull(x, rail), (a + b) / 2, "#C9A23A", 3.2)
        for x, sill, w, h in S.LOWER:
            self._add(self._square(x, sill, w, h), x, "#120D0A", 1, "#C08A4E", 1.6)
        self.upper = VGroup(*[self._box(self._square(x, sill, w, h)) for x, sill, w, h in S.UPPER])
        self.upper_at = [self._square(x, sill, w, h) for x, sill, w, h in S.UPPER]
        self.slab = VMobject(fill_color=BLUE, fill_opacity=0.0, stroke_color=BLUE, stroke_width=4)
        self.passed = -99.0                                                           # how far the survey has come, in metres
        self.pose(0.0)

    @staticmethod
    def _square(x, sill, w, h):
        return S.hull(np.array([x - w, x + w, x + w, x - w]), np.array([sill, sill, sill + h, sill + h]))

    @staticmethod
    def _box(p):
        return Polygon(*seen(p), fill_color=BLUE, fill_opacity=0, stroke_color=BLUE, stroke_width=0)

    def _add(self, p, x, color, o, stroke, sw):
        if len(p):
            m = VMobject(fill_color=color, fill_opacity=o, stroke_color=stroke or color, stroke_width=sw)
            self.pieces.append((m, np.concatenate([p, p[:1]]), x, o, 1.0 if sw else 0.0))
            self.add(m)

    def _line(self, p, x, color, sw):
        m = VMobject(stroke_color=color, stroke_width=sw)
        self.pieces.append((m, p, x, 0.0, 1.0))
        self.add(m)

    def pose(self, gap: float):
        self.gap = gap
        for m, p, x, o, so in self.pieces:
            m.set_points_as_corners(seen(p, gap=gap))
            k = float(np.clip((x - self.passed) / 1.6 + 0.5, 0, 1))
            m.set_fill(opacity=o * k)
            m.set_stroke(opacity=so * k)
        for m, p in zip(self.upper, self.upper_at):
            q = seen(p, gap=gap)
            m.set_points_as_corners([*q, q[0]])
        q = np.linspace(0, 1, 30)
        side = S.hull(np.full(30, CUT), -4.3 + (S.top(CUT) + 4.3) * q)
        l, r = seen(side - [1e-3, 0, 0], gap=gap), seen(side + [2e-3, 0, 0], gap=gap)
        self.slab.set_points_as_corners([*l, *r[::-1], l[0]])
        self.slab.set_stroke(opacity=1.0 if gap > 0.02 else 0.0)
        self.slab.set_fill(opacity=0.42 if gap > 0.02 else 0.0)
        return self


def survey(n: int = 80_000) -> np.ndarray:
    """About as many points as the museum measured, laid along the timbers of a hull of the Vasa's lines.  (The real points are not shown.)"""
    rng = np.random.default_rng(11)
    runs = []
    edge = 0.06
    for x0 in np.arange(-23.4, 23.8, 0.62):                                          # the frames: two edges of each timber
        for dx in (0.0, 0.30):
            q = np.linspace(-4.28, float(S.top(x0 + dx)), 90)
            for s in (1, -1):
                runs.append(S.hull(np.full(90, x0 + dx), q, s))
    x = np.linspace(-23.9, 23.9, 260)
    for q0 in (-4.28, -3.3, -2.2, -1.0, -0.1, *[v for w in S.WALES for v in w[:2]], 1.9, 3.75, 5.0):
        for s in (1, -1):
            runs += [S.hull(x, q0, s)] * (2 if q0 in (0.42, 0.8, 2.4, 2.68, -4.28) else 1)
    for a, b in zip((-23.9, *S.STEPS[::-1]), (*S.STEPS[::-1], 23.9)):                   # the rail, castle by castle
        xx = np.linspace(a + 1e-3, b - 1e-3, 60)
        for s in (1, -1):
            runs += [S.hull(xx, S.top(xx), s)] * 3
        runs.append(np.linspace(S.hull(b - 1e-3, S.top(b - 1e-3)), S.hull(b + 1e-3 if b < 23 else b, S.top(b + 1e-3)), 20))
    for rows in (S.LOWER, S.UPPER):                                                  # every port, both sides
        for px, sill, w, h in rows:
            c = np.array([(px - w, sill), (px + w, sill), (px + w, sill + h), (px - w, sill + h), (px - w, sill)])
            for s in (1, -1):
                runs += [np.concatenate([S.hull(np.linspace(a[0], b[0], 10), np.linspace(a[1], b[1], 10), s) for a, b in zip(c[:-1], c[1:])])] * 4
    for q0, lo, hi in ((0.95, -22, 20), (3.0, -22.5, 21), (4.7, -23, 21.5)):                    # beams under each deck
        for x0 in np.arange(lo, hi, 1.24):
            p, m = S.hull(x0, q0, 1), S.hull(x0, q0, -1)
            k = np.linspace(0, 1, 40)[:, None]
            runs.append(p * (1 - k) + m * k + np.array([0, 0, 0.22]) * np.sin(np.pi * k))
    stem = np.linspace(-4.3, 5.1, 40)
    runs += [np.stack([S._stem(stem) + d, 0 * stem, S.lift(24, stem)], 1) for d in (0.0, 0.42)] * 4
    runs += [np.stack([np.linspace(-23.2, 13.5, 160), 0 * np.linspace(0, 1, 160), np.full(160, z)], 1) for z in (-4.75, -4.3)] * 3
    long = np.array([np.linalg.norm(np.diff(r, axis=0), axis=1).sum() for r in runs])
    take = rng.multinomial(n, long / long.sum())
    out = []
    for r, k in zip(runs, take):
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(r, axis=0), axis=1))]
        at = np.sort(rng.uniform(0, s[-1], k))
        out.append(np.stack([np.interp(at, s, r[:, c]) for c in range(3)], 1))
    return np.concatenate(out) + rng.normal(0, edge * 0.45, (n, 3))


class Cloud(ImageMobject):
    """The measured ship: points of light, brighter where many lie together.  ``passed`` is how far the survey has come (metres)."""

    def __init__(self):
        self.w, self.h = config.pixel_width, config.pixel_height
        super().__init__(np.zeros((self.h, self.w, 4), np.uint8))
        self.set_resampling_algorithm(2)
        self.stretch_to_fit_width(config.frame_width).stretch_to_fit_height(config.frame_height)
        self.p = survey()
        self.passed, self.yaw, self.pitch, self.gap, self.o = -99.0, 0.0, 0.0, 0.0, 1.0

    def pose(self):
        w, h = self.w, self.h
        on = self.p[:, 0] <= self.passed
        p = self.p[on]
        q = seen(p, self.yaw, self.pitch, self.gap)
        a = np.radians(self.yaw)
        near = np.clip(0.5 + (p[:, 0] * np.sin(a) + p[:, 1] * np.cos(a)) / 22, 0, 1)
        fresh = np.exp(-(self.passed - p[:, 0]) / 2.2)
        x, y = (q[:, 0] / config.frame_width + 0.5) * w, (0.5 - q[:, 1] / config.frame_height) * h
        light = (0.30 + 0.70 * (1 - near)) * (1 + 1.6 * fresh)
        ix, iy = np.floor(x).astype(int), np.floor(y).astype(int)
        ok = (ix >= 0) & (ix < w) & (iy >= 0) & (iy < h)
        idx, big = iy[ok] * w + ix[ok], h > 640                                         # at full size a point is three pixels wide, soft at the edge
        img = np.stack([np.bincount(idx, c[ok], h * w) for c in (light, light * fresh)], -1)
        if big:
            soft = np.array([[0.18, 0.42, 0.18], [0.42, 1.0, 0.42], [0.18, 0.42, 0.18]], np.float32)
            img = np.stack([convolve(img[:, c].reshape(h, w).astype(np.float32), soft, mode="constant").ravel() for c in (0, 1)], -1)
        v = img[:, 0] * (0.52 if big else 0.36)
        hot = np.clip(img[:, 1] / np.maximum(img[:, 0], 1e-6), 0, 1)[:, None]
        al = 1 - np.exp(-1.5 * v)
        rgb = np.array([233, 205, 158]) * (1 - hot) + np.array([255, 226, 150]) * hot
        rgb = rgb + (255 - rgb) * np.clip(v - 0.9, 0, 0.7)[:, None]
        self.pixel_array = np.dstack([rgb.reshape(h, w, 3), (al * 255 * self.o).reshape(h, w)]).astype(np.uint8)
        return self


# --------------------------------------------------------------------------------------------------------------- the two builders
def chair(at, s: float = 1.0) -> tuple[VGroup, VGroup]:
    """A high-backed chair of oak and leather: what is behind the one who sits in it, and what is in front."""
    x, y = at
    P = lambda *q: [np.array([x + s * a, y + s * b, 0]) for a, b in q]  # noqa: E731
    wood = dict(fill_color="#74492A", fill_opacity=1, stroke_color="#3A2416", stroke_width=2)
    back, front = VGroup(), VGroup()
    for k in (-1, 1):
        back.add(Polygon(*P((1.18 * k, -0.2), (1.36 * k, -0.2), (1.36 * k, 3.05), (1.18 * k, 3.05)), **wood), Circle(0.13 * s, **wood).move_to(P((1.27 * k, 3.15))[0]))
    back.add(Polygon(*P((-1.18, 0.1), (1.18, 0.1), (1.18, 2.85), (-1.18, 2.85)), fill_color="#5A2C22", fill_opacity=1, stroke_color="#3A2416", stroke_width=2),
             Polygon(*P((-1.18, 2.72), (1.18, 2.72), (1.18, 2.98), (-1.18, 2.98)), **wood))
    back.add(*[Dot(P((a, b))[0], 0.035 * s, color="#D9B45A") for b in (0.45, 2.58) for a in np.linspace(-1.05, 1.05, 12)],
             *[Dot(P((a, b))[0], 0.035 * s, color="#D9B45A") for a in (-1.05, 1.05) for b in np.linspace(0.6, 2.42, 10)])
    front.add(Polygon(*P((-1.40, -0.26), (1.40, -0.26), (1.40, 0.06), (-1.40, 0.06)), fill_color="#6B3529", fill_opacity=1, stroke_color="#3A2416", stroke_width=2),
              Polygon(*P((-1.40, -0.44), (1.40, -0.44), (1.40, -0.26), (-1.40, -0.26)), **wood))
    for k in (-1, 1):
        front.add(Polygon(*P((1.24 * k, -1.35), (1.42 * k, -1.35), (1.42 * k, -0.44), (1.24 * k, -0.44)), **wood),
                  Polygon(*P((1.27 * k, 0.06), (1.42 * k, 0.06), (1.42 * k, 0.80), (1.27 * k, 0.80)), **wood), Polygon(*P((1.12 * k, 0.78), (1.52 * k, 0.78), (1.52 * k, 0.94), (1.12 * k, 0.94)), **wood))
    front.add(Polygon(*P((-1.24, -1.12), (1.24, -1.12), (1.24, -1.0), (-1.24, -1.0)), **wood))
    return back, front


def bench(at, s: float = 1.0) -> VGroup:
    """A shipwright's bench: a thick plank on two trestles, a mallet and a pair of dividers on it."""
    x, y = at
    P = lambda *q: [np.array([x + s * a, y + s * b, 0]) for a, b in q]  # noqa: E731
    wood = dict(fill_color=A.OAK, fill_opacity=1, stroke_color=A.OAK_DARK, stroke_width=2)
    g = VGroup(*[Polygon(*P((k * 1.25, -0.24), (k * 1.05, -0.24), (k * 1.35, -1.35), (k * 1.55, -1.35)), **wood) for k in (-1, 1)])
    g.add(Polygon(*P((-1.42, -0.80), (1.42, -0.80), (1.42, -0.68), (-1.42, -0.68)), **wood))
    g.add(Polygon(*P((-1.95, -0.26), (1.95, -0.26), (1.95, 0.06), (-1.95, 0.06)), fill_color=A.OAK_LIGHT, fill_opacity=1, stroke_color=A.OAK_DARK, stroke_width=2))
    g.add(*[Line(*P((a, b), (a + w, b)), color=A.OAK, stroke_width=1.6) for a, b, w in ((-1.8, -0.06, 1.3), (-0.2, -0.13, 1.5), (0.9, -0.03, 0.9), (-1.2, -0.18, 0.8))])
    g.add(Polygon(*P((1.25, 0.10), (1.72, 0.10), (1.72, 0.36), (1.25, 0.36)), fill_color="#6E4527", fill_opacity=1, stroke_color="#3A2416", stroke_width=2), Line(*P((1.28, 0.23), (0.72, 0.13)), color="#B98552", stroke_width=7 * s))
    return g


def measures() -> VGroup:
    """The sheet with the main measurements: writing, and three lines with a tick at each end.  No figure on it can be read."""
    p = A.page(1.62, 2.0, fold=False)
    rows = A.written(1.2, 3, 0.2, 21).move_to([0, 0.52, 0])
    dims = VGroup()
    for k, w in enumerate((1.2, 0.86, 0.5)):
        y = -0.12 - 0.28 * k
        dims.add(Line([-0.6, y, 0], [-0.6 + w, y, 0], color=A.INKBROWN, stroke_width=2.6), *[Line([a, y - 0.07, 0], [a, y + 0.07, 0], color=A.INKBROWN, stroke_width=2.6) for a in (-0.6, -0.6 + w)])
    return VGroup(p, rows, dims)


class Sleeve(VGroup):
    """An arm bent at the elbow, from the shoulder to a hand that holds a sheet by its edge; ``way`` is the side the hand points to.
    ``thumb`` is apart from the rest, because it goes in front of the sheet."""

    def __init__(self, way: int, skin: str, cloth: str, seam: str):
        super().__init__()
        self.way = way
        kw = dict(cap_style=CapStyleType.ROUND, joint_type=LineJointType.ROUND)
        self.edge, self.arm = VMobject(stroke_color=seam, stroke_width=42.5, **kw), VMobject(stroke_color=cloth, stroke_width=39, **kw)
        self.cuff = VMobject(stroke_color=A.LINEN, stroke_width=36)
        self.palm = VMobject(stroke_color=skin, stroke_width=29, **kw)
        self.thumb = VMobject(stroke_color=skin, stroke_width=12, **kw)
        self.add(self.edge, self.arm, self.cuff, self.palm)

    def reach(self, shoulder, at):
        a, b = np.array([*shoulder, 0.0]), np.array([*at, 0.0])
        d = b - a
        far = np.linalg.norm(d)
        n = np.array([d[1], -d[0], 0]) / far
        n = n if n[1] < 0 else -n                                                    # the elbow hangs
        elbow = (a + b) / 2 + n * 0.33 * far                                          # seen from the front, a near hand is a foreshortened arm
        u = (b - elbow) / np.linalg.norm(b - elbow)
        wrist = b - 0.22 * u
        self.edge.set_points_as_corners([a, elbow, wrist])
        self.arm.set_points_as_corners([a, elbow, wrist])
        self.cuff.set_points_as_corners([wrist - 0.02 * u, wrist + 0.10 * u])
        self.palm.set_points_as_corners([b - 0.06 * u, b + np.array([0.03 * self.way, 0, 0])])
        self.thumb.set_points_as_corners([b + np.array([-0.02 * self.way, 0.09, 0]), b + np.array([0.17 * self.way, 0.12, 0])])


class King(StoryScene):
    def construct(self):
        world = sea_map(0.0135, (19.9, 56.35))
        veil = Rectangle(width=16, height=9.4, fill_color="#070B12", fill_opacity=0.80, stroke_width=0)
        self.mark("music:yard")
        self.creep(0.003)
        self.play(FadeIn(world), FadeIn(veil), run_time=0.9)
        self.chapter("1", "The king's order", "国王的订单")
        self.cousins(world, veil)
        self.contract()
        self.storm()
        self.timbers()
        self.builders()

    # ------------------------------------------------------------------------------------------------------------------------- k1
    def cousins(self, world, veil):
        ch = world.chart
        gustav = monarch("sweden", 3.3, 1).move_to([-4.35, 0.55, 0])
        sigis = monarch("poland", 3.3, 2).move_to([4.35, 0.55, 0])
        n1 = named(gustav, [("Gustav Adolf", "古斯塔夫·阿道夫"), ("King of Sweden", "瑞典国王")])
        n2 = named(sigis, [("Sigismund", "西吉斯蒙德"), ("King of Poland", "波兰国王")])
        VGroup(gustav, n1).shift(RIGHT * 4.35)
        prize = A.crown(1.9).move_to([0, 1.0, 0])
        halo = glow(5.2, 4.2, "#E3B341", 0.34).move_to(prize)
        claim = T("the crown of Sweden", "瑞典的王冠", 34, "#EBCB7A", bold=True).move_to([0, -0.25, 0])
        claim.set_stroke("#0B0E14", 6, 0.85, background=True)
        ties = VGroup(*[Line([k * 2.72, 1.0, 0], [k * 1.42, 1.0, 0], color="#EBCB7A", stroke_width=4) for k in (-1, 1)])
        # k1 [B34] map of the Baltic, two crowns
        with self.voiceover("Gustav Adolf of Sweden was at war with his own cousin, the king of Poland, who also claimed the Swedish crown. <bookmark mark='a'/>His army was on the "
                            "far side of the Baltic, and he needed ships.") as vo:
            self.play(FadeIn(gustav, shift=UP * 0.2), FadeIn(n1), veil.animate.set_fill(opacity=0.52), run_time=0.8)
            cue(vo, "with his own", "对手")
            self.play(VGroup(gustav, n1).animate.shift(LEFT * 4.35), FadeIn(sigis, shift=LEFT * 0.6), FadeIn(n2, shift=LEFT * 0.6), run_time=1.0)
            cue(vo, "also claimed", "也要争")
            self.play(FadeIn(halo), FadeIn(prize, shift=UP * 0.25), run_time=0.6)
            self.play(Create(ties[0]), Create(ties[1]), FadeIn(claim), run_time=0.7)
            vo.wait_until("a")
            home = D.place(ch, (59.33, 18.07), "Stockholm", "斯德哥尔摩", INK, LEFT, 32)
            tents = camp(ch(24.5, 57.02))
            army = T("the king's army", "国王的军队", 34, "#F2D489", bold=True).next_to(tents, DOWN, buff=0.14)
            army.set_stroke("#0B0E14", 6, 0.9, background=True)
            way = D.smooth_path([ch(*q) for q in ((18.35, 59.28), (19.4, 59.12), (20.6, 58.45), (21.7, 57.93), (22.7, 57.92), (23.4, 57.55), (23.85, 57.18))])
            trail = DashedVMobject(way.copy().set_stroke("#DCE9EF", 3, 0.75), num_dashes=34)
            self.play(FadeOut(VGroup(prize, ties, claim, n1, n2), run_time=0.45), FadeOut(halo, run_time=0.45), veil.animate(run_time=0.9).set_fill(opacity=0.0),
                      gustav.animate(run_time=0.9).scale(0.52).move_to([-2.35, 0.99, 0]), sigis.animate(run_time=0.9).scale(0.52).move_to([2.15, -1.98, 0]),       # each in his own kingdom
                      self.camera.frame.animate(run_time=0.9).set(width=12.3).move_to([0.45, -0.02, 0]),
                      *[FadeIn(m, run_time=0.9, rate_func=lambda t: smooth(max(0.0, 2 * t - 1))) for m in (tents, army)])     # (a run_time given to play itself would replace them all)
            cue(vo, "far side", "远在")
            fleet = VGroup(*[follow(A.hullmark(0.34, "#A87243"), way, 0.5 + 1.15 * k, 5.4) for k in range(5)])
            self.add(trail, fleet)
            year = T("1625", "1625年", 38, "#D9CFBB", bold=True).move_to([-5.15, 2.95, 0], aligned_edge=LEFT)       # the war as it stood then, in Livonia
            year.set_stroke("#0B0E14", 6, 0.9, background=True)
            self.play(FadeIn(home), FadeIn(year), Create(trail), run_time=1.0)
        self.wait(0.9)
        self.sweep()

    # ------------------------------------------------------------------------------------------------------------------------- k2
    def contract(self):
        self.creep(0.002)
        sheet = A.page(4.6, 6.4, seal=True).move_to([-4.2, 0, 0])
        seal = sheet.seal
        sheet.remove(seal)
        warm = glow(10.5, 10, "#B0763A", 0.32).move_to(sheet)
        date = T("10 January 1625", "1625年1月10日", 36, A.INKBROWN, bold=True).move_to([-4.2, 2.62, 0])
        text = A.written(3.8, 8, 0.36, 40, 0.5).move_to([-4.2, 0.55, 0])
        sign = A.script(1.9, 77, 0.17).set_stroke(width=3.4).move_to([-5.15, -2.15, 0])
        pen = A.quill(1.9).set_z_index(5)
        pen[0].set_fill("#8C7B66").set_stroke("#4A3D30", 2)                               # a grey goose feather: a white one is lost on the page
        pen[1].set_stroke("#3A2A1C")
        nib = pen[1].get_start() - ORIGIN

        def write(m, long):
            """Handwriting that comes out of the pen."""
            pen.clear_updaters()
            end = m.copy()

            def go(mob, a):
                mob.pointwise_become_partial(end, 0, max(a, 1e-3))
                q = mob.points[-1]
                pen.move_to(q - nib + (pen.get_center() - pen[1].get_start()) + nib)
            return UpdateFromAlphaFunc(m, go, run_time=long, rate_func=linear)
        big = [A.hullmark(1.12), A.hullmark(1.12)]
        small = [A.hullmark(0.74), A.hullmark(0.74)]
        spots = [(0.95, 1.35), (4.75, 1.35), (1.05, -2.0), (4.65, -2.0)]
        fleet = VGroup()
        for k, (m, (x, y)) in enumerate(zip((*big, *small), spots)):
            s = 1.12 if k < 2 else 0.74
            fleet.add(VGroup(bob(m.shift([x, y, 0]), 1.3 * k, 0.030 * s), ripple(3.0 * s, k).move_to([x + 0.2 * s, y - 0.14 * s, 0])))
        bare = VGroup(*[A.hullmark(1.12 if k < 2 else 0.74, "#333B49", sails=False).shift([x, y, 0]) for k, (x, y) in enumerate(spots)])
        for m in bare.family_members_with_points():
            m.set_stroke("#5C6573", 2)
            m.set_fill("#232B38")
        king = monarch("sweden", 3.6, 1).move_to([3.1, 0, 0])
        l1 = T("two large", "两艘大船", 40, bold=True).move_to([3.0, 0.42, 0])
        l2 = T("two small", "两艘小船", 40, bold=True).move_to([3.0, -2.85, 0])
        self.play(FadeIn(warm), FadeIn(sheet, shift=UP * 0.3), FadeIn(king, shift=UP * 0.2), run_time=0.6)
        # k2 [B1 B3] contract; four hulls; Hybertsson and de Groote named on screen
        with self.voiceover("In January sixteen twenty-five he signed for four of them, <bookmark mark='a'/>two large and two small, with a Dutch master shipwright, Henrik "
                            "Hybertsson, and his business partner.") as vo:
            self.play(FadeIn(date), LaggedStart(*[Create(r, rate_func=linear) for r in text], lag_ratio=0.55), run_time=1.9)
            cue(vo, "signed", "签下")
            self.mark("hit:quill")
            self.add(pen)
            self.play(write(sign, 0.95), FadeOut(king, run_time=0.35), Succession(FadeIn(VGroup(), run_time=0.3), LaggedStart(*[FadeIn(b, shift=UP * 0.12) for b in bare], lag_ratio=0.25, run_time=0.65)))
            self.play(FadeOut(pen, shift=UR * 0.4), FadeIn(seal, scale=1.25), run_time=0.35)
            vo.wait_until("a")
            self.play(FadeIn(fleet[0]), FadeIn(fleet[1]), FadeOut(bare[0]), FadeOut(bare[1]), FadeIn(l1), run_time=0.5)
            cue(vo, "two small", "两小")
            self.play(FadeIn(fleet[2]), FadeIn(fleet[3]), FadeOut(bare[2]), FadeOut(bare[3]), FadeIn(l2), run_time=0.5)
            cue(vo, "a Dutch", "承造的是")
            for f in fleet:
                f.generate_target()
            for f, x, s in zip(fleet, (-0.10, 2.05, 4.0, 5.72), (0.62, 0.62, 0.72, 0.72)):
                f.target.scale(s).move_to([x, 0, 0]).align_to([0, 1.62, 0], DOWN)
            master = frame_of(alive(A.person("old", 0, 2.75, 1), 5), 2.75 / 3).move_to([0.60, -0.62, 0])
            partner = frame_of(alive(A.person("partner", 2, 2.75, -1), 6), 2.75 / 3).move_to([4.70, -0.62, 0])
            m1 = named(master, [("Henrik Hybertsson", "亨里克·许贝特松"), ("master shipwright", "造船师")], 0.16, 30)
            m2 = named(partner, [("Arendt de Groote", "阿伦特·德赫罗特"), ("his partner", "合伙人")], 0.16, 30)
            self.play(*[MoveToTarget(f, run_time=0.9) for f in fleet], FadeOut(l1, run_time=0.3), FadeOut(l2, run_time=0.3), Succession(FadeIn(VGroup(), run_time=0.3), FadeIn(master, shift=UP * 0.2, run_time=0.6)))
            cue(vo, "Henrik", "亨里克")
            self.play(FadeIn(m1), run_time=0.4)
            cue(vo, "his business", "他的生意")
            self.play(FadeIn(partner, shift=UP * 0.2), FadeIn(m2), run_time=0.6)
        self.wait(0.5)
        self.sweep()

    # ------------------------------------------------------------------------------------------------------------------------- k3
    def storm(self):
        self.creep(0.003)
        gulf = sea_map(0.066, (22.35, 57.80), 130, 0.30)
        ch = gulf.chart
        fleet = Squadron()
        cape = D.place(ch, (57.76, 22.6), "Domesnäs", "多梅斯内斯角", INK, DL, 34)
        cloud, wet = Weather(), rain()
        count = VGroup(*[T(str(k), None, 170, RED, bold=True).move_to([-3.9, -1.55, 0]) for k in range(1, 11)])
        for c in count:
            c.set_stroke("#0B0E14", 8, 0.6, background=True).set_opacity(0)
        of = T("ships wrecked", "艘船被毁", 40, INK, bold=True).move_to([-3.9, -2.95, 0])
        when = T("September 1625", "1625年9月", 38, "#D9CFBB", bold=True).move_to([-6.3, 3.15, 0], aligned_edge=LEFT)
        small = T("(schematic)", "（示意图）", 22, SOFT).move_to([6.35, -3.35, 0], aligned_edge=RIGHT)
        for m in (of, when, small):
            m.set_stroke("#0B0E14", 6, 0.8, background=True)
        self.mark("water:on")
        self.play(FadeIn(gulf), FadeIn(fleet), FadeIn(cape), FadeIn(when), FadeIn(small), run_time=0.8)
        fleet.t += 0.8                                                                  # a fade runs on copies: the ships themselves have not sailed yet
        gulf.waves.t += 0.8
        # k3 [B4 B6] storm: ten small ships struck out one by one; then a keel on the slip in snow
        with self.voiceover("That September, ten of the navy's ships were wrecked in a single storm. <bookmark mark='a'/>Before the winter was over, the keel of the first large "
                            "ship was laid. <bookmark mark='b'/>She would be the Vasa.") as vo:
            end = vo.until("a")
            self.mark("hit:gust")
            cloud.t = 0.0

            def blow(m, dt):
                m.t += dt
                k = min(1.0, m.t / 2.4)
                m.set_x(-23.5 + 16.5 * (1 - (1 - k) ** 2) + 0.35 * m.t)
                gulf.waves.rough = 1 + 1.5 * k
            cloud.add_updater(blow)
            self.add(cloud, fleet, wet, cape, when, small)
            fleet.begin(0.26 * end, 0.80 * end)

            def tell(m, dt=0):
                n = fleet.gone()
                for k, c in enumerate(m):
                    c.set_opacity(1.0 if k == n - 1 else 0.0)
            count.add_updater(tell)
            self.add(count)
            self.wait(0.26 * end)
            self.play(FadeIn(of), run_time=0.5)
            vo.wait_until("a")
            self.mark("water:off")
            self.film(shots.yard_winter, dissolve=0.9)
            self.sweep(run_time=0.8)
            self.slate("The navy yard, Stockholm", "斯德哥尔摩，海军船厂", "Late winter, 1626", "1626年，冬末", hold=max(2.2, vo.until("b") - 0.7))
            cue(vo, "was laid", "铺下")
            self.mark("hit:hammer")
            vo.wait_until("b")
            self.dim(0.62, 0.7)
            name = T("Vasa", "瓦萨号", 128 if ZH else 150, bold=True).move_to([-0.6, 2.65, 0])
            name.set_stroke("#0B0E14", 10, 0.35, background=True)
            self.play(FadeIn(name, shift=UP * 0.15), run_time=0.8)
        self.wait(1.0)
        self.film(None, dissolve=0.8)
        self.sweep(run_time=0.8)

    # ------------------------------------------------------------------------------------------------------------------------- k4
    def timbers(self):
        self.creep(0.0035)
        lamp = glow(16, 8.5, "#5F4326", 0.42).move_to([0, -0.4, 0])
        tale = Story()
        head = T("the story", "一种说法", 46, BLUE, bold=True).move_to([-6.35, 3.1, 0], aligned_edge=LEFT)
        small = T("(schematic)", "（示意图）", 22, SOFT).move_to([6.35, -3.35, 0], aligned_edge=RIGHT)
        slip = VGroup(*[D.rrect(0.34, 0.24, 0.02, "#6E4A2C", "#2A1A10", 1.5).move_to([x, -1.90, 0]) for x in np.arange(-5.0, 5.1, 0.72)],
                      Rectangle(width=12.4, height=0.16, fill_color="#4A3422", fill_opacity=1, stroke_width=0).move_to([0, -2.10, 0]))
        floor = glow(15, 1.7, "#8A6A42", 0.34).move_to([0, -2.2, 0])
        self.play(FadeIn(lamp), FadeIn(floor), FadeIn(slip), FadeIn(tale), FadeIn(small), run_time=0.7)
        gap = ValueTracker(0.0)
        wide = 1.5

        def hold(m, dt):
            m.pose(gap.get_value())
        tale.add_updater(hold)
        # k4 [B7 B8 B9] hull made of laser points; the myth struck through
        with self.voiceover("You may have heard that the king had her made longer halfway through, and added a second deck of guns. <bookmark mark='a'/>Archaeologists have since "
                            "measured the timbers of the ship, piece by piece. They found no sign of it.") as vo:
            self.play(FadeIn(head, shift=RIGHT * 0.15), run_time=0.6)
            boss = monarch("sweden", 3.3, 1).scale(0.36).move_to([-0.1, 2.74, 0])
            cue(vo, "the king had", "国王下令")
            self.play(FadeIn(boss, shift=UP * 0.12), run_time=0.45)
            cue(vo, "made longer", "把它加长")
            longer = T("longer?", "加长？", 44, BLUE, bold=True).move_to([-0.1, 1.40, 0])
            self.add(tale.slab, tale.upper)
            self.play(gap.animate.set_value(wide), FadeIn(longer, shift=UP * 0.1), run_time=1.1)
            cue(vo, "second deck", "再添")
            more = T("more guns?", "再加一层炮？", 44, BLUE, bold=True).move_to([4.0, 1.75, 0])

            def light(m, a):
                for k, p in enumerate(m):
                    o = float(np.clip(a * 2.2 - 1.2 * (1 - k / (len(m) - 1)), 0, 1))
                    p.set_fill(BLUE, 0.85 * o).set_stroke(BLUE, 3, o)
            self.play(UpdateFromAlphaFunc(tale.upper, light, suspend_mobject_updating=False), FadeIn(more, shift=UP * 0.1), run_time=0.9, rate_func=linear)
            vo.wait_until("a")
            cloud = Cloud()
            cloud.gap = wide
            pass_ = ValueTracker(-26.5)
            turn = ValueTracker(0.0)
            beam = VGroup(*[Line([0, -2.35, 0], [0, 1.9, 0], color="#FFD88A", stroke_width=w, stroke_opacity=o) for w, o in ((22, 0.08), (10, 0.16), (3, 0.95))])

            def shine(m, dt):
                m.passed, m.yaw, m.pitch, m.gap = pass_.get_value(), 34 * turn.get_value(), 8 * turn.get_value(), gap.get_value()
                m.pose()
            cloud.add_updater(shine)

            rail_x = np.linspace(-24, 24, 25)
            rail_z = np.maximum(S.top(np.clip(rail_x, -23.9, 23.9)), S.top(np.clip(rail_x + 1.5, -23.9, 23.9)))

            def scan(m):
                x = pass_.get_value()
                q = U * x - 0.05 + (gap.get_value() / 2) * np.clip((x - CUT) / 1.0, -1, 1)
                top = U * float(np.interp(x, rail_x, rail_z)) + WATERLINE + 0.22                    # it stays under the words
                for n in m:
                    n.put_start_and_end_on([q, -1.95, 0], [q, top, 0])
            beam.add_updater(scan)

            def gone(m, dt):
                m.passed = pass_.get_value()
            tale.add_updater(gone, 0)
            fact = T("about 80,000 measured points", "约八万个测量点", 46, INK, bold=True).move_to(head, aligned_edge=LEFT)
            self.add(cloud, tale.slab, tale.upper, beam)
            self.play(FadeOut(head, run_time=0.25), FadeOut(boss, run_time=0.4), Succession(FadeIn(VGroup(), run_time=0.25), FadeIn(fact, run_time=0.35)))
            left = vo.duration - vo.elapsed()
            self.play(pass_.animate.set_value(26.5), run_time=max(2.4, left - (2.7 if ZH else 1.75)), rate_func=linear)
            cue(vo, "They found", "没有找到")
            self.remove(beam)
            tale.clear_updaters()
            no = T("no sign of a change", "没有改动的痕迹", 60, INK, bold=True).move_to([0, -2.95, 0])
            self.remove(tale)
            self.add(tale.slab, tale.upper)
            tale.slab.add_updater(lambda m, dt: tale.pose(gap.get_value()))                  # the gap closes on the piece that was never there

            def plain(m, a):
                """The upper row was hers from the beginning: it loses the blue, not its place."""
                c = interpolate_color(ManimColor(BLUE), ManimColor("#E9CD9E"), min(1.0, 1.6 * a))
                m.set_fill(c, 0.85 * (1 - a)).set_stroke(c, 3, 1)
            self.play(UpdateFromAlphaFunc(tale.upper, plain, suspend_mobject_updating=False), FadeOut(longer), FadeOut(more), FadeOut(slip), FadeOut(floor),
                      gap.animate(rate_func=smooth).set_value(0.0), FadeIn(no), run_time=0.9)
            self.play(turn.animate(rate_func=rate_functions.ease_in_out_sine, run_time=3.0).set_value(1.0), FadeOut(tale.upper, run_time=0.5))
        self.wait(0.3)
        self.sweep()

    # ------------------------------------------------------------------------------------------------------------------------- k6
    def builders(self):
        self.creep(0.002)
        self.hush(0.30, shot=shots.yard_winter)
        seat, table = (-2.75, -1.15), (2.75, -1.15)
        back, front = chair(seat, 1.12)
        old = A.person("old", 0, 3.6, 1)
        old.shift([seat[0], seat[1] + 1.80 + 0.03, 0])
        young = A.person("builder", 1, 3.6, -1)
        young.shift([table[0], table[1] + 1.80 + 0.03, 0])
        alive(old, 5), alive(young, 9)
        desk = bench(table, 1.12)
        where = ValueTracker(0.0)
        force, up = ValueTracker(1.0), ValueTracker(0.0)
        pools = [glow(6.6, 6.6, "#D79A4E", 0.62).move_to([x, 0.3, 0]) for x in (seat[0], table[0])]
        for k, p in enumerate(pools):
            full = p.pixel_array.copy()

            def shine(m, dt, k=k, full=full):
                a = (1 - where.get_value()) * force.get_value() if k == 0 else where.get_value()
                a = max(a, 0.10) * up.get_value()
                m.pixel_array = np.dstack([full[..., :3], (full[..., 3] * a).astype(np.uint8)])
            p.add_updater(shine)
            shine(p, 0)
        note = measures().scale(0.70).rotate(0.05)
        his, takes = Sleeve(1, D.SKIN[0], "#4A464D", "#27242A"), Sleeve(-1, D.SKIN[1], "#7D603F", "#4C3823")
        # how the old man's shoulder sinks, and where his hand, the other's hand and the sheet are, one moment after another
        held = [np.array(v, float) for v in ((0.00, seat[0] + 0.06, -0.62, table[0] - 1.42, -0.88, seat[0] + 0.55, -0.55),
                                             (-0.11, seat[0] + 0.06, -0.72, table[0] - 1.42, -0.88, seat[0] + 0.55, -0.65),
                                             (-0.11, -0.52, -0.22, 0.52, -0.22, 0.0, -0.18),
                                             (-0.11, seat[0] + 0.55, -0.80, table[0] - 0.06, -0.52, table[0] - 0.55, -0.45))]
        step = ValueTracker(0.0)

        def pass_on(m, dt):
            m.t += dt
            k = step.get_value()
            i = min(int(k), 2)
            low, ax, ay, bx, by, nx, ny = held[i] + (held[i + 1] - held[i]) * smooth(k - i)
            y = 0.018 * np.sin(1.6 * m.t)
            his.reach((seat[0] + 0.86, -0.18 + low), (ax, ay + y))
            takes.reach((table[0] - 0.86, -0.18), (bx, by + (y if k > 1.5 else 0)))
            note.move_to([nx, ny + y, 0])
        clock = VGroup()
        clock.t = 0.0
        clock.add_updater(pass_on)
        pass_on(clock, 0)
        n1 = VGroup(T("Henrik Hybertsson", "亨里克·许贝特松", 32, bold=True)).move_to([seat[0], -3.02, 0], aligned_edge=UP)
        n2 = VGroup(T("Hein Jacobsson", "海因·雅各布松", 32, bold=True)).move_to([table[0], -3.02, 0], aligned_edge=UP)
        first, after = (lambda t: smooth(min(1.0, t / 0.4))), (lambda t: smooth(min(1.0, max(0.0, t - 0.4) / 0.4)))      # one date is gone before the next comes
        when = [T(*w, 38, "#D9CFBB", bold=True).move_to([0, 3.2, 0]) for w in (("late winter 1626", "1626年 冬末"), ("summer 1626", "1626年 夏"), ("spring 1627", "1627年 春"))]
        for m in (n1, n2, *when):
            m.set_stroke("#0B0E14", 6, 0.8, background=True)
        self.add(*pools)
        self.play(up.animate.set_value(1.0), *[FadeIn(m) for m in (back, old, front, young, desk, his, takes, note, his.thumb, takes.thumb, n1)], run_time=0.8)
        self.add(clock)
        # k6 [B15] two men in the yard, the measurements handed over; an empty chair
        with self.voiceover("What did change was the man in charge. <bookmark mark='a'/>Hybertsson was already ill when the keel was laid, and by the summer he had handed the work "
                            "to his assistant, Hein Jacobsson. <bookmark mark='b'/>The next spring he died.") as vo:
            vo.wait_until("a")
            self.play(FadeIn(when[0], shift=UP * 0.1), run_time=0.5)
            cue(vo, "ill when", "病了")
            old.suspend_updating()
            skin = [m for m in old.family_members_with_points() if m.get_fill_opacity() and m.get_fill_color().to_hex().upper() in (D.SKIN[0].upper(), D.SKIN[1].upper())]
            pale = {D.SKIN[0].upper(): "#C9AE9A", D.SKIN[1].upper(): "#B49A88"}
            self.play(old.animate.shift(DOWN * 0.10).rotate(0.035), step.animate.set_value(1.0), force.animate.set_value(0.5), run_time=1.0)
            for m in skin:
                m.set_fill(pale[m.get_fill_color().to_hex().upper()])
            VGroup(his.palm, his.thumb).set_stroke(pale[D.SKIN[0].upper()])
            old.resume_updating()
            cue(vo, "by the summer", "到了夏天")
            self.hush(0.30, shot=shots.yard_frames)
            self.play(FadeOut(when[0], shift=UP * 0.1, rate_func=first), FadeIn(when[1], shift=UP * 0.1, rate_func=after), run_time=0.7)
            cue(vo, "handed the work", "工作交给")
            self.play(step.animate(rate_func=linear).set_value(2.0), run_time=1.0)
            self.play(step.animate(rate_func=linear).set_value(3.0), where.animate.set_value(1.0), run_time=1.1)
            cue(vo, "Hein", "海因")
            self.play(FadeIn(n2), run_time=0.4)
            vo.wait_until("b")
            self.mark("music:none")
            self.play(FadeOut(when[1], shift=UP * 0.1, rate_func=first), FadeIn(when[2], shift=UP * 0.1, rate_func=after), FadeOut(old), FadeOut(his), FadeOut(his.thumb), n1.animate.set_color(FAINT), force.animate.set_value(0.35), run_time=1.6)
        self.wait(1.6)
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.9)

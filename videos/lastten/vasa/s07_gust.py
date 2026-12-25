from manim import CapStyleType, Ellipse, LineJointType, ManimColor, interpolate_color

from videos.lastten.vasa.common import *
from videos.lastten.vasa.s01_hook import shade
from videos.lastten.vasa.s02_thirty import Tracks, joined

ROPE, ROPE_DARK = "#CDB583", "#5E4C2E"
NIGHT = "#0B0E14"


def when(vo, en: str, zh: str) -> float:
    """Seconds into the line at which a word is said, in the language being filmed."""
    if not ZH:
        return vo.mark_time(en)
    said, starts = "", []
    for w in vo.utt.words:
        said += w.text
        starts += [w.start] * len(w.text)
    return starts[said.index(zh)]


def pace(scene, t: float, sec: float, lo: float = 0.8, hi: float = 1.3) -> None:
    """Let the shot now playing be at its moment ``t`` in ``sec`` seconds from now, by its speed alone: no cut and no jump."""
    f = scene._film.now
    f[2] = float(np.clip((t - f[1]) / max(sec, 0.1), lo, hi))


def until(scene, vo, sec: float) -> None:
    """Wait for a second of the line."""
    if sec - vo.elapsed() > 0.04:
        scene.wait(sec - vo.elapsed())


def bent(a, b, l1, l2, side):
    """The knee or elbow between two points."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    n = max(np.hypot(*d), 1e-6)
    m = min(n, (l1 + l2) * 0.999)
    x = (l1 * l1 - l2 * l2 + m * m) / (2 * m)
    y = np.sqrt(max(l1 * l1 - x * x, 0.0))
    u = d / n
    return a + u * x + side * y * np.array([-u[1], u[0]]), a + u * m


class Hand(VGroup):
    """One of the crew from the side, close enough to have hands: ``pose`` takes where his feet, hip, neck and hands are, and finds knees and elbows."""

    def __init__(self, h: float, coat: str, cap: str, skin: str, shade: float = 0.0, breech: str = "#4B463F"):
        super().__init__()
        tone = lambda c, k=0.0: interpolate_color(ManimColor(c), ManimColor(NIGHT), 1 - (1 - shade) * (1 - k))  # noqa: E731
        self.h = h
        edge = tone("#1A1712", 0.2)

        def limb(c, w):
            both = VGroup(*[VMobject(stroke_color=k, stroke_width=q, joint_type=LineJointType.ROUND).set_cap_style(CapStyleType.ROUND)
                            for k, q in ((edge, 100 * w * h + 4), (c, 100 * w * h))])
            return both
        self.leg = [[limb(tone("#8E8570", k), 0.060), limb(tone(breech, k), 0.115), limb(tone("#2A211B", k), 0.062)] for k in (0.38, 0.0)]     # stocking, breeches, shoe
        self.arm = [[limb(tone(coat, k), 0.078), limb(tone(skin, k * 0.8), 0.060)] for k in (0.38, 0.12)]
        self.coat = VMobject(fill_color=tone(coat), fill_opacity=1, stroke_color=edge, stroke_width=2.2)
        self.belt = VMobject(stroke_color=tone("#2E231A"), stroke_width=4.2 * h)
        self.neck = limb(tone(skin, 0.2), 0.075)
        self.head = Circle(1, fill_color=tone(skin), fill_opacity=1, stroke_color=edge, stroke_width=2)
        self.nose = Polygon([0, 0, 0], [1, 0, 0], [0, 1, 0], fill_color=tone(skin), fill_opacity=1, stroke_width=0)
        self.hair = VMobject(fill_color=tone("#3A2A1E"), fill_opacity=1, stroke_width=0)
        self.cap = VMobject(fill_color=tone(cap), fill_opacity=1, stroke_color=edge, stroke_width=2)
        order = [*self.arm[0], *self.leg[0], *self.leg[1], self.neck, self.coat, self.belt, self.nose, self.head, self.hair, self.cap, *self.arm[1]]
        self.add(*order)

    def pose(self, hip, neck, feet, hands, way=1, turn=0.0, nod=0.0, R=None, knees=None):
        """All in the picture's units; ``way`` is where he looks (1: right); ``feet`` and ``hands``: the far one, then the near one."""
        h = self.h
        R = R or (lambda p: np.asarray(p, float))
        hip, neck = np.asarray(hip, float), np.asarray(neck, float)

        def line(mobs, *p):
            q = joined(*[R(x) for x in p])
            for m in mobs:
                m.points = q
        for (low, up, shoe), foot in zip(self.leg, feet):
            knee, end = bent(hip - [0, 0.02 * h], foot, 0.25 * h, 0.25 * h, way * (knees or 1))
            line(low, knee, end)
            line(up, hip, knee + 0.12 * (end - knee))
            line(shoe, end, end + np.array([way * 0.055 * h, -0.004 * h]))
        d = (neck - hip) / max(np.hypot(*(neck - hip)), 1e-6)
        n = np.array([d[1], -d[0]]) * way                                         # towards his front
        shoulder = neck - 0.045 * h * d
        for (sleeve, fist), hand in zip(self.arm, hands):
            elbow, end = bent(shoulder, hand, 0.165 * h, 0.175 * h, -way)
            line(sleeve, shoulder, elbow, elbow + 0.45 * (end - elbow))
            line(fist, elbow + 0.55 * (end - elbow), end)
        body = [neck + n * 0.035 * h, neck + n * 0.092 * h - 0.07 * h * d, hip + n * 0.098 * h + 0.10 * h * d, hip + n * 0.120 * h - 0.075 * h * d,
                hip - n * 0.125 * h - 0.075 * h * d, hip - n * 0.095 * h + 0.10 * h * d, neck - n * 0.100 * h - 0.07 * h * d, neck - n * 0.045 * h]
        self.coat.points = D.smooth_path([R(p) for p in body], closed=True).points
        self.belt.points = joined(R(hip + n * 0.097 * h + 0.07 * h * d), R(hip - n * 0.097 * h + 0.07 * h * d))
        c = neck + 0.105 * h * d + n * 0.018 * h
        line(self.neck, neck - 0.01 * h * d, c)
        a = turn + nod
        e = np.array([way * np.cos(a * way), np.sin(a * way) * 1.0])                  # where the face points
        u = np.array([-e[1], e[0]]) * way
        r = 0.078 * h
        self.head.points = Circle(r).points * 1.0 + np.r_[R(c), 0]
        self.nose.points = Polygon(*[np.r_[R(q), 0] for q in (c + e * r * 0.80 + u * r * 0.30, c + e * r * 1.28 - u * r * 0.10, c + e * r * 0.80 - u * r * 0.28)]).points
        back = [c + r * 1.06 * (np.cos(v) * e + np.sin(v) * u) for v in np.linspace(1.75, 3.85, 9)]
        self.hair.points = D.smooth_path([R(p) for p in [*back, c - e * r * 0.25 - u * r * 0.35]], closed=True).points
        top = [c + r * (1.18 * np.cos(v) * e + 1.24 * np.sin(v) * u) + 0.10 * r * u for v in np.linspace(0.12, 3.15, 9)]
        self.cap.points = D.smooth_path([R(p) for p in [*top, c - e * r * 0.5 + u * r * 0.32, c + e * r * 0.55 + u * r * 0.36]], closed=True).points


class Rope(VGroup):
    """A laid rope along any path; its strands run with it when it is pulled (``slide``, in the picture's units)."""

    def __init__(self, w: float = 11, n: int = 60, shade: float = 0.0):
        super().__init__()
        tone = lambda c: interpolate_color(ManimColor(c), ManimColor(NIGHT), shade)  # noqa: E731
        self.w = w
        self.lay = [VMobject(stroke_color=tone(c), stroke_width=q).set_cap_style(CapStyleType.ROUND) for c, q in ((ROPE_DARK, w + 4), (ROPE, w))]
        self.twist = VMobject(stroke_color=tone("#8E7444"), stroke_width=max(1.6, 0.20 * w))
        self.add(*self.lay, self.twist)

    def along(self, pts, slide: float = 0.0):
        p = np.asarray(pts, float)[:, :2]
        q = joined(*p)
        for m in self.lay:
            m.points = q
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        step, half = 0.021 * self.w, 0.0040 * self.w
        s = np.arange((slide % step) + 0.02, d[-1] - 0.02, step)
        if len(s) < 2:
            self.twist.points = np.zeros((0, 3))
            return self
        at = np.stack([np.interp(s, d, p[:, k]) for k in (0, 1)], 1)
        way = np.stack([np.interp(s + 0.03, d, p[:, k]) - np.interp(s - 0.03, d, p[:, k]) for k in (0, 1)], 1)
        way /= np.maximum(np.hypot(*way.T), 1e-6)[:, None]
        n = np.stack([-way[:, 1], way[:, 0]], 1)
        a, b = at - half * way * 1.1 - half * n, at + half * way * 1.1 + half * n
        z = np.zeros(len(s))
        a, b = np.c_[a, z], np.c_[b, z]
        self.twist.points = np.stack([a, a + (b - a) / 3, a + (b - a) * 2 / 3, b], 1).reshape(-1, 3)
        return self


def hang(a, b, sag, n=26):
    """A rope between two points: straight, or hanging ``sag`` below the line between them."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    u = np.linspace(0, 1, n)[:, None]
    p = a + (b - a) * u
    p[:, 1] -= sag * 4 * u[:, 0] * (1 - u[:, 0])
    return p


def poly(pts, fill, line="#24160D", sw=2.0, o=1.0):
    return Polygon(*[[x, y, 0] for x, y in pts], fill_color=fill, fill_opacity=o, stroke_color=line or fill, stroke_width=sw if line else 0)


def boards(x0, x1, y0, y1, rows, seed=0, tones=(A.OAK, "#7E512E", "#94633B"), down=False):
    """Planks over a rectangle: lying, or (``down``) standing on end."""
    rng = np.random.default_rng(seed)
    g = VGroup()
    e = np.linspace(x0, x1, rows + 1) if down else np.linspace(y0, y1, rows + 1)
    for i, (a, b) in enumerate(zip(e, e[1:])):
        c = tones[i % len(tones)]
        g.add(poly([(a, y0), (b, y0), (b, y1), (a, y1)] if down else [(x0, a), (x1, a), (x1, b), (x0, b)], c, "#2A1A10", 1.6))
        for _ in range(2):
            q = a + (b - a) * rng.uniform(0.2, 0.8)
            g.add(Line([q, y0, 0], [q, y1, 0], color=A.OAK_DARK, stroke_width=1, stroke_opacity=0.5) if down else Line([x0, q, 0], [x1, q, 0], color=A.OAK_DARK, stroke_width=1, stroke_opacity=0.5))
    return g


class Leaning(Tracks):
    """A drawing that stands in the ship and leans with her: everything is drawn upright, and turned by ``tilt`` degrees about the origin."""

    def __init__(self, tilt=0.0, **first):
        super().__init__(tilt=tilt, **first)
        self.fixed = []
        self.R = lambda p: np.asarray(p, float)

    def fix(self, g):
        """Something that belongs to the ship and does not move in her."""
        self.fixed += [(m, m.points.copy()) for m in g.family_members_with_points()]
        return g

    def show(self):
        a = np.radians(self.now("tilt") + 0.35 * np.sin(0.8 * self.t))
        c, s = np.cos(a), np.sin(a)
        self.R = lambda p: np.array([p[0] * c - p[1] * s, p[0] * s + p[1] * c])
        self.Rs = lambda p: np.stack([p[:, 0] * c - p[:, 1] * s, p[:, 0] * s + p[:, 1] * c], 1)
        m3 = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        for m, p in self.fixed:
            m.points = p @ m3.T
        super().show()


# ------------------------------------------------------------------------------------------------------------------ the sheet
class Sheet(Leaning):
    """A corner of a sail, the rope that holds it (the sheet), the hole it comes in by, and the post it is made fast to.  ``free`` 0 to 1: let go."""

    DECK, HOLE, POST = -2.35, (-2.55, -0.95), 4.35

    def __init__(self):
        super().__init__(tilt=7.5, free=0.0, wind=1.0, off=0.0, work=0.0, seen=0.0)
        self.began, self.out = None, 0.0
        self.sail = VMobject(fill_color="#CFC5AE", fill_opacity=1, stroke_color="#8F8468", stroke_width=5)
        self.seams = VGroup(*[VMobject(stroke_color="#A79C82", stroke_width=2) for _ in range(6)])
        self.airs = VGroup(*[VMobject(stroke_color=A.LINEN, stroke_width=4, stroke_opacity=0) for _ in range(5)])
        self.water = A.sea(-3.0, 15.6, 2.4, 0, 0.9)
        deck, wall = self.fix(boards(-2.6, 9.5, self.DECK - 0.30, self.DECK, 1, 1, ("#A8764A",))), VGroup()
        beams = self.fix(VGroup(poly([(-2.6, self.DECK - 2.6), (9.5, self.DECK - 2.6), (9.5, self.DECK - 0.30), (-2.6, self.DECK - 0.30)], "#17110D", None),
                                *[poly([(x, self.DECK - 0.85), (x + 0.55, self.DECK - 0.85), (x + 0.55, self.DECK - 0.30), (x, self.DECK - 0.30)], "#4A2F1C") for x in np.arange(-1.6, 9, 2.1)]))
        hx, hy = self.HOLE
        for lo, hi, n in ((-5.2, hy - 0.26, 9), (hy + 0.26, 0.55, 3)):
            wall.add(boards(-3.15, -2.55, lo, hi, n, 3))
        wall.add(poly([(-3.30, 0.55), (-2.40, 0.55), (-2.40, 0.80), (-3.30, 0.80)], "#8E2E22"))
        wheel = VGroup(Circle(0.23, fill_color="#5B4A36", fill_opacity=1, stroke_color="#1A120C", stroke_width=3).move_to([-2.85, hy, 0]), Dot([-2.85, hy, 0], 0.05, color="#1A120C"))
        hole = poly([(-3.15, hy - 0.26), (-2.55, hy - 0.26), (-2.55, hy + 0.26), (-3.15, hy + 0.26)], "#0E0A08", None)
        self.fix(VGroup(wall, wheel, hole))
        x = self.POST
        post = VGroup(poly([(x - 0.24, self.DECK), (x + 0.24, self.DECK), (x + 0.24, -0.35), (x - 0.24, -0.35)], "#7A4E2E"), poly([(x - 0.33, -0.35), (x + 0.33, -0.35), (x + 0.24, -0.12), (x - 0.24, -0.12)], "#94633B"),
                      Line([x - 0.12, self.DECK + 0.05, 0], [x - 0.12, -0.4, 0], color=A.OAK_DARK, stroke_width=2, stroke_opacity=0.6))
        self.fix(post)
        self.two, self.in_, self.tail = [Rope(12), Rope(12)], Rope(14), Rope(14)
        self.turns = [Rope(14) for _ in range(3)]
        self.block = VGroup(Ellipse(width=0.46, height=0.66, fill_color="#8A5A34", fill_opacity=1, stroke_color="#24160D", stroke_width=3), Circle(0.12, fill_color="#24160D", fill_opacity=1, stroke_width=0))
        self.b0 = [m.points.copy() for m in self.block]
        self.eye = self.fix(VGroup(Circle(0.12, stroke_color="#4B5058", stroke_width=6).move_to([-3.27, 0.02, 0])))
        self.men = [Hand(2.62, "#7C8A9C", "#7A3B34", D.SKIN[0]), Hand(2.55, "#8E6B45", "#39465C", D.SKIN[1]), Hand(2.62, "#6F8570", "#4A3426", D.SKIN[2])]
        self.coil = [Rope(14) for _ in range(3)]
        self.add(self.airs, self.sail, self.seams, self.water, beams, deck, hole, wheel, *self.two, self.block, wall, self.eye, *self.coil, self.men[2], post, self.tail, *self.turns,
                 *[m for man in self.men[:2] for m in (man,)], self.in_)
        self.hold = [VGroup(m.arm[1][1]) for m in self.men]                            # the near fists close over the rope
        self.add(*self.hold)
        self.show()

    def shove(self):
        """How far into a push they are, and how much rope has gone out."""
        if not self.now("work"):
            return 0.0, 0.0, 0.0
        if self.began is None:
            self.began = self.t
        q = (self.t - self.began) / 1.75
        n, f = int(q), q % 1.0
        go = smooth(min(1.0, f / 0.55))
        back = smooth(max(0.0, (f - 0.60) / 0.40))
        return go - back, 0.34 * (n + go), back if f > 0.6 else 0.0

    def show(self):
        super().show()
        t, free, R = self.t, self.now("free"), self.R
        push, out, loose = self.shove()
        slack = free * (0.25 + 0.24 * min(out, 3.0))
        w = self.now("wind")
        flap = free * (0.10 * np.sin(1.3 * t) + 0.05 * np.sin(2.9 * t + 1))
        clew = np.array([-5.35 - 0.22 * free + flap, 2.05 - 0.42 * free - 0.10 * out + 0.5 * flap])
        belly = 0.55 * (1 - 0.62 * free) + 0.05 * np.sin(1.7 * t)
        head = np.array([-3.7, 6.2])
        foot = np.array([-10.5, 2.3])
        u = np.linspace(0, 1, 9)
        leech = [head + (clew - head) * a + np.array([-0.75 * belly, 0]) * 4 * a * (1 - a) + np.array([0.10 * free * np.sin(5 * a - 2.0 * t), 0]) for a in u]
        roach = [clew + (foot - clew) * a + np.array([0, 0.9 * belly - 0.25 * free * np.sin(6 * a + 1.6 * t)]) * 4 * a * (1 - a) for a in u[1:]]
        turned = [R(p) for p in [*leech, *roach]]
        self.sail.points = joined(*turned, R((-11, 7)), R(head))
        for k, m in enumerate(self.seams):
            d = 0.75 * (k + 1)
            m.points = joined(*[R(p + np.array([-d, 0.10 * d * np.sin(3 * a + t) * free])) for p, a in zip(leech, u) if p[1] > clew[1] + 0.09 * d + 0.35 * belly * min(1, d / 2.2)])
        hub = R(clew + np.array([0.17, -0.38]))
        lean = np.arctan2(*(R(clew) - hub)[::-1]) - np.pi / 2
        c, s = np.cos(lean), np.sin(lean)
        for m, p in zip(self.block, self.b0):
            m.points = np.c_[p[:, 0] * c - p[:, 1] * s + hub[0], p[:, 0] * s + p[:, 1] * c + hub[1], p[:, 2]]
        hx, hy = self.HOLE
        self.two[0].along(hang(R((-3.27, 0.02)), hub + [0.10, 0], 0.7 * slack))
        self.two[1].along(hang(hub - [0.10, 0], R((-2.85, hy + 0.02)), slack * 1.25), -out)
        # inside: from the hole through their hands to the post
        x0 = 0.10 - 0.62 * push
        self.grips = [(x0 - 0.30, hy + 0.02), (x0 + 0.20, hy)], [(x0 + 1.78, hy + 0.01), (x0 + 2.24, hy)]
        self.turned(free)
        self.crewmen(push, loose, free)
        for i, m in enumerate(self.airs):                                              # the wind: long strokes, and then short faint ones
            q = (0.23 * w * t + 0.17 * i + 0.13 * t * (1 - w)) % 1.0
            x = 0.8 - 9.2 * q
            y = (3.45, 2.85, 1.55, 3.10, 1.05)[i]
            m.set_points_smoothly([np.array([x + (0.6 + 2.0 * w) * a, y + 0.06 * np.sin(3.4 * a + t + i), 0]) for a in u])
            m.set_stroke(opacity=(0.12 + 0.40 * w) * np.sin(np.pi * q) * (self.now("seen") if "seen" in self.at_first else 1))
        for m, p in zip(self.water, A.sea(-3.05, 15.6, 2.4, t)):
            m.points = p.points

    def turned(self, free):
        """The rope in the ship: straight to the post, or lying loose between the hands."""
        hx, hy = self.HOLE
        P, off, R = self.POST, self.now("off"), self.R
        _, out, _ = self.shove()
        a = np.array([hx - 0.3, hy + 0.02])
        sags = [0.10 * free, 0.0, 0.26 * free, 0.0, 0.42 * free]
        stops = [a, *self.grips[0], *self.grips[1], (P - 0.10 + 0.5 * off, hy - 0.05 - 0.10 * off)]
        k = self.now("work")
        level = [np.array([p[0], hy + 0.0]) for p in stops]
        stops = [np.array(q) * k + p * (1 - k) for p, q in zip(level, stops)]
        path = np.concatenate([hang(p, q, s * (0.35 + 0.65 * k)) for p, q, s in zip(stops, stops[1:], sags)])
        self.in_.along(self.Rs(path), -out)
        for i, m in enumerate(self.turns):
            gone = float(np.clip(3 * off - (2 - i), 0, 1))
            y = hy - 0.02 - 0.17 * i
            m.along(self.Rs(hang((P - 0.27 - 0.10 * gone, y + 0.05), (P + 0.27 + 0.45 * gone, y - 0.05), 0.05 + 0.7 * gone, 12)))
            if off > 0:
                m.set_stroke(opacity=1 - gone)
        y0 = self.DECK
        end = np.array([P + 0.3 + 0.25 * off, hy - 0.42 + 0.30 * off])
        self.tail.along(self.Rs(np.concatenate([hang(end, (P + 1.20, y0 + 0.42), 0.25 + 0.2 * off)])), -out)
        for i, m in enumerate(self.coil):                                              # what is left of it, in a heap
            r = 0.62 - 0.10 * i
            th = np.linspace(0, 2 * np.pi, 26)
            m.along(self.Rs(np.stack([P + 1.55 + r * np.cos(th) + 0.05 * i, y0 + 0.14 + 0.13 * i + 0.13 * np.sin(th)], 1)), -out)

    def crewmen(self, push, loose, free):
        y0, t, k = self.DECK, self.t, self.now("work")
        hy = self.HOLE[1]
        for i, (m, x) in enumerate(zip(self.men[:2], (0.62, 2.72))):
            b = 0.02 * np.sin(1.9 * t + 2 * i)
            hip = np.array([x + 0.10 - 0.30 * push * k, y0 + 1.22 - 0.10 * k * push + b * 0.5])
            neck = np.array([x + 0.06 - 0.12 * k - 0.50 * push * k, y0 + 2.04 - 0.16 * k * push + b])
            far, near = self.grips[i]
            up = 0.10 * loose
            rest = [np.array([x - 0.18, y0 + 1.25]), np.array([x - 0.10, y0 + 1.18])]
            hands = [np.array(g) * k + r * (1 - k) + [0, up * k] for g, r in zip((far, near), rest)]
            m.pose(hip, neck, [(x - 0.42 - 0.12 * k, y0 + 0.07), (x + 0.42 + 0.12 * k, y0 + 0.07)], hands, -1, 0.0, 0.10 + 0.12 * push * k, self.R)
        off = self.now("off")
        x = self.POST + 1.15
        busy = np.sin(5.2 * t) * (0.10 if 0 < off < 1 else 0.02)
        m = self.men[2]
        hands = [(self.POST + 0.34 + 0.10 * off + busy, hy - 0.12 + 0.5 * abs(busy)), (self.POST + 0.42 + 0.10 * off - busy, hy - 0.30)]
        m.pose((x + 0.06, y0 + 1.18), (x - 0.12 + 0.3 * busy, y0 + 1.98 + 0.01 * np.sin(1.7 * t)), [(x - 0.35, y0 + 0.07), (x + 0.36, y0 + 0.07)], hands, -1, 0, 0.22, self.R)


# ------------------------------------------------------------------------------------------------------------------ the gun
def cannon() -> VGroup:
    """One of the big guns on its carriage at its port, from the side; the ship's side is on the right."""
    bronze, dark, wood = "#B08A3E", "#5E471D", "#7A3A2C"
    side = VGroup(boards(2.62, 3.26, 0.90, 3.4, 4, 5), boards(2.62, 3.26, -3.2, -0.08, 5, 6))
    lid = poly([(3.26, 0.92), (4.12, 1.20), (4.09, 1.32), (3.24, 1.06)], "#A3322B")
    barrel = poly([(-2.05, 0.18), (-1.95, 0.02), (3.35, 0.19), (3.52, 0.10), (3.52, 0.68), (3.35, 0.59), (-1.95, 0.78), (-2.05, 0.62)], bronze, dark)
    rings = VGroup(*[Line([x, 0.02 + 0.03 * (x + 2), 0], [x, 0.78 - 0.035 * (x + 2), 0], color=dark, stroke_width=5) for x in (-1.75, -0.55, 0.75, 2.1)])
    shine = Line([-1.85, 0.63, 0], [2.6, 0.50, 0], color="#E4C478", stroke_width=6, stroke_opacity=0.55)
    knob = Circle(0.14, fill_color=bronze, fill_opacity=1, stroke_color=dark, stroke_width=2).move_to([-2.20, 0.39, 0])
    cheek = poly([(-2.15, -0.92), (0.95, -0.92), (0.95, 0.02), (0.35, 0.14), (-0.30, 0.02), (-0.95, -0.06), (-1.25, -0.38), (-2.15, -0.44)], wood, "#2B120C")
    quoin = poly([(-1.98, -0.46), (-1.15, -0.46), (-0.80, 0.04), (-1.98, 0.03)], "#5B4028", "#2B120C")          # the wedge under the breech
    wheels = VGroup(*[VGroup(Circle(0.31, fill_color="#5C3A22", fill_opacity=1, stroke_color="#24160D", stroke_width=3), Dot([0, 0, 0], 0.07, color="#24160D")).move_to([x, -0.94, 0]) for x in (-1.62, 0.42)])
    ring = Circle(0.10, stroke_color="#4B5058", stroke_width=6).move_to([-2.22, -0.70, 0])
    return VGroup(side, lid, quoin, barrel, shine, rings, knob, cheek, wheels, ring)


class Haul(Leaning):
    """Four men, a rope and a gun, on a deck that slopes down to the gunports: ``pull`` 0 to 1 is how hard they try.  The gun does not move."""

    DECK = -1.55

    def __init__(self):
        super().__init__(tilt=-9.0, pull=0.0, men=0.0, slope=0.0)
        k, y0 = 1.08, self.DECK
        gun = cannon().scale(k, about_point=ORIGIN).shift([2.05, y0 + 1.25 * k, 0])
        self.tie = np.array([2.05 - 2.32 * k, y0 + 1.25 * k - 0.70 * k])
        edge = 2.05 + 2.62 * k
        self.edge = edge
        deck = VGroup(boards(-9.5, edge, y0 - 0.26, y0, 1, 1, ("#A8764A",)), *[poly([(x, y0 - 0.80), (x + 0.5, y0 - 0.80), (x + 0.5, y0 - 0.26), (x, y0 - 0.26)], "#4A2F1C") for x in np.arange(-8.4, 4.4, 2.1)])
        self.fix(VGroup(deck, gun))
        self.rope = Rope(13)
        coats = (("#7C8A9C", "#7A3B34", 0), ("#8E6B45", "#39465C", 1), ("#6F8570", "#4A3426", 0), ("#8E5B4A", "#2F2A28", 2))
        self.men = [Hand(2.5, a, b, D.SKIN[s]) for a, b, s in coats]
        self.crew = VGroup(*self.men[::-1], self.rope, *[VGroup(m.arm[1][1]) for m in self.men])
        self.level = DashedLine([0, 0, 0], [1, 0, 0], color=RED, stroke_width=5)
        self.dash = VMobject(stroke_color=RED, stroke_width=5)
        self.wedge = VMobject(fill_color=RED, fill_opacity=0.16, stroke_width=0)
        self.add(self.wedge, deck, gun, self.crew, self.dash)
        self.show()

    def show(self):
        super().show()
        t, R, y0 = self.t, self.R, self.DECK
        p, up = self.now("pull"), self.now("slope")
        heave = p * (0.62 + 0.38 * np.sin(2 * np.pi * t / 1.55)) + p * 0.025 * np.sin(31 * t)
        grips = []
        for i, m in enumerate(self.men):
            x = -1.60 - 1.42 * i
            h = heave * (1 - 0.04 * i)
            b = 0.015 * np.sin(1.9 * t + 1.7 * i)
            hip = np.array([x - 0.18 - 0.42 * h, y0 + 1.16 - 0.32 * h + b])
            neck = np.array([x + 0.06 - 1.08 * h, y0 + 1.93 - 0.50 * h + b])
            near = np.array([x + 0.46 - 0.42 * h, y0 + 1.14 - 0.14 * h])
            far = near + [0.36, -0.03]
            grips = [*grips, far, near]
            m.pose(hip, neck, [(x + 0.42 + 0.06 * h, y0 + 0.07), (x - 0.30, y0 + 0.07)], [far, near], 1, 0, -0.10 - 0.25 * h, R)
        path = [hang(self.tie, grips[0], 0.30 * (1 - min(1, 1.4 * p)))]
        for i in range(1, len(grips) - 1):
            path.append(hang(grips[i - 1] if i == 1 else grips[i], grips[i] if i == 1 else grips[i + 1], (0.16 if i % 2 == 0 else 0) * (1 - min(1, 1.4 * p)), 10))
        last = grips[-1]
        path.append(hang(last, last + [-1.2, -0.95 - 0.1], 0.18, 12))
        self.rope.along(self.Rs(np.concatenate(path)))
        a = R((self.edge, y0 - 0.26))
        reach = 13.5 * up
        s = np.arange(0, reach, 0.42)
        self.dash.points = np.concatenate([joined((a[0] - q, a[1]), (a[0] - min(q + 0.25, reach), a[1])) for q in s]) if up > 0.01 else np.zeros((0, 3))
        far = R((self.edge - reach, y0 - 0.26))
        self.wedge.points = joined(a, far, (far[0], a[1]), a) if up > 0.01 else np.zeros((0, 3))


# ------------------------------------------------------------------------------------------------------------------ the ladder
class Climb(Leaning):
    """Erik Jönsson below: ``water`` is its height in the picture, ``on`` how far he is up the ladder, ``lost`` the ladder coming loose, ``rail`` how far up
    the rail he has got."""

    LOW, UP_ = -3.15, 1.15

    def __init__(self):
        super().__init__(tilt=15.0, water=-3.9, on=0.0, lost=0.0, rail=0.0, seen=0.0)
        lo, up = self.LOW, self.UP_
        old = ("#3F2B1C", "#38261A", "#442F1F")
        back = self.fix(boards(-9, 9, lo - 3.0, up, 13, 8, ("#1C1511", "#191310", "#1F1813")))
        deck = self.fix(VGroup(boards(-9, -0.75, up, up + 0.30, 1, 1, ("#5A3E28",)), boards(1.75, 9, up, up + 0.30, 1, 2, ("#5A3E28",)), boards(-9, 9, lo - 0.3, lo, 1, 3, old),
                               *[poly([(x, up - 0.42), (x + 0.46, up - 0.42), (x + 0.46, up), (x, up)], "#33221A") for x in (-6.4, -4.4, -2.4, 2.6, 4.6, 6.6)],
                               poly([(-0.95, up - 0.42), (-0.70, up - 0.42), (-0.70, up + 0.62), (-0.95, up + 0.62)], "#5A3E28"), poly([(1.70, up - 0.42), (1.95, up - 0.42), (1.95, up + 0.62), (1.70, up + 0.62)], "#5A3E28")))
        sky = self.fix(VGroup(*[poly([(-10, up + 0.1 + 0.55 * k), (10, up + 0.1 + 0.55 * k), (10, up + 7), (-10, up + 7)], "#7FA3B8", None, o=0.075) for k in range(6)], poly([(-10, up), (10, up), (10, up + 7), (-10, up + 7)], "#54748A", None, o=0.30)))
        self.beam = self.fix(VGroup(*[poly([(-0.70, up), (1.70, up), (1.2 + 0.9 * k, lo - 2), (-2.9 - 0.7 * k, lo - 2)], "#A9CBDA", None, o=0.055) for k in np.linspace(-1, 1, 5)]))
        post = VGroup(*[poly([(x - 0.08, up + 0.30), (x + 0.08, up + 0.30), (x + 0.08, up + 1.42), (x - 0.08, up + 1.42)], "#7A5434") for x in (1.98, 3.7, 5.4, 7.1)],
                      poly([(1.80, up + 1.36), (9, up + 1.36), (9, up + 1.52), (1.80, up + 1.52)], "#B07C4A", "#22160E", 2.5))
        self.foot, self.top = np.array([1.16, -1.55]), np.array([1.90, up + 1.44])           # the rail: along the deck, and down through the hatch
        d = self.top - self.foot
        n = np.array([-d[1], d[0]]) / np.hypot(*d) * 0.075
        rail = poly([self.foot + n, self.top + n, self.top - n, self.foot - n], "#B07C4A", "#22160E", 2.5)
        irons = VGroup(Line([*(self.foot + d * 0.80), 0], [1.86, up + 0.2, 0], color="#4B5058", stroke_width=6))
        self.rail = self.fix(VGroup(post, irons, rail))
        self.ladder = VGroup(*[VMobject(stroke_color=c, stroke_width=w) for c, w in (("#1C120B", 15), ("#8A5F3A", 11), ("#1C120B", 15), ("#8A5F3A", 11))], *[VMobject(stroke_color="#8A5F3A", stroke_width=8) for _ in range(11)])
        self.man = Hand(2.35, "#6A3A3D", "#241C18", D.SKIN[0], 0.18, "#3A3733")
        self.wet, self.dark = A.sea(-3.9, 15.8, 7, 0, 0.80), VGroup()
        self.glint = VGroup(*[VMobject(stroke_color="#BFE0EC", stroke_width=2.5, stroke_opacity=0) for _ in range(9)])
        self.add(sky, back, self.beam, self.ladder, deck, self.rail, self.man, VGroup(*[m for m in self.man.arm[1]]), self.wet, self.glint)
        self.show()

    def show(self):
        super().show()
        R, t, lost = self.R, self.t, self.now("lost")
        y = self.now("water") + 0.05 * np.sin(1.3 * t)
        # the ladder: standing, then kicked away by the water, and afloat
        a, b = np.array([-0.95, self.LOW]), np.array([0.92, self.UP_ + 0.35])
        A0, B0 = R(a), R(b)
        fl = y + 0.07 * np.sin(1.9 * t)
        A1, B1 = np.array([-6.0 - 0.10 * t % 1.0 * 0, fl - 0.10 + 0.05 * np.sin(1.1 * t)]), np.array([-1.55, fl + 0.22 + 0.05 * np.sin(1.1 * t + 1.4)])
        shake = 0.05 * np.sin(17 * t) * np.sin(np.pi * min(1.0, lost * 4)) if lost < 0.25 else 0.0
        k = smooth(min(1.0, max(0.0, lost - 0.15) / 0.85))
        A2, B2 = A0 + (A1 - A0) * k + [shake, 0], B0 + (B1 - B0) * k + [-shake, 0]
        d = (B2 - A2) / np.hypot(*(B2 - A2))
        n = np.array([-d[1], d[0]]) * 0.24
        for m, s in zip(self.ladder[:4], (1, 1, -1, -1)):
            m.points = joined(A2 + s * n, B2 + s * n)
        for m, q in zip(self.ladder[4:], np.linspace(0.06, 0.94, 11)):
            p = A2 + (B2 - A2) * q
            m.points = joined(p + n, p - n)
        # the man
        h, up, g = self.man.h, self.now("on"), self.now("rail")
        L = np.array([-0.95, self.LOW]), np.array([0.92, self.UP_ + 0.35])
        way = (L[1] - L[0]) / np.hypot(*(L[1] - L[0]))
        step = np.sin(np.pi * 5 * up)
        base = L[0] + way * (0.35 + 1.75 * up)
        hip0 = base + way * 1.02 + [0.02, 0.0]
        neck0 = hip0 + way * 0.70 + [-0.10, 0.04]
        feet0 = [base + way * (0.10 + 0.16 * step), base + way * (0.10 - 0.16 * step)]
        hands0 = [neck0 + way * (0.30 - 0.14 * step) + [0.24, 0.0], neck0 + way * (0.30 + 0.14 * step) + [0.24, 0.0]]
        r = (self.top - self.foot) / np.hypot(*(self.top - self.foot))
        pull = 0.5 - 0.5 * np.cos(2 * np.pi * 2.5 * g)                                     # hand over hand
        at = self.foot + r * (1.40 + 2.45 * g)
        hands1 = [at + r * (0.16 * pull), at + r * (0.30 - 0.16 * pull + 0.05)]
        neck1 = at + r * (-0.42) + [-0.30, 0.0]
        hip1 = neck1 - r * 0.72 + [-0.10 - 0.06 * np.sin(2.1 * t), 0]
        feet1 = [hip1 + [-0.28 + 0.10 * np.sin(2.6 * t), -1.02], hip1 + [-0.05 + 0.12 * np.sin(2.2 * t + 1), -0.98]]
        q = smooth(min(1.0, max(0.0, lost - 0.10) / 0.50))
        mix = lambda p0, p1: np.asarray(p0) * (1 - q) + np.asarray(p1) * q  # noqa: E731
        self.man.pose(mix(hip0, hip1), mix(neck0, neck1), [mix(i, j) for i, j in zip(feet0, feet1)], [mix(i, j) for i, j in zip(hands0, hands1)], 1, 0, 0.45, R)
        for m, p in zip(self.wet, A.sea(y, 15.8, 7, 1.5 * t)):
            m.points = p.points
        for i, m in enumerate(self.glint):
            f = (0.37 * t + 0.31 * i) % 1.0
            x = -6.2 + 1.55 * i + 0.5 * np.sin(i * 2.4)
            m.points = joined((x - 0.35 * f, y - 0.25 - 0.10 * (i % 4)), (x + 0.45 * f + 0.1, y - 0.25 - 0.10 * (i % 4) + 0.02))
            m.set_stroke(opacity=0.5 * np.sin(np.pi * f) * self.now("seen") if "seen" in self.at_first else 0.5 * np.sin(np.pi * f))


class Gust(StoryScene):
    def construct(self):
        # she sails out from under the cliffs; the wind is on its way while the name of the chapter stands
        over = 4.2 if not ZH else 5.2                                                 # the second of the line at which she is over
        self.mark("music:heel")
        self.mark("water:on")
        self.mark("rig:on")
        self.chapter("5", "Tegelviken", "泰格尔湾", shots.tegelviken, start=5.0 - 3.25 - over)
        # u1 [S12] dark patch of ripples from the gap; 0 to 11, back to 6, 12, back to 9; camera level
        with self.voiceover("A little more wind comes into the sails. <bookmark mark='a'/>She goes over hard to port, away from the wind. <bookmark mark='b'/>Once, perhaps twice, "
                            "she comes part of the way back.") as vo:
            until(self, vo, over - 2.5)
            self.mark("hit:gust")
            vo.wait_until("a")
            until(self, vo, over + 0.2)
            pace(self, 10.0, when(vo, "back", "回来") + 0.4 - vo.elapsed())
            vo.wait_until("b")
        pace(self, 14.5, 3.4)                                                          # and over again
        self.wait(1.5)

        # u2 [S16 S33] sheet slack at its post, men feeding rope out by hand
        rope = Sheet().go("seen", 1.0, 0.8, 0.5)
        self.hush(0.42)
        self.play(FadeIn(rope), run_time=0.8)
        with self.voiceover("The ropes that hold the corners of the sails are let go, to spill the wind. <bookmark mark='a'/>But the wind is too weak to pull them out. The men "
                            "have to push them.") as vo:
            name = T("the sheet", "帆脚索", 34, INK, bold=True).move_to([-3.35, 1.95, 0], aligned_edge=LEFT)
            lead = Line(name.get_left() + [-0.12, -0.10, 0], [-4.22, 0.45, 0], color=INK, stroke_width=2.5)
            until(self, vo, 0.7)
            self.play(FadeIn(name), Create(lead), run_time=0.5)
            go = when(vo, "let go,", "松开")
            until(self, vo, go - 0.35)
            rope.go("off", 1.0, 1.1).go("free", 1.0, 1.5, 0.45).go("wind", 0.12, 2.2, 1.2)
            self.wait(0.9)
            self.play(FadeOut(name), FadeOut(lead), run_time=0.5)
            vo.wait_until("a")
            rope.go("wind", 0.0, 1.2, 0.4)
            until(self, vo, when(vo, "The men", "船员") - 0.55)
            rope.go("work", 1.0, 0.7)
        self.wait(0.9)

        # u3 [S15 S19 B28] gun deck at 12 degrees; port guns; men hauling uphill; guns stay lashed
        self.film(shots.gun_deck, start=2.0, dissolve=0.8)
        self.sweep(run_time=0.6)
        self.mark("hit:timber")
        self.wait(0.4)
        gun = Haul()
        ton = T("more than 1 ton", "1吨多", 60 if not ZH else 72, AMBER, bold=True).move_to([0.75, 2.75, 0])
        with self.voiceover("Others are ordered to haul in the guns. Each of the big ones weighs more than a ton, and the deck is now a slope. <bookmark mark='a'/>They do not get "
                            "a single one in.") as vo:
            until(self, vo, when(vo, "to haul", "把炮往里拉") - 0.2)
            self.hush(0.30)
            self.play(FadeIn(gun), run_time=0.7)
            gun.go("pull", 0.45, 0.8)
            until(self, vo, when(vo, "more", "一吨多") - 0.1)
            self.play(FadeIn(ton, shift=UP * 0.12), run_time=0.45)
            slope = when(vo, "and the deck", "而甲板")
            until(self, vo, slope)
            gun.go("tilt", -13.0, when(vo, "slope.", "斜坡") + 0.5 - slope).go("slope", 1.0, 1.3, 0.3).go("pull", 1.0, 1.0, 0.8)
            vo.wait_until("a")
            until(self, vo, vo.duration - 0.5)
            gun.go("pull", 0.0, 0.7)
        self.wait(1.1)

        # u4 [S13 S17] from a small boat's height on her PORT side: one port touches, then its neighbours; water slides in, no splash
        under = 3.5 if not ZH else 4.8
        self.film(shots.ports_under, start=4.5 - 1.1 - under, dissolve=0.7, bright=1.15)
        self.sweep(run_time=0.6)
        self.wait(0.5)
        with self.voiceover("Then, off an islet called Beckholmen, the lower gunports go under, and the water pours in. Now nothing can bring her back. <bookmark mark='a'/>Erik "
                            "Jönsson is below again. It rises so fast that the ladder comes loose, and he has to drag himself up by a rail.") as vo:
            until(self, vo, under)
            self.mark("music:none")
            self.mark("rig:off")
            until(self, vo, when(vo, "pours", "灌了"))
            self.mark("rush:on")
            vo.wait_until("a")
            erik = Climb().go("seen", 1.0, 0.6)
            who = T("Erik Jönsson", "埃里克·延松", 32, INK, bold=True).move_to([-6.55, 3.3, 0], aligned_edge=LEFT)
            self.hush(0.10)
            self.play(FadeIn(erik), FadeIn(who), run_time=0.7)
            loose, drag = when(vo, "the ladder", "连梯子"), when(vo, "drag", "抓住")
            now = vo.elapsed()
            erik.go("on", 1.0, loose - now, 0.0, linear).go("water", -1.75, loose - now + 0.6, 0.0, linear)
            until(self, vo, loose)
            self.play(FadeOut(who), run_time=0.5)
            erik.go("lost", 1.0, 2.0, 0.0, linear).go("water", -0.45, vo.duration + 1.4 - loose, 0.1, linear)
            until(self, vo, drag - 0.1)
            erik.go("rail", 1.0, vo.duration + 1.0 - drag)
        self.wait(1.2)

        # u5 [S13] on her side, 20 to 70 degrees, then settles, sails on the water, flags trail; camera level
        self.mark("rush:off")
        self.film(shots.goes_down, start=0.6 if not ZH else -1.4, dissolve=1.2)          # (in Chinese the sails and flags are named two seconds later)
        self.sweep(run_time=0.8)
        self.wait(1.4)
        with self.voiceover("She went down slowly, the Council wrote to the king, <bookmark mark='a'/>with her sails up, and her flags, and all.") as vo:
            vo.wait_until("a")
            said = lines(("“with her sails up,", "“帆还张着，旗还挂着，"), ("and her flags, and all”", "船上的一切都沉了下去”"), size=42, buff=0.16)
            by = T("The Council to the king, 12 August 1628", "王国枢密院致国王，1628年8月12日", 24, "#DDE3EC")
            q = VGroup(said, by).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([6.55, 3.55, 0], aligned_edge=UR)
            veil = Rectangle(width=15.6, height=4.6, stroke_width=0).move_to([0, 4.3, 0], aligned_edge=UP)      # the top of the sky, darker, with no edge to it
            veil.set_sheen_direction(DOWN).set_fill(color=["#0A0E16"] * 4, opacity=[0.72, 0.66, 0.36, 0.0])
            self.play(FadeIn(veil), FadeIn(q), run_time=0.9)
        self.wait(1.8)
        self.sweep(run_time=0.7)
        self.wait(2.8)                                                                 # only water

        # u6 [S23 S24 S28 S27] two slanting mast tops, small boats
        self.film(shots.masts_left, start=1.0, dissolve=1.6)
        self.wait(1.2)
        rest = lines(("She lies 32 metres down.", "船沉在32米深处，"), ("Her mastheads stand above the water.", "桅顶还露在水面上。"), size=34, buff=0.14)
        rest = shade(rest.move_to([-6.45, -3.35, 0], aligned_edge=DL), 0.6, 0.6)
        self.play(FadeIn(rest), run_time=0.4)
        self.wait(2.4)
        self.play(FadeOut(rest), run_time=0.4)
        with self.voiceover("The shore is a hundred and twenty metres away. Small boats that had followed her out pick up the people they can reach. <bookmark mark='a'/>About "
                            "thirty people die, or perhaps as many as fifty. They are sailors, and wives and children who had wanted to come along.") as vo:
            way = ValueTracker(0.0)
            gauge = VGroup(*[Line([0, 0, 0], [1, 0, 0], color=c, stroke_width=w) for c, w in (("#0A0E16", 9), (INK, 4.5))] + [Line([0, 0, 0], [0, 1, 0], color=INK, stroke_width=4.5) for _ in range(2)])
            much = T("120 m", "120米", 54, INK, bold=True)

            def hold(m):
                a, b = (np.array([*p, 0.0]) for p in shots.to_shore(self.film_time()))
                b = a + (b - a) * max(way.get_value(), 1e-3)
                for line in m[:2]:
                    line.put_start_and_end_on(a, b)
                for line, p in zip(m[2:], (a, b)):
                    line.put_start_and_end_on(p + DOWN * 0.16, p + UP * 0.16)
            hold(gauge)
            gauge.add_updater(hold)
            until(self, vo, 0.35)
            self.add(gauge)
            self.play(way.animate.set_value(1.0), run_time=1.3)
            a, b = shots.to_shore(self.film_time())
            much.move_to([(a[0] + b[0]) / 2, min(a[1], b[1]) - 0.62, 0])
            self.play(FadeIn(much), run_time=0.4)
            until(self, vo, when(vo, "pick up", "把够得着"))
            gauge.clear_updaters()
            self.play(FadeOut(gauge), FadeOut(much), run_time=0.6)
            vo.wait_until("a")
            self.hush(0.20)
            dead = VGroup(T("About thirty people.", "大约三十人。", 66, INK), T("Perhaps as many as fifty.", "也许多达五十人。", 66, INK)).arrange(DOWN, buff=0.5).move_to([0, 0.25, 0])
            self.play(FadeIn(dead[0]), run_time=0.9)
            until(self, vo, when(vo, "perhaps", "也许"))
            self.play(FadeIn(dead[1]), run_time=0.9)
            until(self, vo, when(vo, "They are", "有水手") - 0.2)                      # and back to the water, a little darker than it was
            f = self._film
            f.now[2], f.goal, f.soft_goal = 1.0, 0.75, 0.0
            self.play(FadeOut(dead), run_time=0.8)
        self.wait(1.2)
        self.mark("water:off")
        self.mark("hit:bell")
        self.wait(3.0)                                                                 # the bell, over the mastheads and the boats
        self.film(None, dissolve=1.4)
        self.wait(1.7)

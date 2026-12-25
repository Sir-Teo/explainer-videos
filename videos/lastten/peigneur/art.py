"""The film's drawings: the ground under the lake in section, to scale, and the things people had in front of them."""

from __future__ import annotations

import numpy as np
from manim import DOWN, LEFT, PI, RIGHT, UP, Arc, Circle, Dot, Line, Polygon, Rectangle, VGroup, VMobject, always_redraw, interpolate_color, ManimColor

from explainer.lastten import draw as D
from explainer.lastten.kit import AMBER, BLUE, EDGE, FAINT, INK, PANEL, RED, SOFT, T
from . import compute as C

SALT, SALT_D, EARTH, EARTH_2, ROOM, WATER, MUD, IRON = "#C9CDD3", "#A9AFB8", "#4A3A2C", "#594634", "#14171E", "#3E86B8", "#8A6136", "#7F8894"
TOP, U = 2.85, 0.0127                # where the lake's surface is drawn, and how much of the frame a metre takes
SHAFT_X = 4.75
WELL_X = SHAFT_X - C.metres(C.SHAFT_TO_HOLE) * U


def bent(*points, **kw) -> VMobject:
    """A line through points, with corners."""
    m = VMobject(**kw)
    m.set_points_as_corners([np.array([*q[:2], 0.0]) for q in points])
    return m


def depth(ft: float) -> float:
    """How far down the frame a depth in feet lies."""
    return TOP - C.metres(ft) * U


def level(ft: float, left: float, right: float = SHAFT_X, high: float = 0.17, seed: int = 0) -> VGroup:
    """One level of the mine: a dark gallery with pillars of salt standing in it.  Its floor lies at ``ft``."""
    y, rng = depth(ft), np.random.default_rng(seed + int(ft))
    g = VGroup(Rectangle(width=right - left, height=high, fill_color=ROOM, fill_opacity=1, stroke_width=0).move_to([(left + right) / 2, y + high / 2, 0]))
    x = left + 0.36
    while x < right - 0.45:
        w = 0.15 + 0.05 * rng.random()
        g.add(Rectangle(width=w, height=high, fill_color=SALT_D, fill_opacity=1, stroke_width=0).move_to([x, y + high / 2, 0]))
        x += 0.50
    g.left_x, g.y, g.high = left, y, high
    return g


def section(rig: bool = True) -> VGroup:
    """The lake, the ground, the dome of salt and the mine in it, 1:1 in both directions from the well to the shaft."""
    g = VGroup()
    earth = Polygon([-7.6, TOP - 0.04, 0], [1.2, TOP - 0.04, 0], [2.2, TOP + 0.08, 0], [4.6, TOP + 0.20, 0], [7.6, TOP + 0.10, 0], [7.6, -4.4, 0], [-7.6, -4.4, 0], fill_color=EARTH, fill_opacity=1, stroke_width=0)
    beds = VGroup()
    for q, y in enumerate((2.35, 1.75, 1.05, 0.30, -0.55, -1.45, -2.4, -3.3)):                      # the beds bend up where the salt has pushed through
        up = lambda x, y=y: y + 0.55 * np.exp(-((x + 4.4) / 1.5) ** 2) * (1 if y < 1.0 else 0.75 if y < 1.9 else 0.1)
        xs = np.linspace(-7.6, -3.3, 24)
        beds.add(bent(*[[x, up(x) if x < -4.4 else up(-4.4) + (0.6 if y < 1.0 else 0.35 if y < 1.9 else 0.12) * (x + 4.4)] for x in xs], stroke_color="#6B543D" if q % 2 else "#3B2E23", stroke_width=5 + 2 * (q % 3), stroke_opacity=0.7))
    dome = D.smooth_path([(-3.95, -4.6), (-3.80, -3.2), (-3.62, -2.0), (-3.40, -0.8), (-3.05, 0.3), (-2.35, 1.35), (-1.1, 2.0), (0.8, 2.28), (3.2, 2.42), (5.4, 2.30), (7.8, 1.9)])
    dome.add_line_to(np.array([7.8, -4.6, 0], float)).add_line_to(np.array([-3.95, -4.6, 0], float)).set_fill(SALT, 1).set_stroke("#E4E7EB", 3)
    bands = VGroup()
    for x in np.linspace(-2.6, 7.2, 13):
        bands.add(D.smooth_path([(x + 0.13 * np.sin(1.1 * y + 2.3 * x) + 0.04 * (y + 4.5), y) for y in np.linspace(-4.5, 1.75 if x > 0 else 1.15 if x > -1.3 else 0.2 if x > -2.2 else -0.6, 9)]).set_stroke("#8E96A1", 5, 0.33).set_fill(opacity=0))
    lake = Rectangle(width=8.9, height=C.metres(8) * U + 0.012, fill_color=WATER, fill_opacity=1, stroke_width=0).move_to([-7.6, TOP, 0], aligned_edge=UP + LEFT)
    shaft = Rectangle(width=0.12, height=TOP + 0.2 - depth(1500), fill_color=ROOM, fill_opacity=1, stroke_width=0).move_to([SHAFT_X, TOP + 0.2, 0], aligned_edge=UP)
    head = VGroup(Line([-0.16, 0, 0], [-0.05, 0.62, 0]), Line([0.16, 0, 0], [0.05, 0.62, 0]), Line([-0.11, 0.3, 0], [0.11, 0.3, 0]), Line([-0.62, 0, 0], [0, 0.56, 0]), Circle(0.09).move_to([0, 0.66, 0])).set_stroke(INK, 3).set_fill(opacity=0)
    head.move_to([SHAFT_X - 0.15, TOP + 0.2, 0], aligned_edge=DOWN)
    levels = VGroup(level(1000, 0.9), level(1300, WELL_X + 0.55), level(1500, -2.1, high=0.29))
    g.add(earth, beds, dome, bands, lake, levels, shaft, head)
    g.earth, g.dome, g.lake, g.levels, g.shaft, g.head = earth, VGroup(dome, bands), lake, levels, shaft, head
    if rig:
        g.rig = tower().move_to([WELL_X, TOP + 0.02, 0], aligned_edge=DOWN)
        g.add(g.rig)
    return g


def tower(h: float = 0.62) -> VGroup:
    """The rig, at the section's scale: about 45 metres."""
    g = VGroup(Line([-0.13, 0.06, 0], [-0.03, h, 0]), Line([0.13, 0.06, 0], [0.03, h, 0]), *[Line([-0.13 + 0.10 * a, 0.06 + (h - 0.06) * a, 0], [0.13 - 0.10 * (a + 0.2), 0.06 + (h - 0.06) * (a + 0.2), 0]) for a in (0, 0.2, 0.4, 0.6, 0.8)],
               Line([-0.30, 0.05, 0], [0.30, 0.05, 0])).set_stroke("#F0776F", 3)
    return g


def pipe(to_ft: float, x: float = WELL_X, color: str = AMBER) -> VGroup:
    return VGroup(Line([x, TOP, 0], [x, depth(to_ft), 0], color=color, stroke_width=6), Dot([x, depth(to_ft), 0], 0.07, color=color))


def feet(ft: float, x: float, zh: str, color=INK, size: float = 30) -> VGroup:
    """A depth's name beside its level."""
    return T(f"{ft:,} ft", zh, size, color, bold=True).move_to([x, depth(ft) + 0.10, 0])


# ----------------------------------------------------------------------------------------------------------- the weight indicator
class Gauge(VGroup):
    """The big dial that shows what hangs from the hook, 0 to 500 thousand pounds."""

    def __init__(self, r: float = 2.35):
        super().__init__()
        self.r, self.value, self.goal = r, 78.0, 78.0
        self.t = 0.0
        self.add(Circle(r + 0.22, fill_color="#2A2F39", fill_opacity=1, stroke_color="#5B6472", stroke_width=6), Circle(r, fill_color="#E9E5D8", fill_opacity=1, stroke_width=0))
        for v in range(0, 501, 10):
            a = self.angle(v)
            big = v % 100 == 0
            p = np.array([np.cos(a), np.sin(a), 0])
            self.add(Line(p * (r - 0.12), p * (r - (0.42 if big else 0.27 if v % 50 == 0 else 0.20)), color="#23262D", stroke_width=5 if big else 2.5))
            if big:
                self.add(T(str(v), None, 28, "#23262D", bold=True).move_to(p * (r - 0.80)))
        self.red = Arc(radius=r - 0.10, start_angle=self.angle(400), angle=self.angle(500) - self.angle(400), color=RED, stroke_width=9)
        self.add(self.red, T("thousand pounds", "千磅", 20, "#4A4F5A").move_to([0, -0.36 * r, 0]))
        self.needle = Polygon([-0.055, -0.45, 0], [0.055, -0.45, 0], [0.012, r - 0.30, 0], [-0.012, r - 0.30, 0], fill_color="#B4231C", fill_opacity=1, stroke_width=0)
        self.hub = Circle(0.17, fill_color="#23262D", fill_opacity=1, stroke_width=0)
        self.rest = self.needle.copy()
        self.add(self.needle, self.hub)
        self.add_updater(lambda m, dt: m.move(dt))

    def angle(self, v: float) -> float:
        return (225 - 270 * v / 500) * PI / 180

    def move(self, dt: float):
        self.t += dt
        self.value += (self.goal - self.value) * min(1.0, 2.6 * dt)
        shown = self.value + (0.010 * self.value + 1.0) * np.sin(23 * self.t) * np.sin(3.1 * self.t)
        c = self.hub.get_center()
        k = self.hub.width / 0.34
        self.needle.set_points(self.rest.get_points() * k)
        self.needle.rotate(self.angle(shown) - PI / 2, about_point=np.zeros(3)).shift(c)


# --------------------------------------------------------------------------------------------------------- how the mud goes round
class Mud(VGroup):
    """The hole in close-up: the pipe, the mud going down inside it and up round it.  ``back`` 1: it returns; 0: it is lost at the bottom."""

    def __init__(self):
        super().__init__()
        self.back, self.t, self.lost = 1.0, 0.0, 0.0
        self.add(Rectangle(width=6.4, height=6.6, fill_color=EARTH, fill_opacity=1, stroke_width=0))
        rng = np.random.default_rng(2)
        for _ in range(60):
            x = rng.uniform(1.15, 3.05) * rng.choice([-1, 1])
            self.add(Dot([x, rng.uniform(-3.2, 3.2), 0], rng.uniform(0.02, 0.06), color="#6B543D" if rng.random() < 0.5 else "#3B2E23"))
        self.hole = Rectangle(width=1.9, height=5.9, fill_color="#1B1510", fill_opacity=1, stroke_width=0).move_to([0, 0.35, 0])
        self.pipe = VGroup(*[Rectangle(width=0.13, height=5.35, fill_color=IRON, fill_opacity=1, stroke_width=0).move_to([s * 0.40, 0.63, 0]) for s in (-1, 1)])
        bit = VGroup(Polygon([-0.55, -2.02, 0], [0.55, -2.02, 0], [0.85, -2.45, 0], [0.45, -2.60, 0], [-0.45, -2.60, 0], [-0.85, -2.45, 0], fill_color="#9AA3AF", fill_opacity=1, stroke_width=0),
                     *[Circle(0.21, fill_color="#5F6875", fill_opacity=1, stroke_color="#2B3038", stroke_width=3).move_to([x, -2.46, 0]) for x in (-0.5, 0, 0.5)])
        self.add(self.hole)
        self.dots = VGroup(*[Dot(radius=0.075, color=MUD) for _ in range(64)])
        self.phase = rng.random(64)
        self.jit = rng.uniform(-1, 1, 64)
        self.add(self.dots, self.pipe, bit)
        self.add_updater(lambda m, dt: m.run(dt))
        self.run(0)

    def run(self, dt: float):
        self.t += dt
        o = self.hole.get_center() - [0, 0.35, 0]
        for k, d in enumerate(self.dots):
            u = (self.phase[k] + 0.16 * self.t) % 1.0
            if u < 0.42:                                                      # down the pipe
                p, a = [0.20 * self.jit[k], 3.25 - 5.3 * u / 0.42, 0], 1.0
            elif u < 0.52:                                                    # out through the bit
                v = (u - 0.42) / 0.10
                s = 1 if self.jit[k] > 0 else -1
                p, a = [s * (0.15 + 0.53 * v), -2.05 - 0.55 * np.sin(PI * v), 0], 1.0
            else:
                v = (u - 0.52) / 0.48
                s = 1 if self.jit[k] > 0 else -1
                if self.back > 0.5 or v * 5.5 < 5.5 - self.lost:
                    p, a = [s * (0.68 + 0.12 * self.jit[k]), -2.3 + 5.5 * v, 0], 1.0
                else:                                                         # away through the ground
                    p, a = [s * (0.75 + 2.1 * v), -2.45 - 0.35 * v, 0], max(0.0, 1 - 1.3 * v)
            d.move_to(o + p).set_opacity(a)

    def lose(self):
        self.back = 0.0
        self.add_updater(lambda m, dt: setattr(m, "lost", min(5.5, m.lost + 2.2 * dt)))


# ------------------------------------------------------------------------------------------------------------- people as marks
def head(color=INK, s: float = 0.20) -> VGroup:
    """A miner as a mark: a head under a helmet, and shoulders."""
    return VGroup(Circle(0.62 * s, fill_color=color, fill_opacity=1, stroke_width=0), Arc(radius=0.80 * s, start_angle=0, angle=PI, color=AMBER, stroke_width=0, fill_color=AMBER, fill_opacity=1).shift(UP * 0.14 * s),
                  D.smooth_path([(-1.05 * s, -2.0 * s), (-0.9 * s, -1.0 * s), (0, -0.72 * s), (0.9 * s, -1.0 * s), (1.05 * s, -2.0 * s)], closed=False).set_fill(color, 1).set_stroke(width=0))


def crowd(n: int, cols: int = 17, dx: float = 0.62, dy: float = 0.82, s: float = 0.22) -> VGroup:
    return VGroup(*[head(INK if k < C.MINERS else "#9CC7E6", s).move_to([(k % cols - (cols - 1) / 2) * dx, -(k // cols) * dy, 0]) for k in range(n)])


def plan(w: float = 7.4) -> VGroup:
    """The thirteen-hundred-foot level from above: rooms and pillars, a corner of it dug out last (schematic)."""
    g, rng = VGroup(), np.random.default_rng(13)
    rows, cols, s = 8, 12, w / 12
    inside = lambda i, j: not ((i < 2 and j > 4) or (i > 9 and j < 2) or (i < 1 and j < 1))
    cells = [(i, j) for i in range(cols) for j in range(rows) if inside(i, j)]
    for i, j in cells:
        g.add(Rectangle(width=s * 1.04, height=s * 1.04, fill_color="#20262F", fill_opacity=1, stroke_width=0).move_to([(i - 5.5) * s, (j - 3.5) * s, 0]))
    g.pillars = VGroup(*[Rectangle(width=0.46 * s, height=0.46 * s, fill_color=SALT_D, fill_opacity=1, stroke_width=0).move_to([(i - 5.5) * s + 0.02 * rng.normal(), (j - 3.5) * s, 0]) for i, j in cells])
    g.add(g.pillars)
    g.x_at = np.array([(1 - 5.5 + 0.48) * s, (1 - 3.5 + 0.45) * s, 0])
    g.shaft_at = np.array([(9 - 5.5 + 0.5) * s, (5 - 3.5 + 0.5) * s, 0])
    return g


def cross(size: float = 0.30, color: str = RED, w: float = 11) -> VGroup:
    return VGroup(Line([-size, -size, 0], [size, size, 0], color=color, stroke_width=w), Line([-size, size, 0], [size, -size, 0], color=color, stroke_width=w))


def corner(kind: str, w: float = 3.7, h: float = 3.5) -> VGroup:
    """One way it may have gone, at the edge of the mine: ``roof`` (it gives way by itself), ``drill`` (the bit comes through) or ``both``."""
    g = VGroup(Rectangle(width=w, height=h, fill_color=EARTH, fill_opacity=1, stroke_color=EDGE, stroke_width=3))
    salt = Polygon([-0.95, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [-1.45, -h / 2, 0], fill_color=SALT, fill_opacity=1, stroke_width=0)
    room = Rectangle(width=2.35, height=0.95, fill_color=ROOM, fill_opacity=1, stroke_width=0).move_to([w / 2, -0.75, 0], aligned_edge=RIGHT)
    g.add(salt, room, Rectangle(width=0.42, height=0.95, fill_color=SALT_D, fill_opacity=1, stroke_width=0).move_to([1.05, -0.75, 0]))
    g.act = VGroup()
    if kind in ("roof", "both"):
        for a in ((-0.35, -0.28, -0.6, 0.5, -0.42, 1.0), (0.25, -0.28, 0.15, 0.35, 0.38, 0.8), (-0.1, -0.28, -0.05, 0.6, -0.2, 1.25)):
            g.act.add(bent(a[0:2], a[2:4], a[4:6], stroke_color=RED, stroke_width=6))
        rng = np.random.default_rng(3)
        g.act.add(*[Polygon(*[[x + 0.13 * np.cos(q + r), -1.08 + 0.10 * np.sin(q + r) + y, 0] for q in (0, 1.4, 2.9, 4.4)], fill_color=SALT, fill_opacity=1, stroke_color="#6F7783", stroke_width=2)
                    for x, y, r in zip(np.linspace(-0.35, 0.6, 6), rng.uniform(-0.05, 0.2, 6), rng.uniform(0, 6, 6))])
    if kind in ("drill", "both"):
        x, low = (-0.22, -0.55) if kind == "drill" else (-0.88, -0.30)
        g.act.add(Line([x, h / 2, 0], [x, low, 0], color=AMBER, stroke_width=9), Polygon([x - 0.14, low, 0], [x + 0.14, low, 0], [x, low - 0.2, 0], fill_color=AMBER, fill_opacity=1, stroke_width=0))
    g.add(g.act)
    return g

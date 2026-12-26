"""The film's drawings: the tank in elevation, to scale, the ring cut from its wall, a joint of its plates, the sheet the city was shown, and small pictures."""

from __future__ import annotations

import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, UP, AnnularSector, Arc, Arrow, Circle, Dot, Ellipse, Line, Polygon, Rectangle, VGroup, ValueTracker, always_redraw)

from explainer.lastten import draw as D
from explainer.lastten.kit import AMBER, FAINT, INK, RED, T, lines

from . import compute as C

STEEL, STEEL_D, SYRUP, SYRUP_L, WATER, RIVET, IRON = "#8E99A6", "#5E6873", "#5A2A10", "#8A4A1E", "#4E9BCB", "#C5CCD4", "#3A424D"


def little(h: float, color: str = INK) -> VGroup:
    """A man ``h`` high, for the size of things."""
    k = h / 1.8
    return VGroup(Circle(0.13, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, 1.66, 0]), Rectangle(width=0.44, height=0.72, fill_color=color, fill_opacity=1, stroke_width=0).move_to([0, 1.12, 0]),
                  *[Rectangle(width=0.17, height=0.80, fill_color=color, fill_opacity=1, stroke_width=0).move_to([x, 0.40, 0]) for x in (-0.12, 0.12)]).scale(k, about_point=[0, 0, 0])


class Tank(VGroup):
    """The tank from the side, cut open: 90 feet by 50, all to one scale.  ``deep`` (feet) is how full it stands and may be moved."""

    def __init__(self, wide: float = 9.0, fill: str = SYRUP, at=(0, -2.6)):
        super().__init__()
        self.u = u = wide / C.ACROSS
        x, y = at
        self.base = np.array([x, y, 0.0])
        self.deep = ValueTracker(0.0)
        h = 50 * u
        self.ground = Line([x - wide / 2 - 1.2, y, 0], [x + wide / 2 + 1.2, y, 0], color=FAINT, stroke_width=4)
        self.walls = VGroup(*[Rectangle(width=0.07, height=h, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([x + s * wide / 2, y + h / 2, 0]) for s in (-1, 1)], Line([x - wide / 2, y, 0], [x + wide / 2, y, 0], color=STEEL, stroke_width=6))
        self.roof = Polygon([x - wide / 2 - 0.05, y + h, 0], [x, y + h + 5 * u, 0], [x + wide / 2 + 0.05, y + h, 0], fill_color=STEEL_D, fill_opacity=1, stroke_width=0)
        self.joints = VGroup(*[Line([x + s * wide / 2 - 0.10, y + h * k / 7, 0], [x + s * wide / 2 + 0.10, y + h * k / 7, 0], color=RIVET, stroke_width=3) for s in (-1, 1) for k in range(1, 7)])
        self.inside = always_redraw(lambda: Rectangle(width=wide - 0.08, height=max(0.004, self.deep.get_value() * u), fill_color=fill, fill_opacity=1, stroke_width=0).move_to([x, y, 0], aligned_edge=DOWN))
        self.man = little(5.8 * u, "#D9DEE6").move_to([x + wide / 2 + 0.55, y, 0], aligned_edge=DOWN)
        self.add(self.ground, self.inside, self.walls, self.joints, self.roof, self.man)

    def y(self, feet: float) -> float:
        return self.base[1] + feet * self.u


class Ring(VGroup):
    """The lowest foot of the wall from above, and what pushes on it.  ``part`` opens it in two halves."""

    def __init__(self, r: float = 1.75):
        super().__init__()
        self.r = r
        self.syrup = Circle(r - 0.07, fill_color=SYRUP, fill_opacity=1, stroke_width=0)
        self.halves = VGroup(*[AnnularSector(inner_radius=r - 0.075, outer_radius=r + 0.075, angle=PI, start_angle=a, fill_color=STEEL, fill_opacity=1, stroke_width=0) for a in (PI / 2, -PI / 2)])
        self.push = VGroup(*[Arrow([0.45 * r * np.cos(a), 0.45 * r * np.sin(a), 0], [0.90 * r * np.cos(a), 0.90 * r * np.sin(a), 0], buff=0, color=AMBER, stroke_width=5, max_tip_length_to_length_ratio=0.32) for a in np.arange(12) * PI / 6 + PI / 12])
        self.add(self.syrup, self.halves, self.push)

    def pulls(self, k: float = 1.0) -> VGroup:
        """The four arrows that hold the halves together, or do not."""
        c = self.syrup.get_center()
        return VGroup(*[Arrow(c + [s * 0.10, q * self.r, 0], c + [s * (0.10 + 1.15 * k), q * self.r, 0], buff=0, color=RED, stroke_width=8, max_tip_length_to_length_ratio=0.25) for s in (-1, 1) for q in (-1, 1)])


def joint(w: float = 6.2, h: float = 3.4) -> VGroup:
    """Two plates lapped, seen from the front, eleven rivets to the foot of height in two rows; and the same edge on (schematic)."""
    a = Rectangle(width=w * 0.56, height=h, fill_color=STEEL_D, fill_opacity=1, stroke_color="#46505B", stroke_width=2).move_to([-w * 0.22, 0, 0])
    b = Rectangle(width=w * 0.56, height=h, fill_color=STEEL, fill_opacity=1, stroke_color="#46505B", stroke_width=2).move_to([w * 0.22, 0, 0])
    rows = VGroup()
    for q in range(11):
        x = (-0.055 if q % 2 else 0.055) * w * 0.62
        rows.add(VGroup(Circle(0.125, fill_color=RIVET, fill_opacity=1, stroke_color="#59636F", stroke_width=2), Arc(0.08, PI * 0.3, PI * 0.5, color="#FFFFFF", stroke_width=2)).move_to([x, h / 2 - h * (q + 0.5) / 11, 0]))
    g = VGroup(a, b, rows)
    g.left, g.right_, g.rivets = a, b, rows
    return g


def edge_on(w: float = 5.6) -> VGroup:
    t = 0.30
    a = Rectangle(width=w * 0.56, height=t, fill_color=STEEL_D, fill_opacity=1, stroke_width=0).move_to([-w * 0.22, -t / 2, 0])
    b = Rectangle(width=w * 0.56, height=t, fill_color=STEEL, fill_opacity=1, stroke_width=0).move_to([w * 0.22, t / 2, 0])
    r = VGroup(Rectangle(width=0.26, height=2 * t, fill_color=RIVET, fill_opacity=1, stroke_width=0), *[AnnularSector(inner_radius=0, outer_radius=0.23, angle=PI, start_angle=0 if s > 0 else PI, fill_color=RIVET, fill_opacity=1, stroke_width=0).move_to([0, s * t, 0], aligned_edge=DOWN if s > 0 else UP) for s in (-1, 1)])
    g = VGroup(a, b, r)
    g.halves = (a, b)
    return g


def sheet(w: float = 8.6, h: float = 5.6) -> VGroup:
    """The drawing that was filed: the tank, its foundation, and room for a stamp."""
    page = VGroup(Rectangle(width=w, height=h, fill_color="#000000", fill_opacity=0.45, stroke_width=0).shift([0.1, -0.1, 0]), Rectangle(width=w, height=h, fill_color="#E9E2CF", fill_opacity=1, stroke_width=0),
                  Rectangle(width=w - 0.35, height=h - 0.35, stroke_color="#7A7563", stroke_width=2, fill_opacity=0))
    ink = "#2B3A55"
    y = -0.95
    tank = VGroup(Rectangle(width=4.5, height=2.5, stroke_color=ink, stroke_width=4, fill_color="#D8D6CC", fill_opacity=1).move_to([-1.35, y + 1.25, 0]), *[Line([-3.6, y + 2.5 * k / 7, 0], [0.9, y + 2.5 * k / 7, 0], color=ink, stroke_width=1.6) for k in range(1, 7)],
                  Polygon([-3.65, y + 2.5, 0], [-1.35, y + 2.75, 0], [0.95, y + 2.5, 0], stroke_color=ink, stroke_width=3, fill_color="#D8D6CC", fill_opacity=1))
    rng = np.random.default_rng(3)
    for k in range(7):
        for x in np.arange(-3.6 + (0.4 if k % 2 else 0.8), 0.8, 0.8):
            tank.add(Line([x, y + 2.5 * k / 7, 0], [x, y + 2.5 * (k + 1) / 7, 0], color=ink, stroke_width=1.2))
    found = VGroup(Rectangle(width=5.0, height=0.34, stroke_color=ink, stroke_width=3, fill_color="#BDB8A6", fill_opacity=1).move_to([-1.35, y - 0.17, 0]))
    for x in np.arange(-3.6, 1.0, 0.36):
        found.add(Line([x, y - 0.34, 0], [x, y - 1.05, 0], color=ink, stroke_width=4))
        found.add(Dot([x + 0.15, y - 0.17 + rng.uniform(-0.09, 0.09), 0], 0.018, color=ink))
    notes = VGroup(*[Line([1.75, 1.9 - 0.26 * k, 0], [1.75 + v, 1.9 - 0.26 * k, 0], color="#8B8775", stroke_width=4) for k, v in enumerate((1.7, 1.9, 1.3, 1.8, 1.5))])
    g = VGroup(page, tank, found, notes)
    g.tank, g.found = tank, found
    return g


def stamp(w: float = 2.5) -> VGroup:
    """An engineer's stamp, with nobody's name on it."""
    c = "#B0392B"
    r = w / 2
    ring = VGroup(Circle(r, stroke_color=c, stroke_width=7, fill_opacity=0), Circle(r * 0.72, stroke_color=c, stroke_width=3, fill_opacity=0))
    word = lines(("CIVIL", "土木"), ("ENGINEER", "工程师"), size=26 * w / 2.5, color=c, bold=True, buff=0.08, align=np.zeros(3)).move_to([0, 0, 0])
    if word.width > r * 1.22:
        word.scale_to_fit_width(r * 1.22)
    ticks = VGroup(*[Line([r * 0.79 * np.cos(a), r * 0.79 * np.sin(a), 0], [r * 0.93 * np.cos(a), r * 0.93 * np.sin(a), 0], color=c, stroke_width=3) for a in np.arange(30) * 2 * PI / 30])
    return VGroup(ring, word, ticks).rotate(0.16).set_opacity(0.92)


def cask(h: float = 2.0) -> VGroup:
    body = D.smooth_path([(-0.62, 1), (-0.80, 0.4), (-0.84, 0), (-0.80, -0.4), (-0.62, -1)])
    for x, y in ((0.62, -1),):
        body.add_line_to(np.array([x, y, 0.0]))
    body.append_points(D.smooth_path([(0.62, -1), (0.80, -0.4), (0.84, 0), (0.80, 0.4), (0.62, 1)]).points)
    body.add_line_to(np.array([-0.62, 1, 0.0])).set_fill("#8A5A33", 1).set_stroke("#4E3018", 3)
    staves = VGroup(*[Line([x * 0.78, 0.97, 0], [x * 0.78, -0.97, 0], color="#6A4325", stroke_width=2.5) for x in (-0.5, -0.17, 0.17, 0.5)])
    hoops = VGroup(*[Rectangle(width=v, height=0.11, fill_color="#3C4048", fill_opacity=1, stroke_width=0).move_to([0, y, 0]) for y, v in ((0.72, 1.42), (0.30, 1.64), (-0.30, 1.64), (-0.72, 1.42))])
    run = VGroup(Rectangle(width=0.13, height=0.75, fill_color=SYRUP_L, fill_opacity=1, stroke_width=0).move_to([0.33, -0.02, 0]), Circle(0.10, fill_color=SYRUP_L, fill_opacity=1, stroke_width=0).move_to([0.33, -0.42, 0]))
    return VGroup(body, staves, hoops, run).scale(h / 2)


def still(h: float = 2.0) -> VGroup:
    """A copper still."""
    c, d = "#B8703C", "#8A4F27"
    pot = Ellipse(width=1.5, height=1.25, fill_color=c, fill_opacity=1, stroke_color=d, stroke_width=3).move_to([-0.35, -0.30, 0])
    neck = Polygon([-0.60, 0.20, 0], [-0.10, 0.20, 0], [-0.24, 0.80, 0], [-0.46, 0.80, 0], fill_color=c, fill_opacity=1, stroke_color=d, stroke_width=3)
    arm = D.smooth_path([(-0.35, 0.82), (0.05, 0.98), (0.62, 0.55), (0.86, -0.1)]).set_fill(opacity=0).set_stroke(c, 11)
    tub = Rectangle(width=0.62, height=0.85, fill_color="#6E7A87", fill_opacity=1, stroke_color="#48525E", stroke_width=3).move_to([0.86, -0.55, 0])
    fire = VGroup(*[Polygon([x - 0.13, -1.0, 0], [x + 0.13, -1.0, 0], [x, -0.72 + 0.05 * (k % 2), 0], fill_color=AMBER, fill_opacity=1, stroke_width=0) for k, x in enumerate((-0.72, -0.47, -0.22, 0.03))])
    return VGroup(fire, arm, pot, neck, tub).scale(h / 2)


def shell(h: float = 2.0) -> VGroup:
    case = Rectangle(width=0.62, height=1.05, fill_color="#B98A3E", fill_opacity=1, stroke_width=0).move_to([0, -0.42, 0])
    head = D.smooth_path([(-0.31, 0.1), (-0.27, 0.5), (0, 1.0), (0.27, 0.5), (0.31, 0.1)])
    head.add_line_to(np.array([-0.31, 0.1, 0.0])).set_fill("#626C78", 1).set_stroke(width=0)
    band = VGroup(Rectangle(width=0.66, height=0.08, fill_color="#8C6225", fill_opacity=1, stroke_width=0).move_to([0, 0.10, 0]), Rectangle(width=0.70, height=0.10, fill_color="#8C6225", fill_opacity=1, stroke_width=0).move_to([0, -0.95, 0]))
    one = VGroup(case, head, band)
    return VGroup(*[one.copy().shift(RIGHT * 0.78 * k) for k in (-1, 0, 1)]).scale(h / 2)


def bomb(h: float = 2.2) -> VGroup:
    """What the company said was in the tank."""
    ball = Circle(0.72, fill_color="#20262F", fill_opacity=1, stroke_color="#5C6878", stroke_width=4).move_to([0, -0.25, 0])
    cap = Rectangle(width=0.36, height=0.22, fill_color="#5C6878", fill_opacity=1, stroke_width=0).move_to([0, 0.52, 0])
    fuse = D.smooth_path([(0, 0.62), (0.08, 0.86), (0.34, 0.92), (0.52, 1.10)]).set_fill(opacity=0).set_stroke("#B99B6B", 6)
    shine = Arc(0.5, PI * 0.62, PI * 0.28, color="#9FB0C4", stroke_width=6).shift([0, -0.25, 0])
    return VGroup(ball, cap, fuse, shine).scale(h / 2)


def cross(s: float = 0.5, color: str = RED) -> VGroup:
    return VGroup(Line([-s, s, 0], [s, -s, 0], color=color, stroke_width=12), Line([s, s, 0], [-s, -s, 0], color=color, stroke_width=12))


NAMES = ("Patrick Breen", "William Brogan", "John Callahan", "Bridget Clougherty", "Stephen Clougherty", "Maria Di Stasio", "William Duffy", "Peter Francis", "Flaminio Gallerani", "Pasquale Iantosca", "James Kenneally",
         "Eric Laird", "George Layhe", "James Lennon", "Ralph Martin", "James McMullen", "Cesare Nicolo", "Thomas Noonan", "John Seiberlich", "Peter Shaughnessy", "Michael Sinnott")


def names(size: float = 31) -> VGroup:
    """The twenty-one, in three columns."""
    cols = VGroup(*[lines(*[(n, n) for n in NAMES[k: k + 7]], size=size, buff=0.34) for k in (0, 7, 14)])
    return cols.arrange(RIGHT, buff=0.95, aligned_edge=UP)


__all__ = [n for n in globals() if not n.startswith("_")]

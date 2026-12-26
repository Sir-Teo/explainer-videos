"""The film's drawings: the tower in elevation, to scale, with its frame; the same from above; the sum for the bolts; two joints; and small pictures."""

from __future__ import annotations

import numpy as np
from manim import (DOWN, LEFT, PI, RIGHT, UP, Arc, Arrow, Circle, DashedLine, Dot, Ellipse, Line, Polygon, Rectangle, RoundedRectangle, VGroup, ValueTracker, always_redraw)

from explainer.lastten import draw as D
from explainer.lastten.kit import AMBER, BLUE, FAINT, INK, RED, SOFT, T, lines

SILVER, GLASS, STEEL, STEEL_D, STONE, BRACE = "#AEB6C1", "#1C2632", "#8E99A6", "#4C5663", "#B7A888", "#E2703A"
FT = 915.0


def _fill(m, c, o=1.0):
    return m.set_fill(c, o).set_stroke(width=0)


class Tower(VGroup):
    """The tower from the front: 915 feet by 157, its legs in the middle of the sides.  ``skin`` covers ``frame``: six tiers of braces."""

    def __init__(self, high: float = 6.6, at=(0.0, -3.4), corner_legs: bool = False):
        super().__init__()
        self.u = u = high / FT
        x, y = at
        P = lambda a, b: np.array([x + a * u, y + b * u, 0.0])
        self.P, w, foot, top, eave = P, 78.5, 114.0, 915.0, 770.0
        self.ground = Line(P(-240, 0), P(240, 0), color=FAINT, stroke_width=4)
        legs = [(-w + 12, 12), (w - 12, 12)] if corner_legs else [(0, 12)]
        self.legs = VGroup(*[_fill(Polygon(P(a - b, 0), P(a + b, 0), P(a + b, foot), P(a - b, foot)), SILVER) for a, b in legs])
        self.core = _fill(Polygon(P(-30, 0), P(30, 0), P(30, foot), P(-30, foot)), "#39424E")
        body = _fill(Polygon(P(-w, foot), P(w, foot), P(w, top), P(-w, top)), GLASS)
        n = 50
        bands = VGroup(*[_fill(Polygon(P(-w, z), P(w, z), P(w, z + 7), P(-w, z + 7)), SILVER) for z in np.linspace(foot, eave - 7, n)])
        crown = _fill(Polygon(P(-w, eave), P(w, eave), P(w, top), P(-w, top)), SILVER)
        self.skin = VGroup(body, bands, crown)
        self.tier = t = (eave - foot) / 6
        self.mast = Line(P(0, foot), P(0, eave), color=STEEL, stroke_width=5)
        self.braces = VGroup()
        for k in range(6):                                                   # a V in every tier: the load comes in from the corners down to the middle
            z = foot + k * t
            self.braces.add(VGroup(*[Line(P(s * w, z + t), P(0, z), color=BRACE, stroke_width=6) for s in (-1, 1)]))
        self.rim = VGroup(Polygon(P(-w, foot), P(w, foot), P(w, top), P(-w, top), color=STEEL_D, stroke_width=3), *[Line(P(-w, foot + k * t), P(w, foot + k * t), color=STEEL_D, stroke_width=2.5) for k in range(1, 7)])
        self.frame = VGroup(_fill(body.copy(), "#10161E"), self.rim, self.mast, self.braces)
        self.add(self.ground, self.core, self.legs, self.frame, self.skin)

    def floor(self, n: int) -> np.ndarray:
        """The place of a storey on the middle line."""
        return self.P(0, 114 + (770 - 114) * (n - 9) / 50)


class Plan(VGroup):
    """The block's corner from above: the tower's outline, its core and legs, the church under one corner."""

    def __init__(self, side: float = 3.6, at=(0.0, 0.0)):
        super().__init__()
        s, c = side, np.array([*at, 0.0])
        self.s, self.c = s, c
        k = s / 157
        self.church = _fill(Polygon(*[c + np.array(p) * k for p in ((-108, 102, 0), (-22, 102, 0), (-22, 38, 0), (-108, 38, 0))]), "#7D6F55")
        self.outline = Rectangle(width=s, height=s, fill_color=SILVER, fill_opacity=0.20, stroke_color=SILVER, stroke_width=5).move_to(c)
        self.core = _fill(Rectangle(width=60 * k, height=60 * k), "#39424E").move_to(c)
        self.corners = VGroup(*[self.leg((a, b)) for a in (-1, 1) for b in (-1, 1)])
        self.middles = VGroup(*[self.leg(p) for p in ((0, 1), (1, 0), (0, -1), (-1, 0))])
        self.add(self.church, self.outline, self.core)

    def leg(self, p) -> VGroup:
        d = 26 * self.s / 157
        q = self.c + np.array([p[0], p[1], 0.0]) * (self.s - d) / 2
        return Rectangle(width=d, height=d, fill_color="#E7EBF0", fill_opacity=1, stroke_color="#0B0E14", stroke_width=2).move_to(q)


def gusts(n: int, wide: float, long: float, color: str = BLUE, sw: float = 7) -> VGroup:
    """Arrows side by side, blowing to the right."""
    return VGroup(*[Arrow([0, y, 0], [long, y, 0], buff=0, color=color, stroke_width=sw, max_tip_length_to_length_ratio=0.28) for y in np.linspace(-wide / 2, wide / 2, n)])


class Scale(VGroup):
    """The sum for the bolts, as lengths: the wind's pull above, the weight's push under it, and what is left over."""
    U = 0.050

    def __init__(self, left: float = -3.6, top: float = 1.7):
        super().__init__()
        self.pull = ValueTracker(0.0)
        self.push = ValueTracker(0.0)
        self.shown = ValueTracker(0.0)
        self.l, self.t = left, top
        bar = lambda v, y, c: _fill(Rectangle(width=max(0.004, v * self.U), height=0.95), c, float(v > 0.1)).move_to([left, y, 0], aligned_edge=LEFT)
        self.wind = always_redraw(lambda: bar(self.pull.get_value(), top, BLUE))
        self.weight = always_redraw(lambda: bar(self.push.get_value(), top - 1.5, "#8E99A6"))
        self.rest = always_redraw(lambda: _fill(Rectangle(width=max(0.004, (self.pull.get_value() - self.push.get_value()) * self.U * self.shown.get_value()), height=0.95), RED, float(self.shown.get_value() > 0.01)).move_to([left + self.push.get_value() * self.U, top - 3.0, 0], aligned_edge=LEFT))
        self.add(self.wind, self.weight, self.rest)


def joint(kind: str = "bolt", w: float = 5.0, bolts: int = 8) -> VGroup:
    """Two lengths of steel meeting end to end: welded into one, or held by a plate and bolts."""
    h = 1.5
    a = _fill(Rectangle(width=w / 2 - 0.03, height=h), STEEL).move_to([-w / 4, 0, 0])
    b = a.copy().move_to([w / 4, 0, 0])
    lip = VGroup(*[Line([-w / 2, y, 0], [w / 2, y, 0], color=STEEL_D, stroke_width=4) for y in (-h / 2 + 0.16, h / 2 - 0.16)])
    g = VGroup(a, b, lip)
    if kind == "weld":
        g.add(VGroup(*[Ellipse(width=0.30, height=0.17, fill_color="#D8DEE6", fill_opacity=1, stroke_color="#7C8794", stroke_width=1.5).move_to([0, y, 0]) for y in np.linspace(-h / 2 + 0.06, h / 2 - 0.06, 14)]))
    else:
        plate = _fill(Rectangle(width=w * 0.50, height=h * 0.66), "#6B7683")
        dots = VGroup(*[VGroup(Circle(0.12, fill_color="#D8DEE6", fill_opacity=1, stroke_color="#2A323C", stroke_width=2.5).move_to([s * x, y, 0])) for s in (-1, 1) for x in np.linspace(0.32, w * 0.25 - 0.26, bolts // 4) for y in (-0.24, 0.24)])
        g.add(plate, dots)
        g.bolts = dots
    return g


def telephone(w: float = 3.4) -> VGroup:
    """A desk telephone of the seventies."""
    c, d = "#C9BE9F", "#8F866C"
    body = D.smooth_path([(-1.15, -0.95), (-1.05, -0.35), (-0.72, 0.42), (0.72, 0.42), (1.05, -0.35), (1.15, -0.95)])
    D.line_to(body, [-1.15, -0.95, 0])
    _fill(body, c)
    dial = VGroup(Circle(0.52, fill_color="#E9E2CC", fill_opacity=1, stroke_color=d, stroke_width=3).move_to([0, -0.32, 0]), Circle(0.18, fill_color=c, fill_opacity=1, stroke_color=d, stroke_width=2).move_to([0, -0.32, 0]),
                  *[Circle(0.068, fill_color="#5C553F", fill_opacity=1, stroke_width=0).move_to([0.35 * np.cos(a), -0.32 + 0.35 * np.sin(a), 0]) for a in np.linspace(-0.6, 4.6, 10)])
    hand = VGroup(_fill(RoundedRectangle(corner_radius=0.16, width=2.3, height=0.32), c).move_to([0, 0.80, 0]), *[_fill(RoundedRectangle(corner_radius=0.16, width=0.66, height=0.52), c).move_to([s * 0.95, 0.62, 0]) for s in (-1, 1)])
    hand.set_stroke(d, 2.5)
    g = VGroup(body, dial, hand)
    g.hand = hand
    return g.scale(w / 2.3)


def sixteen(cell: float = 0.72, red: int = 10) -> VGroup:
    """Sixteen years, and the one."""
    g = VGroup(*[RoundedRectangle(corner_radius=0.08, width=cell, height=cell, fill_color="#26313E", fill_opacity=1, stroke_color="#5D6B7C", stroke_width=2).move_to([(k % 8) * cell * 1.16, -(k // 8) * cell * 1.16, 0]) for k in range(16)])
    g.one = g[red]
    return g.center()


def pad(w: float = 3.0) -> VGroup:
    """A yellow pad."""
    h = w * 1.28
    g = VGroup(_fill(Rectangle(width=w, height=h), "#F0D860"), _fill(Rectangle(width=w, height=0.30), "#8A5A2A").move_to([0, h / 2 - 0.15, 0]), *[Line([-w / 2, y, 0], [w / 2, y, 0], color="#8FA6C4", stroke_width=1.6) for y in np.arange(-h / 2 + 0.34, h / 2 - 0.5, 0.34)],
               Line([-w / 2 + 0.45, -h / 2, 0], [-w / 2 + 0.45, h / 2 - 0.3, 0], color="#D98A8A", stroke_width=2))
    return g


def newspaper(w: float = 5.0, words: tuple = ("", "")) -> VGroup:
    """A front page: a name nobody has, a headline, columns."""
    h = w * 1.22
    g = VGroup(_fill(Rectangle(width=w, height=h), "#E9E4D6"), _fill(Rectangle(width=w * 0.86, height=0.05), "#2A2A2A").move_to([0, h / 2 - 0.95, 0]), _fill(Rectangle(width=w * 0.56, height=0.34), "#2A2A2A").move_to([0, h / 2 - 0.52, 0]))
    for x in (-0.31, 0.0, 0.31):
        n = 11 if x < 0.2 else 16
        g.add(*[_fill(Rectangle(width=w * (0.265 if (k * 7 + int(x * 10)) % 5 else 0.18), height=0.055), "#8D897D").move_to([x * w - w * 0.1325, -h / 2 + 0.34 + 0.19 * k, 0], aligned_edge=LEFT) for k in range(n)])
    g.add(_fill(Rectangle(width=w * 0.58, height=h * 0.22), "#A9A597").move_to([-0.155 * w, h * 0.155, 0]))
    return g


def night_ring(r: float = 2.35) -> VGroup:
    """Five in the afternoon to eight in the morning round a clock: carpenters, welders, cleaners."""
    from manim import AnnularSector
    ang = lambda hour: PI / 2 - 2 * PI * hour / 24
    g = VGroup(Circle(r, stroke_color="#465364", stroke_width=3), Circle(r - 0.62, stroke_color="#465364", stroke_width=3))
    g.parts = VGroup(*[AnnularSector(inner_radius=r - 0.60, outer_radius=r - 0.02, angle=ang(b) - ang(a), start_angle=ang(a), fill_color=c, fill_opacity=1, stroke_width=0) for a, b, c in ((17, 20, "#B98A4E"), (20, 28, "#8FC3FF"), (28, 32, "#5D8A6B"))])
    g.marks = VGroup(*[VGroup(Line([(r - 0.10) * np.cos(ang(q)), (r - 0.10) * np.sin(ang(q)), 0], [(r + 0.10) * np.cos(ang(q)), (r + 0.10) * np.sin(ang(q)), 0], color=INK, stroke_width=4),
                              T(s, z, 28, SOFT).move_to([(r + 0.48) * np.cos(ang(q)), (r + 0.40) * np.sin(ang(q)), 0])) for q, s, z in ((17, "5 pm", "17点"), (20, "8 pm", "20点"), (28, "4 am", "4点")) ])
    g.add(g.parts, g.marks)
    return g


def sitter(h: float = 2.4, coat: str = "#24304A") -> VGroup:
    """Head and shoulders of somebody in a jacket and tie, nobody in particular."""
    b = D.smooth_path([(-1.05, -1.5), (-0.98, -0.72), (-0.62, -0.38), (-0.22, -0.24), (0.22, -0.24), (0.62, -0.38), (0.98, -0.72), (1.05, -1.5)])
    D.line_to(b, [-1.05, -1.5, 0])
    _fill(b, coat)
    tone, dark = "#C4CBD5", "#98A2B0"
    shirt = _fill(Polygon([-0.26, -0.27, 0], [0.26, -0.27, 0], [0, -1.15, 0]), "#EDEFF3")
    tie = _fill(Polygon([-0.07, -0.42, 0], [0.07, -0.42, 0], [0.10, -0.95, 0], [0, -1.12, 0], [-0.10, -0.95, 0]), "#7A2E2A")
    return VGroup(b, shirt, _fill(Polygon([-0.2, 0.1, 0], [0.2, 0.1, 0], [0.24, -0.30, 0], [0, -0.46, 0], [-0.24, -0.30, 0]), dark), tie, _fill(Ellipse(width=0.86, height=1.06), tone).move_to([0, 0.56, 0])).scale(h / 2.6)


def cross(s: float = 0.5, color: str = RED) -> VGroup:
    return VGroup(Line([-s, s, 0], [s, -s, 0], color=color, stroke_width=12), Line([s, s, 0], [-s, -s, 0], color=color, stroke_width=12))

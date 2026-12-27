"""What is drawn in the film: the ship as a small sign, files with numbers in them, apples, the two rooms, the ways past Mars, and the ladder of heights."""

from __future__ import annotations

import numpy as np
from manim import DOWN, LEFT, ORIGIN, PI, RIGHT, UP, Arc, ArcBetweenPoints, Arrow, Circle, DashedLine, Dot, Ellipse, Line, Polygon, Rectangle, RoundedRectangle, VGroup, VMobject

from explainer.lastten import draw as D
from explainer.lastten.kit import AMBER, BLUE, FAINT, GREEN, INK, RED, SOFT, ZH, T
from videos.lastten.mco import compute as C

INKY, PAPERY, GOLD, CELL = "#1E2A44", "#ECE6D6", "#D8963A", "#27408B"


def fill(m, c, o=1.0):
    return m.set_fill(c, o).set_stroke(width=0)


def craft(h: float = 1.6, wings: int = 1) -> VGroup:
    """The ship from the side: its body, its dish, and a wing on one side; an older ship had two."""
    k = h / 1.6
    body = VGroup(fill(Rectangle(width=0.86, height=1.0), "#C9CED6"), fill(Rectangle(width=0.86, height=0.42), "#8D96A3").move_to([0, -0.29, 0]), fill(Rectangle(width=0.86, height=0.14), GOLD).move_to([0, 0.57, 0]))
    noz = fill(Polygon([-0.12, -0.5, 0], [0.12, -0.5, 0], [0.24, -0.8, 0], [-0.24, -0.8, 0]), "#6E7682")
    dish = VGroup(fill(Circle(0.34), "#F1EEE6"), Circle(0.34, stroke_color="#8D96A3", stroke_width=3), fill(Dot(radius=0.05), "#59616E")).move_to([-0.05, 0.05, 0])

    def wing(s):
        g = VGroup(Line([0.43 * s, 0, 0], [0.66 * s, 0, 0], color="#8D96A3", stroke_width=6))
        for j in range(3):
            g.add(VGroup(Rectangle(width=0.62, height=1.25, fill_color=CELL, fill_opacity=1, stroke_color="#DDE3EA", stroke_width=3),
                         *[Line([-0.31 + 0.155 * q, -0.62, 0], [-0.31 + 0.155 * q, 0.62, 0], color="#4767C4", stroke_width=1.5) for q in (1, 2, 3)]).move_to([s * (0.99 + 0.68 * j), 0, 0]))
        return g
    g = VGroup(wing(1), *([wing(-1)] if wings == 2 else []), noz, body, dish).scale(k, about_point=ORIGIN)
    g.wing, g.body = g[0], body
    return g


def apple(r: float = 0.6, share: float = 1.0) -> VGroup:
    """An apple; ``share`` of it, cut from the right."""
    p = D.smooth_path([(0, 0.72), (0.38, 0.92), (0.85, 0.72), (0.98, 0.15), (0.72, -0.58), (0.30, -0.92), (0, -0.82), (-0.30, -0.92), (-0.72, -0.58), (-0.98, 0.15), (-0.85, 0.72), (-0.38, 0.92)], closed=True)
    fill(p, "#D0402F")
    g = VGroup(p, fill(Ellipse(width=0.28, height=0.52), "#F0877A", 0.75).rotate(-0.4).move_to([-0.55, 0.32, 0]), Line([0, 0.68, 0], [0.08, 1.12, 0], color="#7A5230", stroke_width=9 * r),
               fill(Ellipse(width=0.52, height=0.22), "#5FA352").rotate(0.5).move_to([0.34, 1.08, 0]))
    if share < 1:
        from manim import Intersection
        cut = Rectangle(width=2.0 * share, height=2.4).move_to([-1.0 + share, 0, 0])
        g = VGroup(fill(Intersection(p, cut), "#D0402F"), g[1])
    return g.scale(r, about_point=ORIGIN)


def sheet(w: float = 3.2, h: float = 3.9, rows: int = 7, seed: int = 0, head=("SMALL FORCES", "“小推力”"), color="#F1EEE6", ink=INKY, number=None) -> VGroup:
    """A file: a sheet with a turned corner, a name, and lines of numbers.  ``number``: one of them, written large."""
    c = 0.5
    g = VGroup(fill(Polygon([-w / 2, h / 2, 0], [w / 2 - c, h / 2, 0], [w / 2, h / 2 - c, 0], [w / 2, -h / 2, 0], [-w / 2, -h / 2, 0]), color), fill(Polygon([w / 2 - c, h / 2, 0], [w / 2, h / 2 - c, 0], [w / 2 - c, h / 2 - c, 0]), "#B9B3A3"))
    t = T(*head, 26 if not ZH else 32, ink, bold=True)
    if t.width > w - 0.95:
        t.scale_to_fit_width(w - 0.95)
    g.add(t.move_to([-w / 2 + 0.28, h / 2 - 0.38, 0], aligned_edge=LEFT))
    rng = np.random.default_rng(seed)
    if number is None:
        for k in range(rows):
            y = h / 2 - 0.95 - k * (h - 1.35) / max(1, rows - 1)
            for q in range(3):
                x = -w / 2 + 0.28 + q * (w - 0.5) / 3
                g.add(fill(RoundedRectangle(corner_radius=0.05, width=(w - 0.5) / 3 * rng.uniform(0.5, 0.82), height=0.13), "#8C93A3").move_to([x, y, 0], aligned_edge=LEFT))
    else:
        g.n = T(number, None, 96, ink, bold=True).move_to([0, -0.25, 0])
        g.add(g.n)
    return g


def room(en: str, zh: str, color=SOFT, skins=(0, 2)) -> VGroup:
    """Some people, and the name of the place."""
    p = VGroup(*[D.person("technician", s, 1.7, f) for s, f in zip(skins, (1, -1))]).arrange(RIGHT, buff=0.12)
    return VGroup(p, T(en, zh, 36, color, bold=True).next_to(p, DOWN, buff=0.22))


def planet(r: float = 1.0) -> VGroup:
    """Mars, flat."""
    g = VGroup(Circle(r * 1.06).set_fill("#E9A27A", 0.16).set_stroke(width=0), fill(Circle(r), "#C4572E"))
    for x, y, w, h, a in ((-0.30, 0.28, 0.9, 0.22, 0.25), (0.25, -0.15, 0.8, 0.26, -0.2), (-0.15, -0.52, 0.7, 0.16, 0.1), (0.42, 0.42, 0.42, 0.14, -0.3)):
        g.add(fill(Ellipse(width=w * r, height=h * r), "#8E3B22", 0.75).rotate(a).move_to([x * r, y * r, 0]))
    g.add(fill(Ellipse(width=0.52 * r, height=0.12 * r), "#F3EDE6").move_to([0, 0.92 * r, 0]))
    return g


def earth(r: float = 0.6) -> VGroup:
    return VGroup(Circle(r * 1.08).set_fill("#8CC8F0", 0.2).set_stroke(width=0), fill(Circle(r), "#2E6FB5"),
                  *[fill(Ellipse(width=w * r, height=h * r), "#4E9A5B").rotate(a).move_to([x * r, y * r, 0]) for x, y, w, h, a in ((-0.35, 0.3, 0.75, 0.5, 0.5), (0.35, -0.2, 0.5, 0.8, 0.2), (-0.2, -0.55, 0.4, 0.3, 0))],
                  fill(Ellipse(width=0.7 * r, height=0.14 * r), "#F4F7FA").move_to([0.1 * r, 0.82 * r, 0]))


def tick(ok: bool = True, s: float = 0.6) -> VMobject:
    m = VMobject(stroke_color=GREEN if ok else RED, stroke_width=12 * s + 4)
    if ok:
        return m.set_points_as_corners([[-0.5 * s, 0, 0], [-0.12 * s, -0.42 * s, 0], [0.62 * s, 0.5 * s, 0]])
    return VGroup(Line([-0.45 * s, -0.45 * s, 0], [0.45 * s, 0.45 * s, 0]), Line([-0.45 * s, 0.45 * s, 0], [0.45 * s, -0.45 * s, 0])).set_stroke(RED, 12 * s + 4)


# ------------------------------------------------------------------------------------------------------- the ladder of heights
GROUND_KM, TOP_KM = 118.0, 330.0        # as ``shots.limb`` looks at it: the ground is 118 km below the middle, and 330 km fit in the frame


def level(alt: float, x: float = 0.0) -> float:
    """Where a height above Mars lies in the frame of ``shots.limb``, over the point ``x``."""
    km = x * TOP_KM / 8
    return (alt - GROUND_KM - km * km / (2 * C.R)) / TOP_KM * 8


def rung(alt: float, color=INK, x0: float = -7.2, x1: float = 7.2, width: float = 5, dashed: bool = False, word=None, size: float = 40, at: float = 5.0, below: bool = False, gap: float = 0.2) -> VGroup:
    """A way past Mars at a height, with the number on it."""
    xs = np.linspace(x0, x1, 40)
    p = VMobject(stroke_color=color, stroke_width=width).set_points_smoothly([[x, level(alt, x), 0] for x in xs])
    if dashed:
        from manim import DashedVMobject
        p = DashedVMobject(p, num_dashes=60, dashed_ratio=0.55)
    g = VGroup(p)
    t = word if word is not None else T(f"{alt:.0f} km", f"{alt:.0f} 公里", size, color, bold=True)
    t.set_stroke("#05070B", 6, 0.8, background=True)
    g.add(t.move_to([at, level(alt, at) + (-gap - t.height / 2 if below else gap + t.height / 2), 0]))
    g.way, g.word = p, t
    return g


def ways(centre, r: float, low: float, span: float = 9.0, color=BLUE, width: float = 6, n: int = 200, tilt: float = 0.0) -> VMobject:
    """A way past a planet of radius ``r`` on the screen, passing ``low`` above it (screen units), coming from the left."""
    p = r + low
    e = 1.75
    f = np.linspace(-1.86, 1.86, n)
    q = p * (1 + e) / (1 + e * np.cos(f))
    x, y = q * np.sin(f), q * np.cos(f)
    keep = (np.abs(x) < span) & (np.abs(y) < span)
    c, s = np.cos(tilt), np.sin(tilt)
    pts = np.stack([c * x - s * y, s * x + c * y, 0 * x], 1)[keep] + np.array([*centre[:2], 0])
    return VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(pts)


def pair(skins=(0, 2), h: float = 1.0) -> VGroup:
    return VGroup(*[D.person("technician", s, h, f) for s, f in zip(skins, (1, -1))]).arrange(RIGHT, buff=0.06)


def lander(h: float = 1.6) -> VGroup:
    """The lander, on its legs."""
    k = h / 1.6
    g = VGroup(*[VGroup(Line([0.35 * s, 0, 0], [0.95 * s, -0.75, 0]), Line([0.72 * s, -0.12, 0], [0.95 * s, -0.75, 0])).set_stroke("#8D96A3", 7) for s in (-1, 1)],
               *[fill(Ellipse(width=0.42, height=0.12), "#C9CED6").move_to([0.95 * s, -0.78, 0]) for s in (-1, 1)],
               *[Rectangle(width=0.95, height=0.12, fill_color=CELL, fill_opacity=1, stroke_color="#DDE3EA", stroke_width=2).rotate(0.12 * s).move_to([1.12 * s, 0.32, 0]) for s in (-1, 1)],
               fill(Rectangle(width=1.35, height=0.5), GOLD), fill(Rectangle(width=1.5, height=0.12), "#C9CED6").move_to([0, 0.3, 0]), Line([0.3, 0.35, 0], [0.3, 1.05, 0], color="#C9CED6", stroke_width=5), fill(Dot(radius=0.08), "#F1EEE6").move_to([0.3, 1.07, 0]),
               fill(Circle(0.2), "#F1EEE6").move_to([-0.3, 0.6, 0]))
    return g.scale(k, about_point=ORIGIN)


def wheel(r: float = 0.8, a: float = 0.0, color="#AEB9C5") -> VGroup:
    """A heavy wheel, turned by ``a``."""
    return VGroup(Circle(r).set_fill("#2A3342", 1).set_stroke(color, 13 * r), *[Line(ORIGIN, [r * np.cos(a + q), r * np.sin(a + q), 0], color=color, stroke_width=8 * r) for q in np.arange(5) * 2 * PI / 5], fill(Circle(0.17 * r), "#E3E8EE"))


def puff(s: float = 1.0) -> VGroup:
    """A breath of gas, blowing to the right."""
    return VGroup(*[fill(Ellipse(width=0.3 + 0.32 * k, height=0.16 + 0.15 * k), "#CFE6FF", 0.75 - 0.13 * k).move_to([0.16 + 0.24 * k, 0, 0]) for k in range(5)]).scale(s, about_point=ORIGIN)


def spoon(w: float = 3.4) -> VGroup:
    """A teaspoon, full."""
    g = VGroup(D.smooth_path([(-0.2, 0.05), (0.6, 0.13), (1.5, 0.12), (2.3, 0.24), (2.45, 0.05), (2.3, -0.12), (1.5, -0.04), (0.6, -0.03), (-0.2, -0.05)], closed=True), Ellipse(width=1.5, height=0.86).move_to([-0.85, 0, 0]))
    for m in g:
        fill(m, "#C9D0D8")
    g.add(fill(Ellipse(width=1.18, height=0.62), "#9CCBEF").move_to([-0.85, 0.02, 0]), fill(Ellipse(width=0.4, height=0.12), "#E4F3FF").rotate(0.3).move_to([-1.1, 0.14, 0]))
    return g.scale_to_fit_width(w).move_to(ORIGIN)


def letter(w: float = 1.8) -> VGroup:
    h = 0.64 * w
    return VGroup(RoundedRectangle(corner_radius=0.05 * w, width=w, height=h, fill_color="#E9ECF2", fill_opacity=1, stroke_color="#8C93A3", stroke_width=3),
                  VMobject(stroke_color="#8C93A3", stroke_width=4).set_points_as_corners([[-w / 2 + 0.05, h / 2 - 0.05, 0], [0, -0.05 * h, 0], [w / 2 - 0.05, h / 2 - 0.05, 0]]))


def rings(at, n: int = 7, first: float = 0.5, step: float = 0.55, squeeze: float = 0.0, color=BLUE) -> VGroup:
    """The waves of a sender that moves to the right: closer together before it, further apart behind."""
    return VGroup(*[Circle(first + step * k).set_stroke(color, 4, 1.0 - 0.11 * k).move_to(np.array(at) + LEFT * squeeze * step * (k + 1)) for k in range(n)])

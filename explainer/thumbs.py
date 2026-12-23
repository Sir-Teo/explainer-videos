"""Pictures for thumbnails: one bold, flat drawing per idea, legible at the size of a stamp.  Each is a function of no
arguments returning a manim group about six units across, named in ``videos/release/*.txt``; ``tools/release_kit.py`` puts it
beside the words.  Pictures of the made world (banks, planes, cars) are in ``explainer/industry/draw.py``.
"""

from __future__ import annotations

import inspect

import numpy as np
from manim import (BOLD, DOWN, LEFT, ORIGIN, PI, RIGHT, UP, Annulus, AnnularSector, Arc, ArcBetweenPoints, Arrow, Circle,
                   CubicBezier, DashedLine, Ellipse, Line,
                   Polygon, RoundedRectangle, Sector, Square, Star, TAU, Text, Triangle, VGroup, VMobject)

Y, B, R, G, V, O = "#FFD166", "#5AC8FA", "#FF6B6B", "#4CD98A", "#B79CFF", "#FF9F43"
W, L, D, BG = "#F4F6F8", "#9AA5B4", "#3A4454", "#0E1117"
BACK_ = "#2A2413"      # the disc behind an economics picture
SW = 9


# ------------------------------------------------------------------------------------------------- the few strokes
def c(x, y, r, fill=Y, line=None, sw=SW, o=1.0):
    return Circle(radius=r, stroke_color=line or fill, stroke_width=sw if line else 0, fill_color=fill or BG,
                  fill_opacity=o if fill else 0).move_to([x, y, 0])


def ring_(x, y, r, color=Y, sw=SW):
    return Circle(radius=r, stroke_color=color, stroke_width=sw).move_to([x, y, 0])


def r(x, y, w, h, fill=D, line=None, rad=0.12, sw=SW, o=1.0):
    return RoundedRectangle(width=w, height=h, corner_radius=min(rad, w / 2.01, h / 2.01), stroke_color=line or fill,
                            stroke_width=sw if line else 0, fill_color=fill or BG,
                            fill_opacity=o if fill else 0).move_to([x, y, 0])


def p(pts, color=W, sw=SW, fill=None, close=False, o=1.0):
    m = VMobject(stroke_color=color, stroke_width=sw, fill_color=fill or color, fill_opacity=o if fill else 0)
    pts = [np.array([a, b, 0.0]) for a, b in pts]
    return m.set_points_as_corners(pts + pts[:1] if close or fill else pts)


def blob(pts, fill=L, line=None, sw=SW):
    m = VMobject(stroke_color=line or fill, stroke_width=sw if line else 0, fill_color=fill, fill_opacity=1)
    pts = [np.array([a, b, 0.0]) for a, b in pts]
    return m.set_points_smoothly(pts + pts[:1])


def f(fn, x0=-3.0, x1=3.0, color=Y, sw=12, n=160):
    return p([(x, fn(x)) for x in np.linspace(x0, x1, n)], color, sw)


def under(fn, x0, x1, fill=Y, o=0.85, base=-2.0):
    xs = np.linspace(x0, x1, 80)
    return p([(x0, base), *[(x, fn(x)) for x in xs], (x1, base)], fill, 0, fill, o=o)


def t(s, size=60, color=W, x=0.0, y=0.0):
    return Text(s, font="DejaVu Sans", weight=BOLD, font_size=size, color=color).move_to([x, y, 0])


def ar(a, b, color=W, sw=10, tip=0.42):
    return Arrow([*a, 0], [*b, 0], buff=0, stroke_width=sw, color=color, tip_length=tip, max_tip_length_to_length_ratio=1,
                 max_stroke_width_to_length_ratio=99)


def ln(a, b, color=W, sw=SW):
    return Line([*a, 0], [*b, 0], color=color, stroke_width=sw)


def ax(color=L):
    return VGroup(ln((-3, -2), (3.1, -2), color, 6), ln((-3, -2), (-3, 2.6), color, 6))


def man(x=0.0, y=0.0, h=2.0, color=W):
    k = h / 2
    return VGroup(c(x, y + 0.72 * k, 0.28 * k, color), r(x, y - 0.18 * k, 0.78 * k, 1.1 * k, color, rad=0.36 * k),
                  )


def bell_(x, m=0.0, s=1.0, a=3.4, base=-2.0):
    return base + a * np.exp(-((x - m) / s) ** 2 / 2)


def head(color=L):
    """A head in profile, facing right."""
    return blob([(-1.1, -2.6), (-1.2, -1.5), (-2.1, -0.4), (-2.1, 1.1), (-1.1, 2.3), (0.5, 2.5), (1.7, 1.6), (1.9, 0.4),
                 (2.4, -0.45), (1.9, -0.7), (1.9, -1.35), (1.2, -1.75), (0.7, -1.8), (0.7, -2.6)], color)


def gear_(x, y, rad, color=Y, n=9):
    g = VGroup(*[r(0, 0, 0.42 * rad, 2.45 * rad, color, rad=0.05).rotate(PI * k / n) for k in range(n)][::1])
    return VGroup(g, c(0, 0, rad, color), c(0, 0, 0.42 * rad, BG)).move_to([x, y, 0])


def doc(x, y, w=2.4, h=3.2, color=W, lines=4, bar=L):
    g = VGroup(r(x, y, w, h, color, rad=0.1))
    for k in range(lines):
        g.add(r(x - 0.1 * w * (k % 2), y + h * (0.12 - 0.16 * k), w * (0.7 - 0.2 * (k % 2)), 0.13, bar, rad=0.05))
    return g


# ------------------------------------------------------------------------------------------------------ economics
def scissors():
    s = f(lambda x: 0.75 * x, -2.7, 2.7, R, 16)
    d = f(lambda x: -0.75 * x, -2.7, 2.7, B, 16)
    return VGroup(ax(), s, d, c(0, 0, 0.32, Y))


def gauge_face():
    g = VGroup(*[Arc(radius=2.6, start_angle=PI * (1 - k / 3), angle=-PI / 3 + 0.06, stroke_width=44, color=col)
                 for k, col in enumerate((R, Y, G))])
    return VGroup(g, ar((0, 0), (1.3, 1.7), W, 16, 0.5), c(0, 0, 0.3, W))


def scatter():
    rng = np.random.default_rng(3)
    x = np.linspace(-2.6, 2.7, 16)
    y = 0.62 * x + rng.normal(0, 0.62, 16)
    return VGroup(ax(), *[c(a, np.clip(b, -1.8, 2.5), 0.17, B) for a, b in zip(x, y)], f(lambda v: 0.62 * v, -2.8, 2.9, Y, 14))


def hourglass():
    top = p([(-1.5, 2.3), (1.5, 2.3), (0.12, 0), (-0.12, 0)], W, 8, D)
    bot = p([(-0.12, 0), (0.12, 0), (1.5, -2.3), (-1.5, -2.3)], W, 8, D)
    return VGroup(top, bot, p([(-0.85, 1.3), (0.85, 1.3), (0, 0.05)], Y, 0, Y), p([(-1.3, -2.2), (1.3, -2.2), (0, -1.0)], Y, 0, Y),
                  ln((0, 0), (0, -1.2), Y, 7), r(0, 2.5, 3.8, 0.4, O), r(0, -2.5, 3.8, 0.4, O))


def edgeworth():
    g = VGroup(r(0, 0, 5.6, 4.2, None, W))
    for k in (1.0, 1.7, 2.5):
        g.add(f(lambda x, k=k: -2.1 + k * 1.6 / (x + 2.8) * 1.2, -2.8 + k * 0.55, 1.4, B, 8))
        g.add(f(lambda x, k=k: 2.1 - k * 1.6 / (2.8 - x) * 1.2, -1.4, 2.8 - k * 0.55, R, 8))
    return VGroup(g, c(0, 0, 0.3, Y))


def monopoly():
    d = lambda x: -0.75 * x + 0.3   # noqa: E731
    return VGroup(ax(), r(-1.95, -0.25, 2.1, 2.1, G, rad=0.02, o=0.8), f(d, -2.8, 2.8, B, 14),
                  ln((-3, -1.3), (3, -1.3), R, 12), c(-0.9, 0.98, 0.26, Y))


def payoff():
    g = VGroup()
    for i, (a, b) in enumerate((("3,3", "0,5"), ("5,0", "1,1"))):
        for j, s in enumerate((a, b)):
            on = i == j == 1
            g.add(r(-1.35 + 2.7 * j, 1.1 - 2.2 * i, 2.5, 2.0, Y if on else D), t(s, 58, BG if on else W, -1.35 + 2.7 * j, 1.1 - 2.2 * i))
    return g


def pumps():
    def one(x, s, col):
        return VGroup(r(x, 0, 2.0, 4.2, col), r(x, 1.1, 1.4, 1.1, BG), t(s, 40, Y, x, 1.1), p([(x + 1.0, 0.9), (x + 1.35, 0.6),
                      (x + 1.35, -1.0), (x + 1.0, -1.2)], W, 9))
    return VGroup(one(-1.7, "$1.30", R), one(1.6, "$1.30", B))


def eye():
    return VGroup(blob([(-3, 0), (-1.6, 1.25), (0, 1.7), (1.6, 1.25), (3, 0), (1.6, -1.25), (0, -1.7), (-1.6, -1.25)], W),
                  c(0, 0, 1.35, B), c(0, 0, 0.68, BG), c(0.42, 0.45, 0.26, W))


def matching():
    g = VGroup()
    for a, b, col in ((1.8, 0, Y), (0, -1.8, G), (-1.8, 1.8, B)):
        g.add(ln((-2, a), (2, b), col, 13))
    for y in (1.8, 0, -1.8):
        g.add(c(-2.2, y, 0.5, W), r(2.2, y, 0.95, 0.95, W))
    return g


def cycle3():
    pts = [np.array([2.0 * np.cos(a), 2.0 * np.sin(a)]) for a in (PI / 2, -PI / 6, 7 * PI / 6)]
    g = VGroup()
    for i in range(3):
        a, b = pts[i], pts[(i + 1) % 3]
        u = (b - a) / np.linalg.norm(b - a)
        g.add(ar(a + 0.95 * u, b - 0.95 * u, W, 14, 0.5))
    for q, s, col in zip(pts, "ABC", (R, Y, B)):
        g.add(c(*q, 0.78, col), t(s, 62, BG, *q))
    return g


def hockey():
    return VGroup(ax(), f(lambda x: -1.7 + 4.2 / (1 + np.exp(-4.5 * (x - 2.3))), -3, 2.75, Y, 18))


def bulb():
    rays = [ln((2.35 * np.cos(a), 0.6 + 2.35 * np.sin(a)), (2.95 * np.cos(a), 0.6 + 2.95 * np.sin(a)), Y, 12)
            for a in np.linspace(-0.35, PI + 0.35, 8)]
    return VGroup(c(0, 0.6, 1.75, Y), r(0, -1.25, 1.35, 0.7, Y, rad=0.05), *[r(0, y, 1.35, 0.24, L) for y in (-1.8, -2.15, -2.5)],
                  p([(-0.55, 0.5), (-0.25, 1.0), (0, 0.5), (0.25, 1.0), (0.55, 0.5)], BG, 9), *rays)


light_bulb = bulb


def phillips():
    rng = np.random.default_rng(1)
    x = np.linspace(-2.6, 2.6, 11)
    y = 1.9 / (x + 3.4) * 1.6 - 1.7
    return VGroup(ax(), f(lambda v: 1.9 / (v + 3.4) * 1.6 - 1.7, -2.72, 3, R, 15),
                  *[c(a, min(b + e, 2.5), 0.18, W) for a, b, e in zip(x, y, rng.normal(0, 0.3, 11))])


def cycle_wave():
    return VGroup(ln((-3, -1.4), (3, 1.0), L, 6), f(lambda x: 0.4 * x - 0.2 + 1.05 * np.sin(2.1 * x), -3, 3, B, 18))


def steps():
    q = [(-3, -2), (-1.7, -2), (-1.7, -0.7), (-0.3, -0.7), (-0.3, 0.6), (1.2, 0.6), (1.2, 2.0), (3, 2.0)]
    return VGroup(f(lambda x: 0.72 * x + 0.05, -3, 3, L, 6), p(q, Y, 20))


def dominoes():
    g = VGroup(ln((-3.2, -1.6), (3.2, -1.6), L, 8))
    for k in range(6):
        a = [-62, -50, -36, -20, -6, 0][k]
        m = r(0, 0, 0.42, 2.4, [R, R, O, O, Y, W][k], rad=0.08).rotate(a * PI / 180)
        g.add(m.move_to([-2.5 + 1.03 * k, -1.6 + m.height / 2 + 0.05, 0]))
    return g


def coin_pound():
    crack = [(0.68, 2.2), (-0.35, 1.2), (0.3, 0.3), (-0.45, -0.6), (0.05, -1.4), (-0.68, -2.2)]
    arc = lambda u, v: [(2.3 * np.cos(q), 2.3 * np.sin(q)) for q in np.linspace(u, v, 40)]   # noqa: E731
    top, foot = np.arctan2(2.2, 0.68), np.arctan2(-2.2, -0.68)
    return VGroup(p([*arc(top, foot + 2 * PI), *crack[::-1]], Y, 0, Y).shift(0.3 * LEFT), p([*arc(top, foot), *crack[::-1]], Y, 0, Y).shift(0.3 * RIGHT),
                  t("£", 190, BG), p(crack, BACK_, 30))


def two_docs():
    return VGroup(doc(-1.55, 0, 2.6, 4.2), doc(1.55, 0, 2.6, 4.2), r(-1.55, 1.4, 1.8, 0.45, B), r(1.55, 1.4, 1.8, 0.45, R))


def lorenz():
    x = np.linspace(0, 1, 60)
    return VGroup(p([(-2.6, -2.6), (2.6, -2.6), (2.6, 2.6)], L, 7), ln((-2.6, -2.6), (2.6, 2.6), W, 9),
                  p([(-2.6 + 5.2 * a, -2.6 + 5.2 * a ** 3.4) for a in x] + [(2.6, 2.6), (-2.6, -2.6)], Y, 0, Y, o=0.5),
                  p([(-2.6 + 5.2 * a, -2.6 + 5.2 * a ** 3.4) for a in x], Y, 18))


def laffer():
    return VGroup(ax(), f(lambda x: -2 + 4.1 * (1 - ((x) / 3) ** 2), -3, 3, G, 18), c(0, 2.1, 0.3, Y))


def dumbbell():
    g = VGroup(r(0, 0, 3.4, 0.4, L))
    for s in (-1, 1):
        g.add(r(1.75 * s, 0, 0.6, 3.2, R), r(2.4 * s, 0, 0.5, 2.2, R), r(2.85 * s, 0, 0.3, 0.6, L))
    return VGroup(g.rotate(0.35), p([(-1.2, 2.2), (-2.6, 1.2)], BG, 1))


def well():
    return VGroup(blob([(0, 2.6), (1.1, 0.7), (1.55, -0.7), (0.9, -2.0), (0, -2.35), (-0.9, -2.0), (-1.55, -0.7), (-1.1, 0.7)], B),
                  p([(-0.75, -0.8), (-0.55, -1.3), (-0.1, -1.55)], W, 12))


def thermometer():
    return VGroup(r(0, 0.6, 1.1, 4.3, W, rad=0.55), c(0, -1.8, 1.05, W), c(0, -1.8, 0.78, R), r(0, 0.1, 0.5, 3.4, R, rad=0.25),
                  *[ln((0.9, y), (1.5, y), L, 9) for y in (2.0, 1.2, 0.4, -0.4)])


def rings():
    return VGroup(ring_(-0.95, 0, 1.6, Y, 26), ring_(0.95, 0, 1.6, W, 26), p([(0.6, 2.2), (0.95, 1.6), (1.3, 2.2), (0.95, 2.6)], B, 0, B))


def cradle():
    return VGroup(blob([(-2.4, 0.2), (-2.0, -1.3), (0, -1.9), (2.0, -1.3), (2.4, 0.2), (0, 0.1)], O), c(-0.9, 0.75, 0.75, "#F6D2B3"),
                  c(-1.1, 0.8, 0.08, BG), c(-0.65, 0.8, 0.08, BG), Arc(radius=0.25, start_angle=PI + 0.4, angle=PI - 0.8, color=BG, stroke_width=6)
                  .move_to([-0.87, 0.48, 0]), Arc(radius=3.1, start_angle=PI * 1.22, angle=PI * 0.56, color=W, stroke_width=16).move_to([0, -2.2, 0]))


def impulse():
    return VGroup(ln((-3, 0), (3.1, 0), L, 6), p([(x, 0.75 + v) for x, v in [(-3, -.4), (-1.5, .9), (0, .9), (1.5, .45), (3, .1)]]
                  + [(x, v) for x, v in [(3, -1.0), (1.5, -1.5), (0, -1.6), (-1.5, -1.0), (-3, 0)]], R, 0, R, o=0.0),
                  f(lambda x: -2.2 * (x + 3) / 2 * np.exp(1 - (x + 3) / 2), -3, 3, Y, 18), ar((-2.9, 2.4), (-2.9, 0.4), R, 16))


def exam():
    g = VGroup(r(0, 0, 3.7, 5.0, W, rad=0.1))
    for k in range(4):
        y = 1.7 - 1.15 * k
        g.add(r(-1.15, y, 0.6, 0.6, None, BG, sw=7), r(0.5, y, 1.9, 0.2, L))
        if k < 3:
            g.add(p([(-1.35, y), (-1.15, y - 0.2), (-0.7, y + 0.42)], G, 14))
    return g


def stapler():
    return VGroup(r(0, -1.4, 5.4, 0.5, L), p([(-2.6, -0.9), (2.3, 0.9), (2.7, 0.3), (2.5, -0.2), (-2.5, -0.9)], R, 0, R),
                  c(-2.35, -0.95, 0.45, D))


def chain_break():
    def link(x, y, a, col=L):
        return r(0, 0, 2.0, 1.1, None, col, rad=0.54, sw=24).rotate(a).move_to([x, y, 0])
    return VGroup(link(-2.4, -0.9, 0.35), link(-0.95, -0.35, 0.35), link(2.45, 0.95, 0.35), link(1.15, 0.45, 0.35, R),
                  *[ln((0.1 + 0.9 * np.cos(a), 0.05 + 1.0 * np.sin(a)), (0.1 + 1.5 * np.cos(a), 0.05 + 1.7 * np.sin(a)), Y, 10)
                    for a in (1.3, 1.9, -1.2, -1.8)])


def bars_cell():
    return VGroup(man(0, -0.2, 4.0, O), *[r(x, 0, 0.26, 5.2, L) for x in (-2.0, -1.0, 0, 1.0, 2.0)], r(0, 2.5, 5.0, 0.35, L), r(0, -2.5, 5.0, 0.35, L))


def two_humps():
    g = lambda x: bell_(x, -1.4, 0.65, 3.2) + 3.6 * np.exp(-((x - 1.5) / 0.6) ** 2 / 2)   # noqa: E731
    return VGroup(ln((-3, -2), (3.1, -2), L, 6), under(g, -3, 3, O, 0.9), f(g, -3, 3, W, 10), DashedLine([0.1, -2, 0], [0.1, 2.3, 0], color=R, stroke_width=10))


def taxi():
    return VGroup(p([(-3, -0.9), (-3, 0.1), (-1.9, 0.3), (-1.2, 1.3), (1.0, 1.3), (1.9, 0.3), (3, 0.1), (3, -0.9)], Y, 0, Y),
                  p([(-1.55, 0.35), (-1.05, 1.0), (-0.15, 1.0), (-0.15, 0.35)], BG, 0, BG), p([(0.1, 0.35), (0.1, 1.0), (0.85, 1.0), (1.45, 0.35)], BG, 0, BG),
                  r(-0.1, 1.55, 1.3, 0.4, W), *[r(-2.6 + 0.4 * k, -0.25, 0.2, 0.2, BG, rad=0.01) for k in range(14)],
                  *[VGroup(c(x, -0.95, 0.62, D), c(x, -0.95, 0.27, W)) for x in (-1.75, 1.75)])


def trolley():
    return VGroup(p([(-3, 2.0), (-2.1, 2.0), (-1.2, -1.0), (2.2, -1.0)], L, 20), p([(-1.9, 1.3), (2.9, 1.3), (2.2, -0.35), (-1.4, -0.35)], B, 0, B),
                  *[ln((x, 1.3), (x + 0.12 * (0.5 - x) / 2, -0.35), BG, 7) for x in (-0.9, 0.1, 1.1, 2.0)], ln((-1.65, 0.5), (2.55, 0.5), BG, 7), c(-0.9, -1.75, 0.38, W), c(1.8, -1.75, 0.38, W))


def tram():
    """The trolley of the trolley problem: a streetcar on its rails. (`trolley` is a supermarket's.)"""
    return VGroup(ln((0.3, 1.6), (1.5, 2.6), L, 9), ln((-3.2, 2.62), (3.3, 2.62), L, 5), r(0, 1.45, 4.4, 0.35, "#B94A3D", rad=0.12), r(0, 0.1, 5.4, 2.6, R, rad=0.35), r(0, -0.55, 5.4, 0.28, Y),
                  *[r(x, 0.55, 0.85, 0.95, "#CFEAFB", rad=0.08) for x in (-1.95, -0.98, 0.0, 0.98)], r(2.02, 0.2, 0.75, 1.65, "#CFEAFB", rad=0.08), c(-2.35, -0.85, 0.17, W),
                  *[VGroup(c(x, -1.4, 0.45, D), c(x, -1.4, 0.18, L)) for x in (-1.6, 1.6)], ln((-3.3, -1.95), (3.3, -1.95), L, 11))


def ballot():
    """A ballot half way into its box."""
    return VGroup(r(0, 1.2, 1.9, 2.2, W, rad=0.06), p([(-0.5, 1.35), (-0.1, 0.9), (0.6, 1.8)], G, 13), r(0, -1.1, 4.2, 2.5, "#3F6FA8", rad=0.15), r(0, 0.2, 4.6, 0.4, "#5B8FCB", rad=0.08), r(0, 0.2, 2.4, 0.13, BG, rad=0.05))


def piggy():
    """A piggy bank, a coin above its slot."""
    k, dark = "#F29CB3", "#C96F8A"
    return VGroup(*[r(x, -1.45, 0.55, 1.0, dark, rad=0.12) for x in (-1.2, 1.0)], Ellipse(width=4.4, height=3.0, stroke_width=0, fill_color=k, fill_opacity=1), p([(0.9, 1.0), (1.25, 1.95), (1.8, 0.9)], dark, 0, dark),
                  r(2.2, -0.1, 0.75, 1.0, dark, rad=0.25), c(1.45, 0.45, 0.14, BG), ln((-0.75, 1.2), (0.35, 1.2), BG, 11), c(-0.2, 2.2, 0.55, Y), CubicBezier([-2.1, 0.1, 0], [-2.8, 0.2, 0], [-2.7, 0.9, 0], [-2.3, 0.7, 0], stroke_color=dark, stroke_width=10))


def pie():
    """A cake cut in two unequal shares."""
    return VGroup(Sector(radius=2.1, start_angle=PI / 2, angle=1.5 * PI, fill_color=B, fill_opacity=1, stroke_width=0), Sector(radius=2.1, start_angle=0, angle=PI / 2, fill_color=Y, fill_opacity=1, stroke_width=0).shift([0.22, 0.22, 0]))


def star():
    return Star(5, outer_radius=2.1, inner_radius=0.95, stroke_width=0, fill_color=Y, fill_opacity=1)


def family():
    """Two grown-ups and two children."""
    from .industry.draw import person

    ms = [person(h, color=k) for h, k in ((3.4, B), (1.9, Y), (1.5, G), (3.1, R))]
    return VGroup(*ms).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)


def wallet():
    return VGroup(r(-0.2, 0.95, 3.2, 1.3, "#6FBF8B", rad=0.06), r(0, -0.25, 4.4, 2.9, "#8A5A34", rad=0.3), r(1.5, -0.2, 1.7, 0.95, "#6B4426", rad=0.25), c(1.15, -0.2, 0.2, Y))


def bus():
    return VGroup(r(0, 0.2, 6.0, 2.7, "#3F7FC4", rad=0.35), *[r(x, 0.65, 0.95, 0.95, "#CFEAFB", rad=0.08) for x in (-2.2, -1.1, 0.0, 1.1)], r(2.3, 0.35, 0.85, 1.6, "#CFEAFB", rad=0.08), r(-0.55, -0.45, 4.5, 0.2, W, rad=0.05),
                  *[VGroup(c(x, -1.15, 0.52, "#1C232E", L, 6), c(x, -1.15, 0.2, L)) for x in (-1.7, 1.6)])


def fuel_pump():
    return VGroup(r(-0.5, 0.1, 2.3, 3.6, R, rad=0.2), r(-0.5, 0.95, 1.6, 1.05, "#CFEAFB", rad=0.08), r(-0.5, -1.95, 3.0, 0.4, L, rad=0.08), p([(0.65, -0.6), (1.35, -0.6), (1.35, -1.3), (2.0, -1.3), (2.0, 1.0), (1.4, 1.6)], L, 11))


def crown():
    return VGroup(p([(-2.2, -1.1), (-2.5, 1.2), (-1.1, 0.1), (0, 1.8), (1.1, 0.1), (2.5, 1.2), (2.2, -1.1)], Y, 0, Y), r(0, -1.3, 4.4, 0.6, "#D9A93C", rad=0.08), *[c(x, y, 0.27, k) for x, y, k in ((-2.5, 1.4, R), (0, 2.0, B), (2.5, 1.4, R))])


def kidney():
    """Two kidneys."""
    k = "#C9584F"
    one = VGroup(Ellipse(width=1.7, height=3.0, stroke_width=0, fill_color=k, fill_opacity=1), c(0.85, 0.0, 0.62, BG), CubicBezier([0.3, 0, 0], [0.9, -0.2, 0], [0.85, -1.2, 0], [0.85, -2.3, 0], stroke_color=Y, stroke_width=11))
    return VGroup(one.copy().shift(LEFT * 1.35), one.copy().flip(UP).move_to([1.35, one.get_y(), 0]))


def bug():
    """A six-legged insect."""
    return VGroup(*[ln((0, y), (s * 1.7, y + d), L, 8) for y, d in ((0.5, 0.7), (-0.2, 0.0), (-0.9, -0.7)) for s in (-1, 1)], *[ln((0, 1.4), (s * 0.7, 2.4), L, 7) for s in (-1, 1)], Ellipse(width=1.9, height=2.9, stroke_width=0, fill_color=R, fill_opacity=1).shift(DOWN * 0.3),
                  c(0, 1.35, 0.6, D), ln((0, 0.95), (0, -1.7), BG, 7), *[c(x, y, 0.2, BG) for x, y in ((-0.45, 0.2), (0.45, 0.2), (-0.45, -0.8), (0.45, -0.8))])


def bee():
    return VGroup(*[Ellipse(width=1.3, height=2.1, stroke_width=0, fill_color="#CFEAFB", fill_opacity=0.85).rotate(a).move_to([x, 1.2, 0]) for x, a in ((-0.7, 0.35), (0.35, -0.35))], Ellipse(width=3.6, height=2.0, stroke_width=0, fill_color=Y, fill_opacity=1),
                  *[r(x, 0, 0.36, h, BG, rad=0.1) for x, h in ((-0.95, 1.65), (-0.2, 1.9), (0.55, 1.8))], c(1.75, 0.1, 0.62, D), c(1.95, 0.25, 0.12, W), p([(-1.75, 0.2), (-2.35, 0), (-1.75, -0.2)], D, 0, D))


def safe():
    """A bank's safe."""
    return VGroup(*[r(x, -2.0, 0.6, 0.5, D, rad=0.05) for x in (-1.3, 1.3)], r(0, 0, 4.0, 3.8, L, rad=0.25), r(0, 0, 3.3, 3.1, "#5D6B7E", rad=0.15), c(0.1, 0, 0.8, L, W, 7), *[ln((0.1, 0), (0.1 + 1.1 * np.cos(a), 1.1 * np.sin(a)), W, 9) for a in (PI / 2, PI / 2 + TAU / 3, PI / 2 + 2 * TAU / 3)], r(-1.3, 0, 0.22, 1.1, W, rad=0.06))


def lifebuoy():
    return VGroup(Annulus(inner_radius=1.0, outer_radius=2.0, stroke_width=0, fill_color=W, fill_opacity=1), *[AnnularSector(inner_radius=1.0, outer_radius=2.0, start_angle=a - 0.38, angle=0.76, stroke_width=0, fill_color=R, fill_opacity=1) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)])


def gift():
    return VGroup(r(0, -0.8, 3.4, 2.4, B, rad=0.08), r(0, 0.6, 3.9, 0.7, "#3F9FD0", rad=0.08), r(0, -0.5, 0.6, 3.0, Y, rad=0.02), *[Ellipse(width=1.5, height=0.8, stroke_color=Y, stroke_width=12).rotate(-s * 0.45).move_to([s * 0.75, 1.35, 0]) for s in (-1, 1)])


def plug():
    """A mains plug."""
    return VGroup(*[r(x, 1.65, 0.36, 1.2, L, rad=0.06) for x in (-0.65, 0.65)], r(0, 0.6, 2.7, 1.0, W, rad=0.12), p([(-1.35, 0.3), (1.35, 0.3), (0.55, -1.0), (-0.55, -1.0)], W, 0, W), ln((0, -1.0), (0, -2.4), L, 15))


def lighthouse():
    return VGroup(p([(0.3, 1.75), (3.1, 2.6), (3.1, 0.9)], Y, 0, Y, o=0.55), p([(-1.0, -2.0), (1.0, -2.0), (0.6, 1.2), (-0.6, 1.2)], W, 0, W), *[p([(-w1, y1), (w1, y1), (w2, y2), (-w2, y2)], R, 0, R) for w1, y1, w2, y2 in ((0.93, -1.4), (0.82, -0.6)) and ((0.93, -1.4, 0.82, -0.6), (0.73, 0.15, 0.63, 0.95))],
                  r(0, 1.3, 1.7, 0.2, D), r(0, 1.75, 0.8, 0.75, Y, rad=0.05), p([(-0.6, 2.1), (0.6, 2.1), (0, 2.7)], R, 0, R), ln((-2.4, -2.05), (2.4, -2.05), L, 11))


def anchor():
    return VGroup(ring_(0, 1.85, 0.45, L, 13), ln((0, 1.4), (0, -1.9), L, 17), ln((-1.0, 0.8), (1.0, 0.8), L, 15), Arc(radius=1.9, start_angle=PI + 0.25, angle=PI - 0.5, stroke_color=L, stroke_width=17), *[p([(s * 2.35, -0.75), (s * 1.75, 0.15), (s * 1.3, -0.85)], L, 0, L) for s in (-1, 1)])


def deal():
    """Two people and what they agree on, half way between them."""
    from .industry.draw import person

    return VGroup(person(2.9, color=B).move_to([-2.0, 0, 0]), person(2.9, color=O).move_to([2.0, 0, 0]), ln((-1.2, -0.1), (1.2, -0.1), L, 9), c(0, -0.1, 0.55, Y))


def swap():
    """An exchange: one arrow each way."""
    return VGroup(ar((-2.2, 0.75), (2.2, 0.75), G, 17, 0.8), ar((2.2, -0.75), (-2.2, -0.75), B, 17, 0.8))


def wedge():
    """Supply and demand with the lost triangle shaded: the waste of a wrong price."""
    return VGroup(p([(-0.7, 0.62), (-0.7, -0.62), (0, 0)], R, 0, R), ax(), p([(-1.9, 1.7), (1.9, -1.7)], B, 13), p([(-1.9, -1.7), (1.9, 1.7)], O, 13), ln((-0.7, 0.62), (-0.7, -0.62), W, 7))


def baseball():
    return VGroup(c(0.3, 0.5, 1.75, W), *[Arc(radius=1.6, start_angle=a - 0.85, angle=1.7, arc_center=[0.3 + d, 0.5, 0], stroke_color=R, stroke_width=8) for a, d in ((0, -2.2), (PI, 2.2))], ln((-2.6, -2.1), (0.4, -1.75), O, 34))


def boxplot():
    """A box-and-whisker plot with one point out on its own."""
    return VGroup(ln((-2.6, 0), (-1.2, 0), W, 11), ln((1.0, 0), (1.9, 0), W, 11), *[ln((x, -0.5), (x, 0.5), W, 11) for x in (-2.6, 1.9)], r(-0.1, 0, 2.2, 1.7, B, rad=0.04), ln((0.2, -0.85), (0.2, 0.85), BG, 13), c(2.7, 0, 0.2, Y))


def crab():
    k = "#E0653A"
    return VGroup(*[ln((s * 1.2, -0.3), (s * x, y), k, 13) for s in (-1, 1) for x, y in ((2.6, -0.1), (2.5, -0.9), (2.0, -1.5))], *[p([(s * 1.0, 0.4), (s * 1.9, 1.0), (s * 1.7, 1.6)], k, 13) for s in (-1, 1)], *[Sector(radius=0.65, start_angle=PI / 2 + 0.45, angle=TAU - 0.9, fill_color=k, fill_opacity=1, stroke_width=0).shift([s * 1.7, 1.9, 0]) for s in (-1, 1)],
                  Ellipse(width=3.2, height=2.0, stroke_width=0, fill_color=k, fill_opacity=1).shift(DOWN * 0.2), *[VGroup(ln((s * 0.4, 0.6), (s * 0.45, 1.2), k, 9), c(s * 0.45, 1.25, 0.2, W), c(s * 0.45, 1.25, 0.09, BG)) for s in (-1, 1)])


def monkey():
    k, t = "#8A5A34", "#E9C39B"
    return VGroup(*[c(x, 0.3, 0.75, k) for x in (-1.75, 1.75)], *[c(x, 0.3, 0.42, t) for x in (-1.75, 1.75)], c(0, 0.2, 1.8, k), *[c(x, 0.55, 0.72, t) for x in (-0.55, 0.55)],
                  Ellipse(width=2.7, height=1.7, stroke_width=0, fill_color=t, fill_opacity=1).shift(DOWN * 0.65), *[c(x, 0.6, 0.24, BG) for x in (-0.55, 0.55)], *[c(x, -0.35, 0.07, BG) for x in (-0.18, 0.18)],
                  Arc(radius=0.75, start_angle=PI + 0.5, angle=PI - 1.0, arc_center=[0, -0.35, 0], stroke_color=BG, stroke_width=8))


def coins_up():
    g = VGroup()
    for k, n in enumerate((1, 2, 4, 7)):
        g.add(*[r(-2.3 + 1.5 * k, -2.0 + 0.55 * j, 1.3, 0.46, Y if j % 2 else O, rad=0.2) for j in range(n)])
    return VGroup(g, ln((-3.2, -2.35), (3.2, -2.35), L, 8))


def towers():
    g = VGroup(ln((-3.1, -2.4), (3.1, -2.4), L, 8))
    for x, w, h, col in ((-2.5, 0.8, 1.6, L), (-1.55, 0.9, 3.2, B), (-0.55, 0.8, 4.6, W), (0.4, 0.9, 3.8, O), (1.4, 0.9, 2.6, B), (2.4, 0.9, 1.4, L)):
        g.add(r(x, -2.4 + h / 2, w, h, col, rad=0.04), *[r(x + d * w * 0.22, -2.4 + v, 0.15, 0.2, BG, rad=0.01) for v in np.arange(0.4, h - 0.2, 0.48) for d in (-1, 1)])
    return g


def world(color=L):
    from explainer.industry import draw
    return VGroup(*draw.world_map()[:-1]).set_stroke(width=0).set_fill(color, 1)      # the last is its frame


def span():
    cable = lambda x: -0.2 + 0.42 * x * x if abs(x) < 1.6 else 0.88 - 0.95 * (abs(x) - 1.6)   # noqa: E731
    return VGroup(*[ln((x, cable(x)), (x, -0.55), L, 6) for x in np.arange(-2.8, 2.9, 0.4)], f(cable, -3, 3, O, 14), *[r(x, 0, 0.36, 3.6, O, rad=0.04) for x in (-1.6, 1.6)],
                  r(0, -0.65, 6.2, 0.28, W, rad=0.03), f(lambda x: -1.9 + 0.12 * np.sin(5 * x), -3, 3, B, 16))


def heights():
    return VGroup(ln((-3.1, -2.2), (3.1, -2.2), L, 8), *[man(x, -2.2 + 0.5 * h * 0.92, h, col) for x, h, col in ((-2.7, 0.7, L), (-2.05, 1.0, L), (-1.3, 1.35, L), (-0.4, 1.8, B), (0.75, 2.6, B), (2.4, 4.7, Y))])


def euro():
    return VGroup(c(0, 0, 2.6, B), ring_(0, 0, 2.2, W, 8), t("€", 230, W))


def hubs():
    q = [(2.4 * np.cos(a), 2.4 * np.sin(a)) for a in np.arange(9) * 2 * PI / 9]
    return VGroup(*[ln((0, 0), v, L, 12) for v in q], *[c(*v, 0.42, B) for v in q], c(0, 0, 1.15, Y), t("1", 100, BG))


def bucket():
    return VGroup(ln((0.6, -0.4), (2.2, 3.0), "#C08A4E", 24), p([(-1.9, 0.4), (1.9, 0.4), (1.5, -2.2), (-1.5, -2.2)], Y, 0, Y), r(0, 0.45, 4.2, 0.42, O), *[c(x, -2.45, 0.36, L) for x in (-1.0, 1.0)],
                  *[c(x, y, q, W) for x, y, q in ((-1.1, 0.95, 0.38), (-0.4, 1.05, 0.5), (0.35, 0.95, 0.36))])


# ----------------------------------------------------------------------------------------------------- psychology
def head_ruler():
    return VGroup(head(L).shift(0.6 * LEFT), r(2.7, 0, 0.8, 5.2, Y, rad=0.05), *[ln((2.3, y), (2.3 + (0.5 if k % 2 == 0 else 0.3), y), BG, 7)
                                                              for k, y in enumerate(np.linspace(-2.3, 2.3, 11))])


def horse():
    body = blob([(-2.2, 0.4), (-1.9, 0.9), (-0.5, 0.7), (0.9, 0.9), (1.4, 1.9), (1.9, 2.6), (2.15, 2.25), (3.0, 1.35), (2.75, 1.0), (2.1, 1.3),
                 (1.75, 0.3), (1.3, -0.5), (0, -0.6), (-1.5, -0.5), (-2.15, -0.2)], "#B9794B")
    legs = VGroup(*[p(q, "#B9794B", 26) for q in ([(-1.8, -0.2), (-1.95, -1.3), (-1.75, -2.5)], [(-1.25, -0.4), (-1.2, -1.4), (-1.3, -2.5)],
                                                 [(0.8, -0.4), (0.85, -1.4), (0.75, -2.5)], [(1.35, -0.2), (2.1, -0.9), (1.7, -1.7)])])
    return VGroup(p([(-2.1, 0.6), (-2.8, 0.1), (-2.7, -1.2)], BG, 0), p([(-2.1, 0.65), (-2.7, 0.2), (-2.75, -1.1)], "#6B4226", 24), legs, body,
                  p([(1.75, 2.5), (1.25, 1.7), (0.85, 0.95)], "#6B4226", 24), c(2.2, 1.85, 0.09, BG))


def crystal():
    return VGroup(p([(-1.5, -2.4), (1.5, -2.4), (1.0, -1.5), (-1.0, -1.5)], O, 0, O), c(0, 0.3, 2.1, V), c(-0.7, 1.05, 0.45, W, o=0.55),
                  *[Triangle(color=Y, fill_opacity=1, stroke_width=0).scale(s).move_to([x, y, 0]) for x, y, s in ((0.5, 0.2, 0.35), (-0.4, -0.5, 0.22), (0.9, -0.7, 0.18))])


def neuron():
    g = VGroup()
    for a in np.linspace(0.9, 2 * PI - 0.9, 6):
        q = np.array([-1.7 + 1.5 * np.cos(a), 1.5 * np.sin(a)])
        g.add(ln((-1.7, 0), q, B, 16), ln(q, q + 0.7 * np.array([np.cos(a + 0.5), np.sin(a + 0.5)]), B, 10), ln(q, q + 0.7 * np.array([np.cos(a - 0.5), np.sin(a - 0.5)]), B, 10))
    g.add(ln((-1.7, 0), (2.3, 0), B, 14), *[r(x, 0, 0.75, 0.5, W, rad=0.24) for x in (-0.3, 0.6, 1.5)], c(-1.7, 0, 0.72, B), c(-1.7, 0, 0.3, Y),
          *[ln((2.3, 0), (3.0, y), B, 10) for y in (0.8, 0, -0.8)], *[c(3.05, y, 0.17, Y) for y in (0.8, 0, -0.8)])
    return g


def synapse():
    top = blob([(-0.6, 3), (-0.6, 1.8), (-1.9, 0.9), (0, 0.55), (1.9, 0.9), (0.6, 1.8), (0.6, 3)], B)
    bot = blob([(-0.6, -3), (-0.6, -1.9), (-2.2, -1.2), (0, -0.85), (2.2, -1.2), (0.6, -1.9), (0.6, -3)], V)
    return VGroup(top, bot, *[c(x, y, 0.13, Y) for x, y in ((-1.1, 0.25), (-0.4, 0.1), (0.35, 0.22), (1.0, 0.1), (-0.8, -0.35), (0.0, -0.3), (0.75, -0.4))])


def brain(color="#F49AC1"):
    b = blob([(-2.6, 0), (-2.4, 1.3), (-1.2, 2.1), (0.3, 2.2), (1.8, 1.6), (2.6, 0.4), (2.2, -0.7), (1.0, -1.0), (0.6, -1.6), (-0.8, -1.3), (-2.0, -1.0)], color)
    fold = [[(-1.8, 0.9), (-1.0, 0.5), (-1.3, -0.3)], [(-0.6, 1.8), (-0.3, 0.9), (0.4, 0.8), (0.3, 0.0)], [(1.0, 1.5), (0.9, 0.7), (1.7, 0.4)],
            [(-0.7, -0.2), (0.1, -0.7), (1.2, -0.3)], [(-2.0, 0.0), (-1.5, -0.6)]]
    g = VGroup(b)
    for q in fold:
        m = VMobject(stroke_color=BG, stroke_width=9)
        g.add(m.set_points_smoothly([np.array([*v, 0]) for v in q]))
    return VGroup(g, r(0.35, -2.0, 0.6, 1.1, color, rad=0.2))


def brain_rod():
    return VGroup(head(L), p([(-1.9, -1.9), (0.9, 3.0)], R, 30), p([(0.72, 2.75), (0.98, 3.2)], W, 14))


def fish():
    """A live fish; the salmon of the brain scanner is `dead_fish`."""
    fin, body = "#F2A93B", "#FFC857"
    return VGroup(blob([(1.9, 0), (3.1, 1.15), (2.7, 0), (3.1, -1.15)], fin), blob([(-0.7, 0.9), (0.2, 1.75), (1.1, 0.75)], fin),
                  blob([(-3, 0), (-1.7, 1.05), (0.2, 1.15), (2.2, 0.2), (2.2, -0.2), (0.2, -1.15), (-1.7, -1.05)], body),
                  blob([(-0.6, -0.1), (0.35, -0.2), (0.15, -0.75), (-0.55, -0.45)], fin),
                  Arc(radius=0.85, start_angle=-0.8, angle=1.6, color=fin, stroke_width=8).move_to([-1.2, 0, 0]),
                  c(-2.15, 0.28, 0.24, W), c(-2.2, 0.28, 0.12, BG))


def dead_fish():
    """The dead salmon whose brain scan lit up."""
    return VGroup(p([(2.0, 0), (3.1, 1.1), (2.8, 0), (3.1, -1.1)], "#FF8A73", 0, "#FF8A73"),
                  blob([(-3, 0), (-1.7, 1.05), (0.2, 1.2), (2.2, 0.15), (2.2, -0.15), (0.2, -1.2), (-1.7, -1.05)], "#FF8A73"),
                  p([(-0.3, 1.1), (0.4, 1.8), (1.0, 0.85)], "#FF8A73", 0, "#FF8A73"), Arc(radius=0.9, start_angle=-0.8, angle=1.6, color=BG, stroke_width=8).move_to([-1.35, 0, 0]),
                  p([(-2.4, 0.42), (-2.05, 0.08)], BG, 9), p([(-2.4, 0.08), (-2.05, 0.42)], BG, 9), c(0.3, 0.1, 0.42, Y), c(0.95, -0.2, 0.25, R))


def whale():
    body = "#6FA8DC"
    tail = blob([(2.3, 0.35), (2.75, 1.25), (3.6, 1.75), (3.25, 1.05), (3.3, 0.45), (2.7, 0.05)], body)
    hull = blob([(-3.1, -0.1), (-2.9, 0.95), (-1.6, 1.35), (0.2, 1.05), (1.7, 0.45), (2.6, 0.55), (2.75, 0.2), (1.9, -0.55), (0.2, -1.05),
                 (-1.8, -1.1), (-2.9, -0.75)], body)
    belly = blob([(-3.0, -0.35), (-1.7, -0.4), (-0.2, -0.55), (1.2, -0.62), (0.2, -1.02), (-1.8, -1.07), (-2.85, -0.75)], "#DCE9F5")
    fin = blob([(-0.9, -0.45), (-0.1, -0.5), (0.35, -1.35), (-0.4, -1.1)], "#4F86BD")
    spout = VGroup(*[p([(-1.7, 1.55), (-1.7 + 0.25 * d, 2.15), (-1.7 + 0.75 * d, 2.3), (-1.7 + 1.0 * d, 2.0)], B, 10) for d in (-1, 1)])
    return VGroup(tail, hull, belly, fin, spout, c(-2.05, 0.15, 0.13, BG))


def helix():
    g = VGroup()
    for y in np.linspace(-2.6, 2.6, 14):
        a = 1.4 * np.sin(1.75 * y)
        g.add(ln((-a, y), (a, y), [Y, G, V, O][int(round(y * 3)) % 4], 10))
    a = p([(1.4 * np.sin(1.75 * y), y) for y in np.linspace(-2.8, 2.8, 90)], B, 18)
    b = p([(-1.4 * np.sin(1.75 * y), y) for y in np.linspace(-2.8, 2.8, 90)], R, 18)
    return VGroup(g, a, b).rotate(-0.35)


def clock():
    return VGroup(c(0, 0, 2.6, W, L, 16), *[ln((2.05 * np.cos(a), 2.05 * np.sin(a)), (2.35 * np.cos(a), 2.35 * np.sin(a)), BG, 9)
                                          for a in np.arange(12) * PI / 6], ln((0, 0), (0, 1.75), BG, 18), ln((0, 0), (1.15, -0.65), R, 18), c(0, 0, 0.22, BG))


def weights():
    def w(x, s, col):
        return VGroup(p([(x - s, -1.8), (x - 0.7 * s, 0.4 * s), (x + 0.7 * s, 0.4 * s), (x + s, -1.8)], col, 0, col), ring_(x, 0.4 * s + 0.35, 0.36, col, 16))
    return VGroup(w(-1.6, 1.25, B), w(1.6, 1.32, R), ln((-3.1, -1.85), (3.1, -1.85), L, 9))


def radar():
    return VGroup(c(0, 0, 2.7, "#0C2A1C", G, 12), *[ring_(0, 0, q, "#2C7A52", 5) for q in (0.9, 1.8)],
                  p([(0, 0), (2.6 * np.cos(1.2), 2.6 * np.sin(1.2)), (2.6 * np.cos(0.8), 2.6 * np.sin(0.8))], G, 0, G, o=0.35), ln((0, 0), (2.6 * np.cos(1.2), 2.6 * np.sin(1.2)), G, 12),
                  c(1.1, 0.8, 0.2, W), t("?", 70, Y, -1.0, -0.9))


def two_squares():
    g = VGroup(r(-1.45, 0, 2.9, 4.2, "#22272F", rad=0.01), r(1.45, 0, 2.9, 4.2, "#D9DEE5", rad=0.01))
    return VGroup(g, r(-1.45, 0, 1.3, 1.3, "#848B96", rad=0.01), r(1.45, 0, 1.3, 1.3, "#848B96", rad=0.01))


def wave():
    return VGroup(f(lambda x: 0.8 * np.sin(4 * x) + 0.7 * np.sin(6 * x + 0.4), -3, 3, B, 12), DashedLine([-3, -2.1, 0], [3, -2.1, 0], color=Y, stroke_width=16, dash_length=0.35))


def bell_ring():
    return VGroup(blob([(-2.1, -1.4), (-1.5, -0.7), (-1.3, 0.8), (0, 2.0), (1.3, 0.8), (1.5, -0.7), (2.1, -1.4)], Y), r(0, -1.45, 4.5, 0.36, Y), c(0, -1.95, 0.42, O), c(0, 2.15, 0.28, Y),
                  *[Arc(radius=q, start_angle=s - 0.35, angle=0.7, color=W, stroke_width=11) for q in (2.6, 3.1) for s in (0.5, PI - 0.5)])


def spike():
    g = VGroup(ln((-3, -1.7), (3.1, -1.7), L, 6))
    h = [0.3, 0.4, 0.3, 0.35, 0.4, 0.3, 3.8, 3.2, 1.1, 0.4, 0.3, 0.35, 0.3]
    return VGroup(g, *[r(-2.7 + 0.45 * k, -1.7 + v / 2, 0.3, v, Y if v > 1 else B, rad=0.02) for k, v in enumerate(h)])


def ball_pass():
    b = VGroup(c(0, 0, 1.5, O), ln((-1.5, 0), (1.5, 0), BG, 8), ln((0, -1.5), (0, 1.5), BG, 8), Arc(radius=1.35, start_angle=-0.85, angle=1.7, color=BG, stroke_width=8).move_to([-0.85, 0, 0]),
               Arc(radius=1.35, start_angle=PI - 0.85, angle=1.7, color=BG, stroke_width=8).move_to([0.85, 0, 0]))
    gor = VGroup(blob([(-1.6, -2.4), (-1.9, -0.6), (-1.1, 0.7), (-0.75, 1.6), (0, 2.05), (0.75, 1.6), (1.1, 0.7), (1.9, -0.6), (1.6, -2.4)], "#2B313B", L, 7),
                 c(-0.28, 1.3, 0.09, W), c(0.28, 1.3, 0.09, W))
    return VGroup(gor.shift(0.9 * RIGHT + 0.2 * UP), b.scale(0.8).shift(1.7 * LEFT + 1.0 * DOWN))


def slots():
    g = VGroup()
    for k in range(7):
        on = k < 4
        x, y = (-2.25 + 1.5 * (k % 4), 0.9) if k < 4 else (-1.5 + 1.5 * (k - 4), -0.9)
        g.add(r(x, y, 1.25, 1.45, [R, Y, G, B][k] if on else None, None if on else D))
    return g


def crash():
    def car(x, d, col):
        q = [(-1.5, -0.6), (-1.5, 0.0), (-0.9, 0.15), (-0.5, 0.8), (0.55, 0.8), (0.95, 0.15), (1.5, 0.0), (1.5, -0.6)]
        return VGroup(p([(x + d * a, b) for a, b in q], col, 0, col), c(x - 0.85, -0.65, 0.36, W), c(x + 0.85, -0.65, 0.36, W))
    burst = [(0.95 * (1 if k % 2 else 0.45) * np.cos(k * PI / 8), 0.35 + 1.4 * (1 if k % 2 else 0.5) * np.sin(k * PI / 8)) for k in range(16)]
    return VGroup(car(-1.75, 1, B), car(1.75, -1, R), p(burst, Y, 0, Y), ln((-3.2, -1.05), (3.2, -1.05), L, 8))


def penguin():
    return VGroup(blob([(-1.4, -2.2), (-1.55, 0), (-0.9, 1.7), (0, 2.5), (0.9, 1.7), (1.55, 0), (1.4, -2.2), (0, -2.45)], "#333C4A", L, 5),
                  blob([(-0.95, -2.1), (-1.0, -0.3), (-0.5, 0.8), (0, 1.0), (0.5, 0.8), (1.0, -0.3), (0.95, -2.1), (0, -2.3)], W), c(-0.38, 1.55, 0.13, W), c(0.38, 1.55, 0.13, W),
                  p([(-0.3, 1.25), (0.3, 1.25), (0, 0.8)], O, 0, O), *[Ellipse(width=1.0, height=0.4, stroke_width=0, fill_color=O, fill_opacity=1).move_to([x, -2.5, 0]) for x in (-0.6, 0.6)],
                  blob([(-1.45, 0.6), (-2.1, -0.6), (-1.9, -1.2), (-1.4, -0.5)], "#333C4A", L, 5), blob([(1.45, 0.6), (2.1, -0.6), (1.9, -1.2), (1.4, -0.5)], "#333C4A", L, 5))


def speech():
    return VGroup(r(0, 0.4, 5.6, 3.4, G, rad=0.5), p([(-1.5, -1.2), (-0.4, -1.2), (-1.7, -2.5)], G, 0, G), *[c(x, 0.4, 0.34, BG) for x in (-1.3, 0, 1.3)])


def four_cards():
    return VGroup(*[VGroup(r(x, y, 2.2, 2.7, W, rad=0.15), t(s, 105, BG, x, y)) for s, x, y in (("E", -1.3, 1.5), ("K", 1.3, 1.5), ("4", -1.3, -1.5), ("7", 1.3, -1.5))])


def dots_motion():
    rng = np.random.default_rng(4)
    g = VGroup(c(0, 0, 2.8, "#161C26"))
    while len(g) < 24:
        x, y = rng.uniform(-2.3, 2.3, 2)
        if x * x + y * y < 5.4 and all(np.hypot(x - m.get_x(), y - m.get_y()) > 0.62 for m in g[1:]):
            g.add(c(x, y, 0.13, W) if len(g) > 11 else VGroup(c(x, y, 0.17, Y), ln((x - 0.5, y), (x, y), Y, 7)).move_to([x, y, 0]))
        elif len(g) > 20:
            break
    return VGroup(g, ar((-3.0, -3.1), (3.0, -3.1), Y, 16, 0.55))


def prospect():
    return VGroup(ln((-3, 0), (3, 0), L, 6), ln((0, -2.6), (0, 2.6), L, 6), f(lambda x: 1.15 * x ** 0.55, 0, 2.9, G, 18), f(lambda x: -1.75 * (-x) ** 0.4, -2.9, 0, R, 18))


def eye_crossed():
    return VGroup(eye(), ln((-2.5, -2.1), (2.5, 2.1), BG, 44), ln((-2.5, -2.1), (2.5, 2.1), R, 22))


def lever():
    return VGroup(r(0, -1.7, 4.6, 1.0, D), ln((0, -1.4), (1.5, 1.6), L, 24), c(1.55, 1.7, 0.6, R), c(-1.4, -0.7, 0.3, Y))


def bear():
    return VGroup(c(-1.5, 1.6, 0.75, "#8A5A3B"), c(1.5, 1.6, 0.75, "#8A5A3B"), c(-1.5, 1.6, 0.38, "#C99A72"), c(1.5, 1.6, 0.38, "#C99A72"), c(0, 0, 2.2, "#8A5A3B"),
                  Ellipse(width=2.1, height=1.6, stroke_width=0, fill_color="#C99A72", fill_opacity=1).move_to([0, -0.75, 0]), Ellipse(width=0.75, height=0.5, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([0, -0.4, 0]),
                  c(-0.8, 0.5, 0.2, BG), c(0.8, 0.5, 0.2, BG), p([(-0.55, -1.0), (-0.3, -1.25), (0, -1.0), (0.3, -1.25), (0.55, -1.0)], BG, 9), p([(-1.15, 1.05), (-0.55, 0.85)], BG, 11), p([(1.15, 1.05), (0.55, 0.85)], BG, 11))


def growth_line():
    return VGroup(ax(), f(lambda x: -1.9 + 4.2 * (1 - np.exp(-(x + 3) / 1.6)), -3, 3, G, 16), f(lambda x: -1.9 + 2.2 * (1 - np.exp(-(x + 3) / 1.6)), -3, 3, R, 16),
                  DashedLine([-1.2, -2, 0], [-1.2, 2.5, 0], color=Y, stroke_width=10))


def matrix_puzzle():
    g = VGroup()
    for i in range(3):
        for j in range(3):
            x, y = -1.75 + 1.75 * j, 1.75 - 1.75 * i
            g.add(r(x, y, 1.6, 1.6, D))
            if i == j == 2:
                g.add(t("?", 80, Y, x, y))
            else:
                m = (c(0, 0, 0.36, B), r(0, 0, 0.66, 0.66, B, rad=0.02), Triangle(color=B, fill_opacity=1, stroke_width=0).scale(0.42))[(i + j) % 3]
                g.add(*[m.copy().scale(1.05 if i == 0 else 0.55).move_to([x + dx, y + dy, 0]) for dx, dy in (((0, 0),), ((-0.33, 0), (0.33, 0)), ((-0.33, -0.28), (0.33, -0.28), (0, 0.33)))[i]])
    return g


def big_five():
    v = [0.9, 0.55, 0.75, 0.35, 0.65]
    pt = lambda k, q: (2.6 * q * np.sin(2 * PI * k / 5), 2.6 * q * np.cos(2 * PI * k / 5))   # noqa: E731
    return VGroup(*[p([pt(k, q) for k in range(5)], D, 7, close=True) for q in (0.33, 0.66, 1.0)], *[ln((0, 0), pt(k, 1), D, 6) for k in range(5)],
                  p([pt(k, q) for k, q in enumerate(v)], Y, 12, Y, o=0.55), *[c(*pt(k, q), 0.2, W) for k, q in enumerate(v)])


def shock():
    g = VGroup(r(0, 0, 6.0, 3.2, D))
    for k in range(6):
        x = -2.4 + 0.96 * k
        g.add(r(x, -0.55, 0.3, 1.0, L), c(x, 0.75, 0.22, [G, G, Y, O, R, R][k]))
    return VGroup(g, p([(0.3, 2.8), (-0.8, 1.2), (-0.1, 1.2), (-0.5, -0.2), (0.9, 1.6), (0.15, 1.6), (0.7, 2.8)], BG, 14, Y).scale(1.25).move_to([0, 0.3, 0]))


def two_crowds():
    g = VGroup()
    for s, col in ((-1, B), (1, R)):
        for x, y, h in ((1.0, 0.6, 2.0), (2.4, 0.6, 2.0), (1.7, -0.9, 2.5)):
            g.add(man(s * x, y, h, col))
    return VGroup(g, DashedLine([0, -2.4, 0], [0, 2.4, 0], color=W, stroke_width=10, dash_length=0.3))


def door():
    return VGroup(r(0, 0, 3.4, 5.4, L, rad=0.05), r(0, -0.05, 2.9, 5.0, D, rad=0.03), r(0, 1.2, 1.6, 1.4, Y, rad=0.03), *[ln((x, 0.5), (x, 1.9), BG, 11) for x in (-0.4, 0, 0.4)], c(1.05, -0.5, 0.2, Y))


def cloud(x=0.0, y=0.0, k=1.0, color=L):
    return VGroup(*[c(x + a * k, y + b * k, q * k, color) for a, b, q in ((-1.7, -0.2, 0.95), (-0.5, 0.5, 1.3), (0.95, 0.25, 1.1), (1.95, -0.35, 0.8))], r(x + 0.1 * k, y - 0.75 * k, 4.4 * k, 0.8 * k, color, rad=0.4 * k))


def cloud_head():
    return VGroup(man(0, -1.5, 2.8, W), cloud(0, 1.4, 0.95, "#5C687A"), *[ln((x, 0.1), (x - 0.25, -0.6), B, 11) for x in (-1.9, -1.2, 1.3, 2.0)])


def hollow_mask():
    return VGroup(Ellipse(width=3.8, height=5.2, stroke_color=O, stroke_width=22, fill_color="#5A3B1E", fill_opacity=1), *[Ellipse(width=0.95, height=0.5, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([x, 0.6, 0]) for x in (-0.8, 0.8)],
                  p([(0, 0.6), (-0.3, -0.5), (0.25, -0.5)], O, 11), Arc(radius=0.9, start_angle=PI + 0.6, angle=PI - 1.2, color=O, stroke_width=14).move_to([0, -1.45, 0]))


def two_chairs():
    def chair(d, col):
        return VGroup(p([(d * 2.6, 1.8), (d * 2.4, -0.4), (d * 0.9, -0.4)], col, 34), ln((d * 2.35, -0.4), (d * 2.55, -2.2), col, 16), ln((d * 1.0, -0.4), (d * 0.85, -2.2), col, 16))
    return VGroup(chair(-1, B), chair(1, O), r(0, 1.9, 1.7, 1.0, W, rad=0.3), p([(-0.4, 1.5), (0.2, 1.5), (-0.5, 0.95)], W, 0, W))


def repeat():
    g = VGroup()
    for a in (0.35, 0.35 + PI):
        g.add(Arc(radius=2.1, start_angle=a, angle=PI - 0.75, color=Y if a < 1 else B, stroke_width=30))
        e = a + PI - 0.75
        q, u, n = np.array([2.1 * np.cos(e), 2.1 * np.sin(e)]), np.array([-np.sin(e), np.cos(e)]), np.array([np.cos(e), np.sin(e)])
        g.add(p([tuple(q + 0.72 * n), tuple(q - 0.72 * n), tuple(q + 1.0 * u)], Y if a < 1 else B, 0, Y if a < 1 else B))
    return g


def latent():
    g = VGroup(*[ar((0, 1.0), (x, -1.0), L, 11) for x in (-2.4, -0.8, 0.8, 2.4)], c(0, 1.7, 1.0, V), t("?", 90, W, 0, 1.7))
    return VGroup(g, *[r(x, -1.65, 1.2, 1.2, B) for x in (-2.4, -0.8, 0.8, 2.4)])


def item_curves():
    s = lambda m: (lambda x: -1.95 + 4.2 / (1 + np.exp(-2.4 * (x - m))))   # noqa: E731
    return VGroup(ax(), f(s(-1.3), -3, 3, G, 16), f(s(0), -3, 3, Y, 16), f(s(1.3), -3, 3, R, 16))


def clipboard():
    return VGroup(r(0, -0.1, 4.0, 5.2, O), r(0, -0.2, 3.4, 4.5, W, rad=0.05), r(0, 2.4, 1.6, 0.65, L), *[VGroup(ring_(-1.1, y, 0.24, BG, 8), r(0.4, y, 1.9, 0.2, L)) for y in (1.2, 0.1, -1.0)], c(-1.1, 0.1, 0.16, R))


def spaghetti():
    rng = np.random.default_rng(2)
    g = VGroup(ax())
    for k in range(6):
        a, b = rng.uniform(-1.6, 2.0), rng.uniform(-0.75, -0.25)
        g.add(p([(x, np.clip(a + b * x + 0.0, -1.9, 2.4)) for x in np.linspace(-1.0 + 0.75 * k - 1.6, 0.6 + 0.75 * k - 1.6, 8)], B, 11).shift(UP * (0.75 * k - 2.0 - 0.0) * 0.55))
    return VGroup(g, f(lambda x: 0.52 * x + 0.1, -2.8, 2.9, Y, 18))


def forest():
    g = VGroup(DashedLine([-0.9, -2.7, 0], [-0.9, 2.7, 0], color=L, stroke_width=8))
    for k, (m, h) in enumerate(((0.3, 1.3), (-0.6, 1.6), (0.9, 0.9), (0.4, 1.9), (0.7, 0.7))):
        y = 2.3 - 0.95 * k
        g.add(ln((m - h, y), (m + h, y), W, 9), r(m, y, 0.34 + 0.5 / h * 0.3, 0.34 + 0.5 / h * 0.3, B, rad=0.02))
    return VGroup(g, p([(-0.05, -2.45), (0.6, -2.1), (1.25, -2.45), (0.6, -2.8)], Y, 0, Y))


def cursor():
    return VGroup(r(0, 0.6, 5.4, 2.2, B, rad=0.5), t("OK", 110, W, -0.4, 0.6), p([(1.1, 0.3), (1.1, -2.6), (1.75, -2.0), (2.15, -2.9), (2.6, -2.7), (2.2, -1.85), (3.1, -1.8)], BG, 10, W))


def envelope():
    return VGroup(r(0, 0, 5.6, 3.7, W, rad=0.12), p([(-2.75, 1.75), (0, -0.4), (2.75, 1.75)], BG, 12), p([(-2.75, -1.75), (-0.75, 0.15)], L, 7), p([(2.75, -1.75), (0.75, 0.15)], L, 7), c(0, -0.45, 0.5, R))


def lineup():
    return VGroup(*[ln((-3.1, y), (3.1, y), D, 8) for y in (-1.4, -0.4, 0.6, 1.6, 2.6)], *[man(x, y - 0.4, 3.4 + 2 * y, col) for x, y, col in ((-2.3, 0, L), (-0.8, 0.2, L), (0.8, 0.05, R), (2.3, 0.15, L))], ln((-3.1, -2.4), (3.1, -2.4), L, 8))


def cell_virus():
    return VGroup(*[VGroup(ln((1.6 * np.cos(a), 1.6 * np.sin(a)), (2.45 * np.cos(a), 2.45 * np.sin(a)), G, 16), c(2.55 * np.cos(a), 2.55 * np.sin(a), 0.32, G)) for a in np.arange(10) * PI / 5],
                  c(0, 0, 1.8, G), c(-0.6, 0.5, 0.35, "#1F7A4B"), c(0.6, -0.2, 0.45, "#1F7A4B"), c(-0.3, -0.8, 0.25, "#1F7A4B"))


def waves_match():
    return VGroup(f(lambda x: 1.0 + 0.8 * np.sin(2.4 * x), -3, 3, Y, 16), f(lambda x: -1.2 + 0.8 * np.sin(2.4 * x) + 0.18 * np.sin(17 * x), -3, 3, B, 12), t("=", 80, W, 0, -0.1).rotate(0))


def brain_grid():
    return VGroup(brain("#8D7BE0"), *[ln((x, -2.6), (x, 2.6), BG, 5) for x in np.arange(-2.4, 2.5, 0.6)], *[ln((-2.8, y), (2.8, y), BG, 5) for y in np.arange(-2.4, 2.5, 0.6)])


def robot_head():
    return VGroup(ln((0, 1.7), (0, 2.6), L, 14), c(0, 2.7, 0.28, R), r(0, 0, 4.6, 3.6, L, rad=0.5), r(0, 0.1, 3.8, 2.6, BG, rad=0.35), c(-0.95, 0.45, 0.42, B), c(0.95, 0.45, 0.42, B), *[r(-0.8 + 0.4 * k, -0.7, 0.22, 0.35, B, rad=0.03) for k in range(5)],
                  r(-2.55, 0, 0.45, 1.3, L), r(2.55, 0, 0.45, 1.3, L))


# ----------------------------------------------------------------------------------------------------- statistics
def hist():
    v = [0.5, 1.1, 2.1, 3.5, 4.1, 3.2, 1.9, 0.9, 0.4]
    return VGroup(*[r(-2.6 + 0.65 * k, -2 + q / 2, 0.56, q, Y if k == 4 else B, rad=0.03) for k, q in enumerate(v)], ln((-3.1, -2), (3.1, -2), L, 8))


def dice():
    def die(x, y, a, n, col, dot):
        pip = {1: [(0, 0)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)]}[n]
        return VGroup(r(0, 0, 2.6, 2.6, col, rad=0.35), *[c(0.72 * u, 0.72 * v, 0.24, dot) for u, v in pip]).rotate(a).move_to([x, y, 0])
    return VGroup(die(-1.35, 0.9, 0.3, 5, W, BG), die(1.35, -0.9, -0.25, 6, R, W))


def matrix():
    g = VGroup(p([(-2.3, 2.5), (-2.8, 2.5), (-2.8, -2.5), (-2.3, -2.5)], W, 14), p([(2.3, 2.5), (2.8, 2.5), (2.8, -2.5), (2.3, -2.5)], W, 14))
    for i in range(4):
        for j in range(4):
            g.add(r(-1.65 + 1.1 * j, 1.65 - 1.1 * i, 0.9, 0.9, Y if i == j else B, o=1.0 if i == j else 0.25 + 0.5 / (1 + abs(i - j))))
    return g


def ellipse_cloud():
    rng = np.random.default_rng(6)
    q = rng.multivariate_normal([0, 0], [[1.4, 1.0], [1.0, 1.1]], 45)
    q = q[np.abs(q).max(axis=1) < 2.7]
    return VGroup(*[Ellipse(width=5.6 * s, height=2.7 * s, color=Y, stroke_width=11).rotate(0.7) for s in (1.05, 0.65)], *[c(*v, 0.12, B) for v in q])


def photo():
    """A printed photograph: a white border, a hill, a tree and the sun."""
    return VGroup(r(0, 0, 4.6, 5.2, W, rad=0.12), r(0, 0.45, 3.9, 3.6, "#7EC8F5"), c(1.1, 1.45, 0.42, Y), Polygon(*[np.array([x, y, 0]) for x, y in ((-1.95, -1.35), (-1.95, -0.5), (-1.2, 0.0), (-0.6, 0.05), (0.3, -0.45), (1.2, -0.2), (1.95, 0.1), (1.95, -1.35))], stroke_width=0, fill_color="#4FA36B", fill_opacity=1),
                  r(-0.9, 0.2, 0.18, 0.9, "#7A5230"), c(-0.9, 0.95, 0.5, "#2F7D4F"))


def magnet():
    """A horseshoe magnet, its poles down, pulling on two filings."""
    return VGroup(Polygon(*[np.array([q * np.cos(a), 0.5 + q * np.sin(a), 0]) for q, way in ((1.975, 1), (1.025, -1)) for a in np.linspace(0, PI, 25)[::way]], stroke_width=0, fill_color=R, fill_opacity=1), r(-1.5, -0.3, 0.95, 1.7, R), r(1.5, -0.3, 0.95, 1.7, R), r(-1.5, -1.4, 0.95, 0.6, W), r(1.5, -1.4, 0.95, 0.6, W),
                  *[ln((x, -2.0), (x, -2.55), Y, 10) for x in (-1.75, -1.25, 1.25, 1.75)])


def rain():
    """A cloud with rain under it."""
    k = "#9AA3B2"
    return VGroup(c(-1.3, 0.9, 0.95, k), c(0.1, 1.45, 1.25, k), c(1.4, 0.95, 0.95, k), r(0.05, 0.45, 3.6, 1.0, k, rad=0.45), *[ln((x, -0.6 - d), (x - 0.35, -1.6 - d), B, 13) for x, d in ((-1.4, 0), (-0.4, 0.5), (0.6, 0), (1.6, 0.5))])


def leaf():
    """A green leaf with its veins."""
    k = "#1E5B38"
    return VGroup(blob([(-2.4, -1.6), (-1.6, 0.6), (0.4, 1.9), (2.5, 2.0), (2.1, -0.1), (0.7, -1.5), (-1.2, -1.9)], "#4FA36B"), ln((-3.0, -2.3), (1.9, 1.5), k, 11),
                  *[ln((x, y), (x + dx, y + dy), k, 7) for x, y, dx, dy in ((-1.1, -0.85, -0.1, 1.2), (0.1, 0.1, 0.0, 1.2), (-0.5, -0.4, 1.2, -0.3), (0.7, 0.55, 1.1, -0.2))])


def syringe():
    """A syringe, needle to the left."""
    return VGroup(ln((-3.2, 0), (-1.7, 0), L, 7), r(-1.55, 0, 0.35, 0.6, L), r(0.0, 0, 2.9, 1.1, "#DDE6F0", rad=0.1), r(-0.55, 0, 1.7, 0.86, B, rad=0.05), r(0.42, 0, 0.22, 0.86, D),
                  ln((0.5, 0), (2.5, 0), L, 14), r(1.55, 0, 0.18, 1.7, L), r(2.55, 0, 0.22, 1.1, L), *[ln((x, 0.5), (x, 0.22), D, 5) for x in (-1.0, -0.5, 0.0, 0.5, 1.0)])


def sieve():
    """A filter: many dots go in at the top of a funnel, few come out. (`funnel` is the funnel plot.)"""
    dots = [(-1.7, 2.35), (-1.0, 2.7), (-0.3, 2.3), (0.4, 2.75), (1.1, 2.35), (1.8, 2.65), (-1.2, 1.75), (0.0, 1.7), (1.2, 1.75)]
    return VGroup(blob([(-2.5, 1.2), (2.5, 1.2), (0.5, -0.8), (0.5, -1.9), (-0.5, -1.5), (-0.5, -0.8)], "#8FA3BF"), *[c(x, y, 0.24, (R, B, L)[k % 3]) for k, (x, y) in enumerate(dots)], c(0, -2.25, 0.24, G), c(0, -2.95, 0.24, G))


def barrier():
    """A striped barrier across a road, the post at its left. (`gate` is a logic gate.)"""
    return VGroup(r(-2.5, -0.9, 0.7, 2.8, D, rad=0.08), r(0.3, 0.45, 6.0, 0.55, W, rad=0.1), *[r(-1.9 + 1.25 * k, 0.45, 0.62, 0.55, R) for k in range(5)], c(-2.5, 0.45, 0.42, Y), r(2.95, -0.95, 0.3, 2.3, D), ln((-3.4, -2.3), (3.5, -2.3), L, 10))


def cassette():
    """A tape of a voice. (`tape` is a Turing machine's.)"""
    return VGroup(r(0, 0, 5.6, 3.6, D, rad=0.3), r(0, 0.35, 4.6, 1.9, W, rad=0.15), r(0, 0.25, 3.0, 0.95, BG, rad=0.45), *[VGroup(c(x, 0.25, 0.42, L), c(x, 0.25, 0.17, BG)) for x in (-0.95, 0.95)], ln((-1.9, 1.02), (1.9, 1.02), R, 9), r(0, -1.45, 3.0, 0.55, "#1B2130", rad=0.1))


def options():
    """Three cards, each with another shape: things to choose between. (`four_cards` is Wason's puzzle.)"""
    star = p([(1.05 * (0.55 if k % 2 else 1.0) * np.sin(k * PI / 5) + 2.35, 1.05 * (0.55 if k % 2 else 1.0) * np.cos(k * PI / 5)) for k in range(11)], Y, 14)
    return VGroup(*[r(x, 0, 2.0, 3.2, "#1B2536", rad=0.2).set_stroke(col, 9) for x, col in ((-2.35, B), (0, R), (2.35, Y))], c(-2.35, 0, 0.6, B), r(0, 0, 1.05, 1.05, R, rad=0.05), star.scale(0.62))


def round_table():
    """People round a table, seen from above."""
    return VGroup(*[c(2.35 * np.cos(a), 1.9 * np.sin(a), 0.48, col) for a, col in zip(np.linspace(0.3, 0.3 + 2 * PI, 7)[:-1], (B, G, Y, R, "#B79CFF", O))], Ellipse(width=3.5, height=2.6, stroke_width=0, fill_color="#A9713F", fill_opacity=1), Ellipse(width=2.9, height=2.05, stroke_width=0, fill_color="#BE8551", fill_opacity=1),
                  r(-0.55, 0.1, 0.55, 0.75, W, rad=0.03).rotate(0.3), r(0.5, -0.1, 0.55, 0.75, W, rad=0.03).rotate(-0.2))


def bolt():
    """A flash of lightning. (`shock` is a shock generator.)"""
    pts = [(0.7, 2.7), (-1.5, -0.3), (-0.1, -0.3), (-0.8, -2.7), (1.6, 0.6), (0.2, 0.6)]
    return VGroup(Polygon(*[np.array([x, y, 0]) for x, y in pts], stroke_width=0, fill_color=Y, fill_opacity=1))


def muller():
    """The Müller-Lyer illusion: two equal lines, one with its arrowheads out and one with them in."""
    g = VGroup()
    for y, d, col in ((1.1, 1, B), (-1.1, -1, Y)):
        g.add(ln((-1.9, y), (1.9, y), W, 13))
        for x, e in ((-1.9, 1), (1.9, -1)):
            g.add(*[ln((x, y), (x + 0.75 * e * d, y + 0.6 * u), col, 13) for u in (-1, 1)])
    return g


def spikes():
    """A nerve's trace on a screen: flat, then sudden spikes. (`spike` is a histogram with one tall bar.)"""
    pts, x = [(-3.2, -0.7)], -3.2
    for gap in (0.7, 1.0, 0.45, 1.3):
        x += gap
        pts += [(x, -0.7), (x + 0.14, 2.0), (x + 0.3, -1.4), (x + 0.5, -0.7)]
        x += 0.5
    return VGroup(p([*pts, (3.2, -0.7)], G, 13))


def ox():
    k = "#A8653A"
    return VGroup(blob([(-2.9, 0.3), (-2.4, 1.2), (0, 1.35), (1.3, 1.3), (1.6, 0.2), (1.2, -0.9), (-1.0, -0.9), (-2.5, -0.7)], k), blob([(1.0, 1.2), (1.9, 1.6), (2.8, 1.0), (3.0, 0.1), (2.4, -0.3), (1.5, 0.1)], k),
                  *[r(x, -1.6, 0.5, 1.6, k, rad=0.05) for x in (-2.2, -1.5, 0.4, 1.0)], Arc(radius=0.6, start_angle=-0.4, angle=2.0, color=W, stroke_width=16).move_to([2.3, 1.9, 0]), c(2.3, 0.75, 0.1, BG), p([(-2.8, 0.7), (-3.2, -0.5)], k, 12))


def bell():
    return VGroup(ln((-3, -2), (3, -2), L, 6), under(bell_, -3, 3, B, 0.55), under(bell_, 1.25, 3, R, 1), f(bell_, -3, 3, W, 12))


def army_tank():
    k = "#7E9166"
    return VGroup(r(0.2, 0.75, 2.6, 1.2, k, rad=0.3), ln((1.3, 0.95), (3.3, 1.25), k, 26), r(0, -0.35, 5.2, 1.1, k, rad=0.2), r(0, -1.45, 5.6, 1.3, D, rad=0.6), *[c(-2.0 + 1.0 * j, -1.45, 0.4, L) for j in range(5)], t("60", 46, W, 0.2, 0.75))


def teacup():
    return VGroup(ring_(1.95, 0, 0.85, W, 22), blob([(-2.1, 1.1), (-1.8, -0.7), (-0.9, -1.7), (0.9, -1.7), (1.8, -0.7), (2.1, 1.1)], W), Ellipse(width=4.2, height=0.9, stroke_width=0, fill_color="#B5763A", fill_opacity=1).move_to([0, 1.1, 0]),
                  Ellipse(width=5.6, height=0.6, stroke_width=0, fill_color=L, fill_opacity=1).move_to([0, -2.0, 0]), *[f(lambda y, x=x: x, 0, 0.01, W, 1) for x in ()], *[p([(x + 0.18 * np.sin(4 * y), 1.7 + y) for y in np.linspace(0, 1.1, 20)], L, 10) for x in (-0.7, 0, 0.7)])


def intervals():
    rng = np.random.default_rng(11)
    g = VGroup(ln((0, -2.8), (0, 2.8), Y, 12))
    for k in range(10):
        m = [0.4, -0.5, 0.8, -0.2, 1.95, 0.1, -0.9, 0.6, -0.3, 0.3][k]
        y = 2.5 - 0.56 * k
        col = R if abs(m) > 1.4 else W
        g.add(ln((m - 1.4, y), (m + 1.4, y), col, 11), c(m, y, 0.15, col))
    return g


def field_plots():
    pal = [G, Y, B, O]
    sq = ["0123", "1302", "2031", "3210"]
    return VGroup(*[r(-2.1 + 1.4 * j, 2.1 - 1.4 * i, 1.28, 1.28, pal[int(sq[i][j])], rad=0.06) for i in range(4) for j in range(4)])


def billiard():
    return VGroup(r(0, 0, 6.0, 4.0, "#7A4A24", rad=0.25), r(0, 0, 5.3, 3.3, "#1F7A4B", rad=0.08), DashedLine([0.6, -1.6, 0], [0.6, 1.6, 0], color=Y, stroke_width=11), c(0.6, 0.4, 0.38, W), *[c(x, y, 0.28, R) for x, y in ((-1.7, 0.8), (-1.0, -0.9), (1.8, -0.5))])


def two_trends():
    return VGroup(ax(), f(lambda x: 0.62 * x + 0.3 + 0.3 * np.sin(5 * x), -3, 3, R, 15), f(lambda x: 0.55 * x - 0.4 + 0.3 * np.sin(4 * x + 2), -3, 3, B, 15))


def quill():
    return VGroup(blob([(2.6, 2.7), (0.8, 2.2), (-0.7, 0.4), (-1.0, -0.9), (0.4, -0.3), (2.0, 1.1)], W), p([(2.4, 2.5), (0.2, 0.5), (-1.9, -2.2)], L, 11), f(lambda x: -2.45 + 0.14 * np.sin(6 * x), -1.9, 2.6, Y, 11))


def salt():
    rng = np.random.default_rng(8)
    s = VGroup(p([(-1.2, -1.9), (-0.85, 1.0), (0.85, 1.0), (1.2, -1.9)], W, 0, W), r(0, 1.35, 1.9, 0.8, L, rad=0.3), *[c(x, 1.55, 0.08, BG) for x in (-0.4, 0, 0.4)], t("S", 80, BG, 0, -0.6)).rotate(2.3).move_to([0.6, 1.0, 0])
    return VGroup(s, *[r(x, y, 0.17, 0.17, W, rad=0.02) for x, y in zip(rng.uniform(-2.7, -0.9, 14), rng.uniform(-2.6, 0.0, 14))])


def contour():
    g = VGroup(*[Ellipse(width=6.0 * s, height=3.6 * s, color=col, stroke_width=9).rotate(0.4).shift(0.0 * UP) for s, col in ((1, D), (0.75, "#4F6A8F"), (0.5, B), (0.25, W))])
    return VGroup(g, p([(-2.6, 1.6), (-1.5, 0.2), (-0.9, 0.55), (-0.3, -0.15), (0, 0)], Y, 14), c(-2.6, 1.6, 0.2, Y), c(0, 0, 0.26, R))


def likelihood():
    g = lambda x: bell_(x, 0.3, 0.75, 4.2)   # noqa: E731
    return VGroup(ln((-3, -2), (3, -2), L, 6), f(g, -3, 3, V, 18), DashedLine([0.3, -2, 0], [0.3, 2.2, 0], color=Y, stroke_width=10), c(0.3, 2.2, 0.3, Y))


def logistic():
    rng = np.random.default_rng(9)
    x = rng.uniform(-2.8, 2.8, 22)
    return VGroup(f(lambda v: -1.7 + 3.4 / (1 + np.exp(-2.2 * v)), -3, 3, Y, 18), *[c(a, 1.95 if rng.random() < 1 / (1 + np.exp(-2.2 * a)) else -1.95, 0.17, B) for a in x])


def shrink():
    a = np.array([-2.7, -1.7, -0.8, -0.2, 0.7, 1.5, 2.8])
    return VGroup(*[ln((v, 1.7), (0.35 * v, -1.7), L, 8) for v in a], *[c(v, 1.7, 0.24, B) for v in a], *[c(0.35 * v, -1.7, 0.24, Y) for v in a])


def random_walk():
    rng = np.random.default_rng(12)
    q = np.cumsum(rng.normal(0, 0.45, (60, 2)), axis=0)
    q = (q - q.min(axis=0)) / (q.max(axis=0) - q.min(axis=0)).max() * 5.6 - 2.8
    return VGroup(p([tuple(v) for v in q], B, 9), c(*q[0], 0.25, G), c(*q[-1], 0.25, R))


def bumps():
    g = lambda x: bell_(x, -1.4, 0.55, 2.4) + 3.8 * np.exp(-((x - 1.1) / 0.75) ** 2 / 2)   # noqa: E731
    rng = np.random.default_rng(5)
    x = np.concatenate([rng.normal(-1.4, 0.5, 14), rng.normal(1.1, 0.7, 24)])
    return VGroup(under(g, -3, 3, B, 0.4), f(g, -3, 3, Y, 16), *[ln((v, -2.6), (v, -2.15), W, 6) for v in np.clip(x, -2.9, 2.9)])


def outlier():
    rng = np.random.default_rng(3)
    x = np.linspace(-2.7, 1.6, 11)
    return VGroup(ax(), *[c(a, 0.5 * a - 0.2 + e, 0.18, B) for a, e in zip(x, rng.normal(0, 0.2, 11))], f(lambda v: 0.5 * v - 0.2, -2.8, 2.9, W, 9), f(lambda v: -0.05 * v - 0.55, -2.8, 2.9, R, 14), c(2.6, -1.6, 0.34, R))


def map_dots():
    q = [(-2.2, 1.4), (-0.9, 2.1), (0.9, 1.6), (2.2, 0.4), (1.2, -0.6), (-0.4, 0.4), (-1.8, -0.7), (-0.5, -1.7), (1.8, -2.0)]
    g = VGroup()
    for i, a in enumerate(q):
        for b in q[i + 1:]:
            if np.hypot(a[0] - b[0], a[1] - b[1]) < 2.6:
                g.add(DashedLine([*a, 0], [*b, 0], color=L, stroke_width=6))
    return VGroup(g, *[c(*v, 0.27, Y if i == 5 else B) for i, v in enumerate(q)])


def sparse():
    on = {(1, 2), (4, 5), (2, 6), (6, 1), (5, 3)}
    return VGroup(*[r(-2.4 + 0.8 * j, 2.4 - 0.8 * i, 0.68, 0.68, Y if (i, j) in on else "#232B37", rad=0.05) for i in range(7) for j in range(7)])


def conformal():
    m = lambda x: 0.35 * x + 0.8 * np.sin(1.5 * x)   # noqa: E731
    w = lambda x: 0.75 + 0.22 * (x + 3) / 3   # noqa: E731
    xs = np.linspace(-3, 3, 60)
    rng = np.random.default_rng(7)
    q = rng.uniform(-2.9, 2.9, 26)
    return VGroup(p([(x, m(x) + w(x)) for x in xs] + [(x, m(x) - w(x)) for x in xs[::-1]], G, 0, G, o=0.35), f(m, -3, 3, G, 14), *[c(x, m(x) + w(x) * e, 0.13, W) for x, e in zip(q, rng.uniform(-0.9, 0.9, 26))], c(1.2, m(1.2) - 1.75, 0.2, R))


def two_paths():
    return VGroup(ln((-3, 0), (-0.9, 0), W, 26), ar((-0.95, 0), (2.8, 1.9), G, 24, 0.8), DashedLine([-0.95, 0, 0], [2.2, -1.6, 0], color=L, stroke_width=22, dash_length=0.32), t("?", 90, Y, 2.65, -1.8), c(-0.95, 0, 0.36, Y))


def causal_graph():
    a, b, z = (-2.2, -1.2), (2.2, -1.2), (0, 1.7)
    return VGroup(ar((-1.35, -1.2), (1.35, -1.2), Y, 18, 0.6), ar((-0.55, 1.05), (-1.7, -0.45), L, 13, 0.45), ar((0.55, 1.05), (1.7, -0.45), L, 13, 0.45), c(*a, 0.8, B), c(*b, 0.8, G), c(*z, 0.8, R), t("?", 78, W, *z))


def water_pump():
    return VGroup(r(0, -0.4, 1.1, 4.0, L, rad=0.1), r(0, 1.75, 1.6, 0.6, L), c(0, 2.35, 0.32, L), p([(-0.4, 1.4), (-2.3, 1.7), (-2.7, 0.2)], R, 20), p([(0.4, 0.5), (1.7, 0.5), (1.8, -0.2)], L, 24), blob([(1.85, -0.5), (2.2, -1.25), (1.85, -1.6), (1.5, -1.25)], B), r(0, -2.5, 3.0, 0.4, D))


def river():
    q = [(-0.6, 3.0), (0.4, 2.0), (-0.7, 0.9), (0.6, -0.2), (-0.3, -1.4), (0.3, -2.8)]
    m = VMobject(stroke_color=B, stroke_width=70).set_points_smoothly([np.array([*v, 0]) for v in q])
    return VGroup(r(0, 0, 5.2, 5.8, "#C9A86A", rad=0.3), m, m.copy().set_stroke("#BFE6FB", 8), *[Triangle(color="#8A6B35", fill_opacity=1, stroke_width=0).scale(s).move_to([x, y, 0]) for x, y, s in ((-1.7, -1.6, 0.8), (1.8, -0.6, 0.6))])


def km_steps():
    q = [(-3, 2.2), (-2.0, 2.2), (-2.0, 1.4), (-1.0, 1.4), (-1.0, 0.7), (0.2, 0.7), (0.2, -0.2), (1.3, -0.2), (1.3, -0.9), (3, -0.9)]
    return VGroup(ax(), p(q, G, 18), *[ln((x, y - 0.25), (x, y + 0.25), W, 10) for x, y in ((-1.5, 1.4), (-0.4, 0.7), (0.8, -0.2), (1.9, -0.9), (2.5, -0.9))])


def bomber():
    k = L
    return VGroup(Ellipse(width=0.95, height=5.6, stroke_width=0, fill_color=k, fill_opacity=1), Ellipse(width=6.2, height=1.05, stroke_width=0, fill_color=k, fill_opacity=1).move_to([0, 0.6, 0]),
                  Ellipse(width=2.3, height=0.55, stroke_width=0, fill_color=k, fill_opacity=1).move_to([0, -2.4, 0]), *[c(x, 1.05, 0.3, D) for x in (-1.9, -1.0, 1.0, 1.9)],
                  *[c(x, y, 0.12, R) for x, y in ((-2.6, 0.6), (-2.2, 0.35), (-1.45, 0.5), (1.5, 0.55), (2.1, 0.75), (2.6, 0.5), (0.1, -0.6), (-0.15, -1.2), (0.12, -1.7), (0.6, -2.4), (-0.7, -2.4))])


def rejection():
    return VGroup(ln((-3, -2), (3, -2), L, 6), f(lambda x: bell_(x, -1.0, 0.8, 3.6), -3, 3, B, 14), f(lambda x: bell_(x, 1.1, 0.8, 3.6), -3, 3, O, 14), under(lambda x: bell_(x, 1.1, 0.8, 3.6), 0.35, 3, O, 0.6), ln((0.35, -2.3), (0.35, 2.4), Y, 13))


def dip():
    g = lambda x: 0.6 - 2.4 * np.exp(-(x / 0.28) ** 2) + 1.7 * np.exp(-((abs(x) - 0.95) / 0.42) ** 2)   # noqa: E731
    return VGroup(DashedLine([-3, 0.6, 0], [3, 0.6, 0], color=L, stroke_width=8), f(g, -3, 3, R, 17, 300))


def ecdf():
    rng = np.random.default_rng(4)
    x = np.sort(rng.normal(0, 1.15, 14))
    g = lambda v: -2 + 4.2 / (1 + np.exp(-1.6 * v))   # noqa: E731
    pts = [(-3, -2)]
    for k, v in enumerate(x):
        pts += [(v, -2 + 4.2 * k / 14), (v, -2 + 4.2 * (k + 1) / 14)]
    pts.append((3, 2.2))
    return VGroup(ax(), p([(v, g(v) + 0.6) for v in np.linspace(-3, 3, 50)] + [(v, g(v) - 0.6) for v in np.linspace(3, -3, 50)], B, 0, B, o=0.3), f(g, -3, 3, B, 12), p(pts, Y, 13))


def tangent():
    g = lambda x: 1.4 - 0.32 * (x + 0.6) ** 2   # noqa: E731
    return VGroup(f(g, -3, 2.8, B, 18), f(lambda x: g(-1.3) + 0.45 * (x + 1.3), -3, 1.6, Y, 14), c(-1.3, g(-1.3), 0.26, W))


def floor_line():
    return VGroup(ax(), under(lambda x: 1.9 * np.exp(-0.55 * (x + 3)) - 1.4, -3, 3, R, 0.35), f(lambda x: 1.9 * np.exp(-0.55 * (x + 3)) - 1.4, -3, 3, R, 18), *[f(lambda x, k=k: (1.9 + k) * np.exp(-0.5 * (x + 3)) - 1.15 + 0.3 * k, -3, 3, L, 8) for k in (0.6, 1.3)])


def sphere():
    g = VGroup(c(0, 0, 2.6, "#1A2740", B, 12), *[Ellipse(width=5.2, height=h, color="#3E5E8C", stroke_width=5) for h in (1.2, 2.8)], *[Ellipse(width=w, height=5.2, color="#3E5E8C", stroke_width=5) for w in (1.4, 3.4)])
    rng = np.random.default_rng(1)
    return VGroup(g, *[c(x, 0.28 * np.sqrt(max(0, 6.6 - x * x)) * s + e, 0.12, Y) for x, s, e in zip(np.linspace(-2.4, 2.4, 24), np.tile([1, -1], 12), rng.normal(0, 0.13, 24))])


def spectrum():
    a, b = -2.6, 0.9
    g = lambda x: -2 + 2.7 * np.sqrt(max(0, (x - a) * (b - x))) / (x - a + 0.55)   # noqa: E731
    return VGroup(ln((-3, -2), (3.1, -2), L, 6), under(g, a, b, B, 0.6), f(g, a, b, W, 11), r(2.3, -0.9, 0.22, 2.2, R), c(2.3, 0.3, 0.3, R))


def double_descent():
    g = lambda x: (0.9 * (x + 1.6) ** 2 - 1.2 if x < -1.0 else 0) if False else -1.2 + 1.5 * np.exp(-(x + 3) * 1.4) + 3.6 * np.exp(-(x / 0.42) ** 2) - 0.25 * max(x, 0)  # noqa: E731
    return VGroup(ax(), f(g, -3, 3, V, 18, 260), DashedLine([0, -2, 0], [0, 2.6, 0], color=Y, stroke_width=9))


def betting():
    rng = np.random.default_rng(21)
    g = VGroup(ax(), DashedLine([-3, 1.5, 0], [3, 1.5, 0], color=R, stroke_width=11))
    for k, col in enumerate((D, "#4F6A8F", L, Y)):
        y = np.cumsum(rng.normal(0.115 if k == 3 else -0.01, 0.2, 34)) - 1.2
        x = np.linspace(-3, 3, 34)
        if k == 3:
            y = np.interp(x, [-3, -2, -1.2, 0, 0.8, 1.6, 2.4, 3], [-1.2, -0.7, -1.0, 0.2, 0.0, 1.1, 1.6, 2.4])
        g.add(p([(a, np.clip(b, -1.9, 2.5)) for a, b in zip(x, y)], col, 15 if k == 3 else 9))
    return g


def bell_shift():
    return VGroup(ln((-3, -2), (3, -2), L, 6), f(lambda x: bell_(x, -1.0, 0.6, 4.0), -3, 3, L, 11), under(lambda x: bell_(x, 0.9, 1.0, 2.7), -3, 3, R, 0.5), f(lambda x: bell_(x, 0.9, 1.0, 2.7), -3, 3, R, 15), ar((-0.7, 2.4), (1.0, 2.4), Y, 14, 0.5))


def transport():
    a = lambda x: bell_(x, -1.7, 0.6, 2.6)   # noqa: E731
    b = lambda x: bell_(x, 1.6, 0.75, 2.1)   # noqa: E731
    return VGroup(ln((-3.1, -2), (3.1, -2), L, 8), under(a, -3, 0, O), under(b, -0.8, 3.1, B), Arc(radius=2.0, start_angle=2.5, angle=-1.75, color=Y, stroke_width=16).move_to([0, 1.6, 0]), p([(1.75, 1.75), (1.0, 1.9), (1.75, 0.95)], Y, 0, Y))


def mask():
    return VGroup(blob([(-3, 0.9), (-1.5, 1.35), (0, 0.9), (1.5, 1.35), (3, 0.9), (2.6, -0.7), (1.3, -1.25), (0.3, -0.45), (-0.3, -0.45), (-1.3, -1.25), (-2.6, -0.7)], V), *[blob([(x - 0.75, 0.15), (x, 0.5), (x + 0.75, 0.15), (x, -0.3)], BG) for x in (-1.4, 1.4)])


# ----------------------------------------------------------------------------------------------- computer science
def tape():
    g = VGroup()
    for k, s in enumerate("10110"):
        g.add(r(-2.6 + 1.3 * k, 0, 1.24, 1.24, W, rad=0.04), t(s, 62, BG, -2.6 + 1.3 * k, 0))
    return VGroup(g, r(0, 2.1, 1.9, 1.2, R), p([(-0.45, 1.5), (0.45, 1.5), (0, 0.8)], R, 0, R), t("?", 56, W, 0, 2.1), ar((-0.8, -1.4), (0.8, -1.4), Y, 14))


def fifteen():
    g, order = VGroup(r(0, 0, 5.8, 5.8, "#7A4A24", rad=0.2)), [*range(1, 14), 15, 14]
    for k, n in enumerate(order):
        x, y = -2.03 + 1.355 * (k % 4), 2.03 - 1.355 * (k // 4)
        g.add(r(x, y, 1.24, 1.24, Y if n > 13 else "#EAD9B8", rad=0.08), t(str(n), 40, BG, x, y))
    return g


def gate():
    body = p([(-1.5, 1.7), (0.1, 1.7), *[(0.1 + 1.7 * np.cos(a), 1.7 * np.sin(a)) for a in np.linspace(PI / 2, -PI / 2, 30)], (-1.5, -1.7)], B, 0, B)
    return VGroup(ln((-3, 0.85), (-1.4, 0.85), Y, 16), ln((-3, -0.85), (-1.4, -0.85), L, 16), body, ring_(2.1, 0, 0.26, W, 12), ln((2.36, 0), (3.2, 0), Y, 16))


def counter_wrap():
    return VGroup(r(0, 0, 6.0, 2.0, "#161C26", L), *[r(-2.35 + 0.94 * k, 0, 0.8, 1.45, D, rad=0.05) for k in range(6)], *[t(s, 58, R, -2.35 + 0.94 * k, 0) for k, s in enumerate("-21474")], p([(-0.7, 2.2), (0.9, 2.2), (0.1, 1.35)], Y, 0, Y))


def latch():
    return VGroup(r(0, 0, 3.6, 3.6, B, rad=0.2), t("1", 170, W), *[ln((-2.9, y), (-1.8, y), L, 14) for y in (0.9, -0.9)], *[ln((1.8, y), (2.9, y), Y if y > 0 else L, 14) for y in (0.9, -0.9)])


def pipeline():
    pal = [R, O, Y, G, B]
    return VGroup(*[r(-2.45 + 0.7 * (i + j), 2.2 - 1.1 * i, 0.64, 0.92, pal[j], rad=0.05) for i in range(5) for j in range(5)][:25]).scale(0.95)


def shuffle():
    g = VGroup()
    for k, (a, b) in enumerate(((1.8, 0.6), (0.6, 1.8), (-0.6, -1.8), (-1.8, -0.6))):
        col = [R, Y, G, B][k]
        g.add(ln((-1.5, a), (1.5, b), col, 13), r(-2.2, a, 1.3, 0.85, col), r(2.2, b, 1.3, 0.85, col), t(str(k + 1), 42, BG, -2.2, a), t(str(k + 1), 42, BG, 2.2, b))
    return g


def plateau():
    return VGroup(ax(), p([(-3, -1.8), (0.4, 1.5), (3, 1.55)], R, 20), DashedLine([0.4, 1.5, 0], [2.4, 2.6 + 0.8, 0], color=L, stroke_width=11))


def stack_smash():
    g = VGroup()
    for k, col in enumerate((B, B, B, Y, R)):
        g.add(r(0, -2.1 + 1.02 * k, 3.6, 0.92, col if k != 3 else L))
    return VGroup(g, t("RETURN", 44, W, 0, -2.1 + 4 * 1.02), ar((2.6, -2.2), (2.6, 2.3), R, 22, 0.7))


def explosion():
    q = [((2.9 if k % 2 else 1.5) * np.cos(k * PI / 11), (2.6 if k % 2 else 1.35) * np.sin(k * PI / 11)) for k in range(22)]
    return VGroup(p(q, O, 0, O), p([(0.6 * a, 0.6 * b) for a, b in q], Y, 0, Y), t("!", 120, BG))


def code_page():
    g = VGroup(r(0, 0, 5.6, 4.6, "#161C26", L))
    for k, (x, w, col) in enumerate(((0, 2.2, V), (0.6, 3.0, B), (1.2, 2.0, G), (1.2, 2.6, Y), (0.6, 1.4, B), (0, 0.8, V))):
        g.add(r(-2.3 + x + w / 2, 1.75 - 0.7 * k, w, 0.32, col, rad=0.1))
    return g


def lambda_():
    return t("λ", 420, V)


def curves_race():
    return VGroup(ax(), f(lambda x: -2 + 0.5 * (x + 3) ** 2, -3, 0.0, R, 18), f(lambda x: -2 + 0.42 * (x + 3), -3, 3, G, 18))


def hash_():
    g = VGroup(*[r(1.9, 2.2 - 0.88 * k, 2.0, 0.76, Y if k == 3 else D) for k in range(6)])
    return VGroup(g, r(-2.2, 0, 1.7, 1.2, B), t("cat", 44, W, -2.2, 0), ar((-1.25, 0), (0.8, 2.2 - 0.88 * 3), Y, 16, 0.5))


def _net(nodes, edges, col=B, hot=(), rad=0.36):
    return VGroup(*[ln(nodes[a], nodes[b], Y if (a, b) in hot else L, 12 if (a, b) in hot else 9) for a, b in edges], *[c(*q, rad, col) for q in nodes])


def graph():
    n = [(-2.4, 1.6), (-2.4, -1.6), (0, 0), (2.4, 0)]
    g = VGroup(*[Arc(radius=2.0, start_angle=a, angle=b, color=Y, stroke_width=14).move_to([(p1[0] + p2[0]) / 2 + dx, (p1[1] + p2[1]) / 2 + dy, 0])
                 for p1, p2, a, b, dx, dy in ()])
    for s in (-1, 1):
        for k in (-0.55, 0.55):
            q = [np.array([-2.4, 1.7 * s, 0]), np.array([-2.4 + (0 if k < 0 else 1.6), 0.85 * s + 0.2 * s * k, 0]) + np.array([k * 0.4, k * 0.2, 0]), np.array([0 - 2.2 * (0), 0, 0])]
            g.add(VMobject(stroke_color=Y, stroke_width=13).set_points_smoothly(q))
        g.add(ln((-2.4, 1.7 * s), (2.4, 0), Y, 13))
    g.add(ln((0, 0), (2.4, 0), Y, 13))
    return VGroup(g, *[c(*q, 0.5, B) for q in ((-2.4, 1.7), (-2.4, -1.7), (0, 0), (2.4, 0))])


def multiply_tree():
    n = [(0, 2.2), (-1.8, 0.4), (1.8, 0.4), (-2.6, -1.6), (-1.0, -1.6), (1.0, -1.6), (2.6, -1.6)]
    return _net(n, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)], G, rad=0.48)


def orient():
    return VGroup(ar((-2.6, -2.0), (1.6, 2.4), W, 16, 0.6), c(1.9, -0.9, 0.38, R), c(-1.9, 1.2, 0.38, B), c(-0.35, 0.36, 0.38, Y))


def polytope():
    q = [(-2.4, -1.4), (-1.6, 1.2), (0.4, 2.3), (2.4, 1.0), (2.0, -1.5), (-0.4, -2.3)]
    return VGroup(p(q, B, 12, "#1E3A5F"), p([(-0.4, -2.3), (2.0, -1.5), (2.4, 1.0), (0.4, 2.3)], Y, 16), c(0.4, 2.3, 0.34, Y), *[c(*v, 0.18, W) for v in q[:2]])


def bars_two():
    return VGroup(ln((-2.8, -2.4), (2.8, -2.4), L, 8), r(-1.4, -1.85, 1.7, 1.0, G), r(1.4, -0.0, 1.7, 4.7, R))


def tiles():
    pal = [(R, Y, G, B), (B, G, Y, R), (Y, B, R, G)]
    g = VGroup()
    for i in range(3):
        for j in range(3):
            x, y, col = -1.9 + 1.9 * j, 1.9 - 1.9 * i, pal[(i + 2 * j) % 3]
            if i == 2 and j == 2:
                g.add(t("?", 100, W, x, y))
                continue
            for k in range(4):
                a, b = PI / 4 + k * PI / 2, PI / 4 + (k + 1) * PI / 2
                h = 0.9 * np.sqrt(2)
                g.add(p([(x, y), (x + h * np.cos(a), y + h * np.sin(a)), (x + h * np.cos(b), y + h * np.sin(b))], BG, 4, col[k]))
    return g


def maze():
    w = [((-2.7, 2.7), (2.7, 2.7)), ((2.7, 2.7), (2.7, -1.6)), ((2.7, -2.7), (-2.7, -2.7)), ((-2.7, -2.7), (-2.7, 1.6)), ((-1.6, 2.7), (-1.6, 0.5)), ((-1.6, -0.6), (0.5, -0.6)), ((-0.5, 1.6), (1.6, 1.6)), ((1.6, 1.6), (1.6, -0.6)),
         ((-0.5, 1.6), (-0.5, 0.5)), ((-0.5, 0.5), (0.5, 0.5)), ((-1.6, -0.6), (-1.6, -1.6)), ((-0.5, -1.6), (2.7, -1.6)), ((0.5, 0.5), (0.5, -0.6))]
    q = [(-3.1, 2.15), (-2.15, 2.15), (-2.15, -2.15), (3.1, -2.15)]
    return VGroup(*[ln(a, b, W, 15) for a, b in w], p(q, Y, 14))


def seal():
    q = [((2.4 if k % 2 else 2.0) * np.cos(k * PI / 14), 0.4 + (2.4 if k % 2 else 2.0) * np.sin(k * PI / 14)) for k in range(28)]
    return VGroup(p([(-1.3, -1.2), (-1.9, -3.1), (-0.9, -2.6), (-0.1, -3.1), (0.2, -1.4)], R, 0, R), p([(1.3, -1.2), (1.9, -3.1), (0.9, -2.6), (0.1, -3.1), (-0.2, -1.4)], R, 0, R), p(q, Y, 0, Y), p([(-1.0, 0.4), (-0.25, -0.4), (1.1, 1.2)], BG, 28))


def disc():
    return VGroup(c(0, 0, 2.7, "#C8D3E0"), *[ring_(0, 0, q, "#A9B7C8", 5) for q in (2.2, 1.8, 1.4)], c(0, 0, 0.85, W), c(0, 0, 0.38, BG), p([(0.5, 2.4), (1.0, 1.4), (1.5, 0.9), (2.4, -0.4)], R, 14), p([(0.9, 2.3), (1.3, 1.6)], R, 9))


def lock(color=Y):
    return VGroup(Arc(radius=1.25, start_angle=0, angle=PI, color=L, stroke_width=36).move_to([0, 1.35, 0]), ln((-1.25, 0.8), (-1.25, 0.1), L, 36), ln((1.25, 0.8), (1.25, 0.1), L, 36), r(0, -1.1, 4.0, 3.0, color, rad=0.25), c(0, -0.85, 0.42, BG), r(0, -1.5, 0.3, 1.1, BG))


def key():
    return VGroup(ring_(-1.8, 0, 1.0, Y, 44), r(0.9, 0, 3.6, 0.44, Y, rad=0.04), r(1.6, -0.5, 0.4, 0.8, Y, rad=0.04), r(2.4, -0.6, 0.4, 1.0, Y, rad=0.04))


def browser():
    return VGroup(r(0, 0, 6.0, 4.4, W, rad=0.25), r(0, 1.75, 6.0, 0.9, L, rad=0.25), *[c(-2.6 + 0.4 * k, 1.75, 0.13, [R, Y, G][k]) for k in range(3)], r(0.6, 1.75, 3.6, 0.46, W, rad=0.2), t("https://", 24, BG, -0.35, 1.75),
                  r(-1.3, -0.45, 2.6, 2.6, B, rad=0.06), *[r(1.5, y, 2.2, 0.26, L) for y in (0.6, 0.0, -0.6, -1.2)], ln((1.2 - 0.15, 1.6), (1.2 - 0.15, 1.92), R, 8))


def results():
    g = VGroup(r(0, 2.2, 5.8, 1.0, W, rad=0.5), ring_(2.3, 2.27, 0.2, B, 9), ln((2.43, 2.12), (2.6, 1.95), B, 9))
    for k in range(4):
        y = 1.05 - 1.0 * k
        g.add(r(-0.9, y, 3.6, 0.3, Y if k == 0 else B), r(-0.2, y - 0.4, 5.0, 0.18, L))
    return g


def power_cut():
    g = VGroup(*[r(-1.0, 1.9 - 1.25 * k, 3.6, 1.05, L) for k in range(4)], *[c(-2.3, 1.9 - 1.25 * k, 0.17, [R, R, D, D][k]) for k in range(4)], *[r(-0.3, 1.9 - 1.25 * k, 1.6, 0.22, BG) for k in range(4)])
    return VGroup(g, p([(0.8, -2.3), (1.9, -2.3), (1.9, -0.9)], W, 16), r(1.9, -0.45, 0.9, 0.9, W), *[ln((x, 0.0), (x, 0.5), W, 14) for x in (1.7, 2.1)], *[ln((x, 1.0), (x + d, 1.6), Y, 10) for x, d in ((1.5, -0.3), (1.9, 0), (2.3, 0.3))])


def slices():
    pal = [R, Y, G, B, V, O]
    return VGroup(*[p([(0, 0), *[(2.7 * np.cos(a), 2.7 * np.sin(a)) for a in np.linspace(k * PI / 6, (k + 1) * PI / 6, 9)]], BG, 7, pal[k % 6]) for k in range(12)], c(0, 0, 0.9, BG), t("CPU", 40, W))


def pagetable():
    g = VGroup()
    for k, (a, b, col) in enumerate(((1.7, 0.6, B), (0, -1.7, B), (1.7, -0.55, R), (0, 1.75, R))):
        pass
    left, right = [2.0, 0.75, -0.75, -2.0], [2.0, 0.67, -0.67, -2.0]
    for y, z, col in zip(left, (right[1], right[3], right[0], right[2]), (B, B, R, R)):
        g.add(ln((-1.6, y), (1.6, z), col, 12), r(-2.3, y, 1.5, 1.0, col), r(2.3, z, 1.5, 1.0, col))
    return g


def threads():
    return VGroup(f(lambda x: 1.5 - 1.5 / (1 + np.exp(-3 * (x + 0.6))), -3, 0.9, B, 20), f(lambda x: -1.5 + 1.5 / (1 + np.exp(-3 * (x + 0.6))), -3, 0.9, O, 20), c(-2.7, 1.5, 0.35, B), c(-2.7, -1.5, 0.35, O), r(2.0, 0, 2.0, 2.0, R), t("1", 110, W, 2.0, 0))


def btree():
    def node(x, y, w, col=B):
        return VGroup(r(x, y, w, 0.95, col), *[ln((x + d * w / 3, y - 0.47), (x + d * w / 3, y + 0.47), BG, 6) for d in (-0.5, 0.5)])
    return VGroup(*[ln((0, 1.6), (x, -0.9), Y if x > 0 else L, 13 if x > 0 else 9) for x in (-2.2, 0, 2.2)], node(0, 1.7, 2.8), *[node(x, -1.2, 1.9, Y if x > 0 else B) for x in (-2.2, 0, 2.2)])


def hops():
    n = [(-2.8, -1.6), (-1.4, 0.4), (0.0, -1.0), (0.4, 1.7), (1.6, 0.3), (2.8, 1.8), (2.6, -1.6)]
    return _net(n, [(0, 1), (1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (4, 6), (2, 6), (0, 2)], B, hot=((0, 1), (1, 3), (3, 4), (4, 5)))


def raft():
    n = [(2.2 * np.cos(PI / 2 + 2 * PI * k / 5), 2.2 * np.sin(PI / 2 + 2 * PI * k / 5)) for k in range(5)]
    g = VGroup(*[ln(n[0], n[k], L, 9) for k in (1, 3, 4)], *[r(*q, 1.15, 1.15, [Y, B, "#4A2530", B, B][k]) for k, q in enumerate(n)])
    x, y = n[2]
    return VGroup(g, p([(x - 0.35, y - 0.35), (x + 0.35, y + 0.35)], R, 16), p([(x - 0.35, y + 0.35), (x + 0.35, y - 0.35)], R, 16), p([(n[0][0] - 0.45, 2.9), (n[0][0] - 0.45, 3.5), (-0.2, 3.2), (0, 3.6), (0.2, 3.2), (0.45, 3.5), (0.45, 2.9)], Y, 0, Y))


def ring():
    return VGroup(ring_(0, 0, 2.2, L, 16), *[c(2.2 * np.cos(a), 2.2 * np.sin(a), 0.5, col) for a, col in zip(np.arange(8) * PI / 4, (Y, B, Y, B, B, Y, B, B))])


def blocks_tower():
    g = VGroup()
    for k, (x, w) in enumerate(((0, 4.4), (0.1, 3.8), (-0.1, 3.9), (0.25, 3.0), (0.05, 3.2), (0.4, 2.2))):
        g.add(r(x, -2.5 + 0.93 * k, w, 0.86, [L, B, B, V, B, V][k], rad=0.06))
    g[1].become(r(1.55, -2.5 + 0.93, 0.34, 0.86, R, rad=0.03))
    return VGroup(g, *[]).rotate(-0.06)


def commits():
    a = [(-2.7, -0.8), (-1.2, -0.8), (1.8, -0.8), (2.9, -0.8)]
    b = [(-0.3, 1.2), (0.9, 1.2)]
    return VGroup(p([a[0], a[3]], B, 14), p([a[1], b[0], b[1], a[2]], G, 14), *[c(*q, 0.42, B) for q in a], *[c(*q, 0.42, G) for q in b], c(*a[2], 0.42, Y))


def cable_cut():
    return VGroup(ln((-3.2, 0), (-0.9, 0), B, 34), ln((0.9, 0), (3.2, 0), B, 34), *[ln((s * 0.9, y0), (s * 0.35, y1), Y, 8) for s in (-1, 1) for y0, y1 in ((0.1, 0.45), (0, 0), (-0.1, -0.45))], *[ln((0.55 * np.cos(a), 1.0 + 0.4 * np.sin(a)), (1.1 * np.cos(a), 1.2 + 1.1 * np.sin(a)), R, 11) for a in (0.5, PI / 2, PI - 0.5)],
                  r(-3.0, 0, 1.2, 1.7, L), r(3.0, 0, 1.2, 1.7, L))


def ab():
    return VGroup(r(-1.6, 0, 2.8, 4.2, B, rad=0.25), r(1.6, 0, 2.8, 4.2, O, rad=0.25), t("A", 150, W, -1.6, 0), t("B", 150, W, 1.6, 0))


def stream():
    g = VGroup()
    rng = np.random.default_rng(3)
    for y, col in ((1.8, B), (0.6, G), (-0.6, Y), (-1.8, V)):
        x = -3.0
        while x < 2.4:
            w = rng.uniform(0.35, 1.1)
            g.add(r(x + w / 2, y, w, 0.62, col, rad=0.12))
            x += w + rng.uniform(0.2, 0.55)
    return VGroup(g, ar((2.2, 0), (3.4, 0), W, 18, 0.6))


def napkin():
    n = p([(-2.7, 2.2), (2.5, 2.7), (2.8, -2.3), (-2.4, -2.7)], W, 0, W)
    return VGroup(n, r(-1.2, 0.9, 1.5, 1.1, None, "#2B4C7E", sw=8), r(1.2, 0.9, 1.5, 1.1, None, "#2B4C7E", sw=8), r(0, -1.3, 1.9, 1.1, None, "#2B4C7E", sw=8), ar((-0.4, 0.9), (0.4, 0.9), "#2B4C7E", 8, 0.28), ar((1.2, 0.3), (0.4, -0.7), "#2B4C7E", 8, 0.28)).rotate(0.08)


def outage():
    return VGroup(ax(), p([(-3, 1.6), (-1.2, 1.6), (-1.0, -1.7), (3, -1.6)], R, 20), DashedLine([-3, 1.6, 0], [3, 1.6, 0], color=L, stroke_width=7), c(0.8, -0.5, 0.45, G), p([(0.58, -0.5), (0.75, -0.7), (1.05, -0.3)], W, 11))


def render_sphere():
    g = VGroup()
    for k, q in enumerate(np.linspace(2.4, 0.25, 12)):
        a = k / 11
        rgb = tuple(int(v0 + (v1 - v0) * a) for v0, v1 in ((90, 255), (20, 200), (40, 190)))
        g.add(c(-0.75 * a, 0.75 * a, q, "#%02X%02X%02X" % rgb))
    return VGroup(Ellipse(width=4.6, height=0.7, stroke_width=0, fill_color="#05070B", fill_opacity=1).move_to([0.5, -2.4, 0]), g, *[ln((-3.1 + 0.35 * k, 3.1 - 0.0 * k), (-2.0 + 0.4 * k, 2.0), Y, 8) for k in range(3)])


def qubit():
    return VGroup(ring_(0, 0, 2.5, B, 12), Ellipse(width=5.0, height=1.4, color="#3E5E8C", stroke_width=8), DashedLine([0, -2.5, 0], [0, 2.5, 0], color=L, stroke_width=7), ar((0, 0), (1.45, 1.75), Y, 20, 0.7), c(0, 0, 0.18, W), t("0", 54, W, 0, 3.05), t("1", 54, W, 0, -3.05))


def shield_check():
    return VGroup(blob([(0, 2.7), (1.1, 2.2), (2.3, 2.0), (2.2, -0.3), (1.2, -1.9), (0, -2.7), (-1.2, -1.9), (-2.2, -0.3), (-2.3, 2.0), (-1.1, 2.2)], G), p([(-1.05, 0.1), (-0.25, -0.8), (1.2, 1.1)], W, 34))


def trojan():
    k = "#C08A4E"
    return VGroup(r(-0.4, 0.2, 3.4, 1.5, k, rad=0.15), *[r(x, -1.2, 0.42, 1.6, k, rad=0.04) for x in (-1.8, -1.2, 0.5, 1.05)], p([(0.7, 0.6), (1.5, 2.3), (2.0, 2.6), (3.0, 1.7), (2.7, 1.35), (1.9, 1.6), (1.4, 0.1)], k, 0, k), r(-0.5, 0.15, 0.95, 0.95, BG, rad=0.04), c(-0.68, 0.2, 0.1, R), c(-0.32, 0.2, 0.1, R),
                  r(-0.4, -2.15, 4.6, 0.28, L), *[c(x, -2.45, 0.38, L) for x in (-2.0, 1.2)], p([(-2.1, 0.8), (-2.7, -0.3)], k, 18))


def expander():
    n = [(2.5 * np.cos(2 * PI * k / 12), 2.5 * np.sin(2 * PI * k / 12)) for k in range(12)]
    e = [(k, (k + 1) % 12) for k in range(12)] + [(0, 5), (1, 8), (2, 10), (3, 7), (4, 11), (6, 9)]
    return _net(n, e, V, hot=((0, 5), (1, 8), (2, 10), (3, 7), (4, 11), (6, 9)), rad=0.3)


def separator():
    rng = np.random.default_rng(5)
    g = VGroup(f(lambda x: 1.1 * x + 0.1, -2.4, 2.3, Y, 16))
    for s, col in ((1, B), (-1, R)):
        while len([1 for m in g[1:] if m.get_fill_color().to_hex() == col.upper()]) < 9:
            x, y = rng.uniform(-2.7, 2.7, 2)
            if s * (y - 1.1 * x - 0.1) > 0.9 and all(np.hypot(x - m.get_x(), y - m.get_y()) > 0.55 for m in g[1:]):
                g.add(c(x, y, 0.22, col))
    return g


# ------------------------------------------------------------------------- small pictures for the recaps and boards
def heart():
    a = np.linspace(0, 2 * PI, 120)
    return p([(0.16 * 16 * np.sin(u) ** 3, 0.16 * (13 * np.cos(u) - 5 * np.cos(2 * u) - 2 * np.cos(3 * u) - np.cos(4 * u))) for u in a], R, 0, R)


def ruler():
    g = VGroup(r(0, 0, 6.0, 1.5, Y))
    return g.add(*[ln((-2.7 + 0.45 * k, 0.75), (-2.7 + 0.45 * k, 0.75 - (0.75 if k % 4 == 0 else 0.4)), BG, 7) for k in range(13)])


def crowd_dots():
    return VGroup(*[c(-2.2 + 1.1 * i, 1.65 - 1.1 * j, 0.36, Y if (i, j) == (3, 1) else B) for i in range(5) for j in range(4)])


def nine_dots():
    g = VGroup(p([(-1.5, 1.5), (3.0, 1.5), (-1.5, -3.0), (-1.5, 1.5), (1.5, -1.5)], Y, 11))
    return g.add(*[c(-1.5 + 1.5 * i, 1.5 - 1.5 * j, 0.26, W) for i in range(3) for j in range(3)])


def target():
    return VGroup(*[c(0, 0, 2.5 - 0.62 * k, (R, W)[k % 2]) for k in range(4)], ar((3.1, 2.7), (0.12, 0.1), Y, 14, 0.6))


def speaker():
    g = VGroup(r(-2.0, 0, 1.1, 1.7, L), p([(-1.7, 0.85), (-0.3, 2.0), (-0.3, -2.0), (-1.7, -0.85)], W, 0, W))
    return g.add(*[Arc(radius=q, start_angle=-0.7, angle=1.4, arc_center=[-0.2, 0, 0], stroke_width=13, color=B) for q in (0.9, 1.7, 2.5)])


def puzzle():
    def bit(x, y, col, dx, dy):
        return VGroup(r(x, y, 2.1, 2.1, col, rad=0.08), c(x + dx * 1.1, y + dy * 1.1, 0.36, col))
    return VGroup(bit(-1.1, 1.1, B, 1, 0), bit(1.1, 1.1, G, 0, -1), bit(-1.1, -1.1, V, 0, 1), bit(1.9, -1.8, Y, -1, 0))


def pin():
    return VGroup(p([(-1.25, 0.4), (1.25, 0.4), (0, -2.6)], R, 0, R), c(0, 0.9, 1.35, R), c(0, 0.9, 0.55, W))


def pigeon():
    body = blob([(-2.6, -0.9), (-1.2, 0.2), (0.6, 0.5), (1.3, 1.5), (2.0, 1.7), (2.3, 1.1), (1.9, 0.2), (1.2, -1.1), (-0.4, -1.4)], L)
    return VGroup(ln((0.0, -1.2), (0.0, -2.2), O, 9), ln((0.6, -1.2), (0.6, -2.2), O, 9), body,
                  blob([(-2.0, -0.7), (-0.6, 0.1), (0.7, -0.1), (0.2, -0.9), (-0.9, -1.0)], "#6F7C8E"),
                  p([(2.2, 1.4), (2.95, 1.05), (2.2, 0.95)], O, 0, O), c(1.85, 1.3, 0.12, BG))


def megaphone():
    return VGroup(p([(-1.6, 0.6), (1.4, 1.9), (1.4, -1.9), (-1.6, -0.6)], Y, 0, Y), r(-1.9, 0, 0.9, 1.4, O), r(-1.0, -1.35, 0.6, 1.4, L),
                  *[ln((1.9, y), (2.9, y * 1.7), W, 10) for y in (0.9, 0, -0.9)])


def hand():
    g = VGroup(r(0, -1.0, 2.4, 2.3, "#E8B48C", rad=0.6))
    for x, h in ((-0.9, 1.9), (-0.3, 2.3), (0.3, 2.2), (0.9, 1.7)):
        g.add(r(x, 0.0 + h / 2 - 0.4, 0.5, h, "#E8B48C", rad=0.25))
    return g.add(r(1.5, -0.7, 0.55, 1.7, "#E8B48C", rad=0.27).rotate(-0.7))


def mosaic_cells():
    g = VGroup()
    for j in range(4):
        for i in range(5):
            g.add(c(-2.2 + i * 1.05 + 0.52 * (j % 2), 1.4 - 0.92 * j, 0.5, (R, G, R, G, B)[(3 * i + 2 * j) % 5]))
    return g


def basketball():
    g = VGroup(c(0, 0, 2.4, O), ln((-2.4, 0), (2.4, 0), BG, 9), ln((0, -2.4), (0, 2.4), BG, 9))
    for sx in (-1, 1):
        g.add(ArcBetweenPoints([sx * 1.7, 1.69, 0], [sx * 1.7, -1.69, 0], angle=sx * 2.0, stroke_color=BG, stroke_width=9))
    return g


def tennis_ball():
    g = VGroup(c(0, 0, 2.3, "#D3EA3A"))
    for sx in (-1, 1):
        g.add(ArcBetweenPoints([sx * 1.55, 1.7, 0], [sx * 1.55, -1.7, 0], angle=sx * 2.2, stroke_color=W, stroke_width=12))
    return g


def balloon():
    return VGroup(CubicBezier([0, -1.1, 0], [0.5, -1.6, 0], [-0.5, -2.2, 0], [0, -2.8, 0], stroke_color=L, stroke_width=6),
                  Ellipse(width=3.2, height=3.9, stroke_width=0, fill_color=R, fill_opacity=1).move_to([0, 0.9, 0]),
                  p([(0, -0.95), (-0.32, -1.35), (0.32, -1.35)], R, 0, R),
                  Ellipse(width=0.5, height=1.0, stroke_width=0, fill_color=W, fill_opacity=0.55).rotate(-0.5).move_to([-0.75, 1.7, 0]))


def rat():
    fur, dark, pink = "#B9C0CC", "#8D96A6", "#F29BB8"
    return VGroup(CubicBezier([-2.0, -1.0, 0], [-3.4, -1.7, 0], [-3.0, 0.7, 0], [-4.0, 0.3, 0], stroke_color=pink, stroke_width=11),
                  Ellipse(width=4.4, height=2.7, stroke_width=0, fill_color=fur, fill_opacity=1).move_to([-0.3, -0.2, 0]),
                  p([(1.0, 0.95), (3.3, -0.35), (3.2, -0.75), (1.0, -1.2)], fur, 0, fur),
                  c(1.0, 1.0, 0.62, dark), c(1.0, 1.0, 0.38, pink), c(3.28, -0.52, 0.2, pink), c(2.0, 0.2, 0.17, BG),
                  Ellipse(width=0.9, height=0.4, stroke_width=0, fill_color=pink, fill_opacity=1).move_to([-1.2, -1.5, 0]),
                  Ellipse(width=0.9, height=0.4, stroke_width=0, fill_color=pink, fill_opacity=1).move_to([0.9, -1.5, 0]))


def ear():
    skin, dark = "#E8B48C", "#B97F58"
    return VGroup(blob([(-0.9, -2.2), (0.2, -2.4), (0.9, -1.3), (1.9, 0.2), (1.8, 1.8), (0.4, 2.6), (-1.1, 2.0), (-1.6, 0.6), (-1.3, -0.8)], skin),
                  CubicBezier([-0.9, 0.3, 0], [-0.9, 2.2, 0], [1.5, 2.2, 0], [1.1, 0.4, 0], stroke_color=dark, stroke_width=11),
                  CubicBezier([1.1, 0.4, 0], [0.9, -0.6, 0], [0.1, -0.6, 0], [0.1, -1.4, 0], stroke_color=dark, stroke_width=11),
                  CubicBezier([-0.2, 0.9, 0], [0.8, 1.2, 0], [0.7, 0.0, 0], [-0.3, -0.3, 0], stroke_color=dark, stroke_width=11),
                  Ellipse(width=0.55, height=0.8, stroke_width=0, fill_color="#6E4630", fill_opacity=1).move_to([-0.55, -0.35, 0]))


def cochlea():
    t = np.linspace(0, 5.2 * PI, 90)
    m = VMobject(stroke_color=B, stroke_width=20)
    m.set_points_smoothly([np.array([(0.25 + 0.135 * a) * np.cos(a), (0.25 + 0.135 * a) * np.sin(a), 0]) for a in t])
    return VGroup(m, c(*m.get_end()[:2], 0.26, Y))


def tongue():
    return VGroup(Ellipse(width=5.0, height=2.6, stroke_width=0, fill_color="#D2454F", fill_opacity=1).move_to([0, 0.9, 0]),
                  Ellipse(width=3.9, height=1.5, stroke_width=0, fill_color="#5A1420", fill_opacity=1).move_to([0, 0.9, 0]),
                  r(0, 1.45, 2.6, 0.42, W, rad=0.1),
                  r(0, -0.65, 2.5, 3.1, "#FF8FA3", rad=1.24), ln((0, 0.5), (0, -1.5), "#D2657A", 8))


def owl():
    fur, pale = "#A9794F", "#E9D3B4"
    g = VGroup(p([(-1.7, 1.2), (-1.75, 2.7), (-0.5, 2.0)], fur, 0, fur), p([(1.7, 1.2), (1.75, 2.7), (0.5, 2.0)], fur, 0, fur),
               Ellipse(width=4.0, height=5.0, stroke_width=0, fill_color=fur, fill_opacity=1).move_to([0, -0.1, 0]),
               Ellipse(width=2.5, height=2.7, stroke_width=0, fill_color=pale, fill_opacity=1).move_to([0, -1.2, 0]))
    for sx in (-1, 1):
        g.add(c(0.85 * sx, 0.95, 0.85, W), c(0.85 * sx, 0.95, 0.45, BG), c(0.85 * sx + 0.15, 1.1, 0.13, W))
    return g.add(p([(-0.28, 0.5), (0.28, 0.5), (0, -0.15)], O, 0, O))


def dog():
    fur, dark = "#C98F5A", "#8A5A34"
    return VGroup(CubicBezier([-2.0, 0.2, 0], [-2.9, 0.5, 0], [-2.9, 1.3, 0], [-2.5, 1.7, 0], stroke_color=fur, stroke_width=20),
                  *[r(x, -1.6, 0.5, 1.7, fur, rad=0.2) for x in (-1.7, -1.05, 0.45, 1.05)],
                  r(-0.35, -0.35, 3.6, 1.7, fur, rad=0.75), p([(0.7, 0.2), (0.8, 1.4), (1.9, 1.3), (1.45, 0.1), (1.2, -0.3)], fur, 0, fur),
                  r(1.75, 1.35, 1.7, 1.45, fur, rad=0.6), r(2.6, 1.05, 1.3, 0.8, fur, rad=0.35),
                  Ellipse(width=0.65, height=1.4, stroke_width=0, fill_color=dark, fill_opacity=1).rotate(-0.2).move_to([1.15, 1.25, 0]),
                  c(3.15, 1.25, 0.22, BG), c(2.05, 1.6, 0.14, BG), r(1.25, 0.35, 0.95, 0.24, R, rad=0.1))


def stop_sign():
    a = np.arange(8) * PI / 4 + PI / 8
    g = VGroup(r(0, -2.0, 0.28, 2.6, L), p([(2.0 * np.cos(t), 0.7 + 2.0 * np.sin(t)) for t in a], W, 0, W),
               p([(1.8 * np.cos(t), 0.7 + 1.8 * np.sin(t)) for t in a], R, 0, "#D6303A"))
    return g.add(Text("STOP", weight=BOLD, color=W, font_size=64).set(width=2.7).move_to([0, 0.7, 0]))


def bump_dent():
    """Two discs shaded the opposite way round: lit from above, one is a bump and the other a dent."""
    g = VGroup()
    for x, up in ((-1.7, True), (1.7, False)):
        d = Circle(radius=1.45, stroke_width=0)
        d.set_fill(["#EEF1F5", "#3B424E"] if up else ["#3B424E", "#EEF1F5"], opacity=1).set_sheen_direction(DOWN)
        g.add(d.move_to([x, 0, 0]))
    return g


def face():
    skin, hair = "#F0C29A", "#5A3A28"
    g = VGroup(Ellipse(width=4.2, height=4.6, stroke_width=0, fill_color=hair, fill_opacity=1).move_to([0, 0.45, 0]),
               Ellipse(width=3.5, height=4.4, stroke_width=0, fill_color=skin, fill_opacity=1).move_to([0, -0.2, 0]),
               Arc(radius=0.85, start_angle=PI + 0.45, angle=PI - 0.9, stroke_color="#B5483F", stroke_width=13).move_to([0, -1.45, 0]),
               p([(0.05, 0.3), (-0.25, -0.65), (0.15, -0.65)], "#C98F68", 8))
    for sx in (-1, 1):
        g.add(Ellipse(width=0.85, height=0.55, stroke_width=0, fill_color=W, fill_opacity=1).move_to([0.8 * sx, 0.35, 0]),
              c(0.8 * sx, 0.35, 0.22, BG), ln((0.8 * sx - 0.45, 0.95), (0.8 * sx + 0.45, 0.95), hair, 11))
    return g


def dodo():
    """The dodo: a round grey body on short legs, a tuft of a tail and a great hooked beak."""
    grey, dark, bill = "#9AA7B8", "#76839A", "#F2C14E"
    return VGroup(
        *[c(-1.95 + 0.22 * k, 0.15 + 0.3 * k, 0.34, W) for k in range(3)],
        *[r(x, -1.95, 0.2, 0.9, bill, rad=0.08) for x in (-0.5, 0.35)],
        *[r(x + 0.16, -2.35, 0.62, 0.18, bill, rad=0.08) for x in (-0.5, 0.35)],
        Ellipse(width=3.5, height=2.7, stroke_width=0, fill_color=grey, fill_opacity=1).move_to([-0.2, -0.45, 0]),
        p([(0.55, -0.1), (1.5, -0.1), (1.35, 1.6), (0.65, 1.6)], grey, 0, grey, True), c(1.05, 1.6, 0.72, grey),
        Ellipse(width=1.5, height=0.95, stroke_width=0, fill_color=dark, fill_opacity=1).move_to([-0.45, -0.35, 0]).rotate(0.25),
        p([(1.5, 2.0), (2.5, 1.75), (2.62, 1.0), (2.3, 0.85), (2.15, 1.25), (1.45, 1.2)], bill, 0, bill, True),
        c(1.15, 1.75, 0.16, W), c(1.18, 1.75, 0.09, BG))


def iris():
    """An iris in flower: three upright petals, three that fall, a stem and two sword leaves."""
    pur, pale = "#8E6BFF", "#C3AEFF"

    def petal(x, y, w, h, a, col):
        return Ellipse(width=w, height=h, stroke_width=0, fill_color=col, fill_opacity=1).rotate(a).move_to([x, y, 0])

    return VGroup(
        r(0, -1.4, 0.16, 2.6, G, rad=0.06),
        p([(-0.05, -2.7), (-1.15, -0.5), (-0.35, -2.7)], G, 0, G, True), p([(0.05, -2.7), (1.05, -0.9), (0.35, -2.7)], G, 0, G, True),
        petal(-0.55, 1.35, 0.85, 1.9, 0.35, pale), petal(0.55, 1.35, 0.85, 1.9, -0.35, pale), petal(0, 1.5, 0.85, 2.0, 0, pur),
        petal(-1.0, 0.05, 0.9, 1.9, -0.95, pur), petal(1.0, 0.05, 0.9, 1.9, 0.95, pur), petal(0, -0.15, 0.95, 1.5, 0, pur),
        petal(0, 0.05, 0.28, 0.9, 0, Y))


def marshmallow():
    return VGroup(Ellipse(width=5.4, height=1.3, stroke_width=0, fill_color=L, fill_opacity=1).move_to([0, -1.5, 0]),
                  r(0, -0.35, 2.4, 2.1, W, rad=0.5), Ellipse(width=2.4, height=0.8, stroke_width=0, fill_color="#D9DEE6", fill_opacity=1).move_to([0, 0.6, 0]))


def calendar():
    g = VGroup(r(0, -0.2, 5.0, 4.4, W), r(0, 1.6, 5.0, 0.95, R))
    for k in range(15):
        g.add(r(-1.8 + 0.9 * (k % 5), 0.55 - 1.0 * (k // 5), 0.6, 0.6, G if k in (1, 4, 13) else "#C9D1DC"))
    return g


def compass():
    return VGroup(c(0, 0, 2.5, D, W, 12), p([(0.5, 0.2), (1.2, 1.7), (-0.2, 0.5)], R, 0, R), p([(-0.5, -0.2), (-1.2, -1.7), (0.2, -0.5)], W, 0, W),
                  p([(-0.45, 0.45), (1.3, 1.8), (0.45, -0.45)], R, 0, R), p([(-0.45, 0.45), (-1.3, -1.8), (0.45, -0.45)], W, 0, W), c(0, 0, 0.2, BG))


def urn_balls():
    g = VGroup(p([(-2.0, 1.8), (-2.2, -2.0), (2.2, -2.0), (2.0, 1.8)], W, 12))
    for k, (x, y) in enumerate([(-1.5, -1.5), (-0.5, -1.5), (0.5, -1.5), (1.5, -1.5), (-1.0, -0.6), (0, -0.6), (1.0, -0.6), (-0.5, 0.3), (0.6, 0.3)]):
        g.add(c(x, y, 0.45, R if k in (1, 4, 8) else B))
    return g


def fan():
    g = VGroup(ax())
    rng = np.random.default_rng(3)
    for k in range(9):
        y = np.cumsum(rng.normal(0, 0.28, 24))
        g.add(p([(-3 + 0.25 * i, 0.2 + v) for i, v in enumerate([0, *y])], (B, Y, G)[k % 3], 6))
    return g


def funnel():
    rng = np.random.default_rng(8)
    g = VGroup(p([(0, 2.5), (-2.6, -2.2), (2.6, -2.2)], L, 6, close=True))
    for k in range(22):
        y = rng.uniform(-2.0, 1.6)
        x = float(np.clip(rng.normal(0, 0.45), -0.9, 0.9)) * (2.5 - y) * 0.55
        if not (x < -0.35 and y < -0.6):        # the small studies nobody saw
            g.add(c(x, y, 0.15, Y))
    return g


def snip():
    """A pair of scissors (``scissors`` is the supply-and-demand cross)."""
    g = VGroup()
    for k in (1, -1):
        g.add(p([(-0.5, 0.35 * k), (3.0, -1.0 * k), (2.9, -0.65 * k), (-0.2, 0.75 * k)], W, 0, W), ring_(-1.55, 0.95 * k, 0.75, R, 20),
              ln((-0.95, 0.55 * k), (0.2, 0.0), R, 20))
    return g.add(c(0.55, 0, 0.14, BG))


def cheese():
    g = VGroup()
    for k, holes in enumerate((((0.1, 0.9, 0.3), (-0.2, -0.7, 0.25)), ((0.1, 0.9, 0.3), (0.2, -0.2, 0.22)), ((0.1, 0.9, 0.3), (-0.1, -1.1, 0.28)))):
        x = -1.9 + 1.7 * k
        g.add(p([(x - 0.6, 1.7), (x + 0.6, 2.2), (x + 0.6, -1.7), (x - 0.6, -2.2)], Y, 0, Y))
        g.add(*[Ellipse(width=q * 1.4, height=q * 2.2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([x + a, b, 0]) for a, b, q in holes])
    return g.add(ar((-3.0, 0.9), (3.1, 0.9), R, 10))


def venn():
    return VGroup(c(-0.95, 0.6, 1.5, B, o=0.55), c(0.95, 0.6, 1.5, R, o=0.55), c(0, -0.95, 1.5, Y, o=0.55))


def u_curve():
    return VGroup(ax(), f(lambda x: -1.2 + 3.0 * np.exp(-2.2 * (x + 2.7)) + 3.6 * np.exp(-1.5 * (2.7 - x)), -2.7, 2.7, Y, 14))


def skew():
    fn = lambda x: -2.0 + 3.6 * ((x + 2.8) / 0.9) * np.exp(1 - (x + 2.8) / 0.9)  # noqa: E731
    return VGroup(under(fn, -2.8, 3.0, B, 0.45), ax(), f(fn, -2.8, 3.0, B, 12), ln((-0.6, -2), (-0.6, 1.0), Y, 8))


def outcomes():
    g = VGroup()
    for k, (x, y) in enumerate(((-1.2, 1.2), (1.2, 1.2), (-1.2, -1.2), (1.2, -1.2))):
        ok = k in (0, 3)
        g.add(r(x, y, 2.1, 2.1, D, G if ok else R))
        g.add(p([(x - 0.5, y), (x - 0.12, y - 0.45), (x + 0.6, y + 0.5)], G, 16) if ok else
              VGroup(ln((x - 0.45, y - 0.45), (x + 0.45, y + 0.45), R, 16), ln((x - 0.45, y + 0.45), (x + 0.45, y - 0.45), R, 16)))
    return g


def hues():
    cols = ("#FF6B6B", "#FF9F43", "#FFD166", "#A8E05F", "#4CD98A", "#48D6C8", "#5AC8FA", "#6E8BFF", "#B79CFF", "#FF7AC6")
    return VGroup(*[c(2.1 * np.cos(2 * PI * k / 10), 2.1 * np.sin(2 * PI * k / 10), 0.55, q) for k, q in enumerate(cols)])


def needles():
    rng = np.random.default_rng(4)
    g = VGroup(*[ln((-3, y), (3, y), L, 6) for y in (-1.8, -0.6, 0.6, 1.8)])
    for _ in range(11):
        x, y, a = rng.uniform(-2.5, 2.5), rng.uniform(-1.9, 1.9), rng.uniform(0, PI)
        dx, dy = 0.48 * np.cos(a), 0.48 * np.sin(a)
        hit = any(min(y - dy, y + dy) <= q <= max(y - dy, y + dy) for q in (-1.8, -0.6, 0.6, 1.8))
        g.add(ln((x - dx, y - dy), (x + dx, y + dy), Y if hit else B, 10))
    return g


def elephant():
    g = VGroup(*[r(x, -1.35, 0.6, 1.7, "#7E8A9A", rad=0.15) for x in (-1.6, -0.75, 0.45, 1.1)])
    g.add(Ellipse(width=4.2, height=2.7, stroke_width=0, fill_color=L, fill_opacity=1).move_to([-0.4, 0, 0]), c(1.75, 0.7, 1.05, L))
    g.add(p([(2.55, 0.7), (2.85, -0.3), (2.75, -1.4), (3.15, -1.6)], L, 34), Ellipse(width=1.15, height=1.7, stroke_width=0, fill_color="#7E8A9A", fill_opacity=1).move_to([1.15, 0.7, 0]))
    return g.add(c(2.15, 0.95, 0.11, BG), p([(-2.4, 0.3), (-2.85, -0.7)], L, 10))


def reject():
    """Failed, withdrawn, wrong (``seal`` is the badge with a tick)."""
    return VGroup(c(0, 0, 2.2, R), ln((-0.95, -0.95), (0.95, 0.95), W, 46), ln((-0.95, 0.95), (0.95, -0.95), W, 46))


def straight():
    return VGroup(ax(), ln((-2.7, -1.6), (2.6, 1.9), Y, 14), *[c(x, -1.6 + (x + 2.7) * 3.5 / 5.3, 0.2, B) for x in (-2.0, -1.1, -0.2, 0.7, 1.6)])


def reversal():
    """Up within each group, down over all of them."""
    g = VGroup(ax())
    for x, y, col in ((-1.7, 0.9, B), (0.0, -0.1, G), (1.7, -1.1, V)):
        g.add(ln((x - 0.75, y - 0.45), (x + 0.75, y + 0.45), col, 12), *[c(x + d, y + 0.6 * d + e, 0.13, col) for d, e in ((-0.5, 0.2), (0.0, -0.22), (0.5, 0.2))])
    return g.add(DashedLine([-2.6, 1.7, 0], [2.7, -1.8, 0], color=R, stroke_width=12, dash_length=0.25))


def diff_in_diff():
    return VGroup(ax(), ln((-2.7, -1.5), (2.6, -0.5), B, 13), ln((-2.7, -0.5), (0, 0.0), Y, 13), ln((0, 0.0), (2.6, 1.9), Y, 13),
                  DashedLine([0, 0.0, 0], [2.6, 0.5, 0], color=L, stroke_width=10, dash_length=0.2), ar((2.3, 0.6), (2.3, 1.6), G, 10), ln((0, -2), (0, 2), L, 5))


def decay():
    return VGroup(ax(), f(lambda x: -1.7 + 3.4 * np.exp(-0.95 * (x + 2.7)), -2.7, 2.7, R, 14))


def blow_up():
    return VGroup(ax(), f(lambda x: -2.1 + 0.62 / (1 - (x + 2.7) / 5.6), -2.7, 2.05, R, 14),
                  DashedLine([2.5, -2, 0], [2.5, 2, 0], color=L, stroke_width=6, dash_length=0.2))


def links():
    g = VGroup()
    for k, x in enumerate((-2.4, -1.2, 0.0, 1.2, 2.4)):
        g.add(RoundedRectangle(corner_radius=0.42, width=1.65, height=0.95 if k % 2 == 0 else 0.42, stroke_color=Y if k == 0 else L, stroke_width=20).move_to([x, 0, 0]))
    return g.rotate(0.25)


def _pictures() -> dict:
    """The drawings: the functions above that can be called with nothing (the strokes they are made of cannot)."""
    out = {}
    for name, fn in list(globals().items()):
        if inspect.isfunction(fn) and fn.__module__ == __name__ and not name.startswith("_"):
            if all(a.default is not a.empty for a in inspect.signature(fn).parameters.values()) and name not in ("ax", "man", "head", "bulb"):
                out[name.rstrip("_")] = fn
    return {**out, "bulb": bulb, "light_bulb": bulb}


PICTURES = _pictures()

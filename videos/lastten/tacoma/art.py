"""What is drawn in the film: the deck cut across, the slenderest bridges side by side, the model that danced, a swing, an advertisement."""

from __future__ import annotations

import numpy as np
from manim import DOWN, LEFT, ORIGIN, PI, RIGHT, UP, Arc, Circle, Dot, Ellipse, Line, Polygon, Rectangle, RoundedRectangle, VGroup, VMobject

from explainer.lastten.kit import AMBER, BLUE, FAINT, INK, RED, SOFT, T
from explainer.lastten import draw as D
from videos.lastten.tacoma import compute as C

STEEL, DARK, ROAD = "#8FB0A6", "#33443F", "#B9BCC0"


def fill(m, c, o=1.0):
    return m.set_fill(c, o).set_stroke(width=0)


def section(kind: str = "plate", w: float = 5.0) -> VGroup:
    """The deck cut across, to scale: 39 feet from side to side, with plates 8 feet deep or a truss of 25."""
    u = w / 39
    road = fill(Rectangle(width=26 * u, height=1.1 * u), ROAD)
    walks = VGroup(*[fill(Rectangle(width=6.3 * u, height=1.1 * u), "#9A9DA3").move_to([s * 16.3 * u, 0.6 * u, 0]) for s in (-1, 1)])
    g = VGroup(road, walks)
    if kind == "plate":
        sides = VGroup(*[fill(Rectangle(width=0.9 * u, height=8 * u), STEEL).move_to([s * 19.5 * u, -0.9 * u, 0]) for s in (-1, 1)])
        beam = fill(Rectangle(width=38 * u, height=0.8 * u), DARK).move_to([0, -1.6 * u, 0])
    else:
        p = lambda x, y: np.array([x * u, y * u, 0])
        sides = VGroup()
        for s in (-19.5, 19.5):
            sides.add(Line(p(s, 1), p(s, -24), color=STEEL, stroke_width=9 * w / 5))
        beam = VGroup(*[Line(p(a, b), p(c, d), color=STEEL, stroke_width=5 * w / 5) for a, b, c, d in ((-19.5, -1.6, 19.5, -1.6), (-19.5, -24, 19.5, -24), (-19.5, -24, 0, -1.6), (19.5, -24, 0, -1.6))])
    g.add(beam, sides)
    g.sides = sides
    return g


def ribbons(long: float = 11.6, gap: float = 1.32) -> VGroup:
    """Four great bridges from above, drawn equally long: how wide each is for its length."""
    g = VGroup()
    names = (("George Washington", "乔治·华盛顿大桥"), ("Golden Gate", "金门大桥"), ("Tacoma Narrows", "塔科马海峡大桥"))
    for k, (en, zh) in enumerate(names):
        r = C.RATIO[en]
        bar = fill(Rectangle(width=long, height=long / r), RED if k == 2 else "#8894A5").move_to([0, -k * gap, 0])
        t = T(en, zh, 34, INK, bold=k == 2).next_to(bar, UP, buff=0.14).align_to(bar, LEFT)
        n = T(f"1 : {round(r)}", None, 38, RED if k == 2 else INK, bold=True).next_to(bar, UP, buff=0.12).align_to(bar, RIGHT)
        g.add(VGroup(bar, t, n))
    return g


def model(up: float = 0.0, turn: float = 0.0, w: float = 11.0, waves: int = 5) -> VGroup:
    """The bridge as a small model, seen from the side and a little above: ``up``: how far it is waved (-1..1), ``turn``: how far it is twisted (radians at the quarter points)."""
    n = 56
    H, half = w * 0.36, w * 0.5
    x = np.linspace(-half, half, n + 1)
    inside = np.abs(x) <= H
    lift = np.where(inside, 0.20 * up * np.sin(waves * PI * (x + H) / (2 * H)), 0)
    tilt = np.where(inside, turn * np.sin(PI * x / H), 0)
    d, e = 0.34, 0.30                                          # half the width as seen: up the picture for the far edge, and a slant
    far = np.stack([x + e * np.cos(tilt), lift + d * 0.55 * np.cos(tilt) + 0.60 * np.sin(tilt), 0 * x], 1)
    near = np.stack([x - e * np.cos(tilt), lift - d * 0.55 * np.cos(tilt) - 0.60 * np.sin(tilt), 0 * x], 1)
    g = VGroup()
    top = 1.75
    cab = lambda q, s: np.where(np.abs(q) <= H, 0.18 + (top - 0.18) * (q / H) ** 2, top - (top - 0.1) * np.clip((np.abs(q) - H) / (half - H), 0, 1) ** 0.8)
    for s, edge in ((1, far), (-1, near)):
        c = np.stack([x + s * e, cab(x, s) + s * 0.19 + 0.75 * (edge[:, 1] - s * 0.19) * inside, 0 * x], 1)
        line = VMobject(stroke_color="#7E8A99" if s > 0 else "#B8C2CE", stroke_width=3 if s > 0 else 4).set_points_as_corners(c)
        ropes = VGroup(*[Line(c[k], edge[k], color="#5D6876" if s > 0 else "#8A95A3", stroke_width=1.5) for k in range(2, n, 3)])
        towers = VGroup(*[Line([q + s * e, -1.25 + s * 0.19, 0], [q + s * e, top + s * 0.19 + 0.05, 0], color="#74818F" if s > 0 else "#AEB9C5", stroke_width=9) for q in (-H, H)])
        side = VGroup(towers, line, ropes)
        if s > 0:
            g.add(side)
            deck = VGroup()
            for k in range(n):
                shade = 0.62 + 0.38 * np.cos(tilt[k] * 1.6 + 0.3)
                col = np.array([0.72, 0.74, 0.76]) * shade if far[k, 1] > near[k, 1] else np.array([0.30, 0.36, 0.36])
                deck.add(Polygon(near[k], near[k + 1], far[k + 1], far[k], fill_color="#%02x%02x%02x" % tuple(int(255 * q) for q in col), fill_opacity=1, stroke_width=0.6, stroke_color="#808890"))
            g.add(deck, VMobject(stroke_color=STEEL, stroke_width=5).set_points_as_corners(far))
        else:
            g.add(VMobject(stroke_color=STEEL, stroke_width=7).set_points_as_corners(near), side)
    return g


def swing(a: float = 0.4, h: float = 4.4) -> VGroup:
    """A child on a swing, ``a`` radians out."""
    top = np.array([0, h, 0])
    d = np.array([np.sin(a), -np.cos(a), 0])
    n = np.array([np.cos(a), np.sin(a), 0])
    seat = top + d * h * 0.86
    p = lambda x, y: seat + n * x - d * y
    g = VGroup(Line([-1.9, 0, 0], top, color="#6B7787", stroke_width=9), Line([1.9, 0, 0], top, color="#6B7787", stroke_width=9), Line(top, seat, color=SOFT, stroke_width=3))
    body = VGroup(Line(p(-0.06, 0.08), p(-0.16, 0.72), color=AMBER, stroke_width=22), Circle(0.20).set_fill("#D9A98A", 1).set_stroke(width=0).move_to(p(-0.20, 1.05)),
                  Line(p(-0.02, 0.06), p(0.50, 0.10), color=BLUE, stroke_width=15), Line(p(0.50, 0.10), p(0.62, -0.38), color=BLUE, stroke_width=13), Line(p(-0.12, 0.62), p(0.05, 0.98), color=AMBER, stroke_width=10))
    g.add(Line(p(-0.42, 0), p(0.42, 0), color="#C08A4A", stroke_width=9), body)
    return g


def billboard(en: str, zh: str, w: float = 8.6) -> VGroup:
    """An advertisement by the road."""
    board = RoundedRectangle(corner_radius=0.08, width=w, height=2.9, fill_color="#EDE3CC", fill_opacity=1, stroke_color="#7A5A36", stroke_width=9)
    legs = VGroup(*[fill(Rectangle(width=0.22, height=1.7), "#6B4E30").move_to([x, -2.2, 0]) for x in (-w * 0.32, w * 0.32)])
    words = T(en, zh, 46, "#1E3A5C", bold=True)
    if words.width > w - 1:
        words.scale_to_fit_width(w - 1)
    bank = T("PACIFIC NATIONAL BANK", "太平洋国民银行", 26, "#8A2B22", bold=True).move_to([0, -0.85, 0])
    return VGroup(legs, board, words.move_to([0, 0.35, 0]), bank)


def beats(every: float, sec: float, w: float, color: str, r: float) -> VGroup:
    """Marks along a line of time ``w`` long."""
    k = np.arange(0, sec + 1e-6, every)
    return VGroup(*[Dot([-w / 2 + w * q / sec, 0, 0], r, color=color) for q in k])


def telephone(w: float = 3.4) -> VGroup:
    """A desk telephone of the thirties."""
    c, d = "#20242B", "#66707E"
    body = D.smooth_path([(-1.15, -0.95), (-1.05, -0.35), (-0.72, 0.42), (0.72, 0.42), (1.05, -0.35), (1.15, -0.95)])
    D.line_to(body, [-1.15, -0.95, 0])
    fill(body, c)
    dial = VGroup(Circle(0.52, fill_color="#E9E2CC", fill_opacity=1, stroke_color=d, stroke_width=3).move_to([0, -0.32, 0]), Circle(0.18, fill_color=c, fill_opacity=1, stroke_color=d, stroke_width=2).move_to([0, -0.32, 0]),
                  *[Circle(0.068, fill_color="#14171C", fill_opacity=1, stroke_width=0).move_to([0.35 * np.cos(a), -0.32 + 0.35 * np.sin(a), 0]) for a in np.linspace(-0.6, 4.6, 10)])
    hand = VGroup(fill(RoundedRectangle(corner_radius=0.16, width=2.3, height=0.32), c).move_to([0, 0.80, 0]), *[fill(RoundedRectangle(corner_radius=0.16, width=0.66, height=0.52), c).move_to([s * 0.95, 0.62, 0]) for s in (-1, 1)])
    hand.set_stroke(d, 2.5)
    g = VGroup(body, dial, hand)
    g.hand = hand
    return g.scale(w / 2.3)


def old_page(k: int = 0) -> VGroup:
    """A page of an old journal: columns of print too small to read, and on some an engraving of a hanging bridge."""
    g = VGroup(fill(Rectangle(width=3.3, height=4.3), "#000000", 0.4).shift(RIGHT * 0.07 + DOWN * 0.07), fill(Rectangle(width=3.3, height=4.3), "#E6D9BB"))
    ink, rng = "#6E6048", np.random.default_rng(40 + k)
    low = 0.35 if k % 2 == 0 else 1.75
    for x in (-0.72, 0.72):
        g.add(*[Line([x - 0.58, y, 0], [x - 0.58 + (1.16 if rng.random() < 0.8 else 0.7), y, 0], color=ink, stroke_width=3, stroke_opacity=0.65) for y in np.arange(low, -1.85, -0.2)])
    if k % 2 == 0:
        q = np.linspace(-0.75, 0.75, 13)
        c = lambda x: 0.85 + 0.75 * (x / 0.75) ** 2
        cable = VMobject(color=ink, stroke_width=4).set_points_as_corners([[x, c(x), 0] for x in q])
        g.add(cable, Line([-1.3, 0.75, 0], [1.3, 0.75, 0], color=ink, stroke_width=6), *[Line([x, 0.75, 0], [x, c(x), 0], color=ink, stroke_width=1.5) for x in q],
              *[Line([s * 0.75, 0.55, 0], [s * 0.75, 1.68, 0], color=ink, stroke_width=6) for s in (-1, 1)], *[Line([s * 0.75, 1.6, 0], [s * 1.3, 0.8, 0], color=ink, stroke_width=4) for s in (-1, 1)])
    return g

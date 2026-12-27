"""What is drawn in the film: the tank cut open, the shelf and its bolt, the switch, the filter made of what there was, the way round the Moon."""

from __future__ import annotations

import numpy as np
from manim import DOWN, LEFT, ORIGIN, PI, RIGHT, UP, Annulus, Arc, Circle, Dot, Ellipse, Line, Polygon, Rectangle, RoundedRectangle, VGroup, VMobject

from explainer.lastten import draw as D
from explainer.lastten.kit import AMBER, BLUE, FAINT, GREEN, INK, RED, SOFT, T
from videos.lastten.apollo13 import compute as C

STEEL, DARK, COLD, FOIL, EMBER = "#AEB9C5", "#1B2230", "#6FB7E9", "#D8DCE2", "#FF7A3C"


def fill(m, c, o=1.0):
    return m.set_fill(c, o).set_stroke(width=0)


def mix(a: str, b: str, k: float) -> str:
    p = [int(a[i: i + 2], 16) for i in (1, 3, 5)]
    q = [int(b[i: i + 2], 16) for i in (1, 3, 5)]
    k = min(1.0, max(0.0, k))
    return "#%02x%02x%02x" % tuple(round(x + (y - x) * k) for x, y in zip(p, q))


def cap(level: float, r: float) -> VMobject:
    """What stands in a round tank filled to ``level`` (0..1) of its height."""
    y = r * (2 * min(0.999, max(0.001, level)) - 1)
    a = np.arcsin(y / r)
    t = np.linspace(PI - a, 2 * PI + a, 60)
    m = VMobject().set_points_as_corners([[r * np.cos(q), r * np.sin(q), 0] for q in t])
    return m.close_path()


def heat_color(k: float) -> str:
    return mix(mix("#8A97A6", "#C2452A", k * 2), "#FFD27A", k * 2 - 1) if k > 0.5 else mix("#8A97A6", "#C2452A", k * 2)


def tank(level: float = 1.0, hot: float = 0.0, charred: float = 0.0, spin: float = 0.0, crooked: float = 0.0, r: float = 2.35) -> VGroup:
    """The oxygen tank cut open.  ``level``: how full; ``hot``: the heater, 0..1; ``charred``: how much of the wires' insulation is gone; ``spin``: the fans' angle;
    ``crooked``: how far the filling tube has slipped."""
    ri = r * 0.90
    g = VGroup(Circle(r).set_fill("#2A3342", 1).set_stroke(STEEL, 7), Circle(ri).set_fill("#0D131D", 1).set_stroke("#7C8896", 4))
    if level > 0.002:
        g.add(fill(cap(level, ri - 0.03), COLD, 0.55))
        if level < 0.985:
            y = ri * (2 * level - 1)
            w = np.sqrt(max(0, (ri - 0.03) ** 2 - y ** 2))
            g.add(Line([-w, y, 0], [w, y, 0], color="#CFEBFF", stroke_width=3))
    neck = VGroup(fill(Rectangle(width=0.95, height=0.62), "#3A4556").set_stroke(STEEL, 4).move_to([0, r + 0.22, 0]), fill(Rectangle(width=1.25, height=0.2), STEEL).move_to([0, r + 0.58, 0]))
    g.add(neck)
    c = heat_color(hot)
    tube = VGroup()
    if hot > 0.05:
        for k in range(4):
            tube.add(fill(RoundedRectangle(corner_radius=0.2 + 0.1 * k, width=0.5 + 0.28 * k, height=3.2 + 0.28 * k), EMBER, 0.10 * hot).move_to([0.48, -0.1, 0]))
    tube.add(fill(RoundedRectangle(corner_radius=0.10, width=0.34, height=3.15), c).move_to([0.48, -0.1, 0]))
    for y in (1.15, -1.35):
        w = 0.22 * abs(np.cos(spin)) + 0.05
        tube.add(fill(Ellipse(width=2 * w + 0.28, height=0.10), "#E8ECF1").move_to([0.48, y + 0.34 * np.sign(y), 0]), fill(Rectangle(width=0.42, height=0.44), mix("#5E6B7B", c, 0.6)).move_to([0.48, y, 0]))
    g.add(tube)
    g.add(fill(RoundedRectangle(corner_radius=0.06, width=0.20, height=2.9), "#C9D0D8").move_to([-0.52, -0.1, 0]))
    slip = 0.16 * crooked
    g.add(VMobject(stroke_color="#C9D0D8", stroke_width=9).set_points_as_corners([[-0.18, r + 0.5, 0], [-0.18, r - 0.42, 0]]),
          VMobject(stroke_color="#C9D0D8", stroke_width=9).set_points_as_corners([[-0.18 - slip, r - 0.50 - 0.5 * slip, 0], [-0.52 - 1.3 * slip, 1.45, 0]]))
    for s, col in ((0.0, "#F2F4F7"), (0.13, "#E6D9A8")):
        p = D.smooth_path([(0.16 + s, r + 0.4), (0.18 + s, 1.75), (0.76 + s * 0.6, 1.2), (0.78 + s * 0.6, 0.2), (0.76 + s * 0.6, -0.9)])
        p.set_stroke(mix(col, "#15110F", charred), 6 - 2.5 * charred)
        g.add(p)
        if charred > 0.3:
            for q in (0.30, 0.44, 0.58, 0.72, 0.86):
                a = p.point_from_proportion(q)
                b = p.point_from_proportion(min(1, q + 0.07 * (charred - 0.3) / 0.7))
                g.add(Line(a, b, color="#D98A4E", stroke_width=4))
    g.hub = np.array([0.80, 0.3, 0])
    return g


def shelf(front: float = 0.0, tanks: bool = True) -> VGroup:
    """The shelf with its two tanks, seen from the side; the back edge is held, and the ``front`` is lifted by that many units."""
    back = np.array([-3.9, 0, 0])
    m = VGroup(fill(RoundedRectangle(corner_radius=0.05, width=7.4, height=0.30), "#98A4B2").move_to([-0.2, 0, 0]))
    if tanks:
        for x, n in ((-2.0, "1"), (1.55, "2")):
            b = Circle(1.28).set_fill("#C4CBD4", 1).set_stroke("#68727F", 4).move_to([x, 1.50, 0])
            m.add(b, Arc(1.28, PI * 0.16, PI * 0.34, color="#F2F5F8", stroke_width=9).shift(b.get_center()).scale(0.86, about_point=b.get_center()), fill(Rectangle(width=0.62, height=0.34), "#7D8896").move_to([x, 2.90, 0]),
                  T(n, None, 62, "#1E2838", bold=True).move_to(b))
    return m.rotate(np.arcsin(front / 7.4), about_point=back)


def contacts(open_: float = 0.0, w: float = 5.6, weld: float = 0.0, spark: float = 0.0, seed: int = 0) -> VGroup:
    """A switch: two arms that part as they warm.  ``weld``: the points melted into one."""
    g = VGroup(D.rrect(w, 2.7, 0.18, "#141B28", "#46536A", 3))
    y = 0.62 * open_
    low = VGroup(fill(Rectangle(width=2.35, height=0.20), "#D19A5B").move_to([-1.25, -0.16, 0]), fill(Rectangle(width=0.34, height=0.24), "#F0E6D2").move_to([-0.10, 0.02, 0]))
    up = VGroup(fill(Rectangle(width=2.35, height=0.20), "#D19A5B").move_to([1.05, 0.42, 0]), fill(Rectangle(width=0.34, height=0.24), "#F0E6D2").move_to([-0.06, 0.24, 0])).rotate(-0.26 * open_, about_point=[2.2, 0.42, 0])
    g.add(low, up)
    if weld > 0:
        g.add(fill(Ellipse(width=0.62 * weld, height=0.52 * weld), "#7E858E").move_to([-0.08, 0.13, 0]), fill(Ellipse(width=0.30 * weld, height=0.16 * weld), "#B9C0C8").move_to([-0.15, 0.22, 0]))
    if spark > 0:
        rng = np.random.default_rng(seed)
        o = np.array([-0.08, 0.13, 0])
        g.add(*[fill(Circle(0.28 + 0.22 * k), "#9FD0FF", 0.18 * spark) .move_to(o) for k in range(4)])
        for a in rng.uniform(0, 2 * PI, 11):
            q = rng.uniform(0.45, 1.05)
            d = np.array([np.cos(a), np.sin(a), 0])
            g.add(VMobject(stroke_color="#FFFFFF", stroke_width=4, stroke_opacity=spark).set_points_as_corners([o + 0.12 * d, o + 0.55 * q * d + 0.07 * rng.normal(size=3) * [1, 1, 0], o + q * d]))
        g.add(fill(Circle(0.17), "#FFFFFF", spark).move_to(o))
    return g


def plug(volts: str, color: str, r: float = 1.25) -> VGroup:
    """A round socket and its pressure, in volts."""
    g = VGroup(Circle(r).set_fill("#141B28", 1).set_stroke(color, 7))
    g.add(*[fill(Circle(0.12), "#05070B").set_stroke("#8E99A8", 3).move_to([x, 0.62, 0]) for x in (-0.3, 0.3)])
    g.add(T(volts, None, 78, color, bold=True).move_to([0, -0.12, 0]))
    return g


def dial(k: float, end: str = "", r: float = 1.5, color: str = INK, red_from: float = 0.86) -> VGroup:
    """A round gauge whose hand stands at ``k`` (0..1) of its scale."""
    a = lambda q: np.radians(220 - 260 * q)
    p = lambda q, s: np.array([s * r * np.cos(a(q)), s * r * np.sin(a(q)), 0])
    g = VGroup(Circle(r).set_fill("#10161F", 1).set_stroke("#8693A5", 7), Arc(r * 0.80, a(red_from), a(1.0) - a(red_from), color=RED, stroke_width=11))
    g.add(*[Line(p(q, 0.70), p(q, 0.86), color=SOFT, stroke_width=5 if j % 2 == 0 else 3) for j, q in enumerate(np.linspace(0, 1, 11))])
    if end:
        g.add(T(end, None, 28, SOFT, bold=True).move_to([0, -0.62 * r, 0]))
    g.add(Line(-0.12 * p(k, 1), p(k, 0.74), color=color, stroke_width=9), fill(Circle(0.11 * r), "#C8D0DA"))
    return g


def lamps(on: int, n: int = 12, color: str = AMBER, gap: float = 0.62, cols: int = 12) -> VGroup:
    """Rows of small lamps, the first ``on`` of them lit."""
    g = VGroup()
    for k in range(n):
        lit = k < on
        x, y = gap * (k % cols), -gap * (k // cols)
        c = VGroup(fill(Circle(0.30), color, 0.18 if lit else 0), fill(Circle(0.19), color if lit else "#2B3444"))
        g.add(c.move_to([x, y, 0]))
    return g.move_to(ORIGIN)


def bulb(on: float = 1.0) -> VGroup:
    g = VGroup()
    if on > 0:
        g.add(*[fill(Circle(0.55 + 0.17 * k), AMBER, 0.10 * on) for k in range(4)])
    g.add(fill(Circle(0.42), mix("#39424F", "#FFE3A0", on)), fill(Rectangle(width=0.34, height=0.34), "#8E99A8").move_to([0, -0.50, 0]), fill(Rectangle(width=0.22, height=0.10), "#5D6876").move_to([0, -0.71, 0]))
    return g


# ------------------------------------------------------------------------------------------------------- the way round the Moon
def chart(w: float = 11.4) -> VGroup:
    """The way there and back, as it looks when the picture turns with the Moon.  ``.at(hours)`` gives the place that many hours from the lowest point."""
    t, p = C.path()
    u = w / 400_000
    o = np.array([-w * 0.46, 0, 0])
    put = lambda q: o + np.array([q[0] * u, -q[1] * u * 1.25, 0])
    e, m = o, put((C.APARTNESS, 0))
    g = VGroup(VGroup(fill(Circle(0.50), "#2F6FC2"), Arc(0.50, 0.3, 1.5, color="#EAF4FF", stroke_width=9), fill(Ellipse(width=0.5, height=0.22), "#5E9A5E").move_to([-0.1, -0.1, 0]).rotate(0.5)).move_to(e),
               VGroup(fill(Circle(0.24), "#B9BCC0"), fill(Circle(0.05), "#8B8F95").move_to([0.07, 0.05, 0]), fill(Circle(0.035), "#8B8F95").move_to([-0.08, -0.06, 0])).move_to(m))
    g.earth, g.moon = g[0], g[1]

    def way(a: float, b: float, **kw) -> VMobject:
        k = (t >= a) & (t <= b)
        pts = [put(q) for q in p[k]]
        pts = [np.asarray(C.place(a)) for _ in range(0)] + [put(C.place(a))] + pts + [put(C.place(b))]
        s = dict(stroke_color=INK, stroke_width=6)
        s.update(kw)
        return VMobject(**s).set_points_as_corners(pts)
    g.way, g.at, g.ends = way, lambda h: put(C.place(h)), (t[0], t[-1])
    return g


# --------------------------------------------------------------------------------------------------------------- the filter
def canister() -> VGroup:
    """One of Odyssey's: a square box with a grille."""
    g = VGroup(D.rrect(2.5, 2.5, 0.10, "#8D8A5C", "#C9C48A", 4), D.rrect(2.0, 2.0, 0.05, "#33352A", "#C9C48A", 2))
    g.add(*[Line([x, -0.94, 0], [x, 0.94, 0], color="#8D8A5C", stroke_width=5) for x in np.linspace(-0.8, 0.8, 7)])
    return g


def round_hole() -> VGroup:
    """And the place for one in Aquarius."""
    g = VGroup(D.rrect(3.6, 3.6, 0.14, "#38424F", "#68758A", 3), Circle(1.18).set_fill("#090D14", 1).set_stroke("#B7C1CD", 8))
    g.add(*[fill(Circle(0.09), "#8E99A8").move_to([1.5 * np.cos(a), 1.5 * np.sin(a), 0]) for a in np.arange(8) * PI / 4 + PI / 8])
    return g


def box3() -> VGroup:
    """The square canister standing on its side, with a little of its depth."""
    top = fill(Polygon([-1.7, 0.8, 0], [1.2, 0.8, 0], [1.9, 1.45, 0], [-1.0, 1.45, 0]), "#A7A36F").set_stroke("#D6D19A", 3)
    front = fill(Polygon([-1.7, -0.9, 0], [1.2, -0.9, 0], [1.2, 0.8, 0], [-1.7, 0.8, 0]), "#7F7C52").set_stroke("#D6D19A", 3)
    end = fill(Polygon([1.2, -0.9, 0], [1.9, -0.25, 0], [1.9, 1.45, 0], [1.2, 0.8, 0]), "#5F5D3C").set_stroke("#D6D19A", 3)
    return VGroup(top, front, end, *[Line([-1.45 + 0.29 * k, 0.88, 0], [-0.82 + 0.29 * k, 1.38, 0], color="#33352A", stroke_width=6) for k in range(9)])


def card_arch() -> VGroup:
    """A stiff card off the front of a checklist, bent over the top to hold the bag away."""
    m = D.smooth_path([(-1.5, 0.95), (-0.9, 1.75), (0.1, 2.05), (1.1, 1.85), (1.75, 1.3)])
    return VGroup(m.copy().set_stroke("#F2EEDF", 26), m.set_stroke("#B9B29A", 2))


def bag() -> VGroup:
    """A plastic bag pulled over it."""
    m = D.smooth_path([(-1.95, -0.75), (-1.98, 0.7), (-1.55, 1.7), (-0.4, 2.35), (0.9, 2.30), (1.95, 1.75), (2.25, 0.7), (2.1, -0.45)])
    D.line_to(m, [1.3, -1.12, 0], [-1.85, -1.12, 0])
    m.set_fill("#CFE6F5", 0.24).set_stroke("#E6F4FF", 3, 0.85)
    return VGroup(m, *[D.smooth_path(q).set_stroke("#FFFFFF", 3, 0.5) for q in ([(-1.6, 0.6), (-1.3, 1.5), (-0.6, 2.0)], [(0.2, 2.15), (0.9, 2.05), (1.5, 1.7)], [(1.9, 0.6), (2.0, 0.0), (1.9, -0.4)])])


def tape() -> VGroup:
    """Grey tape round the lot."""
    return VGroup(fill(Polygon([-1.98, -0.55, 0], [1.28, -0.62, 0], [1.28, -0.34, 0], [-1.98, -0.27, 0]), "#A3ABB4"), fill(Polygon([1.28, -0.62, 0], [2.18, 0.05, 0], [2.18, 0.33, 0], [1.28, -0.34, 0]), "#868E98"),
                  fill(Polygon([-1.98, 0.35, 0], [1.28, 0.28, 0], [1.28, 0.54, 0], [-1.98, 0.61, 0]), "#A3ABB4"), fill(Polygon([1.28, 0.28, 0], [2.2, 0.85, 0], [2.2, 1.11, 0], [1.28, 0.54, 0]), "#868E98"))


def hose() -> VGroup:
    """A hose from one of the suits."""
    m = D.smooth_path([(-0.35, 1.5), (-0.75, 2.6), (-2.0, 3.0), (-3.2, 2.3), (-3.7, 0.9), (-4.6, 0.3)])
    n = VGroup(m.copy().set_stroke("#2B5FA8", 34), m.copy().set_stroke("#4F86D0", 20))
    for q in np.linspace(0.02, 0.98, 30):
        a, b = m.point_from_proportion(max(0, q - 0.01)), m.point_from_proportion(min(1, q + 0.01))
        d = (b - a) / np.linalg.norm(b - a)
        v = np.array([-d[1], d[0], 0]) * 0.20
        n.add(Line(m.point_from_proportion(q) - v, m.point_from_proportion(q) + v, color="#1E467F", stroke_width=3))
    return n


def television(w: float = 6.6) -> VGroup:
    """A set of 1970, with a snowy picture of three men waving from a cabin."""
    g = VGroup(D.rrect(8.2, 5.4, 0.35, "#4A3320", "#7A5633", 5), D.rrect(5.9, 4.3, 0.55, "#0A0D12", "#2C2118", 6).move_to([-0.8, 0.1, 0]))
    pic = VGroup(fill(RoundedRectangle(corner_radius=0.45, width=5.5, height=3.95), "#6E7F8F"))
    for x, y, s in ((-1.55, -0.55, 0.92), (0.0, -0.30, 1.0), (1.55, -0.60, 0.92)):
        man = VGroup(fill(D.line_to(D.smooth_path([(-0.72, -1.0), (-0.62, -0.25), (-0.2, 0.0), (0.2, 0.0), (0.62, -0.25), (0.72, -1.0)]), [-0.72, -1.0, 0]), "#D7DDE2"), fill(Circle(0.33), "#A9A198").move_to([0, 0.38, 0]),
                     fill(D.line_to(Arc(0.35, 0.1, PI - 0.2).shift([0, 0.42, 0]), Arc(0.35, 0.1, 0.01).get_start() + np.array([0, 0.42, 0])), "#3B3A3A"))
        pic.add(man.scale(s).move_to([x, y, 0]))
    pic.move_to([-0.8, 0.1, 0])
    scan = VGroup(*[Line([-3.5, y, 0], [1.9, y, 0], color="#0A0D12", stroke_width=2, stroke_opacity=0.35) for y in np.arange(-1.75, 1.95, 0.12)])
    knobs = VGroup(*[Circle(0.30).set_fill("#C9B88A", 1).set_stroke("#2C2118", 4).move_to([3.15, y, 0]) for y in (1.4, 0.45)], *[Line([2.75, y, 0], [3.55, y, 0], color="#2C2118", stroke_width=6) for y in (-0.7, -1.0, -1.3, -1.6)])
    g.add(pic, scan, knobs)
    g.picture, g.scan = pic, scan
    return g.scale(w / 8.2)

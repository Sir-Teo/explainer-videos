"""Hand-drawn pictures for *The Last Ten Minutes*: what a renderer cannot show well.  Gauges, a breaker with tape on it, a page of
sums, a cockpit going dark, a map.  Each returns a VGroup with its moving parts as attributes."""

from __future__ import annotations

import numpy as np
from manim import (DOWN, ManimColor, LEFT, ORIGIN, PI, RIGHT, TAU, UP, Arc, ArcBetweenPoints, Circle, Difference, Dot, Ellipse, Intersection, Line, Polygon,
                   Rectangle, RoundedRectangle, Text, VGroup, VMobject, ValueTracker)

from .kit import AMBER, BLUE, EDGE, FAINT, GREEN, INK, MONO, PANEL, RED, SOFT, THOUGHT, TRUE, T

TAPE = "#F2C230"
METAL, METAL_DARK = "#3A4252", "#232936"
GROUND_ = "#0B0E14"
SCREEN, DEAD = "#0A1420", "#07090D"
SKY_C, EARTH_C = "#2E7FC2", "#8A5A2B"


def solid(m, color, opacity=1.0, stroke=None, width=0.0):
    m.set_fill(color, opacity)
    m.set_stroke(stroke or color, width, 1.0 if width else 0.0)
    return m


def line_to(m, *points):
    for q in points:
        m.add_line_to(np.array(q, float))
    return m


def rrect(w, h, r=0.12, color=PANEL, stroke=EDGE, sw=1.5, opacity=1.0):
    return RoundedRectangle(corner_radius=r, width=w, height=h, fill_color=color, fill_opacity=opacity, stroke_color=stroke, stroke_width=sw)


def smooth_path(points, closed=False, **kw):
    m = VMobject(**kw)
    p = [np.array([*q[:2], 0.0]) for q in points]
    m.set_points_smoothly(p + [p[0]] if closed else p)
    return m


# ------------------------------------------------------------------------------------------------------ the fuel gauges
def tape(words_en: str, words_zh: str, w: float = 2.2, h: float = 0.42, angle: float = 0.05, size: float = 20) -> VGroup:
    """A strip of yellow tape with something written on it, its ends torn."""
    rng = np.random.default_rng(len(words_en))
    n = 5
    left = [[-w / 2 + rng.uniform(-0.05, 0.05), h / 2 - h * k / n, 0] for k in range(n + 1)]
    right = [[w / 2 + rng.uniform(-0.05, 0.05), -h / 2 + h * k / n, 0] for k in range(n + 1)]
    strip = Polygon(*left, *right, fill_color=TAPE, fill_opacity=1, stroke_width=0)
    sheen = Rectangle(width=w * 0.96, height=h * 0.2, fill_color="#FFFFFF", fill_opacity=0.18, stroke_width=0).shift(UP * h * 0.22)
    t = T(words_en, words_zh, size, "#2A2208", bold=True)
    if t.width > w * 0.88:
        t.scale(w * 0.88 / t.width)
    return VGroup(strip, sheen, t).rotate(angle)


def fuel_gauges(values=("9.1", "0.0", "9.2"), scale: float = 1.0) -> VGroup:
    """The overhead panel's three fuel windows; ``g.digits`` are the lit figures (fade them for a blank gauge)."""
    plate = rrect(8.2, 2.9, 0.18, METAL, "#4B556A", 2)
    screws = VGroup(*[VGroup(Circle(0.08, fill_color="#5B667B", fill_opacity=1, stroke_width=0), Line(LEFT * 0.05, RIGHT * 0.05, color=METAL_DARK, stroke_width=2)
                             .rotate(k)).move_to([x, y, 0]) for k, (x, y) in enumerate(((-3.85, 1.2), (3.85, 1.2), (-3.85, -1.2), (3.85, -1.2)))])
    head = T("FUEL QTY   KGS x 1000", "燃油量   千克 × 1000", 22, INK, bold=True).move_to([0, 1.08, 0])
    glass, digits, names = VGroup(), VGroup(), VGroup()
    for k, (v, en, zh) in enumerate(zip(values, ("LEFT", "CENTRE", "RIGHT"), ("左", "中", "右"))):
        x = (k - 1) * 2.55
        glass.add(rrect(2.1, 1.05, 0.08, SCREEN, "#10151E", 4).move_to([x, 0.12, 0]))
        digits.add(Text(v, font=MONO, font_size=54, color=AMBER, weight="BOLD").move_to([x, 0.12, 0]))
        names.add(T(en, zh, 20, SOFT).move_to([x, -0.78, 0]))
    shine = VGroup(*[Polygon([x - 1.0, 0.6, 0], [x - 0.35, 0.6, 0], [x - 0.75, -0.36, 0], [x - 1.0, -0.36, 0], stroke_width=0, fill_color="#FFFFFF",
                             fill_opacity=0.045) for x in (-2.55, 0, 2.55)])
    g = VGroup(plate, screws, head, glass, digits, names, shine)
    g.digits, g.glass, g.plate = digits, glass, plate
    return g.scale(scale)


def breaker(n: str = "", r: float = 0.42, live: bool = False) -> VGroup:
    """A push-button circuit breaker seen from the front and a little below.  ``g.cap`` is the button, ``g.collar`` the white band that
    shows when it is out: ``pull(g)`` returns the shift that draws it out."""
    base = VGroup(Circle(r * 1.45, fill_color=METAL_DARK, fill_opacity=1, stroke_color="#4B556A", stroke_width=2),
                  Circle(r * 1.15, fill_color="#0D1016", fill_opacity=1, stroke_width=0))
    collar = Circle(r * 0.86, fill_color="#F2F0EA", fill_opacity=1, stroke_width=0)
    face = Circle(r, fill_color="#14171D", fill_opacity=1, stroke_color="#50596A", stroke_width=2.5)
    num = T(n or "5", None, 48 * r, SOFT, bold=True)
    cap = VGroup(face, num)
    g = VGroup(base, collar, cap)
    g.base, g.collar, g.cap, g.r = base, collar, cap, r
    return g


def out_shift(b) -> np.ndarray:
    """How far the button moves on screen when it is pulled out."""
    return (UP * 0.62 + RIGHT * 0.10) * b.cap.width


def breaker_panel(rows: int = 3, cols: int = 7, r: float = 0.30, at=(1, 4)) -> VGroup:
    """Rows of breakers on a panel; ``g.one`` is the one the story is about."""
    grid = VGroup()
    for j in range(rows):
        for i in range(cols):
            grid.add(breaker(str(([5, 3, 7, 10, 1, 5, 2, 15, 3])[(i * 3 + j * 5) % 9]), r).move_to([(i - (cols - 1) / 2) * r * 4.6, -(j - (rows - 1) / 2) * r * 4.9, 0]))
    names = VGroup(*[Line(LEFT * 0.36, RIGHT * 0.36, color="#5C6573", stroke_width=5).next_to(b.base, DOWN, buff=0.10) for b in grid])
    plate = rrect(cols * r * 4.6 + 0.5, rows * r * 4.9 + 0.55, 0.18, METAL, "#4B556A", 2)
    g = VGroup(plate, names, grid)
    g.one = grid[at[0] * cols + at[1]]
    g.one.cap[1].become(T("5", None, 48 * r, SOFT, bold=True).move_to(g.one.cap[1]))
    g.grid = grid
    return g


def processor(scale: float = 1.0) -> VGroup:
    """The fuel computer: a box with two channels in it."""
    case = rrect(3.9, 2.7, 0.12, METAL, "#5B667B", 2)
    lid = rrect(3.6, 0.42, 0.06, METAL_DARK, "#10151E", 1).move_to([0, 1.02, 0])
    lab = T("FUEL COMPUTER", "燃油计算机", 19, INK, bold=True).move_to(lid)
    chan = VGroup()
    for k, y in enumerate((0.28, -0.68)):
        body = rrect(3.3, 0.76, 0.08, "#121722", EDGE, 1.5).move_to([0, y, 0])
        name = T(f"CHANNEL {k + 1}", f"通道 {k + 1}", 21, INK).move_to([-0.45, y, 0])
        lamp = Circle(0.13, fill_color=GREEN, fill_opacity=1, stroke_width=0).move_to([1.25, y, 0])
        c = VGroup(body, name, lamp)
        c.lamp, c.body = lamp, body
        chan.add(c)
    g = VGroup(case, lid, lab, chan)
    g.channels = chan
    return g.scale(scale)


# ------------------------------------------------------------------------------------------------------------- people
SKIN = ("#D9A27E", "#C98F6B", "#E2B08F", "#B97C58")


def person(kind: str = "pilot", skin: int = 0, h: float = 3.0, facing: int = 1) -> VGroup:
    """Head and shoulders: a 'pilot' (cap, tie, stripes) or a 'technician' (overalls)."""
    s = h / 3.0
    pilot = kind == "pilot"
    cloth = "#1E2A44" if pilot else "#4A6A8C"
    body = smooth_path([(-1.05, -1.5), (-0.98, -0.72), (-0.62, -0.38), (-0.22, -0.24), (0.22, -0.24), (0.62, -0.38), (0.98, -0.72), (1.05, -1.5)])
    line_to(body, [-1.05, -1.5, 0])
    solid(body, cloth)
    neck = solid(Polygon([-0.2, 0.1, 0], [0.2, 0.1, 0], [0.24, -0.34, 0], [0, -0.5, 0], [-0.24, -0.34, 0]), SKIN[(skin + 1) % 4])
    head = solid(Ellipse(width=0.86, height=1.06), SKIN[skin]).move_to([0, 0.56, 0])
    ear = solid(Ellipse(width=0.13, height=0.24), SKIN[(skin + 1) % 4]).move_to([-0.42 * facing, 0.52, 0])
    eyes = VGroup(*[Ellipse(width=0.075, height=0.10, fill_color="#1B1B22", fill_opacity=1, stroke_width=0).move_to([x + 0.12 * facing, 0.60, 0])
                    for x in (-0.15, 0.15)])
    brows = VGroup(*[Line([x - 0.07 + 0.12 * facing, 0.735, 0], [x + 0.07 + 0.12 * facing, 0.735, 0], color="#4A3426", stroke_width=3.5 * s) for x in (-0.15, 0.15)])
    nose = Line([0.13 * facing, 0.56, 0], [0.18 * facing, 0.46, 0], color=SKIN[(skin + 1) % 4], stroke_width=4 * s)
    mouth = ArcBetweenPoints([0.02 * facing, 0.31, 0], [0.24 * facing, 0.32, 0], angle=0.5 * facing, color="#7A3F33", stroke_width=3 * s)
    g = VGroup(body, neck, ear, head)
    if pilot:
        shirt = solid(Polygon([-0.26, -0.27, 0], [0.26, -0.27, 0], [0, -1.15, 0]), "#EDEFF3")
        tie = solid(Polygon([-0.07, -0.42, 0], [0.07, -0.42, 0], [0.10, -0.95, 0], [0, -1.12, 0], [-0.10, -0.95, 0]), "#0F1626")
        marks = VGroup(*[Line([x, -0.62 - 0.09 * k, 0], [x + 0.32 * np.sign(x), -0.72 - 0.09 * k, 0], color="#E3B341", stroke_width=4 * s) for x in (-0.58, 0.58) for k in range(3)])
        crown = solid(line_to(smooth_path([(-0.50, 0.92), (-0.62, 1.20), (-0.2, 1.36), (0.2, 1.36), (0.62, 1.20), (0.50, 0.92)]), [-0.50, 0.92, 0]), "#1B2740")
        band = solid(Rectangle(width=0.98, height=0.13), "#0C1220").move_to([0, 0.94, 0])
        peak = solid(Ellipse(width=0.86, height=0.17), "#070A10").move_to([0.10 * facing, 0.86, 0])
        badge = Circle(0.07, fill_color="#E3B341", fill_opacity=1, stroke_width=0).move_to([0.05 * facing, 1.11, 0])
        g.add(shirt, tie, marks, eyes, brows, nose, mouth, crown, band, peak, badge)
    else:
        hair = solid(Difference(Ellipse(width=0.94, height=1.10).move_to([0, 0.62, 0]), Rectangle(width=1.4, height=1.2).move_to([0.06 * facing, 0.18, 0])), "#3A2A20")
        straps = VGroup(*[solid(Polygon([x - 0.1, -0.36, 0], [x + 0.1, -0.36, 0], [x * 0.9 + 0.1, -1.5, 0], [x * 0.9 - 0.1, -1.5, 0]), "#33506E") for x in (-0.42, 0.42)])
        pocket = rrect(0.34, 0.3, 0.03, "#33506E", "#26405B", 1).move_to([0.55, -1.12, 0])
        g.add(straps, pocket, eyes, brows, nose, mouth, hair)
    g.eyes = eyes
    return g.scale(s, about_point=ORIGIN)


def bubble(en: str, zh: str, w: float = 4.4, tail: int = -1, color: str = "#E9ECF2", ink: str = "#1A2030", size: float = 27, rows=None) -> VGroup:
    """Something said (or heard): a rounded card with a tail at its lower left (-1) or right (1)."""
    t = VGroup(*[T(*r, size=size, color=ink) for r in (rows or [(en, zh)])]).arrange(DOWN, buff=0.12)
    if t.width > w - 0.5:
        t.scale((w - 0.5) / t.width)
    box = RoundedRectangle(corner_radius=0.2, width=w, height=t.height + 0.55, fill_color=color, fill_opacity=1, stroke_width=0)
    x = tail * (w / 2 - 0.7)
    tip = Polygon([x - 0.2, -box.height / 2 + 0.02, 0], [x + 0.2, -box.height / 2 + 0.02, 0], [x + 0.32 * tail, -box.height / 2 - 0.38, 0], fill_color=color,
                  fill_opacity=1, stroke_width=0)
    return VGroup(tip, box, t.move_to(box))


# ------------------------------------------------------------------------------------------------------------ measuring
def wing_tank(level: float = 0.55, w: float = 8.4, h: float = 2.0) -> VGroup:
    """A wing cut open: the fuel in it, and the measuring stick that slides out below.  ``g.stick`` starts stowed."""
    top = [(-w / 2, 0.0), (-w * 0.38, h * 0.36), (-w * 0.12, h * 0.52), (w * 0.2, h * 0.42), (w / 2, 0.06)]
    low = [(w / 2, 0.02), (w * 0.2, -h * 0.30), (-w * 0.12, -h * 0.40), (-w * 0.38, -h * 0.26), (-w / 2, 0.0)]
    edge = [c.point_from_proportion(q) for c in (smooth_path(top), smooth_path(low)) for q in np.linspace(0, 1, 60)]
    skin = Polygon(*edge)
    shell = skin.copy()
    solid(shell, METAL, 1, "#8390A6", 5)
    inner = skin.copy().scale([0.80, 0.84, 1]).shift(LEFT * 0.35)
    solid(inner, "#0C1119", 1, "#5B667B", 2)
    bottom, height = inner.get_bottom()[1], inner.height
    y = bottom + level * height
    pool = Rectangle(width=w, height=y - bottom + 0.6).move_to([0, (y + bottom - 0.6) / 2, 0])
    fuel = Intersection(inner, pool, fill_color="#D99A35", fill_opacity=0.9, stroke_width=0)
    face = Line([fuel.get_left()[0] + 0.02, y, 0], [fuel.get_right()[0] - 0.02, y, 0], color="#FFD68A", stroke_width=4)
    x = -0.9
    long = height * 0.98
    rod = VGroup(Rectangle(width=0.12, height=long, fill_color="#DDE3EC", fill_opacity=1, stroke_width=0))
    ticks = VGroup(*[Line([-0.06, long / 2 - long * k / 12, 0], [0.06 if k % 3 else 0.14, long / 2 - long * k / 12, 0], color="#26303F", stroke_width=2) for k in range(1, 12)])
    knob = Circle(0.13, fill_color=RED, fill_opacity=1, stroke_width=0).move_to([0, -long / 2 - 0.08, 0])
    stick = VGroup(rod, ticks, knob).move_to([x, bottom + long / 2 - 0.05, 0])
    g = VGroup(shell, inner, fuel, face, stick)
    g.stick, g.fuel, g.face, g.inner, g.level_y, g.drop = stick, fuel, face, inner, y, y - bottom
    return g


def paper(w: float = 6.4, h: float = 6.2) -> VGroup:
    """A sheet of squared paper."""
    sheet = Rectangle(width=w, height=h, fill_color="#EFE8D8", fill_opacity=1, stroke_width=0)
    shade = Rectangle(width=w, height=h, fill_color="#000000", fill_opacity=0.45, stroke_width=0).shift(RIGHT * 0.12 + DOWN * 0.12)
    grid = VGroup(*[Line([-w / 2, y, 0], [w / 2, y, 0], color="#B9C8D8", stroke_width=1, stroke_opacity=0.6) for y in np.arange(-h / 2 + 0.4, h / 2, 0.4)],
                  *[Line([x, -h / 2, 0], [x, h / 2, 0], color="#B9C8D8", stroke_width=1, stroke_opacity=0.6) for x in np.arange(-w / 2 + 0.4, w / 2, 0.4)])
    margin = Line([-w / 2 + 0.8, -h / 2, 0], [-w / 2 + 0.8, h / 2, 0], color="#D98A8A", stroke_width=2)
    g = VGroup(shade, sheet, grid, margin)
    g.sheet = sheet
    return g


PENCIL = "#27324A"


def figures(s: str, size: float = 44, color: str = PENCIL) -> Text:
    return Text(s, font=MONO, font_size=size, color=color, weight="BOLD")


def tank_pair(top: float = 24_000.0, h: float = 4.0, w: float = 1.9, gap: float = 5.0) -> VGroup:
    """What they thought and what was there: two tanks to one scale, driven by the trackers ``g.thought`` and ``g.true`` (kilograms)."""
    from manim import always_redraw
    g = VGroup()
    g.thought, g.true = ValueTracker(0.0), ValueTracker(0.0)
    for k, (tr_, color, en, zh) in enumerate(((g.thought, THOUGHT, "what they thought", "他们以为有的"), (g.true, TRUE, "what was there", "实际有的"))):
        x = (k - 0.5) * gap
        glass = RoundedRectangle(corner_radius=0.22, width=w, height=h, fill_color="#0C1119", fill_opacity=1, stroke_color="#6B768A", stroke_width=3).move_to([x, 0, 0])
        ticks = VGroup(*[Line([x + w / 2 - 0.28, -h / 2 + h * q / top, 0], [x + w / 2 - 0.04, -h / 2 + h * q / top, 0], color="#6B768A", stroke_width=2) for q in range(4000, int(top), 4000)])

        def level(t=tr_, box=glass, c=color):       # follows its glass wherever the pair is put, at whatever size
            v, q = max(0.0, t.get_value()), box.width / w
            hh = max(0.012, (box.height - 0.16 * q) * v / top)
            return RoundedRectangle(corner_radius=min(0.16 * q, hh / 2.01), width=box.width - 0.16 * q, height=hh, fill_color=c, fill_opacity=0.92,
                                    stroke_width=0).move_to(box.get_bottom() + UP * (0.08 * q + hh / 2))

        def number(t=tr_, box=glass, c=color):
            v = round(max(0.0, t.get_value()) / 100) * 100
            q = box.width / w
            return VGroup(T(f"{v:,.0f}", None, 46, c, bold=True), T("kg", "千克", 28, c)).arrange(RIGHT, buff=0.14, aligned_edge=DOWN).scale(q) \
                .move_to(box.get_top() + UP * 0.52 * q)
        lab = T(en, zh, 28, SOFT).move_to([x, -h / 2 - 0.45, 0])
        g.add(VGroup(glass, always_redraw(level), ticks, always_redraw(number), lab))
    return g


# ---------------------------------------------------------------------------------------------------------- the cockpit
def _blend(m, colors, direction=DOWN):
    """Fill a shape with a gradient running in ``direction``."""
    m.set_fill(colors, 1.0)
    m.sheen_direction = np.array(direction, float)
    return m


def cockpit() -> VGroup:
    """The view forward from between the seats: window posts, the glare shield, the panel and the two control columns.  What is outside is
    the film behind.  ``g.screens`` are the television screens (each with ``.live``, what is on it), ``g.eicas`` the middle one, with
    ``needles[engine]``, ``figures[engine]`` and ``rows`` (where its messages stand); ``g.standby`` the four old instruments;
    ``g.caution`` the amber lights under the pilots' eyes; ``g.lit`` the figures on the autopilot's panel.
    ``g.outside`` may be a function that says how far the horizon outside is tilted (degrees, right end up): the artificial horizons follow it.  Everything on the panel moves a little: nothing in an aircraft is still."""
    frame, dark, sun = VGroup(), "#0A0B10", "#E9A25E"

    def rim(*pts, w=2.5, o=0.55):
        return VMobject(stroke_color=sun, stroke_width=w, stroke_opacity=o).set_points_as_corners([np.array([*q, 0.0]) for q in pts])
    roof = Polygon([-8, 4.6, 0], [8, 4.6, 0], [8, 3.62, 0], [3.6, 3.30, 0], [0, 3.20, 0], [-3.6, 3.30, 0], [-8, 3.62, 0])
    frame.add(_blend(solid(roof, dark), ["#1B1D26", dark], UP), rim((-8, 3.62), (-3.6, 3.30), (0, 3.20), (3.6, 3.30), (8, 3.62), o=0.35))
    rng = np.random.default_rng(6)
    for row, y in enumerate((3.86, 3.62)):                      # the lower edge of the overhead panel
        for k in range(-11, 12):
            lit = rng.random()
            c = "#F3E3B4" if lit > 0.86 else "#8FC8E8" if lit > 0.80 else "#2A2E3A"
            frame.add(RoundedRectangle(corner_radius=0.02, width=0.20, height=0.11, fill_color=c, fill_opacity=0.9 if lit > 0.80 else 1.0, stroke_width=0)
                      .move_to([0.33 * k, y + 0.0009 * (0.33 * k) ** 2 * 10, 0]))
    post = Polygon([-0.17, 3.35, 0], [0.17, 3.35, 0], [0.27, -0.3, 0], [-0.27, -0.3, 0])
    frame.add(_blend(solid(post, dark), ["#191B23", "#08090D"], RIGHT), rim((-0.17, 3.2), (-0.262, -0.1), w=3))
    for s in (-1, 1):
        side = Polygon([s * 5.35, 3.6, 0], [s * 5.75, 3.6, 0], [s * 6.9, -0.6, 0], [s * 6.35, -0.6, 0])
        frame.add(_blend(solid(side, dark), ["#191B23", "#08090D"], RIGHT), rim(*(((-5.75, 3.55), (-6.9, -0.6)) if s < 0 else ((5.35, 3.45), (6.35, -0.6))), w=3))

    top = [(-8, -0.62), (-5.2, -0.10), (-2.2, 0.15), (0, 0.20), (2.2, 0.15), (5.2, -0.10), (8, -0.62)]
    shield = smooth_path(top)
    line_to(shield, [8, -4.6, 0], [-8, -4.6, 0], [-8, -0.62, 0])
    solid(shield, "#0D0F15")
    lip = smooth_path(top)
    lip.set_stroke(sun, 3.5, 0.60)
    face = Polygon([-8, -1.10, 0], [-5.2, -0.62, 0], [5.2, -0.62, 0], [8, -1.10, 0], [8, -4.6, 0], [-8, -4.6, 0])
    _blend(solid(face, "#2C2F38"), ["#3B3D45", "#1D2028"], DOWN)
    under = Polygon([-8, -1.10, 0], [-5.2, -0.62, 0], [5.2, -0.62, 0], [8, -1.10, 0], [8, -1.32, 0], [5.2, -0.84, 0], [-5.2, -0.84, 0], [-8, -1.32, 0],
                    fill_color="#000000", fill_opacity=0.42, stroke_width=0)
    seams = VGroup(*[Line([x, -0.66, 0], [x, -4.2, 0], color="#101218", stroke_width=3) for x in (-3.72, -1.42, 1.42, 3.72)],
                   *[Dot([x + dx, y, 0], 0.028, color="#15171D") for x in (-3.72, -1.42, 1.42, 3.72) for dx in (-0.12, 0.12) for y in (-1.02, -2.2, -3.5)])

    strip = rrect(5.9, 0.40, 0.05, "#23262F", "#3A3F4C", 1.5).move_to([0, -0.24, 0])      # the autopilot's panel on the glare shield
    mode = VGroup(strip)
    for x, t in ((-2.25, "274"), (-1.15, ".80"), (0.0, "270"), (1.15, "0000"), (2.25, "41000")):
        box = rrect(0.62, 0.17, 0.02, "#050608", "#000000", 0).move_to([x, -0.17, 0])
        mode.add(box, Text(t, font=MONO, font_size=11, color="#FFC46B", weight="BOLD").move_to(box),
                 Circle(0.055, fill_color="#0C0D11", fill_opacity=1, stroke_color="#767D8C", stroke_width=1.5).move_to([x, -0.355, 0]))
    for x in (-1.70, -0.58, 0.58, 1.70):
        for dx in (-0.12, 0.12):
            on = (x, dx) in ((-0.58, 0.12), (0.58, -0.12))
            mode.add(rrect(0.17, 0.13, 0.02, "#E8F0D8" if on else "#14161C", "#555C6B", 1).move_to([x + dx, -0.24, 0]))
    caution = VGroup(*[VGroup(rrect(0.46, 0.17, 0.02, "#2B0F0E", "#4A4F5C", 1.5).move_to([x, -0.20, 0]), rrect(0.46, 0.17, 0.02, "#33260C", "#4A4F5C", 1.5).move_to([x, -0.40, 0]))
                       for x in (-3.62, 3.62)])

    screens, tilt = VGroup(), _Tilt()

    def tube(x, y, w, h, live):
        bezel = rrect(w + 0.26, h + 0.24, 0.1, "#101217", "#4A505E", 2).move_to([x, y, 0])
        glass = rrect(w, h, 0.05, DEAD, "#000000", 0).move_to([x, y, 0])
        live.move_to([x, y, 0])
        sheen = Polygon([x - w / 2, y + h / 2, 0], [x - w * 0.05, y + h / 2, 0], [x - w * 0.36, y - h / 2, 0], [x - w / 2, y - h / 2, 0], fill_color="#FFD9B0", fill_opacity=0.045, stroke_width=0)
        s = VGroup(bezel, glass, live, sheen)
        s.live, s.glass = live, glass
        return s
    for k, x in enumerate((-4.95, 4.95)):
        screens.add(tube(x, -1.62, 2.0, 1.40, attitude(2.0, 1.40, k, tilt)))
        screens.add(tube(x, -3.24, 2.0, 1.36, compass_rose(2.0, 1.36, k)))
    screens.add(tube(0.0, -1.50, 2.45, 1.45, engine_page(2.45, 1.45, 0)))
    screens.add(tube(0.0, -3.22, 2.45, 1.45, engine_page(2.45, 1.45, 1)))
    standby = VGroup(standby_horizon(0.46).move_to([-2.55, -1.42, 0]), dial(0.46, 11, 0.62, "KTS").move_to([-2.55, -2.62, 0]), dial(0.46, 10, 0.35, "ALT").move_to([2.55, -2.62, 0]),
                     whiskey_compass().move_to([0, 2.62, 0]))
    ball = standby[0].ball
    ball.a = 0.0

    def level(m, dt):
        m.rotate(tilt.now - m.a, about_point=standby[0][0].get_center())
        m.a = tilt.now
    ball.add_updater(level)
    others = VGroup(*[dial(r, 8, a, dim=True).move_to([x, y, 0]) for x, y, r, a in ((2.55, -1.42, 0.46, 0.2), (-2.55, -3.70, 0.36, 0.3), (2.55, -3.70, 0.36, 0.7))])
    for k, d in enumerate((*others, standby[1])):
        d.needle.add_updater(_tremble(d.hub, 0.020, 1.3 + 0.37 * k, k))
    yokes = VGroup()
    for x in (-4.95, 4.95):
        wheel = smooth_path([(x - 1.02, -3.62), (x - 1.16, -3.78), (x - 1.12, -4.12), (x - 0.62, -4.30), (x, -4.22), (x + 0.62, -4.30), (x + 1.12, -4.12), (x + 1.16, -3.78), (x + 1.02, -3.62)])
        wheel.set_stroke("#07080B", 26)
        edge = smooth_path([(x - 1.02, -3.545), (x - 1.20, -3.70), (x - 1.225, -3.95)])
        yokes.add(wheel, edge.set_stroke(sun, 2.5, 0.45), Dot([x - 1.02, -3.62, 0], 0.13, color="#07080B"), Dot([x + 1.02, -3.62, 0], 0.13, color="#07080B"),
                  Dot([x - 1.0, -3.585, 0], 0.035, color=RED))
    g = VGroup(frame, shield, lip, face, under, seams, mode, caution, others, screens, standby, yokes)
    frame.add_updater(lambda m, dt: tilt.step(dt, g.outside))
    g.outside = None
    g.screens, g.standby, g.frame, g.eicas, g.caution = screens, standby, frame, screens[4].live, VGroup(*[c[1] for c in caution])
    g.lower = screens[5].live                    # the other engine figures: ``bars[engine]``, ``figures[engine]``
    g.lit = VGroup(*[m for m in mode if isinstance(m, Text)], *[m for m in mode if m.get_fill_color() == ManimColor("#E8F0D8")])
    return g


class _Tilt:
    """How far the horizon stands tilted on the instruments, in radians."""

    def __init__(self):
        self.t, self.now = 0.0, 0.0

    def step(self, dt, outside=None):
        self.t += dt
        goal = np.radians(outside()) if outside else 0.045 * np.sin(0.62 * self.t) + 0.018 * np.sin(1.7 * self.t)
        self.now += float(np.clip(goal - self.now, -0.35 * dt, 0.35 * dt))


def _tremble(hub, size: float, rate: float, seed: int = 0):
    """An updater for a needle that is never quite still: it wanders by about ``size`` radians."""
    state = {"t": 3.7 * seed, "a": 0.0}

    def upd(m, dt):
        state["t"] += dt
        t = state["t"] * rate
        a = size * (np.sin(1.7 * t) + 0.6 * np.sin(4.3 * t + 1) + 0.4 * np.sin(9.1 * t + 2))
        m.rotate(a - state["a"], about_point=hub.get_center())
        state["a"] = a
    return upd


def flash(lights, color: str = AMBER, dark: str = "#33260C", rate: float = 1.6) -> None:
    """Set warning lights blinking (``lights.clear_updaters()`` and a new colour stop them)."""
    lights.t = 0.0

    def upd(m, dt):
        m.t += dt
        m.set_fill(color if (m.t * rate) % 1 < 0.6 else dark)
    lights.add_updater(upd)


def unwind(pit: VGroup) -> None:
    """The standby instruments of a glider: the altimeter winds down."""
    alt = pit.standby[2]
    alt.needle.add_updater(lambda m, dt: m.rotate(0.22 * dt, about_point=alt.hub.get_center()))


def attitude(w, h, seed: int = 0, tilt: "_Tilt | None" = None) -> VGroup:
    """The artificial horizon on its screen, with the speed scale and the height at its sides; the horizon rides with the aircraft."""
    sky = _blend(Rectangle(width=w, height=h, fill_opacity=1, stroke_width=0), ["#1F62A8", "#4A9AD8"], DOWN)
    earth = Polygon([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, -0.05 * h, 0], [-w / 2, -0.05 * h, 0], fill_color="#84552A", fill_opacity=1, stroke_width=0)
    hor = Line([-w / 2, -0.05 * h, 0], [w / 2, -0.05 * h, 0], color=INK, stroke_width=2)
    rungs = VGroup(*[Line([-0.09 - 0.09 * (k % 2), y * h, 0], [0.09 + 0.09 * (k % 2), y * h, 0], color=INK, stroke_width=1.5) for k, y in enumerate((-0.28, -0.17, 0.06, 0.17, 0.28, 0.39))])
    arc = Arc(radius=0.40 * h, start_angle=PI * 0.30, angle=PI * 0.40, color=INK, stroke_width=2).shift(UP * 0.02 * h)
    tip = Polygon([0, 0.40 * h, 0], [-0.045, 0.345 * h, 0], [0.045, 0.345 * h, 0], fill_color=INK, fill_opacity=1, stroke_width=0)
    wings = VGroup(Line([-0.52, 0, 0], [-0.20, 0, 0], color=AMBER, stroke_width=5), Line([-0.20, 0, 0], [-0.20, -0.07, 0], color=AMBER, stroke_width=5),
                   Line([0.20, 0, 0], [0.52, 0, 0], color=AMBER, stroke_width=5), Line([0.20, 0, 0], [0.20, -0.07, 0], color=AMBER, stroke_width=5), Dot(ORIGIN, 0.03, color=AMBER))
    tapes = VGroup(*[VGroup(Rectangle(width=0.30, height=h * 0.80, fill_color="#0A0E14", fill_opacity=0.60, stroke_width=0),
                            *[Line([-0.13 * s, y, 0], [-0.03 * s, y, 0], color=INK, stroke_width=1.2) for y in np.linspace(-0.36, 0.36, 9) * h],
                            Text(word, font=MONO, font_size=10, color="#7ED6A0", weight="BOLD")).move_to([s * (w / 2 - 0.19), 0, 0]) for s, word in ((-1, "272"), (1, "410"))])
    ride = VGroup(earth, hor, rungs)
    ride.t, ride.y = 5.0 * seed, 0.0

    def sway(m, dt):
        m.t += dt
        c = sky.get_center()
        lean, up = np.tan(tilt.now) if tilt else 0.045 * np.sin(0.62 * m.t), h * (-0.05 + 0.020 * np.sin(0.41 * m.t + 1))
        a, b = c + [-w / 2, up - lean * w / 2, 0], c + [w / 2, up + lean * w / 2, 0]
        m[0].set_points_as_corners([c + [-w / 2, -h / 2, 0], c + [w / 2, -h / 2, 0], b, a, c + [-w / 2, -h / 2, 0]])
        m[1].put_start_and_end_on(a, b)
        turn = np.arctan(lean)
        m[2].rotate(turn - m.turn, about_point=c + [0, m.y, 0]).shift(UP * (up - m.y))
        m.y, m.turn = up, turn
    ride.y, ride.turn = -0.05 * h, 0.0
    ride.add_updater(sway)
    return VGroup(sky, ride, arc, tip, wings, tapes)


def compass_rose(w, h, seed: int = 0) -> VGroup:
    """The map screen: the compass arc, the route in magenta, the wind."""
    back = Rectangle(width=w, height=h, fill_color=SCREEN, fill_opacity=1, stroke_width=0)
    r, base = 0.80 * h, DOWN * h * 0.40
    arc = Arc(radius=r, start_angle=PI * 0.20, angle=PI * 0.60, color=INK, stroke_width=2).shift(base)
    ticks = VGroup(*[Line([r * np.cos(a), r * np.sin(a), 0], [(r - 0.06 - 0.05 * (k % 2)) * np.cos(a), (r - 0.06 - 0.05 * (k % 2)) * np.sin(a), 0], color=INK, stroke_width=1.6).shift(base)
                     for k, a in enumerate(np.linspace(PI * 0.24, PI * 0.76, 17))])
    route = VGroup(Line([0, -0.36 * h, 0], [0.07, 0.10 * h, 0], color="#E67BE0", stroke_width=3), Line([0.07, 0.10 * h, 0], [-0.05, 0.33 * h, 0], color="#E67BE0", stroke_width=3),
                   *[Polygon(*[[x + 0.05 * np.cos(q), y * h + 0.05 * np.sin(q), 0] for q in np.arange(4) * PI / 2], color="#E67BE0", stroke_width=2) for x, y in ((0.07, 0.10), (-0.05, 0.33))])
    craft = Polygon([0, -0.24 * h, 0], [-0.09, -0.40 * h, 0], [0.09, -0.40 * h, 0], color=INK, stroke_width=2, fill_opacity=0)
    head = VGroup(rrect(0.36, 0.17, 0.02, SCREEN, INK, 1.5), Text("274", font=MONO, font_size=11, color=INK)).move_to([0, 0.44 * h, 0])
    turning = VGroup(ticks, route)
    turning.t, turning.a = 4.0 * seed, 0.0

    def sway(m, dt):
        m.t += dt
        a = 0.035 * np.sin(0.45 * m.t)
        m.rotate(a - m.a, about_point=back.get_center() + base)
        m.a = a
    turning.add_updater(sway)
    return VGroup(back, arc, turning, craft, head)


def engine_page(w, h, kind) -> VGroup:
    """The middle screens.  ``kind`` 0: messages on the left, two dials to each engine on the right; 1: the other engine figures."""
    back = Rectangle(width=w, height=h, fill_color=SCREEN, fill_opacity=1, stroke_width=0)
    g = VGroup(back)
    if kind == 0:
        g.needles, g.figures = [VGroup(), VGroup()], [VGroup(), VGroup()]
        for e, x in enumerate((0.42, 0.94)):
            for k, (y, n) in enumerate(((0.38, "1.42"), (-0.26, "88.4"))):
                rim = Arc(radius=0.21, start_angle=PI * 1.0, angle=-PI * 1.2, color=INK, stroke_width=2.5).shift([x, y, 0])
                red = Arc(radius=0.21, start_angle=-PI * 0.10, angle=-PI * 0.10, color=RED, stroke_width=4).shift([x, y, 0])
                hub = Dot([x, y, 0], 0.018, color=INK)
                a = PI * (0.24 - 0.06 * k)
                needle = Line([x, y, 0], [x + 0.19 * np.cos(a), y + 0.19 * np.sin(a), 0], color=GREEN, stroke_width=3.5)
                needle.hub = hub
                needle.add_updater(_tremble(hub, 0.030, 1.6 + 0.3 * e, 2 * e + k))
                fig = Text(n, font=MONO, font_size=11, color=INK, weight="BOLD").move_to([x, y - 0.25, 0])
                g.add(rim, red, needle, hub, fig)
                g.needles[e].add(needle)
                g.figures[e].add(fig)
        g.add(Line([0.10, 0.62, 0], [0.10, -0.62, 0], color="#2C3A4C", stroke_width=1.5), *[Text(t, font=MONO, font_size=8, color="#74C0EA").move_to([0.68, y, 0]) for t, y in (("EPR", 0.61), ("N1", -0.03))])
        g.rows = [np.array([-0.56, 0.52 - 0.28 * k, 0]) for k in range(4)]
    else:
        g.bars, g.figures = [VGroup(), VGroup()], [VGroup(), VGroup()]
        for e, x in enumerate((-0.62, 0.62)):
            for k, (n, long) in enumerate((("92.1", 0.62), ("4.9", 0.45), ("48", 0.52), ("17", 0.38))):
                y = 0.50 - 0.32 * k
                bar = Rectangle(width=long, height=0.05, fill_color=GREEN, fill_opacity=0.9, stroke_width=0).move_to([x - 0.40 + long / 2, y - 0.09, 0])
                g.add(Line([x - 0.40, y - 0.09, 0], [x + 0.40, y - 0.09, 0], color="#2C3A4C", stroke_width=2), bar, Text(n, font=MONO, font_size=10, color=INK).move_to([x - 0.22, y + 0.04, 0]))
                g.bars[e].add(bar)
                g.figures[e].add(g[-1])
        g.add(*[Text(t, font=MONO, font_size=8, color="#74C0EA").move_to([0, 0.50 - 0.32 * k, 0]) for k, t in enumerate(("N2", "FF", "OIL P", "VIB"))])
    return g


def dial(r: float, n: int = 10, at: float = 0.4, word: str = "", dim: bool = False) -> VGroup:
    """A round instrument with a needle (``g.needle`` turns about ``g.hub``)."""
    ink = "#4B5464" if dim else INK
    rim = Circle(r, fill_color="#06080B", fill_opacity=1, stroke_color="#3A4252", stroke_width=3)
    marks = VGroup(*[Line([r * 0.88 * np.cos(a), r * 0.88 * np.sin(a), 0], [r * 0.70 * np.cos(a), r * 0.70 * np.sin(a), 0], color=ink, stroke_width=2) for a in
                     PI / 2 - np.arange(n) * TAU / n])
    a = PI / 2 - at * TAU
    needle = Line(ORIGIN, [r * 0.62 * np.cos(a), r * 0.62 * np.sin(a), 0], color=ink, stroke_width=4)
    hub = Dot(ORIGIN, r * 0.09, color=ink)
    ring = Circle(r * 1.10, fill_color="#121419", fill_opacity=1, stroke_color="#4A505E", stroke_width=2)
    name = Text(word, font=MONO, font_size=24 * r, color=ink).move_to([0, 0.36 * r, 0]) if word else VGroup()
    g = VGroup(ring, rim, marks, name, needle, hub)
    g.needle, g.hub, g.rim = needle, hub, rim
    return g


def standby_horizon(r: float) -> VGroup:
    up = solid(line_to(Arc(radius=r * 0.82, start_angle=0, angle=PI), [r * 0.82, 0, 0]), SKY_C)
    down = solid(line_to(Arc(radius=r * 0.82, start_angle=PI, angle=PI), [-r * 0.82, 0, 0]), EARTH_C)
    rim = Circle(r, fill_opacity=0, stroke_color="#3A4252", stroke_width=5)
    back = Circle(r, fill_color="#06080B", fill_opacity=1, stroke_width=0)
    wings = VGroup(Line([-r * 0.55, 0, 0], [-r * 0.18, 0, 0], color=AMBER, stroke_width=5), Line([r * 0.18, 0, 0], [r * 0.55, 0, 0], color=AMBER, stroke_width=5))
    ball = VGroup(up, down)
    g = VGroup(back, ball, rim, wings)
    g.ball = ball
    return g


def whiskey_compass(w: float = 0.95) -> VGroup:
    """The little magnetic compass that sits up by the windscreen."""
    case = rrect(w, 0.52, 0.12, "#090B10", "#3A4252", 3)
    card = rrect(w * 0.8, 0.27, 0.03, "#11161F", "#000000", 0)
    t = Text("24 W 30", font=MONO, font_size=15, color=INK)
    t.scale(w * 0.70 / t.width).move_to(card)
    lubber = Line([0, 0.13, 0], [0, -0.13, 0], color=AMBER, stroke_width=2)
    foot = Rectangle(width=0.16, height=0.3, fill_color="#090B10", fill_opacity=1, stroke_width=0).shift(UP * 0.4)
    return VGroup(foot, case, card, t, lubber)


# ----------------------------------------------------------------------------------------------------------------- maps
# Lake Winnipeg's shore, simplified by hand (longitude, latitude)
LAKE = [(-96.80, 50.38), (-96.97, 50.48), (-96.98, 50.63), (-96.97, 50.90), (-96.88, 51.02), (-96.98, 51.15), (-97.10, 51.35), (-96.95, 51.52), (-96.94, 51.72),
        (-97.25, 51.92), (-97.70, 52.10), (-98.02, 52.32), (-98.30, 52.62), (-98.62, 52.92), (-99.20, 53.15), (-98.90, 53.45), (-98.72, 53.75), (-98.10, 53.86),
        (-97.85, 53.68), (-97.74, 53.35), (-97.42, 53.02), (-97.06, 52.62), (-97.02, 52.34), (-96.86, 52.02), (-96.70, 51.76), (-96.45, 51.45), (-96.30, 51.12),
        (-96.22, 50.95), (-96.36, 50.76), (-96.55, 50.66), (-96.62, 50.55), (-96.70, 50.42)]


class Chart:
    """Longitude and latitude to the frame, true to scale around ``centre``; ``u`` manim units to a nautical mile."""

    def __init__(self, centre=(-95.6, 50.45), u: float = 0.062, at=(0.0, 0.0)):
        self.c, self.u, self.at = centre, u, at

    def __call__(self, lon, lat):
        return np.array([self.at[0] + (lon - self.c[0]) * 60 * np.cos(np.radians(self.c[1])) * self.u, self.at[1] + (lat - self.c[1]) * 60 * self.u, 0.0])

    def off(self, place, east_nm, north_nm):
        """A point so many nautical miles east and north of (lat, lon) ``place``."""
        return self(place[1], place[0]) + np.array([east_nm * self.u, north_nm * self.u, 0.0])


def land(chart: Chart, box=(-170, 25, -50, 75)) -> VGroup:
    """The coasts in the frame (Natural Earth, kept with *Industry, Built*)."""
    import json
    from pathlib import Path

    from explainer.industry import data
    out = VGroup()
    for p in json.loads((Path(data.__file__).parent / "world_land.json").read_text())["polygons"]:
        if any(box[0] < x < box[2] and box[1] < y < box[3] for x, y in p):
            out.add(Polygon(*[chart(x, y) for x, y in p], fill_color="#1D2A33", fill_opacity=1, stroke_color="#46596B", stroke_width=2))
    return out


def lake(chart: Chart) -> VMobject:
    m = smooth_path([chart(*p) for p in LAKE], closed=True)
    return solid(m, "#24507A", 1, "#5D93BF", 2)


def place(chart: Chart, at, en: str, zh: str, color=INK, side=RIGHT, size: float = 27, r: float = 0.08) -> VGroup:
    d = Circle(r, fill_color=color, fill_opacity=1, stroke_color="#0B0E14", stroke_width=2).move_to(chart(at[1], at[0]))
    t = T(en, zh, size, color, bold=True).next_to(d, side, buff=0.14)
    t.set_stroke("#0B0E14", 5, 0.9, background=True)
    g = VGroup(d, t)
    g.dot, g.name = d, t
    return g


def topview(size: float = 1.0, color: str = "#EDEFF3", tail: str = "#C5282B") -> VGroup:
    """An airliner from above, nose up."""
    L = size
    body = smooth_path([(0, 0.5), (0.045, 0.43), (0.052, 0.3), (0.052, -0.25), (0.012, -0.5), (-0.012, -0.5), (-0.052, -0.25), (-0.052, 0.3), (-0.045, 0.43)], closed=True)
    parts = [solid(Polygon([s * 0.04, 0.17, 0], [s * 0.49, -0.135, 0], [s * 0.49, -0.185, 0], [s * 0.17, -0.06, 0], [s * 0.04, -0.06, 0]), "#C9CFD9") for s in (1, -1)]
    parts += [solid(Polygon([s * 0.02, -0.33, 0], [s * 0.19, -0.44, 0], [s * 0.19, -0.475, 0], [s * 0.02, -0.45, 0]), "#C9CFD9") for s in (1, -1)]
    parts += [solid(RoundedRectangle(corner_radius=0.022, width=0.055, height=0.13), "#AEB6C3").move_to([s * 0.165, 0.10, 0]) for s in (1, -1)]
    fin = solid(Polygon([-0.008, -0.30, 0], [0.008, -0.30, 0], [0.006, -0.49, 0], [-0.006, -0.49, 0]), tail)
    g = VGroup(*parts, solid(body, color), fin)
    return g.scale(L, about_point=ORIGIN)


def sideview(size: float = 1.0, color: str = "#EDEFF3") -> VGroup:
    """An airliner from the side, nose to the right: a small mark for a profile."""
    body = smooth_path([(0.5, -0.010), (0.47, 0.022), (0.41, 0.045), (0.33, 0.052), (0.0, 0.052), (-0.35, 0.052), (-0.49, 0.042), (-0.485, 0.022), (-0.30, -0.040), (-0.1, -0.050), (0.2, -0.050), (0.40, -0.050), (0.475, -0.035)], closed=True)
    fin = solid(Polygon([-0.27, 0.05, 0], [-0.42, 0.225, 0], [-0.485, 0.225, 0], [-0.45, 0.045, 0]), "#C5282B")
    wing = solid(Polygon([0.10, -0.03, 0], [-0.10, -0.075, 0], [-0.17, -0.07, 0], [-0.08, -0.025, 0]), "#9AA4B4")
    eng = solid(RoundedRectangle(corner_radius=0.02, width=0.11, height=0.045), "#AEB6C3").move_to([0.09, -0.082, 0])
    return VGroup(fin, solid(body, color), eng, wing).scale(size, about_point=ORIGIN)

"""What this film draws by hand: the people of 1628, the ship cut across, planks, stones, letters and a map of the Baltic.

A contact sheet of all of it: ``python -m videos.lastten.vasa.art`` (writes renders/vasa_art.jpg)."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from manim import (DOWN, LEFT, ORIGIN, RIGHT, UP, Arc, ArcBetweenPoints, Circle, CubicBezier, Difference, Dot, Ellipse, Intersection, Line, Polygon, Rectangle, Text,
                   Triangle, VGroup, VMobject)

from explainer.lastten import draw as D
from explainer.lastten.draw import SKIN, line_to, rrect, smooth_path, solid
from explainer.lastten.kit import AMBER, BLUE, FAINT, GREEN, INK, RED, SOFT, T

from . import compute as C

OAK, OAK_DARK, OAK_LIGHT = "#8A5A34", "#5C3A22", "#B98552"
SEA, SEA_LINE = "#1C4E68", "#8FC7DC"
STONE = ("#8C929B", "#767C86", "#A0A5AC", "#6A707A")
PAGE, INKBROWN = "#E9DCC0", "#3A2A1C"
LINEN = "#EFE9DC"


# ------------------------------------------------------------------------------------------------------------------------ people
def _face(skin, f, s, hair, beard):
    dark = SKIN[(skin + 1) % 4]
    head = solid(Ellipse(width=0.84, height=1.06), SKIN[skin]).move_to([0, 0.56, 0])
    ear = solid(Ellipse(width=0.13, height=0.24), dark).move_to([-0.41 * f, 0.52, 0])
    eyes = VGroup(*[Ellipse(width=0.075, height=0.10, fill_color="#1B1B22", fill_opacity=1, stroke_width=0).move_to([x + 0.12 * f, 0.60, 0]) for x in (-0.15, 0.15)])
    brows = VGroup(*[Line([x - 0.075 + 0.12 * f, 0.73, 0], [x + 0.075 + 0.12 * f, 0.735, 0], color=hair, stroke_width=4 * s) for x in (-0.15, 0.15)])
    nose = Line([0.13 * f, 0.56, 0], [0.18 * f, 0.45, 0], color=dark, stroke_width=4 * s)
    mouth = ArcBetweenPoints([0.03 * f, 0.31, 0], [0.23 * f, 0.315, 0], angle=0.35 * f, color="#7A3F33", stroke_width=3 * s)
    g = VGroup(head, ear, nose, mouth)
    if beard == "full":
        b = smooth_path([(-0.41, 0.50), (-0.36, 0.20), (-0.12, -0.12), (0.10 * f, -0.17), (0.20, -0.06), (0.38, 0.22), (0.41, 0.50), (0.26, 0.40), (0.12 * f, 0.375), (-0.20, 0.38)], closed=True)
        g.add(solid(b, hair), ArcBetweenPoints([0.04 * f, 0.275, 0], [0.22 * f, 0.275, 0], angle=0.3 * f, color="#7A3F33", stroke_width=3.5 * s))
    elif beard == "point":
        tuft = solid(smooth_path([(0.03 * f, 0.22), (0.13 * f, 0.24), (0.23 * f, 0.22), (0.14 * f, -0.10)], closed=True), hair)
        lip = VGroup(*[solid(smooth_path([(0.13 * f, 0.40), (0.13 * f + 0.13 * k, 0.375), (0.13 * f + 0.25 * k, 0.43), (0.13 * f + 0.11 * k, 0.34)], closed=True), hair) for k in (-1, 1)])
        g.add(tuft, lip)
    g.add(eyes, brows)
    g.eyes = eyes
    return g


def person(kind: str = "admiral", skin: int = 0, h: float = 3.0, facing: int = 1) -> VGroup:
    """Head and shoulders in the clothes of the 1620s.  No likeness is known for most of these people, and none is claimed."""
    f, s = facing, h / 3.0
    cloth, hair, beard, hat, collar = {
        "admiral": ("#26324F", "#5A3B22", "point", "plume", "lace"), "king": ("#6A4A1E", "#C79A4B", "point", "crownless", "lace"),
        "captain": ("#4A2E2A", "#33251B", "point", "felt", "plain"), "lieutenant": ("#33513F", "#7A5430", "none", "felt", "plain"),
        "master": ("#4B5563", "#8A8379", "full", "knit", "none"), "builder": ("#6E5335", "#4A3426", "full", "bonnet", "none"),
        "old": ("#3D3A40", "#C9C5BC", "full", "bonnet", "plain"), "partner": ("#2F2F38", "#6B4A2C", "point", "felt", "plain"),
        "widow": ("#24242C", "#6B4A2C", "none", "coif", "plain"), "lawyer": ("#17171D", "#6E6E72", "point", "skull", "plain"),
        "officer": ("#5B2F33", "#4A3222", "full", "felt", "none"), "sailor": ("#6B7787", "#A9793F", "none", "knit", "none")}[kind]
    woman = kind == "widow"
    w = 0.90 if woman else 1.0
    body = smooth_path([(-1.05 * w, -1.5), (-0.99 * w, -0.74), (-0.62 * w, -0.38), (-0.22, -0.24), (0.22, -0.24), (0.62 * w, -0.38), (0.99 * w, -0.74), (1.05 * w, -1.5)])
    line_to(body, [-1.05 * w, -1.5, 0])
    solid(body, cloth)
    neck = solid(Polygon([-0.2, 0.1, 0], [0.2, 0.1, 0], [0.24, -0.34, 0], [0, -0.46, 0], [-0.24, -0.34, 0]), SKIN[(skin + 1) % 4])
    g = VGroup()
    if kind in ("admiral", "king", "captain", "partner", "widow"):                  # hair behind the head
        g.add(solid(smooth_path([(-0.47, 0.80), (-0.54, 0.35), (-0.46, -0.06), (0, -0.14), (0.46, -0.06), (0.54, 0.35), (0.47, 0.80), (0, 1.12)], closed=True), hair))
    g.add(body, neck)
    if kind in ("builder", "old", "sailor", "master"):                                  # an open jerkin over a linen shirt
        g.add(solid(Polygon([-0.25, -0.28, 0], [0.25, -0.28, 0], [0.06, -1.0, 0], [-0.06, -1.0, 0]), LINEN))
        g.add(*[Line([-0.13 + 0.03 * k, -0.52 - 0.14 * k, 0], [0.13 - 0.03 * k, -0.58 - 0.14 * k, 0], color=OAK_DARK, stroke_width=2.6 * s) for k in range(3)])
    else:                                                                             # a doublet with buttons and a seam at each shoulder
        g.add(Line([0, -0.45, 0], [0, -1.5, 0], color="#0B0E14", stroke_width=2 * s, stroke_opacity=0.5))
        g.add(*[Dot([0, y, 0], 0.032, color="#D9B45A" if kind in ("admiral", "king") else "#A9A291") for y in np.arange(-0.62, -1.46, -0.17)])
        g.add(*[ArcBetweenPoints([0.68 * k * w, -0.42, 0], [0.74 * k * w, -1.5, 0], angle=-0.35 * k, color="#0B0E14", stroke_width=2 * s, stroke_opacity=0.45) for k in (-1, 1)])
    if kind == "builder":
        g.add(solid(Polygon([-0.52, -0.92, 0], [0.52, -0.92, 0], [0.60, -1.5, 0], [-0.60, -1.5, 0]), "#9A7148"), *[Line([0.5 * k, -0.92, 0], [0.30 * k, -0.34, 0], color="#9A7148", stroke_width=6 * s) for k in (-1, 1)])
    if kind in ("admiral", "king"):                                                   # a sash
        sash = Polygon([-0.80, -0.44, 0], [-0.55, -0.36, 0], [0.62, -1.5, 0], [0.24, -1.5, 0])
        g.add(solid(sash, "#2D7DB8" if kind == "admiral" else "#C9A23A"))
    if collar != "none":
        lace = collar == "lace"
        c = solid(smooth_path([(-0.20, -0.17), (-0.60, -0.36), (-0.52, -0.62), (-0.16, -0.60), (0, -0.40), (0.16, -0.60), (0.52, -0.62), (0.60, -0.36), (0.20, -0.17), (0, -0.30)], closed=True), LINEN)
        g.add(c)
        if lace:
            g.add(*[Circle(0.045, fill_color=LINEN, fill_opacity=1, stroke_color="#B9B09C", stroke_width=1.2 * s).move_to([k * x, y, 0])
                    for k in (-1, 1) for x, y in ((0.60, -0.40), (0.60, -0.50), (0.55, -0.60), (0.45, -0.65), (0.34, -0.66), (0.23, -0.64))])
    face = _face(skin, f, s, hair, beard)
    g.add(face)
    if hat in ("plume", "felt"):
        tone = {"admiral": "#15171E", "captain": "#241C18", "lieutenant": "#3A2E22", "officer": "#1E1A1C", "partner": "#101116"}[kind]
        crown = solid(line_to(smooth_path([(-0.40, 0.92), (-0.36, 1.32), (0, 1.40), (0.36, 1.32), (0.40, 0.92)]), [-0.40, 0.92, 0]), tone)
        brim = solid(smooth_path([(-0.86, 0.98), (-0.45, 0.86), (0, 0.83), (0.45, 0.86), (0.86, 1.02), (0.45, 0.99), (0, 0.97), (-0.45, 0.98)], closed=True), tone)
        band = solid(Rectangle(width=0.80, height=0.09), "#7A2E2A" if hat == "felt" else "#C9A23A").move_to([0, 1.02, 0])
        for m in (crown, brim):
            m.set_stroke("#454C5C", 1.6 * s, 1)                                       # a dark hat must still show on a dark page
        g.add(crown, band, brim)
        if hat == "plume":
            q = smooth_path([(0.30 * -f, 1.02), (0.55 * -f, 1.30), (0.95 * -f, 1.30), (1.12 * -f, 1.02), (0.92 * -f, 1.08), (0.62 * -f, 1.02)], closed=True)
            g.add(solid(q, "#E8E3D6"), CubicBezier([0.32 * -f, 1.04, 0], [0.55 * -f, 1.24, 0], [0.90 * -f, 1.26, 0], [1.08 * -f, 1.06, 0], color="#B9B2A0", stroke_width=2.4 * s))
    elif hat == "knit":
        tone = "#7A3B34" if kind == "sailor" else "#39465C"
        g.add(solid(line_to(smooth_path([(-0.46, 0.80), (-0.44, 1.14), (0, 1.32), (0.44, 1.14), (0.46, 0.80)]), [-0.46, 0.80, 0]), tone), rrect(1.0, 0.18, 0.08, tone, "#0B0E14", 1.2 * s).move_to([0, 0.86, 0]))
        g.add(*[Line([x, 0.80, 0], [x, 0.92, 0], color="#0B0E14", stroke_width=1.4 * s, stroke_opacity=0.5) for x in np.arange(-0.42, 0.45, 0.105)])
    elif hat == "bonnet":
        tone = "#2F2A28" if kind == "old" else "#5A3E2A"
        g.add(solid(smooth_path([(-0.62, 0.94), (-0.52, 1.20), (0, 1.32), (0.52, 1.20), (0.62, 0.94), (0, 0.84)], closed=True), tone), solid(Ellipse(width=1.02, height=0.13), "#1A1716").move_to([0, 0.88, 0]))
    elif hat == "skull":
        g.add(solid(line_to(smooth_path([(-0.43, 0.82), (-0.36, 1.08), (0, 1.17), (0.36, 1.08), (0.43, 0.82), (0, 0.92)]), [-0.43, 0.82, 0]), "#20222C", 1, "#454C5C", 1.6 * s))
    elif hat == "coif":
        cap = Difference(Ellipse(width=1.12, height=1.36).move_to([-0.03 * f, 0.62, 0]), Ellipse(width=0.78, height=1.06).move_to([0.04 * f, 0.42, 0]))
        g.add(solid(cap, LINEN), Arc(0.46, 0.55, 2.0, arc_center=[0, 0.60, 0], color="#CFC6B2", stroke_width=2.4 * s))
    else:                                                                                   # bareheaded
        g.add(solid(Difference(Ellipse(width=0.94, height=1.14).move_to([0, 0.62, 0]), Ellipse(width=0.80, height=1.0).move_to([0.05 * f, 0.44, 0])), hair))
    g.eyes = face.eyes
    return g.scale(s, about_point=ORIGIN)


def runner(t: float = 0.0, h: float = 0.5, way: int = 1, coat: str = "#6B7787") -> VGroup:
    """A man running, seen small; ``t`` in steps."""
    a = math.sin(math.pi * t)
    b = math.sin(math.pi * t + math.pi)
    hip, neck = np.array([0, 0.42]), np.array([0.10, 0.80])

    def limb(root, swing, long, bend, color, sw):
        k = root + long * np.array([math.sin(swing), -math.cos(swing)])
        e = k + long * np.array([math.sin(swing - bend), -math.cos(swing - bend)])
        return VMobject(stroke_color=color, stroke_width=sw * h * 2).set_points_as_corners([np.r_[p, 0] for p in (root, k, e)])
    g = VGroup(limb(hip, 0.9 * b, 0.21, 0.7 + 0.6 * max(0, -b), "#3B3A40", 9), limb(neck - [0, 0.05], 0.9 * a, 0.16, -1.2, coat, 7),
               Line([*hip, 0], [*neck, 0], color=coat, stroke_width=17 * h * 2), limb(hip, 0.9 * a, 0.21, 0.7 + 0.6 * max(0, -a), "#4C4A50", 9),
               limb(neck - [0, 0.05], 0.9 * b, 0.16, -1.2, coat, 7), Circle(0.095, fill_color=SKIN[0], fill_opacity=1, stroke_width=0).move_to([0.14, 0.95, 0]),
               Arc(0.10, 0.1, 2.9, arc_center=[0.14, 0.96, 0], color="#4A3426", stroke_width=8 * h))
    g.scale(h, about_point=ORIGIN)
    return g if way > 0 else g.flip(UP, about_point=ORIGIN)


# ------------------------------------------------------------------------------------------------------------- the ship cut across
class Section(VGroup):
    """The hull cut across amidships, floating in ``at`` (where the middle of its waterline is when upright), ``u`` units to a metre.

    ``pose(heel)`` turns it as the arithmetic of ``compute.float_at`` says a hull of this shape would float.  Parts: ``hull``, ``decks``,
    ``guns``, ``stones`` and the points ``weight`` and ``push``."""

    def __init__(self, at=(0.0, 0.0), u: float = 0.42, kg: float = 6.0, guns: bool = True, stones: int = 0, mast: float = 0.0, lids: bool = False):
        super().__init__()
        self.at, self.u, self.kg, self.heel = np.array([*at[:2], 0.0]), u, kg, 0.0
        p = C.section()
        self.half = lambda z: float(np.interp(z, *zip(*[(b, a) for a, b in C.HALF])))
        inside = np.c_[np.sign(p[:, 0]) * np.maximum(np.abs(p[:, 0]) - 0.42, 0), np.where(p[:, 1] < 1.2, p[:, 1] + 0.45, p[:, 1] + 0.03)]
        outer = self._poly(p, OAK, OAK_DARK, 3)
        inner = self._poly(inside, "#1B1512", OAK_DARK, 1.5)
        self.hull = VGroup(outer, inner)
        self.decks, self.guns = VGroup(), VGroup()
        for z, thick in ((3.55, 0.22), (5.15, 0.36), (7.55, 0.36), (9.75, 0.24)):
            x = self.half(z) - 0.40
            self.decks.add(self._poly([(-x, z), (x, z), (x, z + thick), (-x, z + thick)], OAK_LIGHT, OAK_DARK, 1))
            for k in (-1, 1):                                                     # the knees that hold each beam to the side
                self.decks.add(self._poly([(k * x, z), (k * (x - 0.75), z), (k * (x + 0.02), z - 0.85)], OAK, OAK_DARK, 1))
        self.ports = VGroup()
        for z, long in ((5.51, 2.5), (7.91, 2.3)):
            for k in (-1, 1):
                x = self.half(z + 0.6)
                sill = z + 0.33
                self.ports.add(self._poly([(k * (x + 0.12), sill), (k * (x - 0.60), sill), (k * (x - 0.60), sill + 0.82), (k * (x + 0.12), sill + 0.82)], "#1B1512", None, 0))
                self.ports.add(self._poly([(k * (x + 0.02), sill + 0.84), (k * (x + 0.95), sill + 1.10), (k * (x + 0.92), sill + 1.20), (k * (x + 0.0), sill + 0.96)], "#A3322B", OAK_DARK, 1))
                if guns:
                    y = sill + 0.42
                    tip = x + 0.75
                    self.guns.add(self._poly([(k * (tip - long), y - 0.24), (k * tip, y - 0.15), (k * (tip + 0.05), y - 0.19), (k * (tip + 0.05), y + 0.19), (k * tip, y + 0.15), (k * (tip - long), y + 0.24)], "#B08A3E", "#6E5424", 1))
                    self.guns.add(self._poly([(k * (tip - long + 0.1), z + 0.12), (k * (tip - 0.95), z + 0.12), (k * (tip - 1.0), y - 0.08), (k * (tip - long + 0.1), y - 0.05)], "#7A3A2C", OAK_DARK, 1))
                    self.guns.add(*[self._disc((k * (tip - long + d), z + 0.16), 0.17, OAK_DARK) for d in (0.35, 1.25)])
        self.stones = VGroup()
        rng = np.random.default_rng(4)
        z, n = 0.85, 0
        while n < stones and z < 3.3:
            x = -(self.half(z) - 0.75)
            while x < self.half(z) - 0.72 and n < stones:
                r = rng.uniform(0.17, 0.25)
                self.stones.add(self._disc((x + r, z + rng.uniform(-0.05, 0.05)), r, STONE[rng.integers(4)], True, rng))
                x += 1.9 * r
                n += 1
            z += 0.36
        self.mast = VGroup()
        if mast:
            self.mast.add(self._poly([(-0.32, 0.9), (0.32, 0.9), (0.24, 11.0 + mast), (-0.24, 11.0 + mast)], OAK, OAK_DARK, 1))
        self.add(outer, inner, self.mast, self.ports, self.decks, self.guns, self.stones)
        self.home = {m: m.points.copy() for m in self.family_members_with_points()}

    def _pt(self, q) -> np.ndarray:
        return self.at + self.u * np.array([q[0], q[1] - C.DRAUGHT, 0.0])

    def _poly(self, pts, fill, line, sw):
        return Polygon(*[self._pt(q) for q in pts], fill_color=fill, fill_opacity=1, stroke_color=line or fill, stroke_width=sw * self.u / 0.42)

    def _disc(self, q, r, color, rough=False, rng=None):
        if not rough:
            return Circle(r * self.u, fill_color=color, fill_opacity=1, stroke_width=0).move_to(self._pt(q))
        a = np.linspace(0, 2 * math.pi, 7)[:-1] + rng.uniform(0, 1)
        return Polygon(*[self._pt((q[0] + r * rng.uniform(0.85, 1.12) * math.cos(b), q[1] + r * rng.uniform(0.8, 1.05) * math.sin(b))) for b in a], fill_color=color, fill_opacity=1,
                       stroke_color="#3F444C", stroke_width=1)

    def pose(self, heel: float, lower: float = 0.0) -> "Section":
        """Heel (degrees, over to the left of the picture) and, for a ship with more stones in her, ``lower`` metres deeper."""
        self.heel, self.lower = heel, lower
        level, _ = C.float_at(round(float(abs(heel)), 3))
        a = math.radians(heel)
        keel = self._pt((0, 0))
        m = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        down = np.array([0, self.u * (C.DRAUGHT - level - lower), 0])
        for sub, p in self.home.items():
            sub.points = (p - keel) @ m.T + keel + down
        self._place = lambda q: (self._pt(q) - keel) @ m.T + keel + down
        return self

    def place(self, q) -> np.ndarray:
        """Where a point of the ship (metres from the middle, metres above the keel) is in the frame now."""
        return self._place(q) if hasattr(self, "_place") else self._pt(q)

    def weight(self) -> np.ndarray:
        return self.place((0.0, self.kg))

    def push(self) -> np.ndarray:
        """The middle of the part under water, in the frame."""
        heel = getattr(self, "heel", 0.0)
        level, b = C.float_at(round(float(abs(heel)), 3))
        x = b[0] if heel >= 0 else -b[0]
        return self.at + self.u * np.array([x, b[1] - level, 0.0])


def sea(at_y: float, w: float = 15.0, depth: float = 6.0, t: float = 0.0, opacity: float = 0.62) -> VGroup:
    """Water in front of a drawing, with a slow swell on its line."""
    x = np.linspace(-w / 2, w / 2, 60)
    y = at_y + 0.035 * np.sin(1.7 * x + 1.1 * t) + 0.02 * np.sin(3.9 * x - 1.7 * t)
    top = [np.array([a, b, 0]) for a, b in zip(x, y)]
    body = VMobject(fill_color=SEA, fill_opacity=opacity, stroke_width=0).set_points_as_corners([*top, [w / 2, at_y - depth, 0], [-w / 2, at_y - depth, 0], top[0]])
    line = VMobject(stroke_color=SEA_LINE, stroke_width=3).set_points_as_corners(top)
    return VGroup(body, line)


def arrow(at, up: bool, color, long: float = 1.5, w: float = 0.17) -> VGroup:
    """A straight pull down or push up that starts at a point."""
    k = 1 if up else -1
    x, y = at[0], at[1]
    shaft = Polygon([x - w / 2, y, 0], [x + w / 2, y, 0], [x + w / 2, y + k * (long - 0.34), 0], [x - w / 2, y + k * (long - 0.34), 0], fill_color=color, fill_opacity=1, stroke_width=0)
    head = Polygon([x - w * 1.35, y + k * (long - 0.36), 0], [x + w * 1.35, y + k * (long - 0.36), 0], [x, y + k * long, 0], fill_color=color, fill_opacity=1, stroke_width=0)
    dot = Circle(0.13, fill_color=color, fill_opacity=1, stroke_color="#0B0E14", stroke_width=3).move_to([x, y, 0])
    return VGroup(shaft, head, dot)


# ----------------------------------------------------------------------------------------------------- planks, letters, ink, sails
def planks(n: int = 8, w: float = 3.4, h: float = 0.46) -> VGroup:
    """The side of a ship, close to: plank over plank.  ``[i]`` counts from the bottom."""
    rng = np.random.default_rng(2)
    g = VGroup()
    for i in range(n):
        p = Rectangle(width=w, height=h * 0.95, fill_color=(OAK, "#7E512E", "#94633B")[i % 3], fill_opacity=1, stroke_color="#2A1A10", stroke_width=2).shift(UP * h * i)
        grain = VGroup(*[Line([-w / 2 + 0.15, h * i + dy, 0], [w / 2 - 0.15, h * i + dy + rng.uniform(-0.02, 0.02), 0], color=OAK_DARK, stroke_width=1.2, stroke_opacity=0.55) for dy in rng.uniform(-h * 0.36, h * 0.36, 3)])
        pegs = VGroup(*[Dot([x, h * i + 0.05 * (-1) ** j, 0], 0.035, color="#3A2416") for j, x in enumerate(np.linspace(-w / 2 + 0.3, w / 2 - 0.3, 5))])
        g.add(VGroup(p, grain, pegs))
    return g.move_to(ORIGIN)


def page(w: float = 5.0, h: float = 6.2, seal: bool = False, fold: bool = True) -> VGroup:
    """An old sheet: uneven edges, a fold, perhaps a wax seal."""
    rng = np.random.default_rng(int(w * 10 + h))
    pts = []
    for (a, b), n in ((((-w / 2, h / 2), (w / 2, h / 2)), 22), (((w / 2, h / 2), (w / 2, -h / 2)), 26), (((w / 2, -h / 2), (-w / 2, -h / 2)), 22), (((-w / 2, -h / 2), (-w / 2, h / 2)), 26)):
        for k in range(n):
            q = np.array(a) + (np.array(b) - a) * k / n
            pts.append([*(q + rng.normal(0, 0.012, 2)), 0])
    sheet = Polygon(*pts, fill_color=PAGE, fill_opacity=1, stroke_color="#B7A37A", stroke_width=2)
    shade = Polygon(*pts, fill_color="#000000", fill_opacity=0.45, stroke_width=0).shift(RIGHT * 0.10 + DOWN * 0.12)
    stains = Intersection(VGroup(*[Ellipse(width=rng.uniform(0.8, 1.8), height=rng.uniform(0.5, 1.2)) for _ in range(1)])[0].move_to([w * 0.36, -h * 0.40, 0]), sheet, fill_color="#C9B483", fill_opacity=0.5, stroke_width=0)
    g = VGroup(shade, sheet, stains)
    if fold:
        g.add(Line([-w / 2 + 0.03, 0, 0], [w / 2 - 0.03, 0.01, 0], color="#C4B083", stroke_width=2))
    if seal:
        wax = smooth_path([(0.38 * math.cos(a) * r, 0.38 * math.sin(a) * r) for a, r in zip(np.linspace(0, 2 * math.pi, 11)[:-1], rng.uniform(0.88, 1.12, 10))], closed=True)
        g.seal = VGroup(solid(wax, "#9C2A24"), Circle(0.24, stroke_color="#6E1B17", stroke_width=3), Triangle(color="#6E1B17", stroke_width=2.5).scale(0.13)).move_to([w * 0.28, -h * 0.36, 0])
        g.add(g.seal)
    g.sheet = sheet
    return g


def script(w: float, seed: int = 0, h: float = 0.075, color: str = INKBROWN) -> VMobject:
    """A line of old handwriting that cannot be read: shapes of words only, because the real page is not shown."""
    rng = np.random.default_rng(seed)
    m = VMobject(stroke_color=color, stroke_width=2.0)
    x = 0.0
    while x < w - 0.15:
        word = min(rng.uniform(0.20, 0.72), w - x)
        n = max(3, int(word / 0.042))
        p = []
        for k in range(n):
            tall = rng.random()
            y = h * (2.0 if tall > 0.86 else -1.1 if tall < 0.10 else 0.85) if k % 2 else 0.0
            p.append([x + word * k / n + (0.03 if k % 2 else 0), y + rng.normal(0, h * 0.06), 0])
        q = VMobject()
        q.set_points_smoothly([np.array(v) for v in p])
        m.append_points(q.points)
        x += word + rng.uniform(0.10, 0.16)
    return m.move_to(ORIGIN)


def written(w: float, n: int, gap: float = 0.32, seed: int = 0, last: float = 0.6) -> VGroup:
    g = VGroup(*[script(w * (last if k == n - 1 else 1.0), seed + k) for k in range(n)])
    for k, line in enumerate(g):
        line.shift(DOWN * gap * k + LEFT * (w - line.width) / 2)
    return g.move_to(ORIGIN)


def quill(h: float = 1.6) -> VGroup:
    f = solid(smooth_path([(0, 0), (0.18, 0.35), (0.62, 1.05), (0.80, 1.60), (0.42, 1.30), (0.16, 0.72)], closed=True), "#EDE8DA")
    rib = CubicBezier([-0.05, -0.18, 0], [0.12, 0.3, 0], [0.45, 0.95, 0], [0.80, 1.6, 0], color="#A79F8B", stroke_width=3)
    return VGroup(f, rib).scale(h / 1.8, about_point=ORIGIN)


def lantern(h: float = 1.2) -> VGroup:
    glow = VGroup(*[Circle(r, fill_color="#FFC765", fill_opacity=0.055, stroke_width=0) for r in np.linspace(0.5, 2.6, 10)])
    frame = VGroup(rrect(0.62, 0.86, 0.05, "#FFD98A", "#2A2018", 5), *[Line([x, -0.42, 0], [x, 0.42, 0], color="#2A2018", stroke_width=4) for x in (-0.11, 0.11)],
                   solid(Polygon([-0.36, 0.43, 0], [0.36, 0.43, 0], [0.12, 0.66, 0], [-0.12, 0.66, 0]), "#2A2018"), Arc(0.17, 0, math.pi, arc_center=[0, 0.66, 0], color="#2A2018", stroke_width=4))
    flame = solid(smooth_path([(0, -0.22), (0.09, -0.06), (0, 0.22), (-0.09, -0.06)], closed=True), "#FFF3C9")
    g = VGroup(glow, frame, flame).scale(h / 1.2, about_point=ORIGIN)
    g.flame, g.glow = flame, glow
    return g


def stone(r: float = 0.35, seed: int = 0) -> VGroup:
    rng = np.random.default_rng(seed)
    a = np.sort(rng.uniform(0, 2 * math.pi, 7) * 0.25 + np.arange(7) / 7 * 2 * math.pi)
    p = [np.array([r * rng.uniform(0.85, 1.1) * math.cos(b), r * 0.85 * rng.uniform(0.85, 1.1) * math.sin(b), 0]) for b in a]
    return VGroup(Polygon(*p, fill_color=STONE[seed % 4], fill_opacity=1, stroke_color="#3F444C", stroke_width=2),
                  Polygon(*[0.55 * q + [-0.12 * r, 0.18 * r, 0] for q in p], fill_color="#FFFFFF", fill_opacity=0.10, stroke_width=0))


def hullmark(size: float = 1.0, color: str = OAK, sails: bool = True) -> VGroup:
    """A small warship from the side, for a map, a contract or a list; the bow to the right."""
    hull = smooth_path([(-1.0, 0.62), (-0.94, 0.05), (-0.75, -0.20), (0.55, -0.20), (0.86, 0.10), (1.18, 0.32)])
    line_to(hull, [0.80, 0.30, 0], [0.2, 0.22, 0], [-0.35, 0.26, 0], [-0.62, 0.44, 0], [-1.0, 0.62, 0])
    g = VGroup(solid(hull, color, 1, "#120D0A", 1.5))
    g.add(*[Rectangle(width=0.055, height=0.055, fill_color="#120D0A", fill_opacity=1, stroke_width=0).move_to([x, y, 0]) for y, a, b in ((0.02, -0.78, 0.66), (0.14, -0.78, 0.56)) for x in np.arange(a, b, 0.165)])
    masts = ((0.58, 1.30), (0.02, 1.55), (-0.58, 1.10))
    g.add(*[Line([x, 0.22, 0], [x, y, 0], color="#6B4A2C", stroke_width=3 * size) for x, y in masts], Line([0.98, 0.30, 0], [1.50, 0.62, 0], color="#6B4A2C", stroke_width=3 * size))
    if sails:
        for x, y0, y1, w0, w1 in ((0.58, 0.42, 0.80, 0.42, 0.36), (0.58, 0.84, 1.18, 0.34, 0.22), (0.02, 0.92, 1.36, 0.42, 0.26)):
            g.add(solid(smooth_path([(x - w0 / 2, y0), (x - w1 / 2, y1), (x + w1 / 2, y1), (x + w0 / 2 + 0.06, y0 + 0.02), (x + 0.03, y0 + 0.07)], closed=True), LINEN))
        g.add(solid(Polygon([-0.80, 0.52, 0], [-0.42, 1.05, 0], [-0.36, 0.48, 0]), LINEN))
    return g.scale(size, about_point=ORIGIN)


def crown(size: float = 0.5, color: str = "#E3B341") -> VGroup:
    p = [(-1, -0.5), (-1.1, 0.45), (-0.55, 0.0), (0, 0.72), (0.55, 0.0), (1.1, 0.45), (1, -0.5)]
    g = VGroup(solid(Polygon(*[np.array([*q, 0]) for q in p]), color, 1, "#7A5A12", 2), *[Dot([x, y, 0], 0.11, color=color) for x, y in ((-1.1, 0.52), (0, 0.80), (1.1, 0.52))],
               Line([-1, -0.3, 0], [1, -0.3, 0], color="#7A5A12", stroke_width=2))
    return g.scale(size / 2, about_point=ORIGIN)


def baltic(u: float = 0.0155, centre=(19.5, 57.4), at=(0, 0)) -> VGroup:
    """The Baltic, to scale, on whatever is behind it (longitude 2 to 37, latitude 50.5 to 64.5); places by ``D.place(g.chart, (lat, lon), ...)``."""
    chart = D.Chart(centre, u, at)
    shores = json.loads((Path(__file__).parent / "baltic.json").read_text())["polygons"]
    g = VGroup(*[Polygon(*[chart(x, y) for x, y in p], fill_color="#26343E", fill_opacity=1, stroke_color="#5B7284", stroke_width=1.6) for p in shores])
    g.chart = chart
    return g


if __name__ == "__main__":
    from manim import Scene, tempconfig

    class Sheet(Scene):
        def construct(self):
            kinds = ["admiral", "king", "captain", "lieutenant", "master", "builder", "old", "partner", "widow", "lawyer", "officer", "sailor"]
            for i, k in enumerate(kinds):
                self.add(person(k, i % 4, 1.75, 1 if i % 2 else -1).move_to([-6.2 + 2.2 * (i % 6), 3.0 - 1.95 * (i // 6), 0]))
            s = Section((-4.6, -2.4), 0.22, stones=60, mast=1.0).pose(0)
            s2 = Section((-0.9, -2.4), 0.22, stones=60).pose(14)
            self.add(s, s2, sea(-2.4, depth=1.7), page(1.5, 2.0, True).move_to([2.2, -2.2, 0]), written(1.2, 6, 0.2).scale(0.9).move_to([2.2, -1.9, 0]), planks(4, 1.6, 0.3).move_to([4.2, -1.6, 0]))
            self.add(hullmark(0.8).move_to([6.1, -1.6, 0]), lantern(0.8).move_to([4.2, -3.1, 0]), quill(0.8).move_to([5.2, -3.1, 0]), stone(0.3, 3).move_to([5.9, -3.3, 0]), crown(0.6).move_to([6.7, -3.0, 0]))
            self.add(*[runner(0.25 * k, 0.55).move_to([-6.6 + 0.6 * k, -3.6, 0]) for k in range(4)])
    with tempconfig({"pixel_width": 1920, "pixel_height": 1080, "background_color": "#0B0E14", "save_last_frame": True, "output_file": "vasa_art", "media_dir": "media/lastten_sheet", "verbosity": "ERROR"}):
        s = Sheet()
        s.render()
        s.renderer.camera.get_image().convert("RGB").save("renders/vasa_art.jpg", quality=92)

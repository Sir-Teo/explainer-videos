"""Words that can be read where they are put: dark ink on a pale shape, and a halo where a line runs behind a label.

The director calls :func:`tidy` on whatever is about to appear.  It changes only the colour of words that nobody could
read (less than three to one against the shape they stand on, when black would do better), and gives a label that lies
across a curve, a grid or an axis a thin edge in the background's colour, as a map does with the names of towns on
roads.  A line drawn *over* words afterwards, a deliberate crossing out, is left alone.
"""

from __future__ import annotations

import numpy as np
from manim import Arrow, ManimColor, NumberLine, ValueTracker, VMobject, config
from manim.mobject.geometry.arc import TipableVMobject

DARK = ManimColor("#0E1117")
LEAST = 3.0         # contrast below which words on a shape are redrawn dark
HALO = 3.6          # width of a label's edge, in manim's stroke units, at 40 point


_set_opacity = VMobject.set_opacity


def _keep_tint(self, opacity, family=True):
    """``set_opacity`` that leaves an outline an outline.  Manim's own gives every shape that much fill, so that a box
    with a faint tint or none, dimmed to 0.35, turns into a grey slab over its words, and a dimmed curve is filled in.
    Here the fill of an outlined shape keeps its share of the outline's opacity, dimmed or brought back."""
    kept = []
    for m in (self.get_family() if family else [self]):
        if not len(m.points):
            continue
        fill, line = m.get_fill_opacity(), m.get_stroke_opacity() if m.get_stroke_width() > 0 else 0
        if fill == 0 and (line > 0 or getattr(m, "hollow", False)):
            m.hollow = True     # so that one hidden altogether comes back as it was
            kept.append((m, 0))
        elif 0 < fill < line and not opacity == line == 1:
            kept.append((m, opacity * fill / line))
    _set_opacity(self, opacity, family)
    for m, fill in kept:
        m.set_fill(opacity=fill, family=False)
    return self


VMobject.set_opacity = _keep_tint


def _tip_for_its_line(self) -> float:
    """The head of an arrow in proportion to its line: manim's is 0.35 long whether the line is a hair or a bar, so a
    thin arrow ends in a slab, and a row of arrows of several lengths in heads of several sizes."""
    tip = self.tip_length
    if tip == 0.35:
        tip = min(tip, 0.1 + 0.045 * self.stroke_width)
    ratio = getattr(self, "max_tip_length_to_length_ratio", None)       # straight arrows only
    return tip if ratio is None else min(tip, ratio * self.get_length())


Arrow.get_default_tip_length = TipableVMobject.get_default_tip_length = _tip_for_its_line       # straight and curved
NumberLine.set_default(tip_width=0.18, tip_height=0.18)      # an axis's head, which would cover its last number


def luminance(c) -> float:
    r, g, b = (x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c.to_rgb())
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: float, b: float) -> float:
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


def shade(m) -> float:
    """The luminance of a shape as it is seen: a translucent one lets the dark background through."""
    a = m.get_fill_opacity()
    return luminance(ManimColor([a * x + (1 - a) * y for x, y in zip(m.get_fill_color().to_rgb(), DARK.to_rgb())]))


def layers(mobjects, is_text, box):
    """``(texts, fills, lines)`` in the order they are drawn: ``(order, mobject, box, ...)``."""
    texts, fills, lines = [], [], []
    n = 0

    def walk(m):
        nonlocal n
        n += 1
        if isinstance(m, ValueTracker):
            return
        if is_text(m):
            glyphs = [g for g in m.family_members_with_points() if g.get_fill_opacity() > 0.3]
            if glyphs and getattr(m, "background_rectangle", None) is None:     # it brings its own ground
                texts.append((n, m, box(m), glyphs))
            return
        if isinstance(m, VMobject) and len(m.points):
            fill, line = m.get_fill_opacity(), m.get_stroke_opacity() if m.get_stroke_width() > 0.4 else 0.0
            if fill > 0.6:
                fills.append((n, m, box(m)))
            if fill <= 0.3 and line > 0.3:
                lines.append((n, m, box(m)))
        for s in sorted(m.submobjects, key=lambda s: getattr(s, "z_index", 0)) if any(
                getattr(s, "z_index", 0) for s in m.submobjects) else m.submobjects:
            walk(s)

    for m in sorted(mobjects, key=lambda m: getattr(m, "z_index", 0)):
        walk(m)
    return texts, fills, lines


def along(m) -> np.ndarray:
    """Points along the outline of ``m``, close enough together not to step over a letter."""
    q = m.points[:len(m.points) // 4 * 4].reshape(-1, 4, 3)
    span = float(np.ptp(m.points[:, 0]) + np.ptp(m.points[:, 1]))
    u = np.linspace(0, 1, int(np.clip(span / 0.05 / max(len(q), 1), 3, 200)))[:, None, None]
    return ((1 - u) ** 3 * q[:, 0] + 3 * u * (1 - u) ** 2 * q[:, 1] + 3 * u ** 2 * (1 - u) * q[:, 2]
            + u ** 3 * q[:, 3]).reshape(-1, 3)


def crossed(b, m, mb) -> bool:
    """Whether the outline of ``m`` runs through the body of a line of text with the box ``b``."""
    if mb[1] <= b[0] or b[1] <= mb[0] or mb[3] <= b[2] or b[3] <= mb[2] or m.get_num_curves() > 600:
        return False
    p, dy = along(m), 0.18 * (b[3] - b[2])
    return bool(np.any((p[:, 0] > b[0]) & (p[:, 0] < b[1]) & (p[:, 1] > b[2] + dy) & (p[:, 1] < b[3] - dy)))


def ground(o, b, fills):
    """The shape a piece of text stands on: the last one drawn before it that holds its middle and most of it."""
    x, y = (b[0] + b[1]) / 2, (b[2] + b[3]) / 2
    under = None
    for n, m, s in fills:
        if n < o and s[0] <= x <= s[1] and s[2] <= y <= s[3] and s[1] - s[0] > 0.7 * (b[1] - b[0]):
            p = m.points
            a, c = p[::4, :2], p[3::4, :2]      # is the middle inside the outline, not only inside its box?
            cut = ((a[:, 1] > y) != (c[:, 1] > y))
            with np.errstate(divide="ignore", invalid="ignore"):
                at = a[:, 0] + (y - a[:, 1]) * (c[:, 0] - a[:, 0]) / (c[:, 1] - a[:, 1])
            if np.count_nonzero(cut & (x < at)) % 2:
                under = m
    return under


def tidy(scene, coming, is_text, box, moving=()) -> None:
    """Redraw what is about to come on (``coming``) so that it can be read where it lands.  ``moving``: what the same
    step moves, changes or takes away; it is not where it will be, so it is not the ground of anything."""
    here = {id(x) for m in scene.mobjects for x in m.get_family()}
    coming = [m for m in coming if id(m) not in here]
    if not any(is_text(x) for m in coming for x in m.get_family()):
        return
    new = {id(x) for m in coming for x in m.get_family()}
    going = {id(x) for m in moving if id(m) in here for x in m.get_family()}
    on = [m for m in scene.mobjects if m is not getattr(scene.camera, "frame", None)]
    texts, fills, lines = layers(on + coming, is_text, box)
    fills, lines = ([x for x in kind if id(x[1]) not in going] for kind in (fills, lines))
    for o, m, b, glyphs in texts:
        if id(m) not in new or b is None:
            continue
        under = ground(o, b, fills)
        if under is not None:
            back = shade(under)
            for g in glyphs:
                if g.get_fill_opacity() > 0.6:
                    now = contrast(luminance(g.get_fill_color()), back)
                    if now < LEAST and contrast(luminance(DARK), back) > now + 1:
                        g.set_fill(DARK)
        elif under is None and b[1] - b[0] > 0.25 and glyphs[0].get_stroke_width(background=True) == 0:
            if any(n < o and crossed(b, x, xb) for n, x, xb in lines):
                h = float(getattr(m, "font_size", 28) or 28)
                m.set_stroke(config.background_color, width=HALO * min(1.0, h / 40), opacity=1, background=True)

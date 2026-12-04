"""The Board on screen: one beat that sets an industry's ten cells against every other industry in the series.

    from explainer.industry.board_scene import board_beat
    board_beat(self, PART)                          # at the end of the landscape chapter
    board_beat(self, PART, close="...")             # with the part's own last sentence

Each row is a strip: one small dot per industry of the series, placed by its rank on the row, and the part's own
industry as the bright dot, with its figure beside the strip.  A cell measured on a BEA line much broader than the
industry is shown grey and not placed; a gap says so.  The narration is written from the Board itself
(:func:`board_say`): the row in each group on which the industry stands out most, said as a plain sentence.
"""

from __future__ import annotations

from manim import DOWN, LEFT, RIGHT, UP, Circle, Line, VGroup

from explainer.industry import board as B
from explainer.industry.beats import beat
from explainer.industry.draw import tx
from explainer.industry.kit import source
from explainer.industry.style import I
from explainer.industry.board_text import (  # noqa: F401  the narration, re-exported for the scenes
    FLIP, GAP_SHORT, GROUPS, LABEL, LEAD, SAY_EXTREME, STANDOUT, VERB, _num, _pick, _pos, _say_cell, _words,
    across_numbers, across_say, board_say, gap_short, say_cell)

def board_mobjects(part: int, top: float = 2.35, row_h: float = 0.47):
    """(base, steps) for :func:`beat`: the header and the strips' tracks in the base, each group's dots and figures a
    step."""
    col = B.column(part)
    hi = I.ACCENT
    x_label, x0, x1, x_val = -6.5, -3.0, 1.6, 2.0
    base = []
    head = VGroup(tx(f"The Board: {B.name(part)}", 22, I.TEXT, bold=True),
                  tx("each dot is one industry of the series, placed by its rank on the row", 13, I.DIM)
                  ).arrange(DOWN, buff=0.1).move_to([0, top + 0.95, 0])
    ends = VGroup(tx("least", 12, I.DIM).move_to([x0, top + 0.32, 0]), tx("most", 12, I.DIM).move_to([x1, top + 0.32, 0]))
    base += [head, ends]
    steps = []
    i = 0
    for g, keys in GROUPS:
        step = VGroup()
        for k in keys:
            y = top - row_h * i - (0.18 if g == "money" else 0.36 if g == "shape" else 0.0)
            i += 1
            cell = col[k]
            lab = tx(LABEL[k], 15, I.TEXT).move_to([x_label, y, 0], aligned_edge=LEFT)
            track = Line([x0, y, 0], [x1, y, 0], stroke_color=I.EDGE, stroke_width=3)
            base += [lab, track]
            dots = VGroup()
            vals = B.values(k)
            n = len(vals)
            for p in vals:
                if p == B.ALIASES.get(part, part):
                    continue
                q = B.percentile(p, k)
                q = 1 - q if k in FLIP else q
                dots.add(Circle(radius=0.045, stroke_width=0, fill_color=I.FAINT, fill_opacity=1).move_to(
                    [x0 + (x1 - x0) * q, y, 0]))
            pos = _pos(part, k)
            if cell.value is None:
                txt = tx("gap: " + gap_short(cell.gap), 12, I.COST)
                if txt.width > 4.7:
                    txt.scale_to_fit_width(4.7)
                step.add(VGroup(dots, txt.move_to([x_val, y, 0], aligned_edge=LEFT)))
                continue
            shown = cell.text.split(" (")[0] if cell.broad else cell.text
            if k == "roic":
                shown = cell.text.replace(" points over its cost", " pts vs cost")
            if k == "cycle":
                shown = cell.text.split(" (")[0]
            txt = tx(shown, 13, I.DIM if cell.broad else hi, bold=not cell.broad)
            if txt.width > 4.7:
                txt.scale_to_fit_width(4.7)
            txt.move_to([x_val, y, 0], aligned_edge=LEFT)
            if pos is None:
                step.add(VGroup(dots, txt))
                continue
            me = Circle(radius=0.11, stroke_color=I.TEXT, stroke_width=1.5, fill_color=hi, fill_opacity=1).move_to(
                [x0 + (x1 - x0) * pos, y, 0])
            step.add(VGroup(dots, me, txt))
        steps.append(step)
    note = []
    if any(c.broad for c in col.values()):
        note.append(f"grey: a wider BEA line ({B.BY_PART[B.ALIASES.get(part, part)].broad}), not ranked")
    filer = B.BY_PART[B.ALIASES.get(part, part)].filer
    src = source("Census SUSB and Economic Census 2022; BEA value added by industry; Damodaran, January 2026"
                 + (f"; {filer[1]}'s Forms 10-K" if filer else "") + ("; " + note[0] if note else ""), size=12)
    base.append(src)
    return base, steps


def board_beat(scene, part: int, close: str = "", say: str | None = None, intro: str | None = None):
    """Play the Board beat for ``part`` in ``scene`` (any :class:`IndustryScene`)."""
    base, steps = board_mobjects(part)
    beat(scene, say if say is not None else board_say(part, close, intro), base=base, steps=steps)


# ------------------------------------------------------------------------------------------- reading across the Board
ACROSS_LABELS = {26: ("Property", DOWN), 56: ("Renewable power", UP), 13: ("Electricity", UP), 8: ("Oil and gas", DOWN),
                 17: ("Automobiles", DOWN), 38: ("Advertising", RIGHT), 51: ("Health insurance", RIGHT),
                 16: ("Electronics", RIGHT), 31: ("Grocery", DOWN), 22: ("Consumer goods", RIGHT)}


def across_mobjects(part: int | None = None):
    import math

    from manim import DashedLine

    from explainer.industry import viz
    a = across_numbers()
    c, r = B.values("capital"), B.values("roic")
    x0 = math.log10(0.08)

    def lx(v):
        return math.log10(v) - x0          # shifted so the axes start at zero, where manim draws the y-axis

    pa = viz.plot_axes([0, lx(8.0)], [0, 55], x_length=9.6, y_length=4.9,
                       xticks=[lx(v) for v in (0.1, 0.3, 1, 3)], yticks=[0, 10, 20, 30, 40, 50],
                       xfmt=lambda v: f"${10 ** (v + x0):.1f}" if 10 ** (v + x0) < 1 else f"${10 ** (v + x0):.0f}",
                       yfmt=lambda v: f"{v:.0f}%", ylabel="return on capital, median year 2015-2025", size=13
                       ).move_to([-0.2, -0.3, 0])
    xl = tx("capital tied up per $1 of a year's sales (log scale)", 13, I.DIM).next_to(pa, DOWN, buff=0.12)
    head = tx("The Board, read across: capital against return", 22, I.TEXT, bold=True).to_edge(UP, buff=0.45)

    def dot(p, col, rad=0.075):
        return Circle(radius=rad, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to(pa.ax.c2p(lx(c[p]), r[p]))

    def label(p, d, col):
        name, side = ACROSS_LABELS[p]
        return tx(name, 12, col).next_to(d, side, buff=0.07)

    heavy = [p for p in a["parts"] if c[p] >= 1.0]
    light = [p for p in a["parts"] if c[p] <= 0.3]
    mid = [p for p in a["parts"] if p not in heavy and p not in light]
    base_dots = VGroup()
    for p in mid:
        d = dot(p, I.FAINT)
        base_dots.add(d)
        if p in ACROSS_LABELS:
            base_dots.add(label(p, d, I.DIM))
    steps = []
    for grp, col in ((heavy, I.COST), (light, I.PROFIT)):
        g = VGroup()
        for p in grp:
            d = dot(p, col)
            g.add(d)
            if p in ACROSS_LABELS:
                g.add(label(p, d, col))
        steps.append(g)
    if part is not None and part in a["parts"]:
        me = Circle(radius=0.12, stroke_color=I.TEXT, stroke_width=2, fill_color=I.ACCENT, fill_opacity=1).move_to(
            pa.ax.c2p(lx(c[part]), r[part]))
        base_dots.add(me, tx(B.name(part), 13, I.ACCENT, bold=True).next_to(me, LEFT, buff=0.08))
    filers = "; ".join(f"{B.name(s.part).lower()}: {s.filer[1]}'s Forms 10-K" for s in B.SPECS if s.filer)
    src = source("the Board: Damodaran's US industries, January 2026 (capital per dollar of sales; return on capital, "
                 f"2015-2025){'; ' + filers if filers else ''}", size=12)
    return [head, pa, xl, base_dots, src], [VGroup(), steps[0], steps[1]]


def across_beat(scene, part: int | None = None, close: str = ""):
    """Play the read-across beat: every industry's capital intensity against its return on capital."""
    base, steps = across_mobjects(part)
    beat(scene, across_say(close), base=base, steps=steps)

"""Helpers shared by the scenes of Part 57 of *Industry, Built* ("Chokepoints")."""

from __future__ import annotations

import numpy as np  # noqa: F401
from manim import *  # noqa: F403

from explainer.industry import draw  # noqa: F401
from explainer.industry import viz  # noqa: F401
from explainer.industry.beats import (beat, bullets, callout, dumbbell, ghost, hbars, head, hline,  # noqa: F401
                                      line_chart, marker, poly, quote, stat_cards, table, vbars)
from explainer.industry.draw import tx  # noqa: F401
from explainer.industry.kit import *  # noqa: F403
from explainer.industry.kit import chapter
from explainer.industry.register import get, span  # noqa: F401
from explainer.voiceover import VoiceoverScene  # noqa: F401
from explainer.industry.kit import IndustryScene as VoiceoverScene  # noqa: F401,F811,E402
from explainer.industry.beats import flow, pictogram, sliver, sparkline, timeline  # noqa: F401

from .compute import at, results  # noqa: F401

PART = 57
ASK = "Which single factories, countries and sea lanes does the world economy depend on?"
R = results()

NODE, LINK, SHOCK, SAFE, STOCK, CN, US, MX, VN, SEA, GAS, CHIP, CAR, GREYED = (
    "#7EC8F5", "#5A6478", "#E8554E", "#7BD88F", "#F6C453", "#E8554E", "#7EC8F5", "#7BD88F", "#F2A65A", "#4FA3D9", "#FF8FB1",
    "#B58CFF", "#F2A65A", "#5A6478")


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def fit(m, w: float = 12.8):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def ctable(rows, col_x, top: float = 2.0, row_h: float = 0.55, size: float = 16, colors=None) -> VGroup:
    """``table`` with one colour per column for the body rows (the header stays grey)."""
    cc = [None] + [list(colors)] * (len(rows) - 1) if colors else None
    return table(rows, col_x=col_x, top=top, row_h=row_h, size=size, colors=cc)


def lesson(scene, title: str, lines, say: str, tag: str = "this series' reading"):
    g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
    for m in g:
        fit(m)
    beat(scene, say, base=[head(title), estimate_tag(tag, size=12)], steps=list(g))


def web_diagram(hot=None, cold=(), width: float = 12.0, top: float = 2.3, bottom: float = -2.4):
    """The Works' web as three columns: chokepoints, industries, final goods.  ``hot`` is the node shown failed (red);
    ``cold`` the nodes it starves (amber).  Returns VGroup(edges, dots, labels) with ``.pos`` (name -> point)."""
    W = R["web"]
    cols = {0: -width / 2 + 1.6, 1: 0.2, 2: width / 2 - 1.4}
    by: dict = {0: [], 1: [], 2: []}
    for name, tier, final in W["nodes"]:
        by[tier].append(name)
    pos = {}
    for tier, names in by.items():
        n = len(names)
        for i, name in enumerate(names):
            y = top - (top - bottom) * (i + 0.5) / n
            pos[name] = np.array([cols[tier], y, 0])
    edges = VGroup()
    for a, b, share in W["edges"]:
        col = SHOCK if hot and a == hot else (STOCK if a in cold else LINK)
        edges.add(Line(pos[a], pos[b], stroke_color=col, stroke_width=1 + 3 * share, stroke_opacity=0.8))
    dots, labels = VGroup(), VGroup()
    for name, tier, final in W["nodes"]:
        col = SHOCK if name == hot else (STOCK if name in cold else (SAFE if final else NODE))
        d = Dot(pos[name], radius=0.11 if not final else 0.16, color=col)
        lab = tx(name, 12, col if name == hot or name in cold else GREY_A)
        if tier == 0:
            lab.next_to(d, LEFT, buff=0.12)
        elif tier == 2:
            lab.next_to(d, RIGHT, buff=0.12)
        else:
            lab.next_to(d, UP, buff=0.06)
        dots.add(d)
        labels.add(lab)
    g = VGroup(edges, dots, labels)
    g.pos = pos
    return g

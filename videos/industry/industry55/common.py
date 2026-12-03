"""Helpers shared by the scenes of Part 55 of *Industry, Built* ("Sports and Live Entertainment")."""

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

PART = 55
ASK = "Why are sports leagues allowed to run as cartels, and who pays for it?"
R = results()

CLUB, BIG, SMALL, TV, GATE, PLAYER, OWNER, PUBLIC, LIVE, TICKET, SPONSOR, BET, LUCK, GREYED = (
    "#7EC8F5", "#F2A65A", "#9FE0D0", "#B58CFF", "#F6C453", "#FF8FB1", "#7BD88F", "#E8554E", "#F6C453", "#7EC8F5", "#7BD88F",
    "#B58CFF", "#9AA3B2", "#5A6478")
GROUP_COL = {"club": "#7EC8F5", "league": "#B58CFF", "live": "#F6C453", "tickets": "#9FE0D0", "betting": "#FF8FB1", "data": "#C9D3E0"}
GROUP_NAME = {"club": "listed clubs", "league": "leagues and promotions", "live": "promoters and venues", "tickets": "ticket sellers",
              "betting": "bookmakers", "data": "sports data"}
RULE_NAME = {"none": "no rules", "share": "share 40% of local revenue", "merit": "half the TV money by results",
             "cap": "a cap and a floor", "wins": "owners spend to win", "open": "open league: spend to win, relegation",
             "patron": "open league with a patron's subsidy"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}m"


def gbp(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}£{abs(v):,.{d}f}m"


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


def league_strip(w, x0: float = -6.0, width: float = 12.0, y: float = -2.6, colors=None) -> VGroup:
    """The thirty clubs as a row of columns, each as tall as its winning percentage, biggest market on the left."""
    n = len(w)
    step = width / n
    g = VGroup()
    for i, v in enumerate(w):
        h = 3.6 * v
        col = colors[i] if colors else interpolate_color(ManimColor(BIG), ManimColor(SMALL), i / max(1, n - 1))
        g.add(Rectangle(width=step * 0.78, height=h, stroke_width=0, fill_color=col, fill_opacity=0.9)
              .move_to([x0 + step * (i + 0.5), y + h / 2, 0]))
    half = DashedLine([x0, y + 1.8, 0], [x0 + width, y + 1.8, 0], stroke_color=GREY_B, stroke_width=2, dash_length=0.1)
    lab = tx(".500", 13, GREY_B).next_to(half, RIGHT, buff=0.08)
    g.half = VGroup(half, lab)
    return g

"""Helpers shared by the scenes of Part 61 of *Industry, Built* ("One Industry, Five Countries")."""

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

from .compute import results  # noqa: F401

PART = 61
ASK = "Why does the same industry look so different from one country to the next?"
R = results()
FIRM = "Harbour Steel"        # Run it's company: the Works' incumbent, a quarter of the industry in year 0
USD = R["run"]["usd"]         # dollars a tonne in one of the Works' price units (a quantity unit is a million tonnes)

NEW, OLD, DEAD, LIVE, CASH, COAL, GREYED = "#F6C453", "#9AA3B2", "#E8554E", "#7BD88F", "#F2A65A", "#8A93A6", "#5A6478"
HEAD, CORE, BET, LOSS, GAIN, TOB, PAPER = "#F6C453", "#7EC8F5", "#B58CFF", "#E8554E", "#7BD88F", "#C98A4B", "#E8EAED"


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


def lines_beat(scene, say: str, lines, tag: str, title: str | None = None, size: float = 19):
    """A beat of coloured lines revealed one per bookmark."""
    g = VGroup(*[tx(t, size, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
    for m in g:
        fit(m)
    base = [estimate_tag(tag, size=12)]
    if title:
        base.append(tx(title, 21, WHITE, bold=True).to_edge(UP, buff=0.6))
    beat(scene, say, base=base, steps=list(g))

US, DE, JP, KR, CN, IN = "#7EC8F5", "#C9D3E0", "#E8554E", "#B58CFF", "#F6C453", "#7BD88F"
COL = {"us": US, "germany": DE, "japan": JP, "korea": KR, "china": CN, "india": IN}
NAME = {"us": "America", "germany": "Germany", "japan": "Japan", "korea": "South Korea", "china": "China", "india": "India"}
BOOKCOL = {"America": US, "Germany": DE, "Japan and Korea": JP, "China": CN, "India (licences)": IN}

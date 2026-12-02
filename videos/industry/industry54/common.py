"""Helpers shared by the scenes of Part 54 of *Industry, Built* ("Outsourcing and Staffing")."""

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

PART = 54
ASK = "How did selling other people's hours across a border become a two-hundred-billion-dollar export?"
R = results()

OFFSHORE, ONSITE, CLIENT, MARGIN, COST, TEMP, PLATFORM, BPO, FACIL, STOCK, OUT, IN, MARKET, VISA = (
    "#7EC8F5", "#F2A65A", "#FF8FB1", "#7BD88F", "#E8554E", "#9FE0D0", "#B58CFF", "#F6C453", "#C9D3E0", "#F6C453", "#E8554E",
    "#7BD88F", "#9AA3B2", "#B58CFF")
GROUP_COL = {"it": "#7EC8F5", "bpo": "#F6C453", "staffing": "#9FE0D0", "facilities": "#C9D3E0", "platform": "#B58CFF"}
GROUP_NAME = {"it": "IT services", "bpo": "call centres and back offices", "staffing": "staffing", "facilities": "facilities and food",
              "platform": "labour platforms"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def usd(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}"


def km(v: float) -> str:
    return f"${v / 1e3:,.0f}k" if abs(v) < 1e6 else f"${v / 1e6:,.2f}m"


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

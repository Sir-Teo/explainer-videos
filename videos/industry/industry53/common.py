"""Helpers shared by the scenes of Part 53 of *Industry, Built* ("Professional Services")."""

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

PART = 53
ASK = "How does a firm with no assets but its people make its partners rich?"
R = results()

PARTNER, ASSOC, TRAINEE, SUPPORT, PROFIT, COST, CLIENT, MARKET, AUDIT, ADVICE, TAX, STOCK, OUT, IN = (
    "#F6C453", "#7EC8F5", "#9FE0D0", "#9AA3B2", "#7BD88F", "#E8554E", "#FF8FB1", "#9AA3B2", "#B58CFF", "#F2A65A", "#9FE0D0",
    "#F6C453", "#E8554E", "#7BD88F")
GROUP_COL = {"consulting": "#7EC8F5", "engineering": "#F2A65A", "search": "#FF8FB1", "research": "#B58CFF", "accounting": "#9FE0D0"}
GROUP_NAME = {"consulting": "consulting", "engineering": "engineering and design", "search": "executive search",
              "research": "research and advice", "accounting": "accounting and tax"}
BIG4_COL = {"Deloitte": "#7BD88F", "PwC": "#F2A65A", "EY": "#F6C453", "KPMG": "#7EC8F5"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def gbp(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}£{abs(v):,.{d}f}m"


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


def pyramid(cohorts, partners, scale: float = 0.06, h: float = 0.17, gap: float = 0.03, x0: float = 0.0, y0: float = -2.4,
            partner_col: str = PARTNER, assoc_col: str = ASSOC) -> VGroup:
    """The firm drawn as a stack of bars: first-year associates at the bottom, the partners on top; widths in people."""
    bars = VGroup()
    rows = list(cohorts) + [partners]
    for i, n in enumerate(rows):
        col = partner_col if i == len(rows) - 1 else interpolate_color(ManimColor(assoc_col), ManimColor("#2F6FA3"), i / max(1, len(rows) - 2))
        b = Rectangle(width=max(0.05, n * scale), height=h, stroke_width=0, fill_color=col, fill_opacity=0.95)
        b.move_to([x0, y0 + i * (h + gap) + h / 2, 0])
        bars.add(b)
    return bars

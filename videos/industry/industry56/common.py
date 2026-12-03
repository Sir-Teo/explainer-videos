"""Helpers shared by the scenes of Part 56 of *Industry, Built* ("The Energy Transition")."""

from __future__ import annotations

import math  # noqa: F401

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

PART = 56
ASK = "What does it cost to rebuild the energy system, and who is making the equipment?"
R = results()

SOLAR, WIND, OFFSHORE, BATT, NUC, GAS, H2, COAL, HYDRO, CN, US, EU, IN, COST, GOOD, GREYED = (
    "#F6C453", "#7EC8F5", "#4FA3D9", "#7BD88F", "#B58CFF", "#FF8FB1", "#9FE0D0", "#9AA3B2", "#5B8DEF", "#E8554E", "#7EC8F5",
    "#F6C453", "#F2A65A", "#E8554E", "#7BD88F", "#5A6478")
GROUP_COL = {"solar": SOLAR, "developer": "#9FE0D0", "equipment": WIND, "storage": BATT, "lithium": "#C9D3E0", "hydrogen": H2,
             "nuclear": NUC}
GROUP_NAME = {"solar": "solar makers", "developer": "developers and owners", "equipment": "turbines and grid", "storage": "storage and cars",
              "lithium": "lithium", "hydrogen": "hydrogen and fuel cells", "nuclear": "nuclear"}
TECH_COL = {"offshore wind": OFFSHORE, "grid batteries": BATT, "electrolysers": H2, "small reactors": NUC}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}m"


def usd(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}"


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


def mw_fmt(v: float) -> str:
    """Label a log10(MW) tick."""
    x = 10 ** v
    if x >= 1e6:
        return f"{x / 1e6:g} TW"
    if x >= 1e3:
        return f"{x / 1e3:g} GW"
    return f"{x:g} MW"


def price_fmt(v: float) -> str:
    x = 10 ** v
    return f"${x:g}" if x >= 1 else f"${x:.2g}"

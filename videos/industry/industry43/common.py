"""Helpers shared by the scenes of Part 43 of *Industry, Built* ("Banks")."""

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

from .compute import results

PART = 43
ASK = "What does a bank sell, and why can one that was profitable on Wednesday be gone by Friday?"
R = results()

DEP, LOAN, BOND, EQUITY, LOSS, CASH, FEE, COST, RATE, PROFIT, STOCK = (
    "#7EC8F5", "#F6C453", "#B58CFF", "#7BD88F", "#E8554E", "#9FE0D0", "#F2A65A", "#9AA3B2", "#FF8FB1", "#7BD88F", "#F6C453")
# NBER recessions as fractions of a year (July 1990-March 1991, March-November 2001, December 2007-June 2009, February-April 2020)
RECESSIONS = ((1990.5, 1991.25), (2001.17, 2001.92), (2007.92, 2009.5), (2020.08, 2020.33))
GROUP_COL = {"universal": "#7EC8F5", "regional": "#F6C453", "cards": "#FF8FB1", "foreign": "#B58CFF"}
GROUP_NAME = {"universal": "the four largest", "regional": "regional banks", "cards": "card and online lenders", "foreign": "foreign, in dollars"}
# the landscape's five regions, in the series' region colours
RCOL = {"america": REGION["US"], "china": REGION["China"], "europe": REGION["Europe"], "japan": REGION["Japan"],
        "korea": REGION["Korea"], "india": REGION["India"]}
RNAME = {"america": "America", "china": "China", "europe": "Europe", "japan": "Japan", "korea": "Korea", "india": "India"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def tn(v: float, d: int = 1) -> str:
    return f"${v:,.{d}f} trillion"


def t_account(title: str, x: float, y: float = 1.2, w: float = 5.4, color: str = GREY_A) -> VGroup:
    """An empty T-account: the bank's name, what it owns on the left and what it owes on the right."""
    top = Line([x - w / 2, y, 0], [x + w / 2, y, 0], stroke_color=color, stroke_width=3)
    mid = Line([x, y, 0], [x, y - 2.6, 0], stroke_color=color, stroke_width=3)
    name = tx(title, 20, WHITE, bold=True).next_to(top, UP, buff=0.42)
    own = tx("owns", 14, GREY_B).move_to([x - w / 4, y + 0.2, 0])
    owe = tx("owes", 14, GREY_B).move_to([x + w / 4, y + 0.2, 0])
    g = VGroup(top, mid, name, own, owe)
    g.x, g.y, g.w = x, y, w
    return g


def entry(acct, side: str, row: int, text: str, color: str, size: float = 15) -> VGroup:
    """One line in a T-account: ``side`` 'own' or 'owe', ``row`` 0, 1, ... from the top, on a coloured tile."""
    t = tx(text, size, "#0E1117", bold=True)
    w = acct.w / 2 - 0.25
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    cx = acct.x - acct.w / 4 if side == "own" else acct.x + acct.w / 4
    box = RoundedRectangle(corner_radius=0.06, width=w, height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.95)
    g = VGroup(box, t).move_to([cx, acct.y - 0.45 - 0.62 * row, 0])
    return g


def month(t: float) -> str:
    """A monthly series' key (year plus month/12) as 'October 2023'."""
    import calendar
    y = int(t + 1e-6)
    m = int(round((t - y) * 12)) + 1
    return f"{calendar.month_name[m]} {y}"

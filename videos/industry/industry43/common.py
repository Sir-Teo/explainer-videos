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


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def tn(v: float, d: int = 1) -> str:
    return f"${v:,.{d}f} trillion"


def month(t: float) -> str:
    """A monthly series' key (year plus month/12) as 'October 2023'."""
    import calendar
    y = int(t + 1e-6)
    m = int(round((t - y) * 12)) + 1
    return f"{calendar.month_name[m]} {y}"

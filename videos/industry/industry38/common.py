"""Helpers shared by the scenes of Part 38 of *Industry, Built* ("Advertising")."""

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

PART = 38
ASK = "How does attention get a price, and who collects it?"
R = results()

GOOG, META, AMZN, AGENCY, ADTECH, PUB, OUTDOOR, PROFIT, LOSS, STOCK, USER, BID = (
    "#7EC8F5", "#B58CFF", "#F2A65A", "#FF8FB1", "#9FE0D0", "#C9D3E0", "#9AA3B2", "#7BD88F", "#E8554E", "#F6C453", "#7EC8F5", "#F6C453")
GROUP_COL = {"platform": "#7EC8F5", "adtech": "#9FE0D0", "agency": "#FF8FB1", "publisher": "#C9D3E0", "outdoor": "#F2A65A"}
GROUP_NAME = {"platform": "platforms", "adtech": "ad technology", "agency": "agencies", "publisher": "publishers", "outdoor": "billboards"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v) / 1e6:,.{d}f}m"

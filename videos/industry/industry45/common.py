"""Helpers shared by the scenes of Part 45 of *Industry, Built* ("Insurance")."""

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

PART = 45
ASK = "How does a business that expects to pay out most of what it takes in last for three centuries?"
R = results()

PREM, CLAIM, EXP, FLOAT, CAT, RE, LIFE, STOCK, PROFIT, MARKET = (
    "#7EC8F5", "#E8554E", "#F2A65A", "#7BD88F", "#B58CFF", "#FF8FB1", "#9FE0D0", "#F6C453", "#7BD88F", "#9AA3B2")
GROUP_COL = {"pc": "#7EC8F5", "re": "#B58CFF", "life": "#9FE0D0", "broker": "#F6C453", "new": "#FF8FB1"}
GROUP_NAME = {"pc": "property and casualty", "re": "reinsurers", "life": "life insurers", "broker": "brokers", "new": "newcomers"}
STRAT = {0.0: ("follow the market", CLAIM), 0.5: ("meet it halfway", STOCK), 1.0: ("hold an adequate price", FLOAT)}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}m"

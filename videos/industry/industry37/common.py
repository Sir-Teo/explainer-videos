"""Helpers shared by the scenes of Part 37 of *Industry, Built* ("Cloud and Data Centres")."""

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

PART = 37
ASK = "How did renting out computers become one of the most profitable businesses ever built, and what does it run on?"
R = results()

AWS, AZURE, GCP, ORACLE, SERVER, HALL, POWER, PROFIT, LOSS, STOCK, ALL, AI = ("#F2A65A", "#7EC8F5", "#7BD88F", "#E8554E", "#B58CFF",
                                                                             "#9AA3B2", "#F6C453", "#7BD88F", "#E8554E", "#F6C453",
                                                                             "#C9D3E0", "#9FE0D0")
NET, OPEX = "#FF8FB1", "#C9D3E0"
GROUP_COL = {"cloud": "#F2A65A", "builder": "#7EC8F5", "landlord": "#9AA3B2", "equipment": "#B58CFF", "network": "#FF8FB1",
             "power": "#F6C453"}
GROUP_NAME = {"cloud": "clouds", "builder": "builders for themselves", "landlord": "landlords", "equipment": "equipment",
              "network": "networks", "power": "power"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v) / 1e6:,.{d}f}m"


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"

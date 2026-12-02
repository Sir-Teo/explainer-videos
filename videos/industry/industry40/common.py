"""Helpers shared by the scenes of Part 40 of *Industry, Built* ("Video Games")."""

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

PART = 40
ASK = "How did games become one of the biggest businesses in entertainment, and who takes the 30%?"
R = results()

HW, SW, NET, STORE, PUB, DEV, PROFIT, LOSS, STOCK, PLAYER, RIVAL, LIVE = (
    "#9AA3B2", "#7EC8F5", "#9FE0D0", "#F2A65A", "#B58CFF", "#FF8FB1", "#7BD88F", "#E8554E", "#F6C453", "#7EC8F5", "#E8554E", "#9FE0D0")
GROUP_COL = {"publisher": "#B58CFF", "platform": "#7EC8F5", "tools": "#9FE0D0", "mobile": "#FF8FB1", "retail": "#F2A65A",
             "hardware": "#9AA3B2"}
GROUP_NAME = {"publisher": "publishers", "platform": "platform", "tools": "engine", "mobile": "mobile", "retail": "retail",
              "hardware": "accessories"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"

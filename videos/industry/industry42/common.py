"""Helpers shared by the scenes of Part 42 of *Industry, Built* ("Artificial Intelligence")."""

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
from explainer.industry.beats import PANEL, flow, pictogram, sliver, sparkline, timeline  # noqa: F401

from .compute import results

PART = 42
ASK = "An industry spending hundreds of billions a year on machines: who is earning it back?"
R = results()

CHIP, CLOUD, LAB, APP, POWER, MEM, PROFIT, LOSS, STOCK, RIVAL = (
    "#7BD88F", "#7EC8F5", "#B58CFF", "#F6C453", "#F2A65A", "#FF8FB1", "#7BD88F", "#E8554E", "#F6C453", "#9AA3B2")
CO_COL = {"Microsoft": "#7EC8F5", "Alphabet": "#F6C453", "Amazon": "#F2A65A", "Meta": "#B58CFF", "Oracle": "#E8554E"}
GROUP_COL = {"chips": "#7BD88F", "kit": "#9FE0D0", "cloud": "#7EC8F5", "neocloud": "#B58CFF", "apps": "#F6C453"}
GROUP_NAME = {"chips": "chips and memory", "kit": "servers, networks, cooling", "cloud": "clouds and platforms",
              "neocloud": "GPU clouds", "apps": "AI software"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"

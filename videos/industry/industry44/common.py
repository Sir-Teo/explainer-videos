"""Helpers shared by the scenes of Part 44 of *Industry, Built* ("Investment Banks and Markets")."""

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

PART = 44
ASK = "What are an investment bank's fees for, and who keeps them?"
R = results()

ADV, UW, FICC, EQ, FIN, AWM, LOSS, PROFIT, STAFF, MACHINE, STOCK = (
    "#7EC8F5", "#F6C453", "#B58CFF", "#FF8FB1", "#9FE0D0", "#7BD88F", "#E8554E", "#7BD88F", "#F2A65A", "#D0D7E2", "#F6C453")
GROUP_COL = {"bulge": "#7EC8F5", "boutique": "#F6C453", "middle": "#F2A65A", "machine": "#D0D7E2", "foreign": "#B58CFF"}
GROUP_NAME = {"bulge": "large securities firms", "boutique": "advisory boutiques", "middle": "mid-sized banks and brokers",
              "machine": "electronic traders", "foreign": "foreign, own currency"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}m"


def pc(v: float, d: int = 1) -> str:
    return f"{v:.{d}f}%"

"""Helpers shared by the scenes of Part 52 of *Industry, Built* ("Education")."""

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

PART = 52
ASK = "Why does the price of a degree rise faster than almost anything else?"
R = results()

STUDENT, COLLEGE, STATE, FED, FAMILY, AID, LOAN, HOSP, RESEARCH, OUT, IN, STOCK, MARKET = (
    "#7EC8F5", "#F6C453", "#9FE0D0", "#B58CFF", "#FF8FB1", "#7BD88F", "#E8554E", "#C9D3E0", "#F2A65A", "#E8554E", "#7BD88F",
    "#F6C453", "#9AA3B2")
GROUP_COL = {"college": "#F6C453", "online": "#7EC8F5", "schools": "#7BD88F", "china": "#FF8FB1"}
GROUP_NAME = {"college": "college operators", "online": "online learning", "schools": "schools, childcare, publishing", "china": "China's tutors"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def tn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}tn"


def usd(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}"


def fit(m, w: float = 12.8):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def recolor(d, colors):
    """Colour each dumbbell row's arrow and end dot (the default colours mean 'up is good')."""
    for row, c in zip(d.rows, colors):
        row[2].set_color(c)
        row[3].set_color(c)
    return d

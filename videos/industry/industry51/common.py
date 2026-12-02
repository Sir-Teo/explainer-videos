"""Helpers shared by the scenes of Part 51 of *Industry, Built* ("Health Insurance and the Drug Channel")."""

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

PART = 51
ASK = "Where does the money go between the premium and the pill?"
R = results()

PATIENT, PLAN, PBM, MAKER, WHOLESALE, PHARM, GOV, OOP, EMPLOYER, OUT, IN, STOCK, MARKET = (
    "#7EC8F5", "#F6C453", "#B58CFF", "#7BD88F", "#9AA3B2", "#F2A65A", "#9FE0D0", "#FF8FB1", "#C9D3E0", "#E8554E", "#7BD88F",
    "#F6C453", "#9AA3B2")
GROUP_COL = {"insurer": "#F6C453", "medicare": "#B58CFF", "medicaid": "#9FE0D0", "wholesaler": "#9AA3B2"}
GROUP_NAME = {"insurer": "insurers with benefit managers", "medicare": "Medicare-led insurer", "medicaid": "Medicaid and Marketplace insurers",
              "wholesaler": "drug wholesalers"}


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

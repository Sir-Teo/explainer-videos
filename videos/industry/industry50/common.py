"""Helpers shared by the scenes of Part 50 of *Industry, Built* ("Hospitals and Doctors")."""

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

PART = 50
ASK = "Why does nobody know what a hospital stay costs, including the hospital?"
R = results()

PATIENT, HOSP, PAYER, MEDICARE, MEDICAID, PRIVATE, OOP, STAFF, OUT, IN, STOCK, MARKET = (
    "#7EC8F5", "#C9D3E0", "#F6C453", "#B58CFF", "#9FE0D0", "#F2A65A", "#FF8FB1", "#7EC8F5", "#E8554E", "#7BD88F", "#F6C453", "#9AA3B2")
GROUP_COL = {"hospital": "#C9D3E0", "outpatient": "#9FE0D0", "specialty": "#B58CFF", "staffing": "#F2A65A"}
GROUP_NAME = {"hospital": "hospital systems", "outpatient": "dialysis and surgery centres", "specialty": "specialty and long-term care",
              "staffing": "staffing"}
PAYER_COL = {"Medicare": MEDICARE, "Medicaid": MEDICAID, "commercial": PRIVATE, "uninsured": OOP}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def tn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}tn"


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}m"


def waterfall(steps, lo, hi, width=10.4, height=4.0, base_y=-2.3, size=14, fmt=None):
    """Bars for a bridge: steps are (label, value, colour, kind) with kind 'total' or 'delta', drawn left to right."""
    fmt = fmt or (lambda v: f"{v:,.0f}")
    n = len(steps)
    w = width / n * 0.7
    x0 = -width / 2 + width / n / 2
    sc = height / (hi - lo)
    level = 0.0
    out = VGroup()
    for i, (lab, v, col, kind) in enumerate(steps):
        x = x0 + i * width / n
        if kind == "total":
            a, b = lo, v
            level = v
        else:
            a, b = level, level + v
            level += v
        y0, y1 = base_y + (min(a, b) - lo) * sc, base_y + (max(a, b) - lo) * sc
        bar = Rectangle(width=w, height=max(y1 - y0, 0.03), stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x, (y0 + y1) / 2, 0])
        bar.grow = DOWN if (kind == "total" or v >= 0) else UP
        val = tx(fmt(v) if kind == "total" else ("+" if v >= 0 else "-") + fmt(abs(v)), size, col, bold=True).next_to(bar, UP, buff=0.08)
        name = tx(lab, size - 1, GREY_A).move_to([x, base_y - 0.3, 0])
        if name.width > width / n - 0.05:
            name.scale_to_fit_width(width / n - 0.05)
        out.add(VGroup(bar, val, name))
    return out

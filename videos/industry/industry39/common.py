"""Helpers shared by the scenes of Part 39 of *Industry, Built* ("Media and Streaming")."""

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

PART = 39
ASK = "Why did the most profitable arrangement in entertainment collapse, and has what replaced it ever paid?"
R = results()

NFLX, DIS, CABLE, CINEMA, HIT, FLOP, PROFIT, LOSS, STOCK, VIEW, SPORT, AD = (
    "#E8554E", "#7EC8F5", "#9AA3B2", "#F2A65A", "#F6C453", "#5B6B84", "#7BD88F", "#E8554E", "#F6C453", "#B58CFF", "#9FE0D0", "#FF8FB1")
GROUP_COL = {"streamer": "#E8554E", "group": "#7EC8F5", "pipe": "#9AA3B2", "audio": "#B58CFF", "cinema": "#F2A65A", "studio": "#F6C453",
             "broadcast": "#9FE0D0"}
GROUP_NAME = {"streamer": "streamer", "group": "media groups", "pipe": "distributors", "audio": "audio", "cinema": "cinemas",
              "studio": "studio", "broadcast": "broadcasters"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def mn(v: float, d: int = 0) -> str:
    return f"{'-' if v < 0 else ''}${abs(v) / 1e6:,.{d}f}m"

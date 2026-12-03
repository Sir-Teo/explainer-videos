"""Helpers shared by the scenes of Part 41 of *Industry, Built* ("Music, Books and Creators")."""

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

PART = 41
ASK = "When a song is played, who is paid, and how much?"
R = results()

SERVICE, LABEL, ARTIST, PUBL, WRITER, LIVE, BOOK, PROFIT, LOSS, STOCK, CREATOR = (
    "#7EC8F5", "#B58CFF", "#F6C453", "#FF8FB1", "#F2A65A", "#E8554E", "#9FE0D0", "#7BD88F", "#E8554E", "#F6C453", "#FF8FB1")
ART_COL = {"pop": "#FF8FB1", "jazz": "#7EC8F5", "sleep": "#9FE0D0", "farm": "#9AA3B2"}
ART_NAME = {"pop": "the pop star", "jazz": "the jazz trio", "sleep": "the sleep sounds", "farm": "the loop farm"}
GRP_NAME = {"heavy": "heavy listeners", "casual": "casual listeners", "niche": "jazz fans", "loop": "accounts on a loop"}
GROUP_COL = {"streaming": "#7EC8F5", "label": "#B58CFF", "live": "#E8554E", "radio": "#F2A65A", "books": "#9FE0D0"}
GROUP_NAME = {"streaming": "streaming", "label": "labels and catalogues", "live": "live", "radio": "radio", "books": "books"}


def card(scene, n, title: str, question: str, say: str, lit=()):
    chapter(scene, PART, n, title, question, say, lit=lit)


def bn(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.{d}f}bn"


def eur(v: float, d: int = 1) -> str:
    return f"{'-' if v < 0 else ''}€{abs(v):,.{d}f}bn"


def m(v: float, d: int = 2) -> str:
    return f"{'-' if v < 0 else ''}${abs(v) / 1e6:,.{d}f}m"

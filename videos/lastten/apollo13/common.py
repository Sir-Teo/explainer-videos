"""What every scene of the film imports."""

from __future__ import annotations

import numpy as np
from manim import (DEGREES, DL, DOWN, DR, LEFT, ORIGIN, PI, RIGHT, UL, UP, UR, Arc, Arrow, Circle, Create, CurvedArrow, DashedLine, DashedVMobject, Dot, FadeIn, FadeOut, GrowFromCenter, GrowFromEdge, Indicate, LaggedStart,
                   Line, MoveAlongPath, Polygon, Rectangle, Rotate, RoundedRectangle, Text, Transform, ValueTracker, VGroup, VMobject, always_redraw, config, linear, rate_functions, smooth, there_and_back)

from explainer.lastten import draw as D
from explainer.lastten.kit import *  # noqa: F401,F403
from explainer.lastten.kit import AMBER, BLUE, FAINT, GREEN, INK, RED, SOFT, ZH, StoryScene, T, lines, tr
from videos.lastten.apollo13 import art as A
from videos.lastten.apollo13 import compute as C
from videos.lastten.apollo13 import shots
from videos.lastten.tacoma.common import passing, shade, stamp, till, till_film, when


def card(en: str, zh: str, sub_en: str, sub_zh: str, size: float = 74, color=INK) -> VGroup:
    """A name and who it was."""
    return VGroup(T(en, zh, size, color, bold=True), T(sub_en, sub_zh, 38, SOFT)).arrange(DOWN, buff=0.28)


def said(scene, en: str, zh: str, color=INK, size: float = 44, y: float = -3.0, run_time: float = 0.35) -> VGroup:
    """Words from the radio, low on a moving picture."""
    m = shade(T(en, zh, size, color, bold=True).move_to([0, y, 0]), 0.45, 0.55)
    scene.play(FadeIn(m), run_time=run_time)
    return m


__all__ = [n for n in globals() if not n.startswith("_")]

"""What every scene of the film imports."""

from __future__ import annotations

import numpy as np
from manim import (DEGREES, DL, DOWN, DR, LEFT, ORIGIN, PI, RIGHT, UL, UP, UR, Annulus, Arc, ArcBetweenPoints, Arrow, Circle, Create, DashedLine, DashedVMobject,
                   Dot, FadeIn, FadeOut, Flash, GrowFromCenter, Indicate, LaggedStart, Line, MoveAlongPath, Polygon, Rectangle, ReplacementTransform, Rotate, Succession,
                   Text, Transform, UpdateFromAlphaFunc, ValueTracker, VGroup, VMobject, Write, always_redraw, config, linear, rate_functions, smooth, there_and_back)

from explainer.lastten import draw as D
from explainer.lastten.kit import *  # noqa: F401,F403
from explainer.lastten.kit import AMBER, BLUE, FAINT, GREEN, INK, RED, SOFT, StoryScene, T, lines, tr
from videos.lastten.gimli import compute as C
from videos.lastten.gimli import shots


def horizon(scene) -> float:
    """How far the horizon is tilted in the cockpit window at this moment (degrees), for the instruments to agree with."""
    now = scene._film.now
    return shots.lean(now[1], now[3].get("bank", 0.0)) if now and now[0] is shots.through_cloud else 0.0


__all__ = [n for n in globals() if not n.startswith("_")]

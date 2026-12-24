"""What every scene of the film imports."""

from __future__ import annotations

import numpy as np
from manim import (DEGREES, DL, DOWN, DR, LEFT, ORIGIN, PI, RIGHT, UL, UP, UR, Annulus, Arc, ArcBetweenPoints, Arrow, Circle, Create, DashedLine, DashedVMobject,
                   Dot, FadeIn, FadeOut, Flash, GrowFromCenter, Indicate, LaggedStart, Line, MoveAlongPath, Polygon, Rectangle, ReplacementTransform, Rotate, Succession,
                   Text, Transform, UpdateFromAlphaFunc, ValueTracker, VGroup, VMobject, Write, always_redraw, config, linear, rate_functions, smooth, there_and_back)

from explainer.lastten import draw as D
from explainer.lastten.kit import *  # noqa: F401,F403
from explainer.lastten.kit import AMBER, BLUE, FAINT, GREEN, INK, RED, SOFT, StoryScene, T, lines, tr
from videos.lastten.vasa import art as A
from videos.lastten.vasa import compute as C
from videos.lastten.vasa import shots

__all__ = [n for n in globals() if not n.startswith("_")]

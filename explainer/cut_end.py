"""The last scene of a short cut (`python tools/build.py econ26 --cut`): the end screen, pointing to the whole film.

It is one scene for every cut; the film comes from EXPLAINER_VIDEO, which tools/build.py sets."""

from __future__ import annotations

import os

from manim import MovingCameraScene

from explainer.endscreen import GROUND, end_screen
from videos.release import cuts


class CutEnd(MovingCameraScene):
    def construct(self):
        self.camera.background_color = GROUND
        end_screen(self, cut=cuts()[os.environ["EXPLAINER_VIDEO"]])

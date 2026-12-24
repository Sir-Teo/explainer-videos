"""The paints of shores and houses: rock, walls, tiles (numbers 40 to 59 of ``render3d.PAINT``), worked out pixel by pixel.

After editing this file, ``touch explainer/lastten/render3d.py``: numba keeps the compiled renderer by the date of that file only."""

from __future__ import annotations

import numpy as np
from numba import njit

from .brush import _hash, _line, _mix, fbm, smooth  # noqa: F401

TOWN_PAINT = {}


@njit(cache=True)
def paint_town(what, x, y, up, foot, c):
    """Change ``c``, the vertex's colour, at a point whose own coordinates are ``x``, ``y``, ``up``; ``foot``: metres to a pixel there."""
    return

"""Helpers shared by the scenes of Part 61 ("Doing Research")."""

from __future__ import annotations

from explainer.cs import *  # noqa: F403
from videos.cs.cs7.common import mono  # noqa: F401
from videos.cs.cs8.common import bar_chart, grid_table  # noqa: F401
from videos.cs.cs31.common import BG, DATA, HEAD, KERN, LAM, NO, YES  # noqa: F401
from videos.cs.cs37.common import axes, trace  # noqa: F401
from videos.cs.cs40.common import code_block, module_box  # noqa: F401

from .compute import load  # noqa: F401

PART = 61


def ruled(values, n: int = 4, foot: float = 0.0, head: float = 0.0):
    """``(lo, hi, ticks, decimals)`` of an axis that holds measured ``values``: they are taken on the machine that renders
    the film, so a chart's range cannot be written down in advance.  ``foot`` and ``head`` leave a share of it empty."""
    v0, v1 = float(np.min(values)), float(np.max(values))
    v1 = max(v1, v0 * 1.001 + 1e-9)
    lo, hi = v0 - (0.06 + foot) * (v1 - v0), v1 + (0.06 + head) * (v1 - v0)
    while True:
        raw = (hi - lo) / n
        ten = 10.0 ** np.floor(np.log10(raw))
        step = next(k * ten for k in (1, 2, 2.5, 5, 10) if k * ten >= raw * 0.999)
        ticks = [float(t) for t in np.arange(np.ceil(lo / step), np.floor(hi / step) + 1) * step]
        if len(ticks) >= 3:
            break
        n += 1
    decimals = next(d for d in range(7) if abs(round(step, d) - step) < 1e-9)
    return lo, hi, ticks, decimals


def share_said(x: float, say) -> str:
    """A share as the narrator says it before "percent": 'under one', or a whole number."""
    return "under one" if x < 0.01 else say(100 * x)


def tag_box(text: str, color=DATA, size=18, w=None, h=0.5):
    """A DOM node or a token drawn as a rounded box with monospace text."""
    t = mono(text, size=size, color=color)
    box = RoundedRectangle(width=w or t.width + 0.35, height=h, corner_radius=0.08, stroke_color=color,
                           stroke_width=1.6, fill_color=BG, fill_opacity=1)
    t.move_to(box)
    return VGroup(box, t)


def timeline_bar(x0: float, x1: float, y: float, color, h=0.32, scale=1.0, label_text=None, size=14):
    """A span of time on a horizontal timeline (x in scene units), optionally labelled inside."""
    r = Rectangle(width=max(0.02, (x1 - x0) * scale), height=h, stroke_width=0, fill_color=color, fill_opacity=0.85)
    r.move_to([x0 * scale + (x1 - x0) * scale / 2, y, 0])
    if label_text:
        t = label(label_text, font_size=size, color=BLACK)
        if t.width < r.width - 0.05:
            t.move_to(r)
            return VGroup(r, t)
    return VGroup(r)

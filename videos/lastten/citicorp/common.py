"""What every scene of the film imports."""

from __future__ import annotations

import numpy as np
from manim import (DEGREES, DL, DOWN, DR, LEFT, ORIGIN, PI, RIGHT, UL, UP, UR, Arc, Arrow, Circle, Create, DashedLine, Dot, FadeIn, FadeOut, GrowFromCenter, GrowFromEdge, Indicate, LaggedStart, Line,
                   Polygon, Rectangle, Rotate, RoundedRectangle, Text, Transform, ValueTracker, VGroup, VMobject, always_redraw, config, linear, rate_functions, smooth, there_and_back)

from explainer.lastten import draw as D
from explainer.lastten.kit import *  # noqa: F401,F403
from explainer.lastten.kit import AMBER, BLUE, FAINT, GREEN, INK, RED, SOFT, ZH, StoryScene, T, lines, tr
from videos.lastten.citicorp import art as A
from videos.lastten.citicorp import compute as C
from videos.lastten.citicorp import shots


def when(vo, en: str, zh: str) -> float:
    """Seconds into the line at which a few of its words are said, in the language being filmed."""
    if not ZH:
        return vo.mark_time(en)
    first = "".join(w.text for w in vo.utt.words).find(zh)
    if first < 0:
        raise ValueError(f"the line does not say {zh!r}")
    k = 0
    for w in vo.utt.words:
        k += len(w.text)
        if k > first:
            return w.start
    return vo.duration


def till(scene, vo, t: float):
    dt = t - vo.elapsed()
    if dt > 1 / 60:
        scene.wait(dt)


def shade(m, by: float = 0.6, dark: float = 0.5) -> VGroup:
    """Soft dark ground behind words that stand on a moving picture: plates, each fainter and wider than the one inside it."""
    n, sum_, plates = 14, 0.0, VGroup()
    for k in range(n, -1, -1):
        out = by * (k / n) ** 1.3
        want = dark * (0.5 + 0.5 * np.cos(np.pi * k / n))
        o = 1 - (1 - want) / (1 - sum_)
        sum_ = want
        plates.add(RoundedRectangle(corner_radius=0.2 + 0.75 * out, width=m.width + 0.3 + 2 * out, height=m.height + 0.2 + 1.5 * out, fill_color="#070B12", fill_opacity=max(0.0, o),
                                    stroke_width=0).move_to(m))
    return VGroup(plates, m)


def passing(scene, m, hold: float, rise: float = 0.5):
    """Put something on the screen that comes and goes by itself, whatever else is played."""
    life = [0.0]
    parts = [(q, q.get_fill_opacity(), q.get_stroke_opacity()) for q in m.family_members_with_points()]

    def upd(_, dt):
        life[0] += dt
        k = max(0.0, min(1.0, life[0] / rise, (hold + rise - life[0]) / rise))
        for q, f, o in parts:
            q.set_fill(opacity=f * k)
            q.set_stroke(opacity=o * k)
    upd(m, 0)
    m.add_updater(upd)
    scene.add(m)
    return m


def clock(s: str, at=(-6.55, 3.35), size: float = 50) -> VGroup:
    """The time of day, in the upper left corner."""
    return shade(T(s, None, size, AMBER, bold=True).move_to([*at, 0], aligned_edge=UL), 0.4, 0.5)


def map_mark(at, en: str, zh: str, size: float = 34) -> VGroup:
    """A town on the weather map."""
    d = Dot(shots.on_map(*at), 0.10, color=AMBER).set_stroke("#0B0E14", 2)
    t = T(en, zh, size, INK, bold=True).next_to(d, LEFT, buff=0.18).set_stroke("#0B0E14", 6, 0.85, background=True)
    return VGroup(d, t)


def till_film(scene, t: float):
    """Wait until the shot that is playing has run for ``t`` seconds."""
    dt = t - scene.film_time()
    if dt > 1 / 60:
        scene.wait(dt)


def date_of(day: float) -> tuple:
    """The map's date in New York (the track's days are Greenwich's)."""
    n = int(day - 4 / 24)
    return (("Friday 1 September", "9月1日，星期五"), ("Saturday 2 September", "9月2日，星期六"), ("Sunday 3 September", "9月3日，星期日"), ("Monday 4 September", "9月4日，星期一"))[max(0, min(3, n - 1))]


def track(scene) -> VGroup:
    """The way the storm has come, drawn as the map runs."""
    pts = [(d, shots.on_map(la, lo)) for d, la, lo, _ in C.fine(6)]

    def draw():
        now = shots.day_run(scene.film_time())
        la, lo, _ = C.at(now)
        q = [p for d, p in pts if d < now] + [shots.on_map(la, lo)]
        return VGroup(*[Line(a, b, color=RED, stroke_width=5) for a, b in zip(q, q[1:])])
    return always_redraw(draw)


__all__ = [n for n in globals() if not n.startswith("_")]

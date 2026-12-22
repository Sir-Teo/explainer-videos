"""The last twelve seconds of a film, laid out for YouTube's end screen.

    end_screen(self)        # the last line of the last scene's `construct`

YouTube lets a video carry an end screen of clickable videos over its last 5 to 20 seconds
(support.google.com/youtube/answer/6388789), and a film that stops on its last word leaves nowhere to put them.  This
frame asks the viewer to answer the film's question once more, in their own words, and shows two pictures of films at
the size and place of the two video elements: the next part, large, on the left, and Part 1 of the series on the right.
They are the films' own thumbnails, so the frame also reads where no end screen is shown (a phone's browser, the course
site).  The lower right corner stays empty for the subscribe button.  The series' score plays its close here.

`thumbnail(series, n)` is the drawing itself, which `tools/release_kit.py` renders to the file that is uploaded.
"""

from __future__ import annotations

import re
from contextlib import nullcontext

from manim import BOLD, DOWN, LEFT, UP, Circle, Create, FadeIn, Line, Rectangle, Text, VGroup, linear

from explainer import lang
from videos.coursekit import PREFIX
from videos.release import SERIES, rows

NAME = {"economics": "Economics, Built", "psychology": "Psychology, Built", "stats": "Statistics, Built",
        "cs": "Computer Science, Built"}
SHORT = {"economics": "ECONOMICS", "psychology": "PSYCHOLOGY", "stats": "STATISTICS", "cs": "COMPUTER SCIENCE"}
COLOR = {"economics": "#FFD166", "psychology": "#FF8FB1", "stats": "#5AC8FA", "cs": "#4CD98A"}
BACK = {"economics": "#2A2413", "psychology": "#2C1822", "stats": "#12273A", "cs": "#11291E"}
GROUND = "#0B0E14"
FONTS = ("Inter", "Helvetica Neue", "Arial", "Liberation Sans", "DejaVu Sans")
SECONDS = 12.0
# the two video elements, as (centre, width) in manim's units; YouTube's are 16:9 as well
NEXT, FIRST = ((-3.05, -1.0), 7.3), ((4.35, -0.02), 4.7)


def _font() -> str:
    import manimpango

    have = set(manimpango.list_fonts())
    return next(f for f in FONTS if f in have)


def thumbnail(series: str, n: int, words: bool = True, glow_radius: float = 3.75, row=None) -> VGroup:
    """The film's thumbnail, filling the frame: its picture on the right, its few words on the left.
    ``row``: other words and picture than the film's own (an alternative to test, or a cut)."""
    from explainer import thumbs
    from explainer.industry import draw

    row, color, font = row or rows(series)[n], COLOR[series], _font()
    pic = thumbs.PICTURES[row.picture]() if row.picture in thumbs.PICTURES else getattr(draw, row.picture)()
    pic.scale(min(5.5 / pic.width, 5.9 / pic.height)).move_to([4.0, 0.15, 0])
    glow = Circle(radius=glow_radius, stroke_width=0, fill_color=BACK[series], fill_opacity=1).move_to([4.0, 0.15, 0])
    bar = Rectangle(width=14.3, height=0.16, stroke_width=0, fill_color=color, fill_opacity=1).move_to([0, -4 + 0.08, 0])
    if not words:
        return VGroup(glow, pic, bar)
    said = [w.strip() for w in row.words.split("/")]
    lines = VGroup(*[Text(w, font=font, weight=BOLD, font_size=100, color=color if k == len(said) - 1 and len(said) > 1 else "#FFFFFF")
                     for k, w in enumerate(said)])
    cap = Text("H", font=font, weight=BOLD, font_size=100).height
    size = min(7.0 / lines.width, 5.4 / (cap * (1 + 1.42 * (len(said) - 1))), 2.9 / cap / 1.6)
    for k, m in enumerate(lines):       # on their baselines, so a comma or a Q does not push a line about
        m.scale(size)
        low = Text("H" + said[k], font=font, weight=BOLD, font_size=100).scale(size)
        m.shift([-6.75 - m.get_left()[0], -k * 1.42 * cap * size - (low[0].get_bottom()[1] - low.get_center()[1]) - m.get_center()[1], 0])
    top, foot = lines[0].get_top()[1], -(len(said) - 1) * 1.42 * cap * size
    lines.shift([0, 0.1 - (top + foot) / 2, 0])
    tag = Text(f"{SHORT[series]}  {n}", font=font, weight=BOLD, font_size=25, color=color)
    tag.move_to([-6.7, 3.6, 0], aligned_edge=LEFT)
    return VGroup(glow, pic, lines, tag, bar)


def film_of(module: str) -> tuple[str, int]:
    """('economics', 26) for a scene in videos.economics.econ26."""
    name = module.split(".")[-2]
    m = re.fullmatch(r"([a-z]+)(\d+)", name)
    series = next(s for s in SERIES if PREFIX.get(s, s) == m[1])
    return series, int(m[2])


def _screen(series: str, n: int, at, words: bool) -> VGroup:
    (x, y), w = at
    ground = Rectangle(width=128 / 9, height=8, stroke_width=0, fill_color=GROUND, fill_opacity=1)
    edge = Rectangle(width=128 / 9, height=8, stroke_width=3, stroke_color=COLOR[series], fill_opacity=0)
    screen = VGroup(ground, thumbnail(series, n, words, 3.05), edge)      # nothing past the edge
    return screen.scale(w / (128 / 9), about_point=[0, 0, 0]).shift([x, y, 0])


def layout(series: str, n: int, cut: str = "") -> tuple[VGroup, VGroup, VGroup]:
    """(the question, the next film, the first film), as they stand on the frame.  For a ``cut`` (its title), the large
    screen is the whole film it was taken from."""
    english = lang.LANG == "en"
    font, last = _font(), max(rows(series))
    after = n if cut else n + 1 if n < last else None

    def say(words, size, color, width):
        m = Text(words, font=font, font_size=size, color=color)
        return m.scale(min(1.0, width / m.width))

    ask = VGroup()
    if english:
        ask = VGroup(say("Before you go: could you explain it to a friend?", 30, "#B8BEC9", 13.0),
                     say(cut or rows(series)[n].title, 46, "#FFFFFF", 13.2)).arrange(DOWN, buff=0.24)
        ask.move_to([0, 2.62, 0])
    at_first = FIRST if after else (NEXT[0], NEXT[1])
    first = _screen(series, 1, at_first, english)
    if english:
        first.add(say("The whole series, from Part 1", 24 if after else 30, "#B8BEC9", at_first[1])
                  .next_to(first, DOWN, buff=0.16))
    then = VGroup()
    if after:
        then = _screen(series, after, NEXT, english)
        if english:
            then.add(say("The whole film" if cut else f"Next: Part {after}", 30, COLOR[series], NEXT[1]).next_to(then, DOWN, buff=0.16))
    return ask, then, first


def module_of(cls) -> str:
    """The scene's module, from ``videos.`` on: manim names a scene file by its whole path ("/.home.me.videos.cs.cs1.s09_outro")."""
    return next(m[0].lstrip(".") for c in cls.__mro__ if (m := re.search(r"(?:^|\.)videos\..*", c.__module__)))


def end_screen(scene, seconds: float = SECONDS, cut=None) -> None:
    """Hold the end screen's frame; call it last in the film.  ``cut``: a ``videos.release.Cut`` this ends."""
    module = f"videos.{cut.film}.cut" if cut else module_of(type(scene))
    series, n = film_of(module)
    if scene.mobjects:
        scene.clear_scene()
    ask, then, first = layout(series, n, cut.title if cut else "")
    with getattr(scene, "wide", nullcontext)():
        scene.play(*[FadeIn(m, shift=UP * 0.15) for m in (ask, then, first) if len(m)], run_time=0.8)
        line = Line([-6.6, 1.72, 0], [6.6, 1.72, 0], stroke_width=3, color=COLOR[series])
        scene.play(Create(line), run_time=seconds - 0.8, rate_func=linear)      # the time left to answer

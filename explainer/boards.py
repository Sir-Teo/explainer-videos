"""Beats told in pictures from a line of text each: :func:`board_section` films a list of points as a storyboard
(:mod:`explainer.storyboard`), one large picture and a few words for each, and :func:`picture` draws the picture a short
description names, so a scene can say what is on each panel without drawing it:

    board_section(self, [
        ("lever = lever", r"two levers, one shape", AUTH),
        ("lever > plane", r"a knob shaped like what it moves", GOOD),
    ], narration="<bookmark mark='a'/> Two levers felt the same. <bookmark mark='b'/> So ...")
"""

from __future__ import annotations

import re

from manim import WHITE

from explainer import storyboard as B
from explainer.psychology.viz import card_picture, shrink_to

__all__ = ["board_section", "picture"]

SIGNS = {">": None, "<>": None, "=": "$=$", "+": "$+$", "?": "?", "/=": r"$\neq$", "<": "$<$", "<<": "$<$", ">>": "$>$", "or": "or", "vs": "vs"}


def _part(word: str):
    """One drawing, number or sign; ``(mobject, is it a sign)``."""
    if word == ">":
        return B.arrow(1.3), True
    if word == "<>":
        return card_picture("swap"), True
    if word == "door":                                              # the thumbnails' door is a cell's
        return B.door(), False
    if word in SIGNS:
        return B.say_(SIGNS[word], WHITE, 100), True
    if word[0] == "!" and len(word) > 1:
        return B.crossed(_part(word[1:])[0]), False
    if m := re.fullmatch(r"p(\d+)(?:/(\d+))?", word):               # a crowd; p10/3 lights three of ten
        n, lit = int(m[1]), int(m[2] or 0)
        return B.people(n, cols=min(n, 5), **({"color": "#FFD166", "lit": range(lit)} if m[2] else {})), False
    if m := re.fullmatch(r"(\w+)\*(\d+)", word):                    # the same thing several times
        n = int(m[2])
        return B.many(lambda k: shrink_to(card_picture(m[1]), 1.6, 1.6), n, min(n, 3) if n != 4 else 2), False
    if m := re.fullmatch(r"pie:(\d+)", word):
        return B.donut(int(m[1]) / 100, "#FFD166"), False
    if m := re.fullmatch(r"bar:([\d./%$]+)", word):                 # bars to one scale, each with its number
        vals = m[1].split("/")
        hues = ("#FF7A7A", "#4CD98A", "#5AC8FA", "#FFD166")
        return B.bars([(float(re.sub(r"[%$]", "", v)), v.replace("%", r"\%").replace("$", r"\$"), "", c)
                       for v, c in zip(vals, hues)]), False
    if re.fullmatch(r"[a-z]\w{3,}", word):
        from explainer import thumbs
        from explainer.industry import draw

        if word not in thumbs.PICTURES and word not in ("city", "table") and not callable(getattr(draw, word, None)):
            raise KeyError(f"no drawing called {word!r}")
    return card_picture(word), False


def picture(spec: str):
    """The picture ``spec`` describes: names of drawings (as on the cards of :func:`explainer.psychology.viz.point_cards`),
    numbers and signs, set in a row.  ``>`` is an arrow, ``= + ? /= < << >> or vs`` (``<<`` is ``<`` too) are signs, ``!name`` is crossed out, ``name*3``
    comes three times, ``p10/3`` is ten people with three lit, ``pie:66`` is a share, ``bar:11%/7%`` bars with their numbers."""
    parts = [_part(w) for w in spec.split()]
    if len(parts) == 1:             # alone on its panel, so as large as a panel takes; a number no more than twice its size
        m = parts[0][0]
        return m.scale(max(1.0, min(5.5 / m.width, 3.2 / m.height, 2.0)))
    things = sum(1 for _, sign in parts if not sign)
    w, h = {1: (5.0, 3.2), 2: (3.6, 2.8), 3: (2.9, 2.4)}.get(things, (2.3, 2.0))
    return B.row(*[shrink_to(m, 1.3, 1.3) if sign else shrink_to(m, w, h) for m, sign in parts], buff=0.55)


def board_section(scene, items, *, narration: str, tag=None, **pace):
    """A beat as a storyboard: ``items`` are (picture, a few words, colour), one to a bookmark (a, b, c, ...),
    with one more in front for a narration that speaks before its first bookmark; a picture is
    a drawing, or the text :func:`picture` reads, and with no colour a panel takes the storyboard's next one.  ``narration``
    is always given by name: it is how the tools that read a film's words from its source find them."""
    with scene.voiceover(narration, **pace) as vo:
        marks = "abcdefghij"[:len(items)]
        if not re.search(rf"mark\s*=\s*['\"]{marks[-1]}['\"]", narration):
            marks = marks[:-1]                                      # what is said before the first bookmark has a picture too
        B.storyboard(scene, vo, marks,
                     [B.Panel(picture(p) if isinstance(p, str) else p, words, *c) for p, words, *c in items], tag=tag)
    scene.clear_scene()

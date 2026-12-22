"""Pictures for Computer Science's storyboards: arrays, graphs, trees, code, tapes and formulas, large enough to be the
whole frame.  Used with ``explainer/storyboard.py`` (``B``) and the drawing library (``D``)::

    from explainer.cs import pics as pix
    B.Panel(pix.graph({"a": (0, 0), "b": (2, 1)}, ["ab"], hot=["ab"]), r"one edge", DATA)
"""

from __future__ import annotations

import numpy as np
from manim import (BOLD, DOWN, GREY_B, LEFT, ORIGIN, RIGHT, UP, WHITE, Arrow, Circle, Dot, Ellipse, Line, MathTex,
                   RoundedRectangle, Square, Text, VGroup, VMobject)

from explainer.analysis import label

INK, DIM, CARD = "#E8EAED", "#6B7688", "#1A2130"
GOOD, BAD = "#5BC98C", "#F25F5C"


def _verbatim(s, **kw):
    from explainer.zh_text import verbatim

    with verbatim():
        return Text(s, **kw)


def code(*lines, color=INK, size=34, hot=(), hue="#F6C453", card=True):
    """Lines of code, set big: those numbered in ``hot`` (from 0) in ``hue``."""
    cw = _verbatim("0" * 20, font="DejaVu Sans Mono", font_size=size).width / 20
    g = VGroup()
    for k, s in enumerate(lines):
        if s.strip():
            m = _verbatim(s.strip(), font="DejaVu Sans Mono", font_size=size, color=hue if k in hot else color)
            g.add(m.move_to([(len(s) - len(s.lstrip(" "))) * cw + m.width / 2, -k * size * 0.0175, 0]))
    if not card:
        return g.center()
    b = RoundedRectangle(corner_radius=0.16, width=g.width + 0.8, height=g.height + 0.7, stroke_width=2.5, stroke_color="#3A4458",
                         fill_color=CARD, fill_opacity=1).move_to(g)
    return VGroup(b, g).center()


def math(tex, color=WHITE, size=96):
    """A formula big enough to be the picture; several strings are coloured parts: ``math(("a", RED), ("+", WHITE))``."""
    if isinstance(tex, str):
        return MathTex(tex, font_size=size, color=color)
    m = MathTex(*[t for t, _ in tex], font_size=size)
    for part, (_, c) in zip(m, tex):
        part.set_color(c)
    return m


def lines(*rows, size=76, buff=0.42, color=WHITE, align=LEFT):
    """Formulas one under another: each is a string or (string, colour)."""
    return VGroup(*[MathTex(*([r] if isinstance(r, str) else [r[0]]), font_size=size, color=color if isinstance(r, str) else r[1])
                    for r in rows]).arrange(DOWN, buff=buff, aligned_edge=align)


def rule(above, below, name="", color=WHITE, size=70):
    """An inference rule: what is known, a line, what follows."""
    a = MathTex(above, font_size=size, color=color) if above else VGroup()
    b = MathTex(below, font_size=size, color=color)
    w = max(a.width if above else 0, b.width) + 0.5
    ln = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=5, color=color)
    b.next_to(ln, DOWN, buff=0.25)
    if above:
        a.next_to(ln, UP, buff=0.25)
    g = VGroup(a, ln, b) if above else VGroup(ln, b)
    if name:
        g.add(label(name, font_size=size * 0.5, color=DIM).next_to(ln, RIGHT, buff=0.3))
    return g


def cells(values, color=INK, lit=(), hue="#F6C453", side=1.0, size=44, names=(), buff=0.06, colors=None):
    """An array: one square a value; those in ``lit`` in ``hue``; ``names`` go under them."""
    g = VGroup()
    for k, v in enumerate(values):
        c = colors[k] if colors else hue if k in lit else color
        q = RoundedRectangle(corner_radius=0.1, width=side, height=side, stroke_width=4, stroke_color=c, fill_color=c,
                             fill_opacity=0.28 if (k in lit or colors) else 0.08)
        t = label(str(v), font_size=size, color=c) if str(v) else VGroup()
        if str(v) and t.width > side * 0.84:
            t.scale(side * 0.84 / t.width)
        one = VGroup(q, t.move_to(q)) if str(v) else VGroup(q)
        g.add(one)
    g.arrange(RIGHT, buff=buff)
    if names:
        under = VGroup(*[label(n, font_size=size * 0.7, color=DIM).next_to(q, DOWN, buff=0.18) for n, q in zip(names, g) if n])
        return VGroup(g, under)
    return g


def grid(rows, on="#5BA8FF", off="#263044", side=0.5, buff=0.05, colors=None):
    """A bitmap: rows of 0/1 (or keys of ``colors``)."""
    colors = colors or {0: off, 1: on, "0": off, "1": on}
    g = VGroup(*[VGroup(*[Square(side_length=side, stroke_width=0, fill_color=colors[v], fill_opacity=1) for v in r]).arrange(RIGHT, buff=buff)
                 for r in rows])
    return g.arrange(DOWN, buff=buff)


def graph(at, edges, directed=False, lit=(), hot=(), color="#5BA8FF", hue="#F6C453", r=0.42, size=40, names=None, colors=None,
          edge="#8B95A7", width=6):
    """A graph: ``at`` places the nodes, ``edges`` are pairs (``"ab"`` or ``("a", "b")``); lit nodes and hot edges in
    ``hue``.  ``names`` replaces what a node says; ``colors`` a node's colour."""
    names, colors = names or {}, colors or {}
    hot = {tuple(e) for e in hot}
    es = VGroup()
    for e in map(tuple, edges):
        p, q = np.array([*at[e[0]], 0.0]), np.array([*at[e[1]], 0.0])
        u = (q - p) / max(np.linalg.norm(q - p), 1e-9)
        c, w = (hue, width + 3) if e in hot else (edge, width)
        p, q = p + u * (r + 0.05), q - u * (r + (0.1 if directed else 0.05))
        es.add(Arrow(p, q, buff=0, stroke_width=w, color=c, max_tip_length_to_length_ratio=0.3, tip_length=0.28)
               if directed else Line(p, q, stroke_width=w, color=c))
    ns = VGroup()
    for n, (x, y) in at.items():
        c = colors.get(n, hue if n in lit else color)
        ball = Circle(radius=r, stroke_width=4, stroke_color=c, fill_color=c, fill_opacity=0.3).move_to([x, y, 0])
        says = names.get(n, n if len(str(n)) <= 3 else "")
        one = VGroup(ball)
        if says:
            t = label(str(says), font_size=size, color=INK)
            if t.width > 1.6 * r:
                t.scale(1.6 * r / t.width)
            one.add(t.move_to(ball))
        ns.add(one)
    return VGroup(es, ns)


def tree(spec, dx=1.5, dy=1.35, lit=(), **kw):
    """A tree from nested tuples, ``("+", "a", ("*", "b", "c"))``; ``lit`` are positions in reading order (root 0)."""
    at, edges, names, x, k = {}, [], {}, [0.0], [0]

    def place(s, depth):
        me = k[0]
        k[0] += 1
        head, kids = (s[0], s[1:]) if isinstance(s, tuple) else (s, ())
        names[me] = head
        ids = [place(c, depth + 1) for c in kids]
        if ids:
            here = (at[ids[0]][0] + at[ids[-1]][0]) / 2
        else:
            here, x[0] = x[0], x[0] + dx
        at[me] = (here, -depth * dy)
        edges.extend((me, i) for i in ids)
        return me

    place(spec, 0)
    return graph(at, edges, names=names, lit=lit, **kw)


def ring(n, r=1.6, chords=(), **kw):
    """``n`` nodes in a circle, each joined to the next, with extra chords."""
    a = [np.pi / 2 - 2 * np.pi * k / n for k in range(n)]
    return graph({k: (r * np.cos(t), r * np.sin(t)) for k, t in enumerate(a)}, [*[(k, (k + 1) % n) for k in range(n)], *chords],
                 **{"names": {k: "" for k in range(n)}, **kw})


def box(words, color=INK, size=44, w=0, h=0):
    """A component: a rounded box with its name."""
    t = label(words, font_size=size, color=color)
    b = RoundedRectangle(corner_radius=0.16, width=max(w, t.width + 0.8), height=max(h, t.height + 0.7), stroke_width=4,
                         stroke_color=color, fill_color=color, fill_opacity=0.14)
    return VGroup(b, t.move_to(b))


def mono(s, color=INK, size=60):
    """One line of code or data as the picture."""
    return _verbatim(s, font="DejaVu Sans Mono", font_size=size, color=color)


def tick(h=1.0, color=GOOD):
    return VMobject(stroke_color=color, stroke_width=16).set_points_as_corners(
        [np.array(p) * h for p in ([-0.45, 0.0, 0], [-0.12, -0.4, 0], [0.5, 0.45, 0])])


def cross(h=0.8, color=BAD):
    a = h / 2
    return VGroup(Line([-a, -a, 0], [a, a, 0], stroke_width=16, color=color), Line([-a, a, 0], [a, -a, 0], stroke_width=16, color=color))


def marked(m, good=True, h=0.8):
    """A picture with its verdict beside it."""
    return VGroup(m, (tick(h) if good else cross(h)).next_to(m, RIGHT, buff=0.7))


def versus(a, b, words="or", buff=0.8):
    return VGroup(a, label(words, font_size=52, color=DIM), b).arrange(RIGHT, buff=buff)


def over(*parts, buff=0.45, align=ORIGIN):
    """Pictures one under another."""
    return VGroup(*parts).arrange(DOWN, buff=buff, aligned_edge=align)


def tape(values, head=0, color=INK, hue="#F6C453", side=1.0, size=46):
    """A Turing machine's tape with its head under one square."""
    c = cells(values, color=color, lit=(head,), hue=hue, side=side, size=size)
    a = Arrow(DOWN * 0.9, ORIGIN, buff=0, stroke_width=10, color=hue).next_to(c[head], DOWN, buff=0.12)
    return VGroup(c, a)


def bits(s, one="#F6C453", zero="#6B7688", size=64):
    """A string of bits, the ones lit."""
    return VGroup(*[_verbatim(c, font="DejaVu Sans Mono", font_size=size, weight=BOLD, color=one if c == "1" else zero if c == "0" else INK)
                    for c in s]).arrange(RIGHT, buff=0.12)


def switch(on=False, h=1.6, color=GOOD):
    """A toggle, on or off."""
    c = color if on else DIM
    b = RoundedRectangle(corner_radius=h / 2 - 0.01, width=2 * h, height=h, stroke_width=0, fill_color=c, fill_opacity=1)
    return VGroup(b, Circle(radius=0.4 * h, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(b.get_center() + (RIGHT if on else LEFT) * h / 2))


def orbit(h=2.4, color="#F6C453"):
    """A planet on its ellipse, the sun at a focus."""
    path = Ellipse(width=3.4, height=2.4, stroke_width=5, color=GREY_B)
    sun = Dot([1.2, 0, 0], radius=0.32, color=color)
    planet = Dot(path.point_from_proportion(0.3), radius=0.2, color="#58A6FF")
    g = VGroup(path, sun, planet)
    return g.scale_to_fit_height(h)

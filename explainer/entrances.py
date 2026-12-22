"""What a plain fade should have been: the entrance an object's own shape suggests (used by every series' scenes)."""

from __future__ import annotations

import os

from manim import (UP, Arc, Arrow, Circle, Create, Dot, FadeIn, GrowArrow, LaggedStart, Line, MathTex,
                   ParametricFunction, VGroup, Write)

SHORT_TEX = 44  # characters of TeX source a label may have and still be written stroke by stroke


def lively(anim, top=True):
    """A plain ``FadeIn``, given the entrance its content suggests: an arrow grows from its tail; a line, arc or
    plotted curve is drawn along its length; a short one-line label or formula is written; a group of a few parts
    arrives part by part, each with its own entrance.  The end state is the same, so layouts are untouched; anything
    else keeps its fade.  ``EXPLAINER_PLAIN_FADES=1`` turns this off."""
    if os.environ.get("EXPLAINER_PLAIN_FADES") or type(anim) is not FadeIn:
        return anim
    m = anim.mobject
    kw = {"run_time": anim.run_time, "rate_func": anim.rate_func}
    if hasattr(m, "entrance"):              # it says itself how it comes on
        return m.entrance(m, **kw)
    if isinstance(m, Arrow):
        return GrowArrow(m, **kw)
    if isinstance(m, (Line, Arc, ParametricFunction)) and not isinstance(m, (Dot, Circle)):
        return Create(m, **kw)
    if isinstance(m, MathTex):
        src = m.tex_string
        if len(src) <= SHORT_TEX and "\\\\" not in src and any(
                g.get_fill_opacity() > 0 for g in m.family_members_with_points()):
            return Write(m, **kw)
        return anim
    if top and type(m) is VGroup and 2 <= len(m.submobjects) <= 40:
        parts = [lively(FadeIn(c, shift=0.08 * UP), top=False) for c in m.submobjects]
        return LaggedStart(*parts, lag_ratio=0.25, run_time=anim.run_time)
    return anim


def regroup(scene, plain, played):
    """A group brought on part by part is on stage as its parts.  Put the group itself back in their place, as a plain
    fade would have left it: otherwise it loses what it knows (``.wide_shot``), and the next ``Indicate(group)`` puts it
    in front of everything drawn on it since."""
    for p, a in zip(plain, played):
        m = p.mobject if a is not p else None
        if m is None or not isinstance(a, LaggedStart):
            continue
        at = [next((i for i, x in enumerate(scene.mobjects) if x is c), None) for c in m.submobjects]
        if None in at:
            continue
        rest = [x for i, x in enumerate(scene.mobjects) if i not in at]
        first = min(at)
        rest.insert(first - sum(i < first for i in at), m)
        scene.mobjects = rest
    enliven(scene, plain)


def enliven(scene, played):
    """Pictures that came on just now and move of themselves (the medal on a card) begin to."""
    from .alive import Life

    for a in played:
        m = a.mobject if type(a) is FadeIn else None
        for x in () if m is None else (m, *m.submobjects):
            if hasattr(x, "entrance"):
                Life(scene, x).start()

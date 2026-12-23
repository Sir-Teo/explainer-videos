"""A heading that is alone on the frame, with seconds of talk before anything joins it, is shown as what it is.

A beat often begins with its heading, or with the first line of a derivation, at the top of an empty frame, while the
narrator takes ten seconds to get to the first thing to draw.  :func:`show`, called by the camera director
(``explainer/director.py``) at the start of such a wait, brings the camera in on the words, so they stand large in the middle, with
the picture their own words name under them, or the chapter's (``explainer/chapter_art.py``), and is back at the wide frame, the
picture gone, when the wait is over: the scene's own drawing lands on time, in the place it was given.
"""

from __future__ import annotations

import inspect
import os
import re

import numpy as np
from manim import DOWN, FadeOut

LEAST = 4.5         # seconds of nothing new: shorter than this a heading is still being read
IN, OUT = 1.0, 0.8
CLOSER = 1.7        # as far in as it goes
LINES = 1.7         # taller words than this fill the frame well enough
PICTURE = 2.3       # how tall a picture is, in the wide frame's units
WIDE = 12.4         # what the words may fill of a frame 14.2 wide


def alone(scene) -> tuple | None:
    """The box of the words on screen if a line or two of words is all there is, else None."""
    from .director import _shown, box, is_tag, is_text, union

    said, frame, home = [], scene._frame(), scene._is_home()

    def walk(m) -> bool:
        """False as soon as something is there that is not words."""
        if getattr(m, "wide_shot", False):
            return False
        if is_text(m):
            b = box(m)
            leaves = m.family_members_with_points()
            if b and any(_shown(x) for x in leaves) and not (home and is_tag(b) and b[3] < 0):
                said.append(b)
            return True
        if type(m).__name__ == "ImageMobject":
            return False
        if len(getattr(m, "points", ())) and _shown(m) and type(m).__name__ != "ValueTracker":
            p = m.points
            if np.ptp(p[:, 0]) > 0.02 or np.ptp(p[:, 1]) > 0.02:
                return False
        return all(walk(s) for s in m.submobjects)

    if not all(walk(m) for m in scene.mobjects if m is not frame and (home or not getattr(m, "_tag_home", None))) or not said:
        return None
    b = union(said)
    return tuple(b) if b[3] - b[2] <= LINES else None


# headings whose words name no drawing and whose chapter's picture would pass judgement on them (a tick, a cross)
BY_HAND = {
    "Three ways to be convinced": "D.magnifier", "Proof by reduction": "links", "never point at something unwritten": "dominoes",
    "Wilkinson's polynomial": "wave", "Wilkinson's model of rounding": "ruler", "the residual is the backward error": "D.scales",
    "Derivable": "links", "Big steps for commands": "steps", "The while case": "repeat", "What the picture assumed": "eye",
    "nobody ever sees a true score": "eye", "The same selection mechanism": "sieve", "A year in the life of a cluster": "calendar",
    "Counting nines": "D.calculator",
}


def _said(scene) -> str:
    """The words of the heading, as its picture is looked up by."""
    from .director import is_text

    frame, out = scene._frame(), []

    def walk(m):
        if is_text(m):
            out.append(str(getattr(m, "tex_string", "") or getattr(m, "text", "")))
            return
        for s in m.submobjects:
            walk(s)

    for m in scene.mobjects:
        if m is not frame:
            walk(m)
    return " ".join(out)


def picture(scene):
    """The picture the heading's own words name, or else its chapter's; not the one the scene's last heading had, if there
    is another."""
    from . import chapter_art
    from .alive import still
    from .waiting import JUDGES

    film = next((p for p in type(scene).__module__.split(".") if re.fullmatch(r"(?:cs|stats|econ|psych)\d+", p)), None)
    if film is None or still(scene):
        return None
    had = scene.__dict__.setdefault("_headed", [])
    names = [*chapter_art.named(film, _said(scene)), chapter_art.own(film, inspect.getsourcefile(type(scene)))]
    # a cross, a tick or a stop sign under a heading says that it is wrong, or right; an explosion is for what fails
    fails = re.search(r"\b(?:fail\w*|crash\w*|stops?|explo\w+|incidents?)\b", _said(scene), re.I)
    names = [n for n in names if n not in JUDGES or (n == "explosion" and fails)]
    names = [n for words, n in BY_HAND.items() if words in _said(scene)] or names
    if not names:
        return None
    name = next((n for n in names if n not in had), names[0])
    had.append(name)
    try:
        m = chapter_art.draw(name, PICTURE)
    except (KeyError, TypeError, AttributeError):
        return None
    m.name = name
    return m


def show(scene, duration: float) -> float:
    """Fill ``duration`` seconds of a wait with the heading, large; returns the seconds used (0 if this is not such a wait)."""
    if duration < LEAST or not scene.DIRECT or scene._by_hand or scene._wide or scene._big or scene._saying is None:
        return 0.0
    if scene._frame() is None or os.environ.get("EXPLAINER_DIRECTOR", "1") == "0":
        return 0.0
    if os.environ.get("EXPLAINER_STILL") or any(m.get_family_updaters() for m in scene.mobjects):
        return 0.0
    b = alone(scene)
    if b is None:
        return 0.0
    from .director import FRAME_H, FRAME_W
    from .storyboard import Life, enter

    start = scene.renderer.time
    pic = picture(scene)
    x, w = (b[0] + b[1]) / 2, max(b[1] - b[0], 0.1)
    zoom = min(CLOSER, WIDE / w)
    y0 = b[2]
    if pic is not None:
        pic.next_to([x, b[2], 0], DOWN, buff=0.45)
        y0 = pic.get_bottom()[1]
        zoom = min(zoom, 0.82 * FRAME_H / (b[3] - y0))
    zoom = max(zoom, 1.0)
    middle = np.array([x, (b[3] + y0) / 2, 0.0])
    if pic is None and zoom < 1.15 and np.linalg.norm(middle) < 1.0:
        return 0.0
    came = [enter(scene, pic, IN)] if pic is not None else []
    play = super(type(scene)._director, scene).play
    shot = (float(middle[0]), float(middle[1]), FRAME_W / zoom)
    play(*scene._move(shot, IN), *came)
    life = None
    if pic is not None:
        scene.add(pic)
        life = Life(scene, pic)
        life.start()
    scene._note(shot)
    scene.shots[-1]["headline"] = getattr(pic, "name", "")
    scene._drop_frame()
    scene._moved_last = scene.renderer.time
    rest = duration - (scene.renderer.time - start) - OUT
    scene._hold(rest)
    if life is not None:
        life.stop()
    gone = [FadeOut(pic, run_time=0.45)] if pic is not None else []
    left = max(duration - (scene.renderer.time - start), 0.3)
    play(*scene._move(None, left), *gone)
    scene._drop_frame()
    scene._note(None)
    scene._moved_last = scene.renderer.time
    scene._opened = False       # what comes next is the beat's opening shot
    return duration

"""Pointing: while a line is spoken over a picture that is already complete, the name being said lights up on it.

A lecturer at a blackboard points.  Narration knows when each word is spoken, and a label knows what it says, so the
director (``explainer/director.py``) can do the same through every wait of a line without the scene asking for it:

* a **label** whose words are being spoken brightens and swells a little, as they are spoken;
* where nothing on screen is named for a while, a light runs along the **curve** last drawn;
* where there is no curve either, the camera **breathes**: in by three per cent and back out;
* where that would cut something off at the edge, a light runs round the **card** or shape last drawn, or the curve again.

Each is over before the next reveal and leaves everything exactly where it was.  A label is pointed at once in a line of
narration, not in the moment after it appeared (it has just been noticed), and never on a question still open, whose
answer it would give away.  ``POINT = False`` on a scene class turns it off, ``EXPLAINER_STILL=1`` everywhere.
"""

from __future__ import annotations

import re

import numpy as np
from manim import ManimColor, ShowPassingFlash, Transform, ValueTracker, VMobject, rate_functions

SWELL = 1.09
TAKES = 1.3         # seconds a label stays lit
APART = 2.4         # seconds between two
FRESH = 2.5         # a label is left alone this long after it appears
QUIET = 7.0         # seconds without any of this before a curve is traced
BREATH = 6.0        # seconds a breath of the camera takes
DEEP = 0.03
GOLD = "#FFE08A"

_SMALL = set("the a an of and to in is it its on for with by at as or that this be are was were from not no than then "
             "so if but how what why who when where which you we they he she i do does did has have had can will would "
             "there here one all more most very just".split())


def words_of(text: str) -> list[str]:
    """The words of ``text`` as they are compared: lower case, no punctuation, no plural s."""
    out = []
    for w in re.findall(r"\d[\d.,]*\d|\d|[^\W\d_]+", text.lower().replace("’", "'").replace("'s", "")):
        w = w.replace(",", "")
        out.append(w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w)
    return out


def telling(words) -> list[str]:
    """Those that can be recognised: not the small words, no single letters or digits."""
    return [w for w in words if w not in _SMALL and (len(w) > 2 or (w[0].isdigit() and len(w) > 1))]


def named(label: list[str], said: list[str]) -> int | None:
    """Where in ``said`` the words of a label are spoken, or None.  A short name must be said whole; of a sentence,
    three telling words in a row will do."""
    want = telling(label)
    if not want or (len(want) == 1 and len(want[0]) < 4 and not want[0][0].isdigit()):
        return None
    heard = [(k, w) for k, w in enumerate(said) if w not in _SMALL]
    n = len(want)
    need = n if n <= 3 else 3
    runs = [want] if n <= 3 else [want[i:i + 3] for i in range(n - 2)]
    for j in range(len(heard) - need + 1):
        for run in runs:
            if [w for _, w in heard[j:j + need]] == run:
                return heard[j][0]
    return None


def plain(text: str) -> str:
    """What a viewer reads in a line of TeX; formulas are left out, plain numbers kept."""
    text = re.sub(r"\\begin\{\w+\}(\{[^{}]*(\{[^{}]*\})*[^{}]*\})?|\\end\{\w+\}", " ", text)
    text = re.sub(r"\$([^$]*)\$", lambda m: m[1] if re.fullmatch(r"[\d.,\s\\%{}-]*", m[1]) else " ", text)
    text = re.sub(r"(\d)\{,\}(\d)", r"\1,\2", text)
    text = re.sub(r"\\(?:text\w\w|mathrm|emph)\{([^}]*)\}", r" \1 ", text)
    return re.sub(r"\\[a-zA-Z]+|\\.|[{}$~]", " ", text)


def labels(scene, is_text, box, view) -> list[tuple]:
    """``(mobject, its words)`` for the labels in the frame that may be pointed at."""
    out = []

    def walk(m):
        if getattr(m, "wide_shot", False) or getattr(m, "parked", None) or hasattr(m, "options") or m.updaters:
            return
        if is_text(m):
            said = getattr(m, "prose", None) or getattr(m, "tex_string", None) or getattr(m, "text", None)
            b = box(m)
            ink = next((g for g in m.family_members_with_points() if g.get_fill_opacity() > 0.45), None)
            if (isinstance(said, str) and b and ink is not None and b[0] > view[0] and b[1] < view[1]
                    and b[2] > view[2] and b[3] < view[3] and abs(b[2] + b[3]) / 2 < 3.3):
                w = words_of(plain(said))
                if 0 < len(w) <= 14:
                    out.append((m, w))
            return
        for s in m.submobjects:
            walk(s)

    for m in scene.mobjects:
        if m is not getattr(scene.camera, "frame", None):
            walk(m)
    return out


def plan(found, spoken, start, end, since, done) -> list[tuple]:
    """``[(when, mobject), ...]`` between ``start`` and ``end``: ``found`` are the labels, ``spoken`` the line as
    ``[(word, when), ...]``, ``since(m)`` when a label appeared, ``done`` the labels already pointed at."""
    said = [w for w, _ in spoken]
    hits = []
    first = next((k for k, (_, t) in enumerate(spoken) if t >= start), len(spoken))
    for m, label in found:
        if id(m) in done:
            continue
        k = named(label, said[first:])
        if k is not None:
            t = spoken[first + k][1] - 0.1
            if t >= since(m) + FRESH:
                hits.append((t, -len(telling(label)), len(hits), m))
    out, last = [], start - APART + 0.3
    for t, _, _, m in sorted(hits, key=lambda h: h[:3]):
        if t >= last + APART and t + TAKES + 0.2 <= end:
            out.append((t, m))
            last = t
    return out


def light(m):
    """A label lit for a moment: it ends as it began."""
    to = m.copy().scale(SWELL)
    for g in to.family_members_with_points():
        c = g.get_fill_color()
        pale = min(c.to_rgb()) > 0.75
        g.set_fill(ManimColor(GOLD) if pale else c.interpolate(ManimColor("#FFFFFF"), 0.45), opacity=1)
    return Transform(m, to, run_time=TAKES, rate_func=rate_functions.there_and_back_with_pause)


def curve(scene, done):
    """The curve last drawn that is still on screen: open, unfilled, long, and bent."""
    best = None
    for top in scene.mobjects:
        for m in top.get_family():
            if (not isinstance(m, VMobject) or isinstance(m, ValueTracker) or id(m) in done or m.get_num_curves() < 12
                    or m.get_fill_opacity() > 0.05 or m.get_stroke_opacity() < 0.5 or m.get_stroke_width() < 1.5):
                continue
            p = m.points
            if np.ptp(p[:, 0]) < 2.0 or np.linalg.norm(p[0] - p[-1]) < 0.3 or np.ptp(m.get_color().to_rgb()) < 0.12:
                continue
            best = m
    return best


def outline(scene, done):
    """The card, box or shape last drawn whose edge is drawn too: closed, seen, and large enough to be worth a look."""
    best = None
    for top in scene.mobjects:
        for m in top.get_family():
            if (not isinstance(m, VMobject) or isinstance(m, ValueTracker) or id(m) in done or not 4 <= m.get_num_curves() <= 64
                    or m.get_stroke_opacity() < 0.4 or m.get_stroke_width() < 1.0):
                continue
            p = m.points
            wide, high = np.ptp(p[:, 0]), np.ptp(p[:, 1])
            if np.linalg.norm(p[0] - p[-1]) < 0.05 and wide > 1.5 and high > 0.7 and wide < 12:
                best = m
    return best


def glint(m):
    """A light running along a curve."""
    pale = m.get_color().interpolate(ManimColor("#FFFFFF"), 0.75)
    ghost = VMobject().set_points(m.points.copy())
    ghost.set_stroke(pale, width=m.get_stroke_width() + 3.5, opacity=1).set_z_index(m.z_index)
    return ShowPassingFlash(ghost, time_width=0.22, run_time=2.4, rate_func=rate_functions.ease_in_out_sine)

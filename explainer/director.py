"""A camera director for narrated scenes: it films a finished layout the way an editor would, so a scene written as a
wide slide is watched as a sequence of shots.

    class StatsScene(Directed, VoiceoverScene, MovingCameraScene): ...       # every scene of a series, at once
    class Hook(DirectedScene): ...                                           # or a plain narrated scene

Nothing in a scene has to change.  While a line is being spoken the director looks at what each ``play`` brings on and
chooses the shot for it:

* **the first reveal of a beat is wide**: the viewer sees where everything will be;
* **then it goes in on what is being said**, up to :attr:`Directed.MAX_ZOOM`, which also makes the small labels
  legible on a phone.  A shot is only taken if it is *clean*: it holds the whole thing revealed, it never cuts
  through a line of text or the edge of a card, and it does not leave a picture to look at words.  If no clean closer shot exists the
  camera stays wide;
* **what is said must be readable**: if the words revealed are smaller than 28 as filmed, the camera may go in as far as
  :attr:`Directed.READ_ZOOM` for them; if no shot can enlarge them (a sentence as wide as the frame), they are said
  large in the empty part of the frame and go to their own place before the next reveal (``explainer/spotlight.py``);
  if the frame has no empty part, the picture dims for as long as a sentence takes to read (
  ``SPOTLIGHT = False`` on a class turns that off);
* **it does not fidget**: if what is revealed is already in the frame, or the next bookmark is about to land, the
  camera stays where it is;
* **the last seconds of a line show everything again**, framed to what is there: four lines of text in the middle of
  an empty frame fill the picture instead;
* **it points**: through a wait, the label whose words are being spoken lights up, a light runs along a curve nobody
  names, and the camera breathes when there is neither (``explainer/pointing.py``; ``POINT = False`` turns it off);
* **a heading is never left at the top of an empty frame**: with seconds to go before anything joins it, it stands large
  in the middle, over the picture its words name (``explainer/headline.py``);
* **a chart does not stand empty while its story is told**: until its first curve arrives, a picture of what is being
  said stands in it, as in the empty part of a page that holds one card or a line of words (``explainer/waiting.py``);
* **words can be read where they land**: dark ink on a pale shape, a halo on a label a line runs behind
  (``explainer/legible.py``);
* **sources and ``simulated`` tags travel with the camera** in their corner, at the size they were set, and a shot in
  which one would cover something is not taken.

It stays wide, on purpose, for a demonstration the viewer performs (``demo_stage``, ``game_stage``: anything with
``.wide_shot = True``), for animation driven by a ``ValueTracker`` (the director cannot see what will move), when a
tag comes on, outside narration, and while a scene is moving the camera itself.  A scene can
take over: ``with self.wide():`` holds the wide shot, ``self.shot(mob)`` goes in on something, and ``DIRECT = False``
on the class turns the director off.  ``EXPLAINER_DIRECTOR=0`` turns it off everywhere.

The camera moves during reveals and for about a second at the end of a line; between moves the frame is still, so a
directed film costs little more to render than the undirected one.
"""

from __future__ import annotations

import os
import re
import weakref
from contextlib import contextmanager

import numpy as np
from manim import (DOWN, UP, AnimationGroup, FadeIn, FadeOut, MovingCameraScene, Rectangle, RoundedRectangle, ValueTracker, VGroup,
                   VMobject, Wait, config, rate_functions)
from manim.animation.animation import prepare_animation

from explainer import headline, legible, pointing, spotlight, waiting
from explainer.entrances import regroup
from explainer.voiceover import VoiceoverScene

FRAME_W, FRAME_H = 128 / 9, 8.0
TEXT = {"SingleStringMathTex", "MathTex", "Tex", "Text", "MarkupText", "Paragraph", "DecimalNumber", "Integer"}
TAG_Y = 3.3           # a small thing whose centre is beyond this, top or bottom, is a tag: a source, "simulated"
TAG_H = 0.45
CARD = 1.0            # a rectangle of at least this area is a card or a panel: in the shot whole, or not in it
SOLID = 7.0           # a filled drawing up to this size is kept whole, or out of the shot
HALF = 2.4            # what running through such a drawing costs a shot: more than a closer lens or larger words are worth
JOIN = 0.06           # filled pieces nearer than this are one drawing: a head on its shoulders, the parts of a bar
SAFE = 0.2            # a line of text keeps this far from the edge of a shot (in wide-frame units), or stays out of it


# ---------------------------------------------------------------------------------------------- what is on screen
def is_text(m) -> bool:
    if any(c.__name__ in TEXT for c in type(m).__mro__):
        return True
    subs = getattr(m, "submobjects", None)      # a slice of a formula or label: a bare group of glyphs
    return bool(subs) and all(type(s).__name__ == "VMobjectFromSVGPath" for s in subs)


def _shown(m) -> bool:
    try:
        return m.get_fill_opacity() > 0.05 or (m.get_stroke_opacity() > 0.05 and m.get_stroke_width() > 0)
    except Exception:   # an image, a tracker: no fill to ask about
        return True


def box(m):
    """``(x0, x1, y0, y1)`` of a mobject, or None if it draws nothing."""
    pts = m.get_all_points() if hasattr(m, "get_all_points") else np.zeros((0, 3))
    if len(pts) == 0:
        return None
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    return float(lo[0]), float(hi[0]), float(lo[1]), float(hi[1])


def units(mobjects):
    """What a shot has to respect: ``(text boxes, mark boxes, card boxes)``.  A line of text is one unit; everything
    else is taken leaf by leaf; a card is a rectangle big enough to be a panel (it is a mark too)."""
    text, marks, cards = [], [], []

    def walk(m):
        if isinstance(m, ValueTracker):
            return
        if is_text(m):
            leaves = m.family_members_with_points()
            if leaves and _shown(leaves[0]):
                text.append(box(m))
            return
        if hasattr(m, "points") and len(m.points) and _shown(m):
            pts = m.points
            b = (pts[:, 0].min(), pts[:, 0].max(), pts[:, 1].min(), pts[:, 1].max())
            marks.append(b)
            if (b[1] - b[0]) * (b[3] - b[2]) > CARD and any(c.__name__ == "Rectangle" for c in type(m).__mro__):
                cards.append(b)
        for s in m.submobjects:
            walk(s)

    for m in mobjects:
        walk(m)
    return tuple(np.array([b for b in bs if b], float).reshape(-1, 4) for bs in (text, marks, cards))


def _outline(m) -> bool:
    """A shape drawn round or shaded: a ring, a node, a band.  Not a curve or an axis, which run on past a frame."""
    p = m.points
    if m.get_fill_opacity() > 0.1 and m.get_fill_opacity() * max(np.ptp(p[:, 0]), 1e-3) * np.ptp(p[:, 1]) > 0.02:
        return True
    return (m.get_stroke_opacity() > 0.3 and m.get_stroke_width() > 0.5 and np.allclose(p[0], p[-1], atol=1e-3)
            and min(np.ptp(p[:, 0]), np.ptp(p[:, 1])) > 0.2)


def solids(mobjects):
    """The boxes of what is drawn as one thing: a person, a bar, a pile of boxes, a ring, a shaded band.  Pieces that touch are
    one drawing.  A shot that runs through one of these looks like a mistake, where one that runs through an axis or a
    curve does not.  Things too big to keep whole at any zoom, and specks, are left out."""
    out = []

    def walk(m):
        if isinstance(m, ValueTracker) or is_text(m):
            return
        if isinstance(m, VMobject) and len(m.points) and (m.get_fill_opacity() > 0.5 or _outline(m)):
            pts = m.points
            b = [pts[:, 0].min(), pts[:, 0].max(), pts[:, 1].min(), pts[:, 1].max()]
            if b[1] - b[0] <= SOLID and b[3] - b[2] <= SOLID and max(b[1] - b[0], b[3] - b[2]) > 0.05:
                out.append(b)
        for s in m.submobjects:
            walk(s)

    for m in mobjects:
        walk(m)
    if not 0 < len(out) <= 400:         # a field of dots is a texture, not a set of things
        return np.zeros((0, 4))
    b = np.array(out, float)
    while True:                         # join what touches
        used, joined = np.zeros(len(b), bool), []
        for i in range(len(b)):
            if used[i]:
                continue
            near = _touch(b, b[i], JOIN) & ~used
            used |= near
            joined.append([b[near, 0].min(), b[near, 1].max(), b[near, 2].min(), b[near, 3].max()])
        if len(joined) == len(b):
            break
        b = np.array(joined, float)
    size = np.maximum(b[:, 1] - b[:, 0], b[:, 3] - b[:, 2])
    return b[(size > 0.2) & (size <= SOLID)]


def headed(table, head):
    """Say that ``head`` (its cells) are the column heads of ``table``: a shot of a cell keeps them in the picture, and
    a shot of anything else has the whole table in it or none of it.  Returns ``table``.  (A table of three columns or
    more is recognized without this: :func:`built_by_hand`.)"""
    for m in head:
        m._headed = weakref.ref(table)
    return table


def tables(mobjects):
    """``(box of the table, box of its column heads)`` for each headed table with its heads on screen."""
    found = {}
    for top in mobjects:
        for m in top.get_family():
            table = m._headed() if hasattr(m, "_headed") else None
            b = box(m) if table is not None else None
            if b:
                found.setdefault(id(table), (table, []))[1].append(b)
    return [(b, union(heads)) for table, heads in found.values() if (b := box(table))]


def built_by_hand(mobjects, known=()):
    """The same as :func:`tables` for a table nobody marked: a row of three or more words or signs with two or more
    rows close under it, at least three of whose items stand under one of them each.  A row of numbers heads nothing
    (it is the ticks of charts side by side).  ``known`` are the tables already found."""
    items = []

    def walk(m):
        if isinstance(m, ValueTracker) or hasattr(m, "_headed") or getattr(m, "x_range", None) is not None:
            return
        if is_text(m):
            leaves = m.family_members_with_points()
            if leaves and _shown(leaves[0]):
                said = str(getattr(m, "tex_string", None) or getattr(m, "text", None) or "")
                items.append((box(m), any(c.isalpha() for c in re.sub(r"\\[A-Za-z]+", "", said))))
            return
        for s in m.submobjects:
            walk(s)

    for m in mobjects:
        walk(m)
    items = [i for i in items if i[0][3] - i[0][2] < 0.9 and not any(_touch(np.array([w]), i[0], 0.0)[0] for w, _ in known)]
    items = sorted(items, key=lambda i: -(i[0][2] + i[0][3]))
    rows = []
    for b, word in items:
        if rows and abs((rows[-1][0][0][2] + rows[-1][0][0][3]) - (b[2] + b[3])) / 2 < 0.12:
            rows[-1].append((b, word))
        else:
            rows.append([(b, word)])
    found, k = [], 0
    while k < len(rows):
        head, under, n = rows[k], [], 0
        if len(head) >= 3 and sum(w for _, w in head) * 2 > len(head):
            foot = min(b[2] for b, _ in head)
            for row in rows[k + 1:]:
                top = max(b[3] for b, _ in row)
                met = {i for i, (h, _) in enumerate(head) for b, _ in row
                       if min(abs(h[0] + h[1] - b[0] - b[1]) / 2, abs(h[0] - b[0]), abs(h[1] - b[1])) < 0.15}
                if len(met) < 3 or foot - top > 0.8:
                    break
                under += [b for b, _ in row]
                foot = min(b[2] for b, _ in row)
                n += 1
            k += n
            if n >= 2:
                heads = union([b for b, _ in head])
                found.append((union([heads, *under]), heads))
        k += 1
    return found


def is_tag(b) -> bool:
    """A small thing along the foot of the wide frame or in one of its top corners (a heading is not one)."""
    y = (b[2] + b[3]) / 2
    return b[3] - b[2] < TAG_H and (y < -TAG_Y or (y > TAG_Y and abs(b[0] + b[1]) / 2 > 3.0))


def listing_size(m) -> float | None:
    """The type size of a program listing in ``m`` (lines of ``Text`` and at most their panel), or None: what a
    camera has to go in for although nobody could say it large."""
    lines, other = [], []

    def walk(x):
        if is_text(x):
            if box(x) and len(getattr(x, "text", "") or "") >= 12:
                lines.append(float(x.font_size))
            return
        if len(getattr(x, "points", ())) and _shown(x) and not any(c.__name__ == "Rectangle" for c in type(x).__mro__):
            other.append(x)
        for s in x.submobjects:
            walk(s)

    walk(m)
    return min(lines) if lines and not other else None


def union(boxes):
    b = np.array(boxes, float)
    return b[:, 0].min(), b[:, 1].max(), b[:, 2].min(), b[:, 3].max()


# --------------------------------------------------------------------------------------------------- choosing a shot
ZOOMS = (1.12, 1.18, 1.26, 1.34, 1.42, 1.5, 1.6, 1.75, 1.9, 2.1)


def _seen(boxes, x0, x1, y0, y1):
    """The share of each box that the frame shows."""
    w, h = boxes[:, 1] - boxes[:, 0], boxes[:, 3] - boxes[:, 2]
    ix = np.clip(np.minimum(boxes[:, 1], x1) - np.maximum(boxes[:, 0], x0), 0, None) / np.maximum(w, 1e-3)
    iy = np.clip(np.minimum(boxes[:, 3], y1) - np.maximum(boxes[:, 2], y0), 0, None) / np.maximum(h, 1e-3)
    ix = np.where(w < 1e-3, (boxes[:, 0] >= x0) & (boxes[:, 0] <= x1), ix)     # an upright line has no width
    iy = np.where(h < 1e-3, (boxes[:, 2] >= y0) & (boxes[:, 2] <= y1), iy)
    return np.clip(ix * iy, 0, 1)


def _touch(boxes, b, pad):
    return ((boxes[:, 1] > b[0] - pad) & (boxes[:, 0] < b[1] + pad)
            & (boxes[:, 3] > b[2] - pad) & (boxes[:, 2] < b[3] + pad))


def best_shot(target, text, marks, pins=(), wordy=False, max_zoom=1.6, margin=0.35, zooms=ZOOMS,
              cards=(), need=1.0, solid=()):
    """``(cx, cy, width)`` of the best clean shot of ``target`` (a box) given everything on screen, or None if the
    wide shot is better.  ``pins`` are the tags that travel with the camera (their boxes in the wide frame);
    ``wordy`` says the target is only words, so a picture is not left for it, unless they cannot be read from further
    off than a zoom of ``need``; ``solid`` are the drawings a shot should not run through.  Pure geometry: the same layout always
    gives the same shot."""
    tx0, tx1, ty0, ty1 = target
    tcx, tcy = (tx0 + tx1) / 2, (ty0 + ty1) / 2
    size = ((marks[:, 1] - marks[:, 0]) * (marks[:, 3] - marks[:, 2])) if len(marks) else np.zeros(0)
    # a thing that holds the target (its card, its panel) is not something else to look at
    if len(marks):
        holds = (marks[:, 0] <= tx0) & (marks[:, 1] >= tx1) & (marks[:, 2] <= ty0) & (marks[:, 3] >= ty1)
        size = np.where(holds, 0.0, size)
    # how much there is to look at: an empty axis is nothing, a chart or a drawing is
    there = min(1.0, float(size.sum()) / 6.0)
    total = max(float(size.sum()), 1e-6)
    holding = cards[:0]
    if len(cards):      # the panel the target sits in may run off the frame; another one may not
        around = _touch(cards, target, 0.0)
        holding = cards[around]
        cards = cards[~around | ((cards[:, 0] >= tx0 - 0.01) & (cards[:, 1] <= tx1 + 0.01)
                                 & (cards[:, 2] >= ty0 - 0.01) & (cards[:, 3] <= ty1 + 0.01))]
    if len(solid):
        solid = solid[~((solid[:, 0] <= tx0) & (solid[:, 1] >= tx1) & (solid[:, 2] <= ty0) & (solid[:, 3] >= ty1))]
    everything = np.concatenate([text, marks]) if len(marks) else text
    words = (text[:, 1] - text[:, 0]) * (text[:, 3] - text[:, 2]) if len(text) else np.zeros(0)
    best, value = None, 0.0
    for z in zooms:
        if z > max_zoom + 1e-6:
            continue
        w, h, k = FRAME_W / z, FRAME_H / z, 1 / z
        m = max(margin * k, SAFE * k)
        lox, hix = max(tx1 + m - w / 2, -(FRAME_W - w) / 2), min(tx0 - m + w / 2, (FRAME_W - w) / 2)
        loy, hiy = max(ty1 + m - h / 2, -(FRAME_H - h) / 2), min(ty0 - m + h / 2, (FRAME_H - h) / 2)
        if lox > hix + 1e-9 or loy > hiy + 1e-9:
            continue        # too big for this lens, or too near the edge of the picture
        for cx in np.unique(np.append(np.linspace(lox, hix, 9), np.clip(tcx, lox, hix))):
            for cy in np.unique(np.append(np.linspace(loy, hiy, 7), np.clip(tcy, loy, hiy))):
                r = np.array([cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2])
                if len(text):
                    s = SAFE * k        # in with room to spare, or out altogether
                    inside = ((text[:, 0] >= r[0] + s) & (text[:, 1] <= r[1] - s)
                              & (text[:, 2] >= r[2] + s) & (text[:, 3] <= r[3] - s))
                    outside = (text[:, 1] <= r[0]) | (text[:, 0] >= r[1]) | (text[:, 3] <= r[2]) | (text[:, 2] >= r[3])
                    if not np.all(inside | outside):
                        continue
                if len(cards):
                    e = 1e-3
                    whole = ((cards[:, 0] >= r[0] - e) & (cards[:, 1] <= r[1] + e)
                             & (cards[:, 2] >= r[2] - e) & (cards[:, 3] <= r[3] + e))
                    off = ((cards[:, 1] <= r[0]) | (cards[:, 0] >= r[1]) | (cards[:, 3] <= r[2])
                           | (cards[:, 2] >= r[3]))
                    if not np.all(whole | off):
                        continue
                if len(holding):        # a panel just cut at one side looks like a mistake, a close-up in it does not
                    w_, h_ = holding[:, 1] - holding[:, 0], holding[:, 3] - holding[:, 2]
                    a = (np.minimum(holding[:, 1], r[1]) - np.maximum(holding[:, 0], r[0])) / w_
                    b = (np.minimum(holding[:, 3], r[3]) - np.maximum(holding[:, 2], r[2])) / h_
                    if np.any((np.minimum(a, b) < 0.999) & (np.minimum(a, b) > 0.8)):
                        continue
                    lop = (((holding[:, 0] >= r[0]) != (holding[:, 1] <= r[1])) & (a > 0.5)
                           | ((holding[:, 2] >= r[2]) != (holding[:, 3] <= r[3])) & (b > 0.5))
                    if np.any(lop):     # nor may a shot slide along it until one side shows and the other is lost
                        continue
                if any(len(everything) and np.any(_touch(everything, (cx + p[0] * k, cx + p[1] * k, cy + p[2] * k,
                                                                      cy + p[3] * k), 0.06 * k)) for p in pins):
                    continue
                cut = out = 0.0
                if len(marks):
                    seen = _seen(marks, *r)
                    cut = float((np.where((seen > 0.02) & (seen < 0.98), 1 - seen, 0) * size).sum()) / total
                    out = float((np.where(seen <= 0.02, 1.0, 0) * size).sum()) / total
                off = abs(cx - tcx) / w + abs(cy - tcy) / h
                left = float(words[outside].sum()) / max(float(words.sum()), 1e-6) if len(text) else 0.0
                v = (2.0 * (z - 1) - there * ((3.0 if wordy else 2.0) * cut + (2.0 if wordy else 0.5) * out)
                     - 1.1 * off - 0.35 * left)
                if need > 1.0 and z >= need - 1e-6:
                    v += 1.2
                if len(solid):          # half a person, or a bar that seems to go on for ever
                    e = 1e-3
                    s = 0.5 * SAFE * k      # nor pressed against the edge of the frame
                    whole = ((solid[:, 0] >= r[0] + s) & (solid[:, 1] <= r[1] - s)
                             & (solid[:, 2] >= r[2] + s) & (solid[:, 3] <= r[3] - s))
                    if not np.all(whole | ~_touch(solid, r, -e)):
                        v -= HALF
                if v > value + 1e-9:
                    best, value = (float(cx), float(cy), float(w)), v
    return best


# ---------------------------------------------------------------------------------------------------- the director
class Directed:
    """Mix in before ``VoiceoverScene``; the scene needs a ``MovingCamera``."""

    DIRECT = True
    MAX_ZOOM = 1.6
    READ_ZOOM = 2.1     # as close as it goes for words that are too small to read otherwise
    SPOTLIGHT = True
    POINT = True
    FILE = 0.55         # seconds a line said large takes to go to its place
    READING = 16.0      # characters a second, for a sentence said over a dimmed picture
    OVER_LEAST = 36     # characters: a shorter line is never worth dimming a picture for
    VEIL = 0.62         # how far it is dimmed
    OVER_REST = 6.0     # seconds a picture stays before it can be dimmed again
    MOVE = 1.2          # seconds a camera move takes
    MIN_SHOT = 2.4      # a shot is held at least this long before the camera goes in on something else
    LAST_LOOK = 3.6     # with this much of a line left after the last reveal, pull back to the whole picture
    PACE, PACE_SHARE, PACE_EXTRA = 2.0, 0.4, 2.0    # a drawn reveal may run longer, never past the next bookmark
    QUICK = frozenset({"FadeIn", "FadeOut", "Flash", "Indicate", "Circumscribe", "Wiggle", "Wait", "FocusOn",
                       "ApplyWave", "Blink"})

    def setup(self):
        super().setup()
        self._vo = None             # the line being spoken
        self._opened = False        # the beat has had its wide shot
        self._wide = 0              # nested ``with self.wide()``
        self._moved_at = -1e9       # when the camera last moved
        self._by_hand = False       # the scene is moving the camera itself
        self._big_until = None      # when what was said over a dimmed picture has been read
        self._over_next = 0.0       # no sooner than this again
        self._big = None            # (words said large, what they stand for, what made way for them)
        self._saying = None           # the line being spoken, its last wait included (``_vo`` is None by then)
        self._pointing = False      # one of the director's own small movements is being played
        self._moved_last = 0.0      # when anything last moved
        self._read_by = 0.0         # when the last sentence brought on can have been read
        self._met: dict = {}        # labels on screen: when each was first there
        self._lit: dict = {}        # what has been pointed at in this line
        self.shots: list[dict] = []  # what the director did, for the audit and the tests

    # ------------------------------------------------------------------------------------------ for a scene to use
    @contextmanager
    def wide(self):
        """Hold the wide shot for a while: ``with self.wide(): ...``."""
        self._wide += 1
        try:
            yield
        finally:
            self._wide -= 1

    def shot(self, *mobs, run_time: float | None = None):
        """Go in on ``mobs`` now, as close as a clean shot allows."""
        s = self._shot_for([box(m) for m in mobs if box(m)], all(is_text(m) for m in mobs))
        if s and self._frame() is not None:
            self._go(s, run_time or self.MOVE)

    def phrase(self, new, at=DOWN * 3.0):
        """The animations that put one short phrase on screen, large, in place of the last one.  A few words name what
        the picture shows; the narrator says the rest."""
        new.move_to(at)
        old, self._phrase = getattr(self, "_phrase", None), new
        if old is None or old not in self.mobjects:
            return [FadeIn(new)]
        return [AnimationGroup(FadeOut(old, run_time=0.3), FadeIn(new, run_time=0.7), lag_ratio=1.0)]   # never both

    # --------------------------------------------------------------------------------------------------- the frame
    def _frame(self):
        return getattr(self.camera, "frame", None)

    def _directing(self) -> bool:
        return (self.DIRECT and self._vo is not None and not self._wide and not self._by_hand
                and self._frame() is not None and os.environ.get("EXPLAINER_DIRECTOR", "1") != "0")

    def _is_home(self) -> bool:
        f = self._frame()
        return f is None or (abs(f.width - FRAME_W) < 1e-3 and float(np.linalg.norm(f.get_center())) < 1e-3)

    def _pins(self):
        """The tags on screen, each with where it sits in the wide frame."""
        out = []
        for m in self.mobjects:
            if m is self._frame():
                continue
            if self._is_home():
                b = box(m)
                tag = b is not None and is_tag(b) and not m.get_family_updaters()
                m._tag_home = (m.get_center().copy(), m.width, b) if tag else None
            home = getattr(m, "_tag_home", None)
            if home is not None:
                out.append((m, home))
        return out

    def _move(self, shot, run_time, tags=True):
        """The animations that take the camera to ``shot`` (None for the wide shot), its tags with it."""
        cx, cy, w = shot or (0.0, 0.0, FRAME_W)
        kw = dict(run_time=run_time, rate_func=rate_functions.ease_in_out_sine)
        out = []
        for m, (at, width, _) in (self._pins() if tags else ()):
            k = w / FRAME_W
            out.append(m.animate(**kw).set(width=width * k).move_to(np.array([cx, cy, 0.0]) + k * at))
        return out + [self._frame().animate(**kw).set(width=w).move_to(np.array([cx, cy, 0.0]))]

    def _widening(self, anims, kw) -> list:
        """The camera's way home when ``with self.wide()`` finds it still in on the beat before (a checkpoint, say)."""
        if (not self._wide or self._by_hand or not self.DIRECT or self._is_home()
                or os.environ.get("EXPLAINER_DIRECTOR", "1") == "0"):
            return []
        t = kw.get("run_time") or max(getattr(a, "run_time", self.MOVE) for a in anims)
        return [prepare_animation(a) for a in self._move(None, t)]

    def _drop_frame(self):
        f = self._frame()
        if f is not None and f in self.mobjects:
            self.mobjects.remove(f)

    def _go(self, shot, run_time):
        super().play(*self._move(shot, run_time))
        self._drop_frame()
        self._note(shot)

    def _note(self, shot):
        self._moved_at = self.renderer.time
        self.shots.append({"time": round(self.renderer.time, 2), "zoom": round(FRAME_W / shot[2], 2) if shot else 1.0})

    # -------------------------------------------------------------------------------------------- reading a reveal
    def _targets(self, anims):
        """The boxes of what ``anims`` bring on or change, or None if only a wide shot will do."""
        out = []
        frame = self._frame()

        def read(a):
            m = getattr(a, "mobject", None)
            if isinstance(a, FadeOut) or m is None or m is frame:
                return True
            if isinstance(a, AnimationGroup):
                return all([read(x) for x in a.animations])
            if any(isinstance(x, ValueTracker) for x in m.get_family()):
                return False
            if any(getattr(x, "wide_shot", False) for x in m.get_family()):
                return False
            for x in (m, getattr(a, "target_mobject", None), getattr(m, "target", None)):
                b = box(x) if x is not None and hasattr(x, "get_all_points") else None
                if b:
                    if is_tag(b):
                        return False
                    out.append(b)
            return True

        return out if all([read(a) for a in anims]) else None

    def _coming(self, anims):
        """What ``anims`` bring on.  (manim leaves introducers out of an ``AnimationGroup``'s own mobject.)"""
        for a in anims:
            if isinstance(a, AnimationGroup):
                yield from self._coming(a.animations)
            elif a.mobject is not None and not isinstance(a, FadeOut):
                yield a.mobject

    def _becoming(self, anims):
        """What ``anims`` turn things into: a sentence that grows into a longer one is framed as the longer one."""
        for a in anims:
            if isinstance(a, AnimationGroup):
                yield from self._becoming(a.animations)
            elif isinstance(getattr(a, "target_mobject", None), VMobject):
                yield a.target_mobject

    def _moving(self, anims):
        """Everything ``anims`` act on, what they take away included."""
        for a in anims:
            if isinstance(a, AnimationGroup):
                yield from self._moving(a.animations)
            elif a.mobject is not None:
                yield a.mobject

    def _shot_for(self, boxes, wordy=False, coming=(), need=1.0):
        if not boxes:
            return None
        pins = self._pins()
        tags = {id(m) for m, _ in pins}
        on = [m for m in self.mobjects if m is not self._frame() and id(m) not in tags] + list(coming)
        if any(getattr(x, "wide_shot", False) for m in on for x in m.get_family()):
            return None
        text, marks, cards = units(on)
        if wordy:       # a chart is lines without area: for words, it counts as the whole picture it is
            whole = [box(m) for m in on if not is_text(m) and spotlight.read(m, box, is_text) is None]
            whole = [b for b in whole if b and (b[1] - b[0]) * (b[3] - b[2]) > 2.0]
            if whole:
                marks = np.concatenate([marks, np.array(whole, float)])
        known = tables(on)
        for whole, heads in [*known, *built_by_hand(on, known)]:     # a number is nothing without the head of its column
            if np.any(_touch(np.array(boxes, float), whole, 0.0)):
                boxes = [*boxes, heads]
            cards = np.concatenate([cards, np.array([whole], float)])
        closest = max(self.MAX_ZOOM, min(self.READ_ZOOM, need * 1.12))
        return best_shot(union(boxes), text, marks, [p[2] for _, p in pins], wordy, closest, cards=cards, need=need,
                         solid=solids(on))

    def _whole(self, coming=()):
        """The shot that holds everything on screen: the wide frame, or closer if there is little on it."""
        pins = {id(m) for m, _ in self._pins()}
        on = [m for m in self.mobjects if m is not self._frame() and id(m) not in pins] + list(coming)
        boxes = [b for b in map(box, on) if b]
        return self._shot_for(boxes, coming=coming) if boxes else None

    def _in_frame(self, boxes, margin=0.15) -> bool:
        f = self._frame()
        x0, x1, y0, y1 = union(boxes)
        if not self._is_home():     # a tag travelling in the corner must not be under it
            tags = [box(m) for m, _ in self._pins()]
            if any(b and np.any(_touch(np.array(boxes, float).reshape(-1, 4), b, 0.04)) for b in tags):
                return False
        return (x0 - margin >= f.get_left()[0] and x1 + margin <= f.get_right()[0]
                and y0 - margin >= f.get_bottom()[1] and y1 + margin <= f.get_top()[1])

    def _gap(self) -> float:
        """Seconds of narration until the next bookmark, or until the line ends."""
        el = self._vo.elapsed()
        now = el + 0.05 + 1.0 / self.renderer.camera.frame_rate     # a wait ends up to a frame before its bookmark
        ahead = [t for t in (self._vo.mark_time(m) for m in self._vo.marks) if t > now]
        return max(0.0, (min(ahead) if ahead else self._vo.duration) - el)

    # ------------------------------------------------------------------------------------------- the scene's verbs
    @contextmanager
    def voiceover(self, *a, **k):
        with super().voiceover(*a, **k) as tr:
            before, self._vo = self._vo, tr
            self._saying, self._lit = tr, {}
            try:
                yield tr
                left = tr.duration - tr.elapsed()
                if self._big and left >= self.LAST_LOOK:
                    hold = min(0.6 * left, left - 2.0)
                    if self._big_until is not None:
                        hold = max(0.1, min(hold, self._big_until - self.renderer.time))
                    self._hold(hold)
                    self._file()
                    left = tr.duration - tr.elapsed()
                if self._directing() and not self._is_home() and left >= self.LAST_LOOK:
                    whole = self._whole()
                    if self._far(whole):
                        self._pass(min(0.45 * left, 7.0))
                        self._go(whole, self.MOVE + 0.2)
            finally:
                self._vo = before
        self._saying = before

    def _entrance(self, anim):
        """A hook for a series' livelier entrances."""
        return anim

    def play(self, *anims, **kw):
        if self._pointing:
            return super().play(*anims, **kw)
        try:
            return self._film(*anims, **kw)
        finally:
            if not all(isinstance(a, Wait) for a in anims):
                self._moved_last = self.renderer.time
                self._read_by = max(self._read_by, self._moved_last + self._reading(anims))

    def _dark(self) -> bool:
        """Whether nothing at all is on screen."""
        frame = self._frame()
        return not any(len(x.points) and not isinstance(x, ValueTracker)
                       for m in self.mobjects if m is not frame for x in m.get_family())

    def _reading(self, anims) -> float:
        """How long the longest sentence these bring on needs before it may go again."""
        said = [str(getattr(x, "tex_string", "") or getattr(x, "text", ""))
                for m in self._coming([a for a in anims if hasattr(a, "mobject")]) if isinstance(m, VMobject)
                for x in m.get_family() if is_text(x)]
        n = max((len(w.split()) for w in said), default=0)
        return min(2.0, 0.5 + 0.15 * n) if n >= 5 else 0.0

    def _film(self, *anims, **kw):
        frame = self._frame()
        try:
            anims = tuple(prepare_animation(a) for a in anims)
        except Exception:       # let manim report what is wrong with it
            return super().play(*anims, **kw)
        if frame is not None and any(getattr(a, "mobject", None) is frame for a in anims):
            super().play(*anims, **kw)      # the scene's own camera work: stand back until it brings it home
            self._by_hand = not self._is_home()
            return None
        if not anims or all(isinstance(a, Wait) for a in anims):
            return super().play(*anims, **kw)
        if (going := waiting.leaves(self, anims)) is not None:      # the chart it stood in is being drawn in
            for k in [k for k in kw if not k.startswith("subcaption")]:
                v = kw.pop(k)
                for a in anims:
                    setattr(a, k, v)
            anims += (prepare_animation(going),)
        self._file(instead=anims)
        if self._frame() is not None and self.DIRECT and os.environ.get("EXPLAINER_DIRECTOR", "1") != "0":
            legible.tidy(self, [m for m in self._coming(anims) if isinstance(m, VMobject)], is_text, box,
                         moving=[m for m in self._moving(anims) if isinstance(m, VMobject)])
        plain, anims = anims, tuple(self._entrance(a) for a in anims)
        lively = anims
        if not self._directing():
            back = self._widening(anims, kw)
            super().play(*anims, *back, **kw)
            regroup(self, plain, lively)
            if back:
                self._drop_frame()
                self._note(None)
            return None

        for k in [k for k in kw if not k.startswith("subcaption")]:     # as manim applies them, but before the
            v = kw.pop(k)                                               # camera's own move joins the others
            for a in anims:
                setattr(a, k, v)
        gap = self._gap()
        small = self._small(plain)
        self._pace(anims, gap)
        opening = not self._opened
        shot, move = self._decide(anims, gap)
        large = self._say_large(small, shot, move, gap, anims)
        if large is None and not opening:       # no clean shot, no room: go in for the words even if it cuts a picture
            need = self._need(list(self._coming(anims)))
            if need > 1.0:
                shot, move = self._decide(anims, gap, need)
            if self._say_over(small, shot, move, gap, plain, kw):
                return None
        if large is not None:
            big, homes, gone, rest = large
            rest = [*rest, *[FadeOut(m, run_time=0.4) for m in gone]]
            t = max([a.run_time for a in rest] + [0.8])
            back = [] if self._is_home() else [prepare_animation(a) for a in self._move(None, max(t, self.MOVE))]
            super().play(FadeIn(big, shift=0.12 * UP, run_time=min(t, 0.9)), *rest, *back, **kw)
            regroup(self, plain, lively)
            if back:
                self._drop_frame()
                self._note(None)
            self._big = (big, homes, gone)
            self.shots.append({"time": round(self.renderer.time, 2), "large": round(big.words[0].font_size)})
            return None
        if move:
            going = {id(x) for a in anims if a.mobject is not None for x in a.mobject.get_family()}
            going |= {id(x) for m in self._coming(anims) for x in m.get_family()}
            t = max(self.MOVE, min(1.8, max(a.run_time for a in anims)))
            anims += tuple(a for a in map(prepare_animation, self._move(shot, t)) if id(a.mobject) not in going)
        super().play(*anims, **kw)
        regroup(self, plain, lively)
        if move:
            self._drop_frame()
            self._note(shot)
        return None

    # --------------------------------------------------------------------------------- said large, then put away
    def _small(self, anims):
        """The reveals among ``anims`` that are words: ``[(index, mobject, what it says), ...]``."""
        out = []
        for i, a in enumerate(anims):
            if type(a) is FadeIn and a.mobject is not None:
                items = spotlight.read(a.mobject, box, is_text)
                if items and not is_tag(box(a.mobject)):
                    out.append((i, a.mobject, items))
        return out

    def _need(self, coming) -> float:
        """The zoom at which the sentences in ``coming`` can be read."""
        sizes = []
        for m in coming:
            items = spotlight.read(m, box, is_text)
            if items and spotlight.says_something(items):
                sizes.append(spotlight.size(items))
            elif items is None and (fs := listing_size(m)):
                sizes.append(fs)
        return max(1.0, spotlight.READ / min(sizes)) if sizes else 1.0

    def _say_large(self, small, shot, move, gap, anims):
        """``(the words set large, what they stand for, the other animations)``, or None if they can be read as they
        are, there is no room, or no time to read them."""
        if not self.SPOTLIGHT or not small or gap < 3.0:
            return None
        alone = [x for x in small if spotlight.says_something(x[2])]
        small = alone or small      # a sentence is said large; a short name that comes with it is put in its place
        items = [t for _, _, ts in sorted(small, key=lambda x: (-round(box(x[1])[3], 1), box(x[1])[0])) for t in ts]
        if not spotlight.says_something(items):
            return None
        zoom = FRAME_W / (shot[2] if move and shot else FRAME_W if move else self._frame().width)
        if spotlight.size(items) * zoom >= spotlight.READ - 0.5:
            return None
        mine = {id(m) for _, m, _ in small}
        rest = [a for i, a in enumerate(anims) if i not in {i for i, _, _ in small}]
        leaving = {id(x) for a in anims if isinstance(a, FadeOut) and a.mobject is not None
                   for x in a.mobject.get_family()}     # what the scene takes away is not there to come back
        there = [m for m in self.mobjects if m is not self._frame() and id(m) not in leaving] + [m for m in self._coming(rest) if id(m) not in mine]
        if any(getattr(x, "wide_shot", False) for m in there for x in m.get_family()):
            return None
        blocks, said = [], []
        for m in there:         # a picture is taken whole, the empty middle of a chart included
            home = getattr(m, "_tag_home", None)
            b = home[2] if home is not None and not self._is_home() else box(m)
            if b is None:
                continue
            if home is None and b[3] < 3.0 and m in self.mobjects and spotlight.read(m, box, is_text):
                said.append((m, b))     # words the viewer has had
            elif (b[1] - b[0]) * (b[3] - b[2]) > 0.55 * FRAME_W * FRAME_H:
                text, marks, _ = units([m])
                blocks += [*map(tuple, text), *map(tuple, marks)]
            else:
                blocks.append(b)
        said, held = spotlight.loose(said, blocks)      # the steps of a drawing stay with its arrows
        blocks += held
        b = union([box(m) for _, m, _ in small])
        homes = [m for _, m, _ in small]
        if any(spotlight.points_at(m, box, is_text) for m in homes):    # its dot belongs on the chart, now: the
            blocks += [box(m) for m in homes]                           # large words are a second copy
            rest, homes = [a for a in anims], []
        near = ((b[0] + b[1]) / 2, (b[2] + b[3]) / 2)
        found, gone = spotlight.place(items, blocks + [x for _, x in said], near), []
        if found is None and said and not any(self._is_card(m) for m, _ in said):
            # the frame is full of lines already said: they make way, and come back.  Cards stay: they are the picture
            found = spotlight.place(items, blocks, near)
            if found:
                gone = [m for m, _ in said]
                gone += [m for m in self.mobjects if m not in gone and any(self._boxes(m, x) for _, x in said)]
        if found is None:
            return None
        from explainer.analysis import wrapped_label
        big = spotlight.set_large(items, *found, wrapped_label)
        if big is None:
            return None
        if homes:       # a frame drawn round the words waits with them: an empty box says nothing
            around = [b, *map(box, homes)]
            frames = [a for a in rest if any(self._is_frame_of(a, x) for x in around)]
            rest = [a for a in rest if a not in frames]
            homes += [a.mobject for a in frames]
        return big, homes, gone, rest

    @staticmethod
    def _is_card(m) -> bool:
        """Whether ``m`` is words in a frame of their own."""
        b = box(m)
        return any(isinstance(x, Rectangle) and c is not None and c[1] - c[0] >= 0.9 * (b[1] - b[0]) and c[3] - c[2] >= 0.9 * (b[3] - b[2])
                   for x in m.get_family() for c in [box(x)])

    @staticmethod
    def _is_frame_of(anim, b) -> bool:
        """Whether ``anim`` draws nothing but a box close round ``b``."""
        m = anim.mobject
        return type(anim).__name__ in ("Create", "FadeIn", "DrawBorderThenFill") and Directed._boxes(m, b)

    @staticmethod
    def _boxes(m, b) -> bool:
        """Whether ``m`` is nothing but a box close round ``b``."""
        if m is None or m.submobjects or is_text(m):
            return False
        c = box(m)
        return b is not None and c is not None and (
            all(-0.02 <= d <= 0.6 for d in (b[0] - c[0], c[1] - b[1], b[2] - c[2], c[3] - b[3]))
            or (all(-0.02 <= d <= 5.0 for d in (b[0] - c[0], c[1] - b[1]))          # the row of a table
                and all(-0.02 <= d <= 0.15 for d in (b[2] - c[2], c[3] - b[3]))))

    def _say_over(self, small, shot, move, gap, plain, kw) -> bool:
        """The last resort: a whole sentence that no shot can enlarge, on a frame with no room.  The picture dims for
        as long as the sentence takes to read, and comes back with the sentence in its place."""
        now = self.renderer.time
        small = [x for x in small if spotlight.says_something(x[2])]
        items = [t for _, _, ts in small for t in ts]
        length = sum(len(spotlight._plain(t[0])) for t in items)
        if not self.SPOTLIGHT or length < self.OVER_LEAST or now < self._over_next:
            return False
        read = 1.0 + length / self.READING
        if gap < min(read, 4.0) + self.FILE + 0.6:
            return False
        zoom = FRAME_W / (shot[2] if move and shot else FRAME_W if move else self._frame().width)
        if spotlight.size(items) * zoom >= 0.85 * spotlight.READ:
            return False
        mine = {i for i, _, _ in small}
        rest = [a for i, a in enumerate(plain) if i not in mine]
        if any(type(a).__name__ not in ("Indicate", "FadeOut", "Flash", "Circumscribe") for a in rest):
            return False            # something is being drawn: it is to be seen
        from explainer.analysis import wrapped_label
        found = spotlight.place(items, [], (0.0, 0.0))
        words = found and spotlight.set_large(items, *found, wrapped_label)
        if words is None:
            return False
        veil = VGroup(Rectangle(width=FRAME_W + 1, height=FRAME_H + 1, stroke_width=0, fill_color=config.background_color,
                                fill_opacity=self.VEIL),        # the picture stays to be seen; behind the words it is dark
                      RoundedRectangle(corner_radius=0.2, width=words.width + 0.7, height=words.height + 0.6, stroke_width=0,
                                       fill_color=config.background_color, fill_opacity=0.9).move_to(words))
        big = VGroup(veil, *words).set_z_index(90)
        words.words.set_z_index(91)
        big.words, big.veil = words.words, veil
        back = [] if self._is_home() else [prepare_animation(a) for a in self._move(None, self.MOVE)]
        rest = [a for a in rest if isinstance(a, FadeOut)]
        super().play(FadeIn(big, run_time=0.7), *rest, *back, **kw)
        if back:
            self._drop_frame()
            self._note(None)
        self._big = (big, [m for _, m, _ in small], [])
        self._big_until = self.renderer.time + read
        self._over_next = self.renderer.time + read + self.OVER_REST
        self.shots.append({"time": round(self.renderer.time, 2), "large": round(big.words[0].font_size), "over": True})
        return True

    def _file(self, instead=()):
        """Put what was said large in its own place, at its own size."""
        if not self._big:
            return
        (big, homes, gone), self._big, self._big_until = self._big, None, None
        if big not in self.mobjects:                # the scene has been cleared
            return
        leaving = {id(x) for a in instead if isinstance(a, FadeOut) and a.mobject is not None
                   for x in a.mobject.get_family()}
        if id(big) in leaving:                      # everything goes, the large words with it
            return
        if not homes:
            super().play(FadeOut(big), *[FadeIn(m) for m in gone if id(m) not in leaving], run_time=self.FILE)
            return
        b = union([box(m) for m in homes])
        if hasattr(big, "veil"):
            homes = [m for m in homes if id(m) not in leaving]
            super().play(FadeOut(big), *map(FadeIn, homes), run_time=self.FILE)
            return
        at = np.array([(b[0] + b[1]) / 2, (b[2] + b[3]) / 2, 0.0])
        away = FadeOut(big, target_position=at, scale=min(1.0, (b[1] - b[0]) / max(big.width, 0.1)))
        super().play(away, *[FadeIn(m) for m in gone + homes if id(m) not in leaving], run_time=self.FILE)

    def wait(self, duration=1.0, *a, **k):
        """Before the next bookmark lands, what was said large is already in its place."""
        if not a and not k:
            duration -= waiting.show(self, duration)
            if waiting.alone(self) and duration > waiting.OUT + 0.5:        # it stands there for this wait only
                self._rest(duration - waiting.OUT)
                return waiting.gone(self)
        return self._rest(duration, *a, **k)

    def _rest(self, duration, *a, **k):
        if self._big and duration > self.FILE + 0.6 and not a and not k and self._vo is not None:
            read = duration if self._big_until is None else self._big_until - self.renderer.time
            first = max(0.1, min(duration - self.FILE, read))
            self._hold(first)
            self._file()
            if duration - first - self.FILE > 1.0 / self.renderer.camera.frame_rate:
                super().wait(duration - first - self.FILE)
            return None
        if a or k:
            return super().wait(duration, *a, **k)
        duration -= headline.show(self, duration)
        return self._pass(duration) if duration > 1.0 / self.renderer.camera.frame_rate else None

    def _hold(self, duration):
        """A long look at words said large: the camera breathes, so the picture is never a photograph."""
        end = self.renderer.time + duration
        while end - self.renderer.time > pointing.QUIET + 3.0 and self.POINT and not os.environ.get("EXPLAINER_STILL"):
            super().wait(0.7 * pointing.QUIET)
            room = end - self.renderer.time - 0.3
            anim = self._murmur(room, trace=False)
            if anim is None:        # the camera has to stay: the picture beside the words stirs, or the words do
                big = self._big[0] if self._big else None
                anim = self._edge(room) if not hasattr(big, "veil") else None
                if anim is None and big in self.mobjects:
                    anim = big.animate(run_time=min(room, pointing.BREATH), rate_func=rate_functions.there_and_back).scale(1.025)
            if anim is None:
                break
            super().play(anim)
            self._drop_frame()
            if getattr(anim, "home", False):
                self._note(None)
            self._moved_last = self.renderer.time
        if end - self.renderer.time > 1.0 / self.renderer.camera.frame_rate:
            super().wait(end - self.renderer.time)

    def _pass(self, duration):
        """A wait, spent pointing at what is being said (``explainer/pointing.py``)."""
        end = self.renderer.time + duration
        for at, movement in self._to_point(end) if duration >= pointing.TAKES + 0.5 else ():
            anim = movement()
            if anim is None:
                continue
            ahead = at - self.renderer.time
            if ahead > 1.0 / self.renderer.camera.frame_rate:
                super().wait(ahead)
            self._pointing = True
            try:
                self.play(anim)
            finally:
                self._pointing = False
                self._moved_last = self.renderer.time
                self._drop_frame()
                if getattr(anim, "home", False):
                    self._note(None)
        left = end - self.renderer.time
        if left > 1.0 / self.renderer.camera.frame_rate or left == duration:
            super().wait(left)

    def _to_point(self, end) -> list:
        """``[(when, a function that gives the animation), ...]`` until ``end``."""
        tr, frame = self._saying, self._frame()
        if (tr is None or frame is None or self._big or not self.POINT or not self.DIRECT
                or os.environ.get("EXPLAINER_DIRECTOR", "1") == "0" or os.environ.get("EXPLAINER_STILL")):
            return []
        now, view = self.renderer.time, (frame.get_left()[0], frame.get_right()[0], frame.get_bottom()[1], frame.get_top()[1])
        found = pointing.labels(self, is_text, box, view)
        for m, _ in found:
            self._met.setdefault(id(m), (m, now))
        spoken = [(w, tr.start + x.start) for x in tr.utt.words for w in pointing.words_of(x.text)]
        hits = pointing.plan(found, spoken, now, end, lambda m: self._met[id(m)][1], self._lit)
        out = []
        for t, m in hits:
            self._lit[id(m)] = m
            out.append((t, lambda m=m: pointing.light(m)))
        if any(m.has_time_based_updater() for top in self.mobjects for m in top.get_family()):
            return out
        quiet, since = [], self._moved_last
        for t in [t for t, _ in out] + [end]:       # the stretches in which nobody names anything
            at = max(since + 0.6 * pointing.QUIET, now + 0.3)
            while t - since >= pointing.QUIET and at + 2.4 + 0.5 <= t:
                room = t - at - 0.5
                quiet.append((at, lambda room=room: self._murmur(room)))
                at += pointing.BREATH + 0.8 * pointing.QUIET
            since = t + pointing.TAKES
        return sorted(out + quiet, key=lambda x: x[0])

    def _murmur(self, room, trace=True):
        """A light along the curve last drawn, or a breath of the camera, in at most ``room`` seconds; or None."""
        line = pointing.curve(self, self._lit) if trace else None
        if line is not None:
            self._lit[id(line)] = line
            return pointing.glint(line)
        if room < 0.7 * pointing.BREATH or self._by_hand:
            return self._edge(room) if trace else None
        f = self._frame()
        x0, x1, y0, y1 = f.get_left()[0], f.get_right()[0], f.get_bottom()[1], f.get_top()[1]
        boxes = [b for b in (box(m) for m in self.mobjects if m is not f) if b]
        for deep in (pointing.DEEP, pointing.DEEP / 2):         # in and back, unless that would cut something off
            w, h = (x1 - x0) * deep / 2, (y1 - y0) * deep / 2
            if not any((x0 <= b[0] < x0 + w) or (x1 - w < b[1] <= x1) or (y0 <= b[2] < y0 + h)
                       or (y1 - h < b[3] <= y1) for b in boxes):
                k = 1 - deep
                break
        else:       # something stands at the very edge: out and back, unless that would let something else peep in
            for deep in (pointing.DEEP, pointing.DEEP / 2):
                w, h = (x1 - x0) * deep / 2, (y1 - y0) * deep / 2
                if self._is_home():
                    peeps = any(b[0] < x0 or b[1] > x1 or b[2] < y0 or b[3] > y1 for b in boxes)
                else:
                    peeps = any(b[0] < x1 + w and b[1] > x0 - w and b[2] < y1 + h and b[3] > y0 - h
                                and (b[1] <= x0 or b[0] >= x1 or b[3] <= y0 or b[2] >= y1) for b in boxes)
                if not peeps:
                    k = 1 + deep
                    break
            else:
                if self._is_home() or room < 5.0:
                    return self._edge(room) if trace else None
                back = AnimationGroup(*map(prepare_animation, self._move(None, 2.4)))     # stand back, and stay there
                back.home = True
                return back
        return f.animate(run_time=min(room, pointing.BREATH), rate_func=rate_functions.there_and_back).scale(k)

    def _edge(self, room):
        """What is left when the camera has to stay where it is: a light round a card or a shape, or along the curve again."""
        if room < 2.5:
            return None
        m = pointing.outline(self, self._lit) or pointing.curve(self, ()) or pointing.outline(self, ())
        if m is not None:
            self._lit[id(m)] = m
            return pointing.glint(m)
        return None

    def _pace(self, anims, gap):
        """A drawing followed by seconds of talk is drawn while it is talked about."""
        if all(type(a).__name__ in self.QUICK for a in anims):
            return
        rt = max(a.run_time for a in anims)
        if rt < 0.3:
            return
        new = min(rt * self.PACE, rt + self.PACE_EXTRA, max(rt, self.PACE_SHARE * gap))
        if new > rt + 0.05:
            for a in anims:
                a.run_time *= new / rt

    def _far(self, shot) -> bool:
        """Whether ``shot`` is different enough from the present one to be worth a move."""
        cx, cy, w = shot or (0.0, 0.0, FRAME_W)
        f = self._frame()
        x, y, _ = f.get_center()
        return abs(f.width - w) > 0.5 or abs(x - cx) > 0.6 or abs(y - cy) > 0.45

    def _decide(self, anims, gap, need=1.0):
        """``(shot, whether the camera has to move)`` for a reveal with ``gap`` seconds before the next one."""
        home = self._is_home()
        boxes = self._targets(anims)
        if boxes is None or not self._opened:       # an opening, a tag, a tracker: the wide frame
            self._opened = self._opened or bool(boxes) or boxes is None
            return None, not home
        if not boxes:
            return None, False
        inside = self._in_frame(boxes)
        settled = self.renderer.time - self._moved_at >= self.MIN_SHOT
        if not home and inside and (not settled or gap < 4.0):
            return None, False
        coming = [*self._coming(anims), *self._becoming(anims)]
        if gap < 2.0 or (not settled and home):     # no time to look: stay, or step back so it is seen
            return (None, False) if home or inside else (self._whole(coming), True)
        wordy = not len(units(coming)[1])
        shot = self._shot_for(boxes, wordy, coming, need)
        if shot is None:
            shot = self._whole(coming)
        return shot, self._far(shot) or not inside

    def clear_scene(self, *keep, extra=(), **kw):
        self._drop_frame()
        if self._big and any(m in keep for m in self._big[1] + self._big[2]):
            self._file()
        self._big = None
        waiting.drop(self)
        extra = [prepare_animation(a) for a in extra]
        if not self._is_home() and not any(a.mobject is self._frame() for a in extra):
            extra += self._move(None, kw.get("run_time", 1.0), tags=False)
        rest = self._read_by - self.renderer.time
        if rest > 0.15 and any(is_text(x) for m in self.mobjects if m not in keep for x in m.get_family()):
            self.wait(rest)         # the last sentence came as the line ended: leave it up to be read
        self._read_by = 0.0
        super().clear_scene(*keep, extra=extra, **kw)
        self._met, self._lit = {}, {}
        self._drop_frame()
        self._opened = False
        self._by_hand = self._by_hand and not self._is_home()


Directed._director = Directed      # where the scene's own verbs begin, for ``headline``


class DirectedScene(Directed, VoiceoverScene, MovingCameraScene):
    """A narrated scene with a camera and a director: the drop-in for ``VoiceoverScene``."""

    def _entrance(self, anim):
        from explainer.entrances import lively
        return lively(anim)

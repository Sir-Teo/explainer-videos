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
* **it does not fidget**: if what is revealed is already in the frame, or the next bookmark is about to land, the
  camera stays where it is;
* **the last seconds of a line show everything again**, framed to what is there: four lines of text in the middle of
  an empty frame fill the picture instead;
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
from contextlib import contextmanager

import numpy as np
from manim import DOWN, AnimationGroup, FadeIn, FadeOut, MovingCameraScene, ValueTracker, Wait, rate_functions
from manim.animation.animation import prepare_animation

from explainer.voiceover import VoiceoverScene

FRAME_W, FRAME_H = 128 / 9, 8.0
TEXT = {"SingleStringMathTex", "MathTex", "Tex", "Text", "MarkupText", "Paragraph", "DecimalNumber", "Integer"}
TAG_Y = 3.3           # a small thing whose centre is beyond this, top or bottom, is a tag: a source, "simulated"
TAG_H = 0.45
CARD = 1.0            # a rectangle of at least this area is a card or a panel: in the shot whole, or not in it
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


def is_tag(b) -> bool:
    """A small thing along the foot of the wide frame or in one of its top corners (a heading is not one)."""
    y = (b[2] + b[3]) / 2
    return b[3] - b[2] < TAG_H and (y < -TAG_Y or (y > TAG_Y and abs(b[0] + b[1]) / 2 > 3.0))


def union(boxes):
    b = np.array(boxes, float)
    return b[:, 0].min(), b[:, 1].max(), b[:, 2].min(), b[:, 3].max()


# --------------------------------------------------------------------------------------------------- choosing a shot
ZOOMS = (1.12, 1.18, 1.26, 1.34, 1.42, 1.5, 1.6)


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
              cards=()):
    """``(cx, cy, width)`` of the best clean shot of ``target`` (a box) given everything on screen, or None if the
    wide shot is better.  ``pins`` are the tags that travel with the camera (their boxes in the wide frame);
    ``wordy`` says the target is only words, so a picture is not left for it.  Pure geometry: the same layout always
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
    if len(cards):      # the panel the target sits in may run off the frame; another one may not
        around = _touch(cards, target, 0.0)
        cards = cards[~around | ((cards[:, 0] >= tx0 - 0.01) & (cards[:, 1] <= tx1 + 0.01)
                                 & (cards[:, 2] >= ty0 - 0.01) & (cards[:, 3] <= ty1 + 0.01))]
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
                if v > value + 1e-9:
                    best, value = (float(cx), float(cy), float(w)), v
    return best


# ---------------------------------------------------------------------------------------------------- the director
class Directed:
    """Mix in before ``VoiceoverScene``; the scene needs a ``MovingCamera``."""

    DIRECT = True
    MAX_ZOOM = 1.6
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

    def _shot_for(self, boxes, wordy=False, coming=()):
        if not boxes:
            return None
        pins = self._pins()
        tags = {id(m) for m, _ in pins}
        on = [m for m in self.mobjects if m is not self._frame() and id(m) not in tags] + list(coming)
        if any(getattr(x, "wide_shot", False) for m in on for x in m.get_family()):
            return None
        text, marks, cards = units(on)
        return best_shot(union(boxes), text, marks, [p[2] for _, p in pins], wordy, self.MAX_ZOOM, cards=cards)

    def _whole(self, coming=()):
        """The shot that holds everything on screen: the wide frame, or closer if there is little on it."""
        pins = {id(m) for m, _ in self._pins()}
        on = [m for m in self.mobjects if m is not self._frame() and id(m) not in pins] + list(coming)
        boxes = [b for b in map(box, on) if b]
        return self._shot_for(boxes, coming=coming) if boxes else None

    def _in_frame(self, boxes, margin=0.15) -> bool:
        f = self._frame()
        x0, x1, y0, y1 = union(boxes)
        return (x0 - margin >= f.get_left()[0] and x1 + margin <= f.get_right()[0]
                and y0 - margin >= f.get_bottom()[1] and y1 + margin <= f.get_top()[1])

    def _gap(self) -> float:
        """Seconds of narration until the next bookmark, or until the line ends."""
        el = self._vo.elapsed()
        ahead = [t for t in (self._vo.mark_time(m) for m in self._vo.marks) if t > el + 0.05]
        return max(0.0, (min(ahead) if ahead else self._vo.duration) - el)

    # ------------------------------------------------------------------------------------------- the scene's verbs
    @contextmanager
    def voiceover(self, *a, **k):
        with super().voiceover(*a, **k) as tr:
            before, self._vo = self._vo, tr
            try:
                yield tr
                left = tr.duration - tr.elapsed()
                if self._directing() and not self._is_home() and left >= self.LAST_LOOK:
                    whole = self._whole()
                    if self._far(whole):
                        super().wait(min(0.45 * left, 7.0))
                        self._go(whole, self.MOVE + 0.2)
            finally:
                self._vo = before

    def _entrance(self, anim):
        """A hook for a series' livelier entrances."""
        return anim

    def play(self, *anims, **kw):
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
        anims = tuple(self._entrance(a) for a in anims)
        if not self._directing():
            return super().play(*anims, **kw)

        for k in [k for k in kw if not k.startswith("subcaption")]:     # as manim applies them, but before the
            v = kw.pop(k)                                               # camera's own move joins the others
            for a in anims:
                setattr(a, k, v)
        gap = self._gap()
        self._pace(anims, gap)
        shot, move = self._decide(anims, gap)
        if move:
            going = {id(x) for a in anims if a.mobject is not None for x in a.mobject.get_family()}
            going |= {id(x) for m in self._coming(anims) for x in m.get_family()}
            t = max(self.MOVE, min(1.8, max(a.run_time for a in anims)))
            anims += tuple(a for a in map(prepare_animation, self._move(shot, t)) if id(a.mobject) not in going)
        super().play(*anims, **kw)
        if move:
            self._drop_frame()
            self._note(shot)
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

    def _decide(self, anims, gap):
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
        coming = list(self._coming(anims))
        if gap < 2.0 or (not settled and home):     # no time to look: stay, or step back so it is seen
            return (None, False) if home or inside else (self._whole(coming), True)
        wordy = not len(units(coming)[1])
        shot = self._shot_for(boxes, wordy, coming)
        if shot is None:
            shot = self._whole(coming)
        return shot, self._far(shot) or not inside

    def clear_scene(self, *keep, extra=(), **kw):
        self._drop_frame()
        extra = [prepare_animation(a) for a in extra]
        if not self._is_home() and not any(a.mobject is self._frame() for a in extra):
            extra += self._move(None, kw.get("run_time", 1.0), tags=False)
        super().clear_scene(*keep, extra=extra, **kw)
        self._drop_frame()
        self._opened = False
        self._by_hand = self._by_hand and not self._is_home()


class DirectedScene(Directed, VoiceoverScene, MovingCameraScene):
    """A narrated scene with a camera and a director: the drop-in for ``VoiceoverScene``."""

    def _entrance(self, anim):
        from explainer.entrances import lively
        return lively(anim)

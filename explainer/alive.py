"""Pictures that behave like what they are: a heart beats, a gear turns, a clock runs, a ship rocks, and people have eyes,
which blink and look about.

A storyboard picture used to fade up and then stand frozen until the next one.  Here it arrives the way such a thing would
(a car drives in, a coin drops, the rest pop up) and then keeps a small motion of its own, a few percent of its size, so the
frame is alive while the narrator speaks and nothing pulls the eye off the words.  Only things are moved: a chart, a formula
or a diagram holds still, because in those a motion would mean something.

Colour and faces on the pictures of a lesson help people learn from it (Brom, Starkova and D'Mello 2018, 33 samples:
about a third of a standard deviation); ornament beside the point does not, so nothing is added that is not the thing spoken of.

What a picture is comes from the function that drew it: :func:`known` notes the name on what a drawing function returns
(``explainer/industry/draw.py``, ``explainer/storyboard.py``'s ``pic``).  ``EXPLAINER_STILL=1`` turns all of it off, and
the films in :data:`GRAVE`, whose subject is suffering, never have it.
"""

from __future__ import annotations

import functools
import os

import numpy as np
from manim import (DOWN, LEFT, UP, AnimationGroup, Circle, FadeIn, GrowFromCenter, LaggedStart, VGroup, rate_functions)

from .entrances import lively

GRAVE = {"psych39", "psych40", "psych41", "psych42", "psych57", "psych59"}
EYE = "#0E1117"
MIN_FACE = 1.05      # a person drawn smaller than this has no eyes: a crowd of dots with eyes is only noise
MAX_FACES = 12
TAU = 2 * np.pi


def known(fn, name: str | None = None):
    """The drawing function ``fn``, its pictures marked with what they are."""
    @functools.wraps(fn)
    def drawn(*a, **k):
        m = fn(*a, **k)
        if hasattr(m, "submobjects"):
            m.what = name or fn.__name__
        return m
    return drawn


def still(scene=None) -> bool:
    if os.environ.get("EXPLAINER_STILL"):
        return True
    return scene is not None and any(p in GRAVE for p in type(scene).__module__.split("."))


# ---------------------------------------------------------------------------------------------------- how things move
# Each motion is f(t, h) -> (sx, sy, angle, dx, dy): what is done at time t to a picture h tall, about its pivot.
def _bump(t, every, length):
    """A smooth 0-1-0 bump of ``length`` seconds, once in every ``every``."""
    u = (t % every) / length
    return np.sin(np.pi * u) ** 2 if u < 1 else 0.0


def beat(t, h):
    s = 1 + 0.09 * _bump(t, 1.15, 0.26) + 0.05 * _bump(t - 0.3, 1.15, 0.26)
    return s, s, 0, 0, 0


def turn(t, h):
    return 1, 1, -0.7 * t, 0, 0


def minute_hand(t, h):
    return 1, 1, -0.9 * t, 0, 0


def hour_hand(t, h):
    return 1, 1, -0.075 * t, 0, 0


def turn_slowly(t, h):
    return 1, 1, 0.16 * t, 0, 0


def drift(t, h):
    return 1, 1, 0, 0.035 * h * np.sin(TAU * t / 5.2), 0.02 * h * np.sin(TAU * t / 3.7)


def rock(t, h):
    return 1, 1, 0.055 * np.sin(TAU * t / 3.4), 0, 0.015 * h * np.sin(TAU * t / 2.3)


def sway(t, h):
    return 1, 1, 0.045 * np.sin(TAU * t / 3.8), 0, 0


def swing(t, h):
    return 1, 1, 0.16 * np.sin(TAU * t / 1.5) * (0.35 + 0.65 * _bump(t, 5.0, 4.0)), 0, 0


def idle(t, h):         # an engine running
    return 1, 1 + 0.008 * np.sin(TAU * t * 3.1), 0, 0, 0.006 * h * np.sin(TAU * t * 3.1)


def hover(t, h):
    return 1, 1, 0, 0.008 * h * np.sin(TAU * t * 2.9), 0.045 * h * np.sin(TAU * t / 2.6)


def flicker(t, h):
    return 1 + 0.03 * np.sin(TAU * t * 1.7), 1 + 0.06 * np.sin(TAU * t * 1.1) + 0.03 * np.sin(TAU * t * 2.7), 0, 0, 0


def glow(t, h):
    s = 1 + 0.035 * np.sin(TAU * t / 2.2)
    return s, s, 0, 0, 0


def flip(t, h):         # a coin turned over, once in a while
    u = (t % 3.4) / 0.9
    return (max(abs(np.cos(np.pi * u)), 0.06) if u < 1 else 1.0), 1, 0, 0, 0.12 * h * (np.sin(np.pi * u) if u < 1 else 0)


def knock(t, h):
    u = t % 4.2
    return 1, 1, 0.22 * (_bump(u, 9, 0.35) + _bump(u - 0.4, 9, 0.35) * (u > 0.4)), 0, 0


def search(t, h):       # a magnifying glass going over something
    return 1, 1, 0, 0.05 * h * np.cos(TAU * t / 3.6) - 0.05 * h, 0.05 * h * np.sin(TAU * t / 3.6)


def buzz(t, h):
    return 1, 1, 0.05 * np.sin(TAU * t * 9) * _bump(t, 3.6, 0.7), 0, 0


def waddle(t, h):
    return 1, 1, 0.04 * np.sin(TAU * t / 1.8), 0, 0.02 * h * abs(np.sin(TAU * t / 1.8))


def tumble(t, h):
    return 1, 1, 0.14 * np.sin(TAU * t * 1.4) * _bump(t, 3.2, 1.0), 0, 0.09 * h * _bump(t, 3.2, 0.5)


def write(t, h):
    return 1, 1, 0.05 * np.sin(TAU * t * 1.3), 0.03 * h * np.sin(TAU * t * 1.3), 0


def breathe(t, h):
    return 1, 1 + 0.012 * np.sin(TAU * t / 3.3), 0, 0, 0


ONWARD = (turn, turn_slowly, minute_hand, hour_hand)     # these go round and on: they are never put back

# what: (motion, where it turns or is scaled: "c"entre, "b"ottom or "t"op)
MOVES = {
    "heart": (beat, "c"), "gear": (turn, "c"), "repeat": (turn, "c"), "sun": (turn_slowly, "c"),
    "rain": (drift, "c"), "bolt": (glow, "c"), "magnet": (sway, "t"), "leaf": (sway, "b"),
    "cloud": (drift, "c"), "storm": (drift, "c"), "moon": (drift, "c"), "world": (hover, "c"), "satellite": (drift, "c"),
    "plane": (hover, "c"), "rocket": (hover, "c"), "brain": (glow, "c"), "light_bulb": (glow, "c"), "bulb": (glow, "c"),
    "crystal": (glow, "c"), "sailboat": (rock, "b"), "ship": (rock, "b"), "tanker": (rock, "b"), "cruise_ship": (rock, "b"),
    "umbrella": (sway, "b"), "key": (sway, "t"), "price_tag": (sway, "t"), "mask": (sway, "c"), "wheat": (sway, "b"),
    "trophy": (glow, "b"), "helix": (sway, "c"), "envelope": (hover, "c"), "bell_ring": (swing, "t"),
    "car": (idle, "b"), "van": (idle, "b"), "taxi": (idle, "b"), "tram": (idle, "b"), "race_car": (idle, "b"), "locomotive": (idle, "b"),
    "truck": (idle, "b"), "tractor": (idle, "b"), "bin_lorry": (idle, "b"), "army_tank": (idle, "b"), "engine": (idle, "b"),
    "flame": (flicker, "b"), "coin": (flip, "c"), "gavel": (knock, "b"), "magnifier": (search, "c"), "phone": (buzz, "c"),
    "feed_phone": (buzz, "c"), "megaphone": (buzz, "c"), "dice": (tumble, "c"), "quill": (write, "b"),
    "rat": (waddle, "b"), "dog": (waddle, "b"), "dodo": (waddle, "b"), "iris": (sway, "b"), "owl": (waddle, "b"), "cochlea": (turn_slowly, "c"),
    "balloon": (hover, "c"), "basketball": (turn_slowly, "c"), "tennis_ball": (turn_slowly, "c"),
    "fish": (drift, "c"), "whale": (drift, "c"), "horse": (waddle, "b"), "bear": (waddle, "b"), "penguin": (waddle, "b"), "pigeon": (waddle, "b"),
    "elephant": (waddle, "b"), "ox": (waddle, "b"), "cow": (waddle, "b"), "pig": (waddle, "b"), "chicken": (waddle, "b"),
    "person": (breathe, "b"), "explosion": (glow, "c"), "compass": (sway, "c"), "hand": (sway, "b"), "flask": (sway, "b"),
    "bee": (hover, "c"), "bug": (waddle, "b"), "crab": (waddle, "b"), "monkey": (waddle, "b"), "piggy": (waddle, "b"), "bus": (idle, "b"),
    "cradle": (rock, "b"), "lifebuoy": (rock, "b"), "anchor": (sway, "t"), "disc": (turn, "c"), "baseball": (sway, "c"),
    "star": (glow, "c"), "crown": (glow, "b"), "lighthouse": (glow, "b"), "speaker": (buzz, "c"), "gift": (waddle, "b"), "dumbbell": (hover, "c"),
}
DRIVES = {"car", "van", "taxi", "bus", "race_car", "locomotive", "truck", "tractor", "bin_lorry", "army_tank", "sailboat", "ship",
          "tanker", "cruise_ship", "fish", "whale", "horse"}
FLIES = {"plane", "rocket"}
DROPS = {"coin", "gold_bar", "parcel", "dice", "envelope", "sack", "barrel"}


def _blink(t, phase=0.0):
    return 1 - 0.92 * _bump(t + phase, 3.9, 0.22)


def _parts(m):
    """Moving parts of a picture that is not moved whole: (part, motion, pivot) for a clock's hands, a robot's eyes ..."""
    what, kids = getattr(m, "what", ""), m.submobjects
    if what == "clock" and len(kids) >= 4:
        c = kids[-1].get_center()
        return [(kids[-3], minute_hand, c), (kids[-2], hour_hand, c)]
    if what == "robot_head" and len(kids) >= 6:
        return [(k, lambda t, h: (1, _blink(t), 0, 0.1 * h * np.sin(TAU * t / 5), 0), k.get_center()) for k in kids[4:6]]
    if what == "speech" and len(kids) >= 5:
        return [(k, lambda t, h, i=i: (1, 1, 0, 0, 0.35 * h * _bump(t - 0.16 * i, 1.5, 0.5)), k.get_center())
                for i, k in enumerate(kids[-3:])]
    return []


def things(m) -> list:
    """The outermost pictures in ``m`` that :func:`known` has named."""
    if getattr(m, "what", None):
        return [m]
    return [x for s in m.submobjects for x in things(s)]


# ---------------------------------------------------------------------------------------------------------- the living
class Life:
    """The motion of one picture on the stage.  ``stop`` puts everything back exactly where it was, so whatever the scene does
    with the picture next starts from the picture as drawn; ``start`` again when it is done."""

    def __init__(self, scene, picture):
        self.scene, self.picture, self.jobs, self.eyes = scene, picture, [], None
        self.quiet = still(scene)

    def start(self):
        if self.quiet or self.jobs:
            return self
        for m in things(self.picture):
            move, where = MOVES.get(m.what, (None, "c"))
            if move is not None:
                h = m.height
                self._job(m, move, {"c": m.get_center(), "b": m.get_bottom(), "t": m.get_top()}[where], h)
            for part, f, at in _parts(m):
                self._job(part, f, at, part.height)
        self._open_eyes()
        return self

    def _job(self, m, move, pivot, h):
        rest = [(x, x.points.copy()) for x in m.get_family() if len(x.points)]
        clock = [0.0]
        pivot = np.array(pivot, float)

        def live(_, dt):
            clock[0] += dt
            t, on = clock[0], min(1.0, clock[0] / 0.8)
            sx, sy, a, dx, dy = move(t, h)
            sx, sy, a = 1 + on * (sx - 1), 1 + on * (sy - 1), a if move in ONWARD else on * a
            c, s = np.cos(a), np.sin(a)
            r = np.array([[c * sx, -s * sy, 0], [s * sx, c * sy, 0], [0, 0, 1]])
            off = pivot + on * np.array([dx, dy, 0])
            for x, p in rest:
                x.points = (p - pivot) @ r.T + off

        m.add_updater(live, call_updater=False)
        self.jobs.append((m, live, rest, move in ONWARD))

    def _open_eyes(self):
        if self.eyes is not None:
            return
        seen = [f for x in self.scene.mobjects if isinstance(getattr(x, "faces", None), list) for f in x.faces]
        who = [m for m in things(self.picture) if m.what == "person" and len(m.submobjects) >= 2 and m.height >= MIN_FACE
               and not any(m.submobjects[1] is f for f in seen)]
        if not who or len(who) > MAX_FACES:
            return
        unit = Circle(radius=1, stroke_width=0, fill_opacity=1).points
        eyes = VGroup(*[Circle(radius=0.05, stroke_width=0, fill_color=EYE, fill_opacity=0) for _ in range(2 * len(who))])
        eyes.faces = [m.submobjects[1] for m in who]
        clock, scene = [0.0], self.scene

        def look(g, dt):
            clock[0] += dt
            t = clock[0]
            shown = set(map(id, (x for m in scene.mobjects if m is not g for x in m.get_family())))
            for k, m in enumerate(who):
                face, r = m.submobjects[1], m.submobjects[1].width / 2
                there = id(face) in shown
                wide = _blink(t, 0.53 * k)
                gaze = np.array([0.16 * np.sin(TAU * t / 6.1 + 0.9 * k), -0.05 + 0.07 * np.sin(TAU * t / 4.3), 0]) * r
                for j, side in enumerate((-1, 1)):
                    e = g[2 * k + j]
                    e.points = unit * np.array([0.13 * r, 0.19 * r * wide, 1]) + face.get_center() + gaze + np.array([side * 0.36 * r, 0, 0])
                    e.set_fill(opacity=min(1.0, 3 * t) * face.get_fill_opacity() if there else 0)

        eyes.set_z_index(1)         # over the face, whatever is played with the face since
        eyes.add_updater(look, call_updater=False)
        self.eyes = eyes
        self.scene.add(eyes)

    def stop(self, back: bool = True):
        """Hold still, as drawn; with ``back=False``, as it stands (a clock being put away keeps its time).  The eyes go on
        following the faces: they are not part of the picture."""
        for m, live, rest, onward in self.jobs:
            m.remove_updater(live)
            for x, p in rest if back and not onward else ():
                x.points = p.copy()
        self.jobs = []
        return self


# --------------------------------------------------------------------------------------------------------- the entrance
def _arrive(m, k: int = 0):
    what = getattr(m, "what", None)
    if what in DRIVES:
        return FadeIn(m, shift=1.6 * (np.array([1.0, 0, 0])), rate_func=rate_functions.ease_out_cubic)
    if what in FLIES:
        return FadeIn(m, shift=1.4 * UP + 0.7 * (-LEFT), rate_func=rate_functions.ease_out_cubic)
    if what in DROPS:
        return FadeIn(m, shift=1.1 * DOWN, rate_func=rate_functions.ease_out_bounce)
    if what:
        return GrowFromCenter(m, rate_func=rate_functions.ease_out_back)
    return lively(FadeIn(m, shift=0.2 * UP))


def enter(scene, m, run_time: float = 1.0):
    """The animation that brings ``m`` on: each thing in it arrives its own way, one just after another."""
    if still(scene) or not things(m):
        return lively(FadeIn(m, shift=0.2 * UP, run_time=run_time))
    if getattr(m, "what", None):
        a = _arrive(m)
        a.run_time = run_time
        return AnimationGroup(a, run_time=run_time)
    kids = m.submobjects
    if not 1 < len(kids) <= 24:
        return lively(FadeIn(m, shift=0.2 * UP, run_time=run_time))
    return LaggedStart(*[_arrive(s, k) for k, s in enumerate(kids)], lag_ratio=min(0.3, 1.5 / len(kids)), run_time=run_time)

"""The film's moving pictures: each shot is a function of the time since it began (seconds) that returns a frame, linear colour.
``python -m videos.lastten.peigneur.shots [names]`` writes a contact sheet, ``renders/peigneur_shots.jpg``.

All of them are a reconstruction (see ``world``): the times, sizes and depths are the federal report's, the views are not."""

from __future__ import annotations

import math
from functools import lru_cache

import numpy as np

from explainer.lastten import saltmine as S
from explainer.lastten.render3d import Camera, Mesh, box, puff, rotation

from . import world as W
from .world import Flow, Swirl

DRAWN_WITH = ("basin", "saltmine", "sea", "brush", "paint_town", "paint_ship")
PIT = -16.0                         # the water in the crater next morning lay 40 to 50 feet below the lake's old level


# ------------------------------------------------------------------------------------------------------------ helpers
def ease(a, b, t):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def keys(t, *marks):
    """A smooth curve through (time, value) marks, at rest at each and flat outside."""
    if t <= marks[0][0]:
        return float(marks[0][1])
    for (a, x), (b, y) in zip(marks, marks[1:]):
        if t <= b:
            return x + (y - x) * ease(a, b, t)
    return float(marks[-1][1])


def _go(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


@lru_cache(maxsize=1)
def _shore():
    return Mesh.join(*W.shore_things(W.before()), W.far_things())


def _see(cam, w, h, t, sky, land=None, flow=None, extra=(), mirror=True, wet=0.0, later=False):
    """The lake and everything on it.  ``land`` None: as it was."""
    still = land is None
    m = Mesh.join(_shore(), *extra) if still else Mesh.join(*W.shore_things(land, later), W.far_things(), *extra)
    sh = W.shaded(m, sky) if sky.sun[2] > 0 else None
    return W.view(cam, w, h, sky, W.before() if still else land, W.before(), m, t, flow or Flow(), sh, mirror, wet)


def _float(m, x, y, z, turn, t=0.0, lean=0.0, k=1.0):
    return m.moved(rotation(turn, 1.2 * k * math.sin(0.9 * t + x), 1.5 * k * math.sin(0.7 * t + y) + lean), (x, y, z + 0.05 * k * math.sin(1.1 * t + x)))


def _on(l, x, y, what="w"):
    return W._on(l, x, y, what)


# --------------------------------------------------------------------------------------------------- the morning on the lake
def dawn(t, w, h):
    """Just after seven: two people fishing, and behind them the rig, leaning a little."""
    cam = Camera((-163 + 0.30 * t, -152 + 0.35 * t, 2.7), (12, 6, 15), 50 - 0.22 * t)
    sk = _float(W.skiff(), -146, -137, 0, 28 + 2 * math.sin(0.2 * t), t)
    return _see(cam, w, h, t, W.sky(7.15), extra=[W.rig_at(4.5 + 0.12 * t, deck=0.8), sk], flow=Flow(rough=0.30))


def _fall(t):
    """The derrick's lean and how far it has gone down, seconds after it begins to go."""
    tilt = 7 + 47 * ease(0, 7.5, t) ** 1.7 + 14 * ease(6, 13, t)
    return tilt, 62 * ease(3.6, 14.5, t) ** 1.5


def rig_over(t, w, h):
    """7:25: the derrick goes over and down, and the water, which is three metres deep, closes over it."""
    tilt, down = _fall(t)
    cam = Camera((-74 - 0.25 * t, -86, 4.4), (3 - 4 * ease(2, 9, t), -9 * ease(2, 9, t), 21 - 11 * ease(2, 11, t)), 55)
    k = ease(3.5, 9, t)
    land = W.land(R=26 * k, D=60 * k, bowl=1.3 * k, whirl=30) if k > 0 else None
    fl = Flow(rough=0.32 + 0.35 * k, muddy=0.0, swirl=Swirl(-2, -12, 46, 0.9 * k, 0.45, 2.0))
    img = _see(cam, w, h, t, W.sky(7.42), land, fl, [W.rig_at(tilt, down, deck=0.8 + 4.0 * ease(4, 12, t))])
    for q in range(26):                                                            # spray where the steel goes in
        b = 3.4 + 0.42 * q
        u = (t - b) / 2.4
        if 0 < u < 1:
            a = 2.4 * q
            puff(img, cam, (-5 + 9 * math.cos(a), -17 + 8 * math.sin(a), 1 + 9 * u * (1 - u) * 2.2), 2.4 + 5 * u, (0.80, 0.72, 0.66), 0.42 * (1 - u))
    return img


def rig_gone(t, w, h):
    """The platform without its tower, and turning water where that went."""
    cam = Camera((-74 - 0.2 * t, -80 - 0.2 * t, 5.0), (-1, -8, 8), 50)
    land = W.land(R=26, D=60, bowl=1.3, whirl=30)
    return _see(cam, w, h, t, W.sky(7.5), land, Flow(rough=0.4, swirl=Swirl(-2, -12, 46, 0.9, 0.45, 2.0)), [W.rig_at(deck=4.8, tower=False)])


def island(t, w, h):
    """The lake, the rig, the mine and the gardens from the air, on a morning when nothing has happened yet."""
    a = math.radians(208 + 1.1 * t)
    cam = Camera((190 + 900 * math.cos(a), 60 + 900 * math.sin(a), 285 - 1.2 * t), (190, 120, 0), 46)
    return _see(cam, w, h, t, W.sky(9.2), extra=[W.rig_at(), _float(W.barge(0), -34, 2, 0, 88, t), _float(W.barge(1), -46, 6, 0, 88, t), _float(W.barge(2), 40, 14, 0, 84, t), _float(W.tug(), -60, -34, 0, 60, t)], flow=Flow(rough=0.30))


def gardens(t, w, h):
    """The house and the old oaks by the water."""
    cam = Camera((130 + 1.2 * t, -500, 52), (150, -190, 4), 32)
    return _see(cam, w, h, t, W.sky(9.6), extra=[W.rig_at()])


# ----------------------------------------------------------------------------------------------------------------- the rig
def _glows(img, cam, t, k=1.0):
    for x, y, z, p in ((9, 0, 46, .5), (9, 0, 28, .6), (9, 0, 13, 1.0), (-20, -12, 8, .6), (-7, -12, 8, .7), (20, -12, 8, .6)):
        puff(img, cam, (x, y, z), 17 * p, (1.0, 0.76, 0.46), 0.20 * k * p)
        puff(img, cam, (x, y, z), 5 * p, (1.0, 0.86, 0.6), 0.32 * k * p)
    return img


def rig_night(t, w, h):
    """Before dawn: the rig working under its own lights."""
    cam = Camera((-92 + 0.5 * t, -66 - 0.3 * t, 6), (4, 0, 21), 53)
    s = W.night()
    return _glows(_see(cam, w, h, t, s, extra=[_glare(W.rig_at(lit=True)), _float(W.barge(0), -40, 2, 0, 88, t), _float(W.barge(2), -56, 4, 0, 88, t)], flow=Flow(rough=0.28)), cam, t)


@lru_cache(maxsize=4)
def _glared(which):
    m = W.rig(True, which)
    lamps = np.array([(9, 0, 13.0), (9, 0, 30.0), (9, 0, 46), (-20, -12, 9), (-7, -12, 9), (20, -12, 9), (-20, 12, 9), (-7, 12, 9), (20, 12, 9)])
    lit = np.zeros(len(m.v))
    for p in lamps:
        v = p - m.v
        d2 = (v ** 2).sum(1) + 6
        lit += 46 * (0.35 + 0.65 * np.abs((v * m.n).sum(1)) / np.sqrt(d2)) / d2
    return lit


def _glare(m):
    """The rig as its own lamps show it: light laid into its colours, which the night sky then hardly adds to."""
    lit = np.concatenate([_glared(False), _glared(True)])
    lamp = m.c.max(1) > 2
    c = m.c * (np.minimum(lit, 1.5)[:, None] * np.array([1.0, 0.80, 0.55]) * 22)
    c[lamp] = m.c[lamp]
    # what shines by itself is what lies over 1: lift every lit point there by its own brightness
    c = np.where(lamp[:, None], c, np.where(c > 0, 1 + 0.045 * c, 0))
    out = Mesh(m.v, m.f, m.n, c, m.s, m.o, np.where(lamp, 0, 0))
    return out


def rig_lean(t, w, h):
    """A quarter to six and after: the platform leans, the barges are let go and the tug takes them off."""
    u = ease(5, 24, t)
    s = W.sky(6.75)
    cam = Camera((-104, -58 + 0.4 * t, 5.0), (-8, 6 + 16 * u, 19), 58)
    x = -36 - 34 * u
    ex = [W.rig_at(1.0 + 5.0 * ease(0, 9, t), deck=0.8 * ease(0, 9, t)), _float(W.barge(0), x, 14 + 42 * u, 0, 88 + 14 * u, t), _float(W.barge(2), x - 14, 16 + 44 * u, 0, 88 + 14 * u, t),
          _float(W.tug(), x - 11 - 4 * u, 52 + 44 * u, 0, 100 + 6 * u, t)]
    return _see(cam, w, h, t, s, extra=ex, flow=Flow(rough=0.30, streams=[(x - 10, 46 + 44 * u, x - 8, 20 + 42 * u, 3, -3)] if u > 0 else []))


def headframe(t, w, h):
    """The mine's yard before seven: the day shift walks to the shaft."""
    x, y = W.MINE
    z = _on(W.before(), x, y, "z")
    s = W.sky(6.92)
    cam = Camera((x - 62 + 0.4 * t, y - 40, z + 3.0), (x + 2, y + 2, z + 14), 58)
    who = []
    for q in range(9):
        a = 44 - 1.15 * t - 2.7 * q - 1.3 * (q % 2)
        if a > 7:
            step = 0.03 * abs(math.sin(4.6 * t + q))
            c = [(0.17, 0.22, 0.32), (0.33, 0.20, 0.11), (0.22, 0.25, 0.20), (0.30, 0.29, 0.27)][q % 4]
            who.append(W.man(c, hat=(0.72, 0.62, 0.10) if q % 3 else (0.65, 0.65, 0.63), turn=48 + 8 * math.sin(3 * q)).moved(np.eye(3), (x - 0.62 * a - 3, y - 0.75 * a + 1.1 * (q % 3) - 1, z + step - 0.05)))
    img = _see(cam, w, h, t, s, extra=who)
    for p, r in (((x, y - 4.8, z + 5), 1.0), ((x - 28, y - 5, z + 5), 0.8), ((x, y, z + 36), 0.7)):
        puff(img, cam, p, 6 * r, (1.0, 0.75, 0.42), 0.45)
        puff(img, cam, p, 1.3 * r, (2.2, 1.7, 1.0), 0.9)
    return img


# ---------------------------------------------------------------------------------------------------------------- the mine
ROOMS = (48.0, 40.0, 23.0)
LOW = (30.0, 30.0, 10.0)            # the upper level's rooms (their size is made up)


def _row(n, step, y, z, p, warm=0.45, x0=0.0):
    return [(x0 + step * k, y, z, p, warm) for k in range(n)]


@lru_cache(maxsize=1)
def _truck() -> Mesh:
    y, k = (0.62, 0.45, 0.07), []
    k += [box((4.8, 1.9, 0.75), (0, 0, 0.95), y, 0.05), box((1.7, 1.75, 0.8), (0.15, 0, 1.72), y, 0.05), box((1.55, 1.8, 0.5), (0.2, 0, 1.78), (0.03, 0.04, 0.05), 0.3), box((1.9, 1.6, 0.08), (-1.45, 0, 1.36), (0.10, 0.09, 0.07)), box((0.2, 1.7, 0.2), (2.45, 0, 0.7), (0.3, 0.3, 0.3), 0.1)]
    for x in (-1.5, 1.5):
        for s in (-1, 1):
            k.append(W.turned([(0, -0.14), (0.42, -0.14), (0.42, 0.14), (0, 0.14)], (0.035, 0.035, 0.035), 14).moved(np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (x, 0.93 * s, 0.42)))
    k += [box((0.06, 0.3, 0.2), (2.42, s * 0.65, 1.05), (3.6, 3.3, 2.6)) for s in (-1, 1)] + [box((0.06, 0.25, 0.14), (-2.43, s * 0.75, 1.05), (2.2, 0.12, 0.08)) for s in (-1, 1)]
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def _loader() -> Mesh:
    """A front-end loader, for the size of the rooms."""
    y, k = (0.66, 0.46, 0.06), []
    k += [box((4.2, 2.6, 1.7), (-2.4, 0, 2.2), y), box((2.0, 2.2, 2.0), (0.0, 0, 3.6), (0.05, 0.06, 0.07), 0.2), box((2.2, 2.4, 0.15), (0, 0, 4.7), y), box((2.4, 1.6, 1.2), (1.6, 0, 1.7), y)]
    for x in (-2.8, 1.9):
        for s in (-1, 1):
            k.append(W.turned([(0, -0.4), (1.05, -0.4), (1.05, 0.4), (0, 0.4)], (0.05, 0.05, 0.05), 18).moved(np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (x, 1.55 * s, 1.05)))
    k += [W.beam((1.5, 0.8 * s, 2.3), (4.6, 0.8 * s, 1.0), 0.2, y, k=5) for s in (-1, 1)] + [box((1.5, 3.3, 1.2), (5.1, 0, 0.9), (0.20, 0.19, 0.18))]
    return Mesh.join(*k)


def rooms(t, w, h):
    """The lowest level: rooms fifty metres wide and as high as a seven-storey house, and what a loader looks like in one."""
    cam = Camera((3 + 0.9 * t, 32, 5.0), (105, 48, 8.5), 60)
    ls = _row(6, 44, 44, 17.5, 520, 0.35, 22)
    ld = _loader().moved(rotation(168), (74 - 1.0 * t, 40, 0))
    return S.view(cam, w, h, t, ls, ROOMS, 0.0, things=[ld, W.man(turn=200).moved(np.eye(3), (56, 50.5, 0)), W.man((0.36, 0.17, 0.08), turn=160).moved(np.eye(3), (57.6, 51.5, 0))], base=0.012,
                  beams=[(70 - 1.0 * t, 40, 3, -1, 0.12, -0.10, 26, 700)])


@lru_cache(maxsize=1)
def _reels() -> Mesh:
    """Reels of cable, where the electrician is counting them."""
    th = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
    k = []
    for x, y, r in ((0, 0, 0.85), (1.9, 0.3, 0.7), (-1.9, 0.2, 0.75), (0.9, 1.9, 0.6)):
        k += [W.turned([(0, -0.5), (r, -0.5), (r, -0.43), (0.45 * r, -0.43), (0.62 * r, -0.4), (0.62 * r, 0.4), (0.45 * r, 0.43), (r, 0.43), (r, 0.5), (0, 0.5)], (0.33, 0.23, 0.13), 18).moved(th, (x, y, r)),
              W.turned([(0.63 * r, -0.41), (0.63 * r, 0.41)], (0.05, 0.05, 0.055), 18).moved(th, (x, y, r))]
    return Mesh.join(*k)


def _gaddison(turn=0.0, arm=0.0):
    return W.man((0.17, 0.23, 0.34), hat=(0.70, 0.70, 0.67), turn=turn, arm=arm)


def station(t, w, h):
    """Thirteen hundred feet down: somebody among reels of cable, and a dark tunnel behind."""
    cam = Camera((24.0 + 0.10 * t, 22.6, 1.75), (40, 33.5, 1.75), 50)
    turn = 150 + 90 * ease(6.0, 7.2, t)
    return S.view(cam, w, h, t, [(31, 27, 7.5, 260, .5), (76, 30, 7.5, 190, .6), (136, 30, 7.5, 150, .6)], LOW, 0.0, things=[_reels().moved(rotation(24), (33.5, 30.2, 0)), _gaddison(-turn).moved(np.eye(3), (32.4, 27.9, 0))], base=0.006, see=170)


def _drum(x, y, z, a, roll, c):
    m = W.turned([(0, -0.44), (0.29, -0.44), (0.30, -0.15), (0.285, -0.14), (0.30, -0.13), (0.30, 0.15), (0.285, 0.16), (0.30, 0.17), (0.29, 0.44), (0, 0.44)], c, 16, shine=0.10)
    return m.moved(rotation(a, 0, 90 + roll), (x, y, z))


DRUM = [(0.10, 0.20, 0.38), (0.45, 0.09, 0.06), (0.09, 0.10, 0.11), (0.50, 0.34, 0.06)]


def _drums(t, level, x0, y0, n=11, speed=1.3, spread=5.0, seed=3):
    rng, out = np.random.default_rng(seed), []
    for q in range(n):
        x, y = x0 + rng.uniform(0, 26) - speed * t * rng.uniform(0.9, 1.1), y0 + rng.uniform(-spread, spread) + 0.5 * math.sin(0.5 * t + q)
        out.append(_drum(x, y, level + 0.05 + 0.05 * math.sin(1.7 * t + 2 * q), 40 * q + 14 * t * rng.uniform(-1, 1), 7 * math.sin(1.3 * t + q), DRUM[q % 4]))
    return out


def flood(t, w, h):
    """Muddy water, more than two feet deep, comes up the tunnel with fuel drums knocking about on it."""
    lv = 0.30 + 0.38 * ease(0, 7, t)
    cam = Camera((22 - 0.15 * t, 28.6, 1.9), (60, 30.5, 0.9), 54)
    return S.view(cam, w, h, t, [(31, 29, 7.8, 230, .5), (76, 30, 7.8, 220, .55), (120, 30, 7.8, 160, .6), (170, 30, 7.8, 120, .6)], LOW, lv, (-2.6, 0.15), things=_drums(t, lv, 34, 29.5, 13, 1.5), base=0.006, see=150)


BLINK = 1.25                        # seconds from one flash to the next


def _power(t, first=0.0):
    """The lamps' brightness while the switch is thrown off and on three times, the first time at ``first``."""
    u = t - first
    if u < 0 or u > 3 * BLINK:
        return 1.0
    v = u % BLINK
    return 1.0 - ease(0, 0.09, v) + ease(0.62, 0.72, v)


def flashes(t, w, h):
    """The lowest level when the power goes off and on three times (from t = 1)."""
    p = _power(t, 1.0)
    cam = Camera((8 + 0.18 * t, 34, 2.6), (72, 46, 6.0), 60)
    late = ease(1.9, 3.4, t)
    gang = [W.man(c, turn=180 + a - 70 * late, arm=0.0).moved(np.eye(3), p_) for c, a, p_ in (((0.33, 0.20, 0.11), 40, (31, 44.5, 0)), ((0.17, 0.22, 0.30), 210, (29.4, 45.6, 0)), ((0.24, 0.27, 0.20), 130, (30.4, 47.2, 0)))]
    heads = [(31, 44.5, 1.95, 3.5, 0.2), (29.4, 45.6, 1.95, 3.5, 0.2), (30.4, 47.2, 1.95, 3.5, 0.2)]
    return S.view(cam, w, h, t, [(x, y, z, q * p, b) for x, y, z, q, b in _row(6, 44, 44, 17.5, 520, 0.35, 22)] + heads, ROOMS, 0.0, things=gang + [_loader().moved(rotation(150), (58, 52, 0))], base=0.0035)


def far_rooms(t, w, h):
    """Beyond the lamps: headlights come through the dark and find four people at work."""
    x = 150 - 9.5 * min(t, 10.5) + (0.0 if t < 10.5 else 0.0)
    y = 44.0
    cam = Camera((24, 37.5, 2.0), (60, 44.5, 2.8), 56)
    four = [W.man(c, turn=a + (0 if t < 8 else -a * ease(8, 9, t))).moved(np.eye(3), p) for c, a, p in (((0.33, 0.20, 0.11), 100, (36, 41.8, 0)), ((0.17, 0.22, 0.30), 200, (37.5, 43.2, 0)), ((0.24, 0.27, 0.20), 260, (36.4, 45.2, 0)), ((0.35, 0.32, 0.28), 150, (39.4, 46.6, 0)))]
    heads = [(36, 41.8, 1.95, 5, 0.2), (37.5, 43.2, 1.95, 5, 0.2), (36.4, 45.2, 1.95, 5, 0.2), (39.4, 46.6, 1.95, 5, 0.2)]
    img = S.view(cam, w, h, t, heads, ROOMS, 0.0, things=four + [_truck().moved(rotation(180), (x, y, 0))], beams=[(x - 2.5, y + s, 1.05, -1, 0.02 * s, -0.045, 17, 1500) for s in (-0.65, 0.65)], base=0.0022)
    for s in (-0.65, 0.65):
        p = (x - 2.6, y + s, 1.05)
        d = math.dist(p, cam.eye)
        puff(img, cam, p, 0.6 + 0.035 * d, (1.8, 1.6, 1.2), 0.5)
        puff(img, cam, p, 0.25 + 0.007 * d, (4, 3.7, 3), 0.95)
    return img


@lru_cache(maxsize=1)
def _landing() -> Mesh:
    """The shaft's landing: a steel frame in the salt, and the dark behind it."""
    c, k = (0.36, 0.33, 0.28), []
    for y in (-2.2, 2.2):
        k.append(W.beam((0, y, 0), (0, y, 5.2), 0.17, c, k=4))
    k += [W.beam((0, -2.4, 5.2), (0, 2.4, 5.2), 0.2, c, k=4), box((0.3, 7, 10), (3.2, 0, 5), (0.02, 0.02, 0.02))]
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def _cage() -> Mesh:
    """The cage that hangs in the shaft."""
    c = (0.42, 0.33, 0.10)
    k = [box((2.6, 3.8, 0.14), (1.5, 0, 0.10), (0.25, 0.23, 0.20)), box((2.6, 3.8, 0.12), (1.5, 0, 3.5), c), W.beam((1.5, 0, 3.6), (1.5, 0, 12), 0.04, (0.08, 0.08, 0.08), k=4)]
    k += [box((2.6, 0.06, 1.3), (1.5, s * 1.9, 0.9), c) for s in (-1, 1)] + [W.beam((0.2 + 2.6 * a, s * 1.9, 0.1), (0.2 + 2.6 * a, s * 1.9, 3.5), 0.06, c, k=4) for s in (-1, 1) for a in (0, 1)]
    return Mesh.join(*k)


def cage_up(t, w, h):
    """Nine people in the cage, standing ankle-deep in muddy water, before it goes up."""
    up = 0.0 if t < 7.0 else 0.55 * (t - 7.0) ** 1.8
    lv = 0.24 + 0.02 * t
    cam = Camera((28.6, 27.0 + 0.12 * t, 1.9), (44, 32.4, 1.9), 48)
    at = (40.8, 32.6, 0)
    who = []
    for q in range(9):
        c = [(0.17, 0.23, 0.34), (0.33, 0.20, 0.11), (0.24, 0.27, 0.20), (0.34, 0.31, 0.27)][q % 4]
        who.append(W.man(c, hat=(0.70, 0.70, 0.67) if q == 0 else (0.72, 0.60, 0.10), turn=165 + 25 * math.sin(2 * q)).moved(np.eye(3), (at[0] + 0.55 + 0.85 * (q // 3), at[1] - 1.1 + 1.1 * (q % 3) + 0.2 * math.sin(q), 0.17 + up)))
    frame = Mesh.join(_landing().moved(np.eye(3), at), _cage().moved(np.eye(3), (at[0], at[1], up)))
    return S.view(cam, w, h, t, [(37.5, 31.5, 6.6, 150, .55), (31, 24, 7.5, 60, .55)], LOW, lv, (0.9, 0.3), things=[frame] + [m for m in who if up < 6], base=0.006, see=150)


def johnson(t, w, h):
    """One lamp goes against the stream to find where it comes from, until the stream is too strong."""
    x = 34 + 1.05 * min(t, 6.5) - 0.5 * max(0, t - 7.5)
    lv = 0.55 + 0.02 * t
    cam = Camera((29 + 0.5 * t, 28.0, 2.0), (60, 31.4, 1.5), 52)
    me = W.man((0.36, 0.17, 0.08), turn=6, arm=0.6).moved(rotation(0, -8 - 4 * math.sin(2 * t), 3 * math.sin(1.7 * t)), (x, 30, 0))
    return S.view(cam, w, h, t, [(31, 27, 7.6, 150, .6), (76, 30, 7.6, 60, .6), (x + 0.2, 30, 1.98, 5, .1)], LOW, lv, (-4.2, 0.2), things=[me] + _drums(t, lv, 50, 30, 9, 2.6, 6), beams=[(x + 0.2, 30, 1.9, 1, 0.03 * math.sin(t), -0.09, 20, 900)], base=0.004, see=120)


# ------------------------------------------------------------------------------------------------------- the lake goes
def _phase(s):
    """The lake at a stage ``s`` of its going: 0 the first turning, 1 the great whirlpool, 2 the lake gone."""
    R = keys(s, (0, 40), (1, 168), (2, W.CRATER_R))
    return dict(R=R, D=keys(s, (0, 45), (1, 60), (2, 62)), level=keys(s, (0, -0.1), (1, -1.0), (1.45, -5.0), (2, -34.0)), bowl=keys(s, (0, 1.8), (1, 11), (1.7, 9), (2, 4)),
                whirl=keys(s, (0, 60), (1, W.WHIRL_R), (2, 150)), slump=keys(s, (0.75, 0), (1.45, 1.0)))


def _swirling(s, k=1.0):
    return Flow(muddy=keys(s, (0, 0.15), (1, 0.55), (2, 1.0)), rough=0.45, swirl=Swirl(0, 0, keys(s, (0, 90), (1, 1.18 * W.WHIRL_R), (2, 170)), k, 0.30, 5.0))


def turning(t, w, h):
    """In the fishing boat: the whole lake has begun to turn."""
    a = math.radians(212 + 1.6 * t)
    r = 196.0
    x, y = r * math.cos(a), r * math.sin(a)
    head = math.degrees(a) + 142 + 4 * math.sin(0.6 * t)
    l = W.land(**_phase(0.40 + 0.02 * t))
    b = math.radians(math.degrees(a) - 0.7)
    cam = Camera(((r + 13.5) * math.cos(b), (r + 13.5) * math.sin(b), 3.9), (0.80 * x, 0.80 * y, -0.4), 58, roll=1.6 * math.sin(0.8 * t))
    z = _on(l, x, y)
    ex = [_float(W.skiff(), x, y, z, head, 1.6 * t, k=2.2), W.rig_at(deck=8, sunk=1.5, tower=False)]
    return _see(cam, w, h, t, W.sky(8.6), l, _swirling(0.45), ex, False)


def _riders(t, s, l, n=7):
    """The barges going round and in, one after another."""
    out = []
    for q in range(n):
        u = t / 26 + q * 0.17
        r = 215 * max(0.0, 1.0 - u) ** 0.6 * (1 - 0.05 * (q % 3))
        if u > 1 or r < 26:
            continue
        a = 1.15 * q + 0.055 * t * (260 / (r + 60)) + 1.5 * u
        x, y = r * math.cos(a), r * math.sin(a)
        dip = 20 * ease(70, 26, r)
        out.append(W.barge(q).moved(rotation(math.degrees(a) + 90, -18 * ease(95, 30, r), 14 * ease(110, 30, r)), (x, y, _on(l, x, y) - 0.3 - 0.35 * dip)))
    return out


def whirl(t, w, h):
    """The whirlpool a quarter of a mile across, from the air."""
    s = 0.92 + 0.008 * t
    l = W.land(**_phase(s))
    a = math.radians(236 + 1.5 * t)
    cam = Camera((590 * math.cos(a), 590 * math.sin(a), 235 - 1.5 * t), (40, 20, -6), 47)
    return _see(cam, w, h, t, W.sky(10.5), l, _swirling(1.0), _riders(t, s, l) + ([W.rig_at(deck=14 + 1.6 * t, sunk=4 + 1.2 * t, tower=False)] if t < 14 else []), False)


def barges(t, w, h):
    """From just above the water: the platform goes, and the barges go round after it."""
    s = 0.86 + 0.012 * t
    l = W.land(**_phase(s))
    cam = Camera((-268, -148, 24), (-10, 6, -7), 50)
    sink = 1.5 + 26 * ease(1.5, 9, t) ** 1.4
    return _see(cam, w, h, t, W.sky(10.5), l, _swirling(1.0), _riders(t + 3, s, l, 6) + ([W.rig_at(deck=10 + 32 * ease(0.5, 8, t), sunk=sink, tower=False)] if t < 9 else []), False)


def shore_goes(t, w, h):
    """The gardens slide: oaks, glass and the ground under the house."""
    u = ease(1.0, 12, t)
    ph = _phase(1.0)
    ph.update(slump=0.02 + 0.98 * u, R=170 + 45 * u)
    l = W.land(**ph)
    cam = Camera((20 + 1.0 * t, -400, 42), (165, -165, 0), 49)
    img = _see(cam, w, h, t, W.sky(11.0), l, _swirling(1.0), (), False)
    for q in range(22):                                                             # dust along the edge as it goes
        b = 1.6 + 0.45 * q
        v = (t - b) / 3.6
        if 0 < v < 1:
            a = math.radians(-88 + 5.2 * q)
            r = 300 + 40 * math.sin(3 * q)
            x, y = r * math.cos(a), r * math.sin(a)
            puff(img, cam, (x, y, _on(l, x, y, "z") + 2 + 9 * v), 8 + 14 * v, (0.52, 0.45, 0.37), 0.30 * (1 - v) * min(1, 6 * v))
    return img


def drains(t, w, h):
    """The last of the lake runs in, from high up."""
    s = keys(t, (0, 1.30), (13, 2.0))
    l = W.land(**_phase(s))
    cam = Camera((-560 - 2 * t, -330, 210 + 2 * t), (-20, 60, 0), 56)
    k = 1 - ease(8, 13, t)
    return _see(cam, w, h, t, W.sky(11.6), l, _swirling(s, k), (), False, wet=ease(3, 12, t))


def empty(t, w, h):
    """No lake: a plain of mud, a hole, and fish-grey light in the puddles."""
    l = W.land(R=W.CRATER_R, D=62, slump=1, level=-34)
    cam = Camera((-262 + 1.0 * t, -30 + 1.0 * t, 9), (30, 20, -22), 60)
    return _see(cam, w, h, t, W.sky(12.2), l, Flow(muddy=1.0, rough=0.25), (), False, wet=1.0)


def air_shaft(t, w, h):
    """About one o'clock: the mine's air shaft blows mud and water into the sky."""
    x, y = W.AIR_SHAFT
    z = _on(W.before(), x, y, "z")
    l = W.land(R=W.CRATER_R, D=62, slump=1, level=-30)
    cam = Camera((x - 78, y - 66, z + 2.6), (x + 8, y - 4, z + 25), 60)
    img = _see(cam, w, h, t, W.sky(13.0), l, Flow(muddy=1.0), (), False, wet=1.0)
    k = ease(0.3, 1.5, t)
    parts = []
    for q in range(560):
        rng = _hash1(q)
        born = 0.4 + 0.024 * q
        age = (t - born) % 13.44 if t > born else -1
        if age < 0 or age > 6.5:
            continue
        v0, a, out = 27 + 11 * rng[0], 6.283 * rng[1], 1.0 + 3.0 * rng[2] ** 2
        px, py, pz = x + out * age * math.cos(a) + 0.8 * age, y + out * age * math.sin(a), z + 3.5 + v0 * age * 0.86 - 4.9 * age * age
        if pz > z:
            parts.append((-(px - cam.eye[0]) ** 2 - (py - cam.eye[1]) ** 2, (px, py, pz), 1.3 + 1.25 * age, 0.50 * min(1, 5 * age) * (1 - age / 6.5), rng[3]))
    for _, p, r, a, c in sorted(parts):
        g = 0.75 + 0.4 * c
        puff(img, cam, p, r, (0.50 * g, 0.43 * g, 0.35 * g), a * k)
    return img


@lru_cache(maxsize=2048)
def _hash1(q):
    return tuple(np.random.default_rng(1000 + q).random(4))


def _running(t=0.0, pit=PIT, stream=1.0):
    return W.land(R=W.CRATER_R, D=62, slump=1, level=pit, stream=stream, canal=-2.5)


STREAMS = [(-60, -75, -330, -410, 17, -7), (-330, -410, -730, -1326, 17, -5)]


def waterfall(t, w, h):
    """The canal runs backwards across the bed of the lake and over the edge of the crater."""
    l = _running()
    cam = Camera((-44 + 0.6 * t, -118 - 0.3 * t, -7.5 + 0.25 * t), (-150, -186, -6.5), 56)
    img = _see(cam, w, h, t, W.sky(9.8), l, Flow(muddy=1.0, rough=0.7, streams=STREAMS), (), False, wet=1.0)
    for q in range(46):                                                               # spray
        r = _hash1(q + 700)
        age = (t * 0.8 + 5 * r[0]) % 4.0
        x, y = -124 + 22 * (r[1] - 0.5), -155 + 26 * (r[2] - 0.5)
        puff(img, cam, (x, y, PIT + 1 + 4.0 * age), 4 + 3.0 * age, (0.80, 0.76, 0.70), 0.12 * math.sin(math.pi * age / 4))
    return img


def canal(t, w, h):
    """Shrimp boats on the bottom of the canal, the water that is left running past them the wrong way."""
    u, v = np.array(W.CANAL_DIR), np.array([0.9165, -0.40])
    at = lambda a, o: np.array(W.MOUTH) + u * a + v * o
    l = W.land(R=W.CRATER_R, D=62, slump=1, level=PIT, stream=1.0, canal=-3.42)
    p, q = at(300 - 0.7 * t, -21), at(120, 4)
    cam = Camera((*p, 5.2), (*q, -1.2), 54)
    ex = []
    for k in range(9):
        a, o = 262 - 33 * k, (-9.5 if k % 2 else 9.5) + 2 * math.sin(3 * k)
        x, y = at(a, o)
        ex.append(W.shrimper().moved(rotation(math.degrees(math.atan2(-u[1], -u[0])) + 9 * math.sin(2 * k), 2, (13 if k % 2 else -14) + 3 * math.sin(k)), (x, y, -2.95)))
    return _see(cam, w, h, t, W.sky(15.2), l, Flow(muddy=1.0, rough=0.5, streams=[(*at(340, 0), *at(-20, 0), 9, 4)]), ex, False, wet=1.0)


def refill(t, w, h):
    """Two days later the lake is full, and the barges come up out of it."""
    l = W.land(R=W.CRATER_R, D=62, slump=1, level=0.0)
    cam = Camera((-160 + 0.6 * t, -196, 11), (10, 10, 0), 54)
    ex, rings = [], []
    for q, (x, y, a, b) in enumerate(((-52, -66, 20, 1.6), (34, -8, 75, 4.4), (-22, 52, 130, 6.4), (92, 58, 40, 8.2), (-96, 20, 95, 9.8))):
        u = t - b
        if u < -0.8:
            continue
        z = 5.4 * math.exp(-0.55 * max(u, 0)) * math.cos(1.75 * max(u, 0) - 0.2) * ease(-0.8, 0.5, u) - 14 * (1 - ease(-0.8, 0.5, u))
        nose = 34 * math.exp(-0.7 * max(u, 0)) * math.cos(1.5 * max(u, 0))
        ex.append(W.barge(q).moved(rotation(a, nose, 7 * math.exp(-0.4 * max(u, 0)) * math.sin(2 * u)), (x, y, z)))
        rings.append((x, y, u))
    img = _see(cam, w, h, t, W.sky(9.0), l, Flow(muddy=0.55, rough=0.35, streams=[]), ex, True, later=True)
    for x, y, u in rings:
        for k in range(18):
            r = _hash1(k + 40)
            v = (u - 0.05 * k) / 1.9
            if 0 < v < 1:
                a = 6.283 * r[0]
                puff(img, cam, (x + (12 + 14 * v) * math.cos(a), y + (6 + 8 * v) * math.sin(a), 0.6 + 13 * v * (1 - v) * (0.6 + r[1])), 2.2 + 3.6 * v, (0.82, 0.78, 0.72), 0.5 * (1 - v))
    return img


@lru_cache(maxsize=1)
def _chimney():
    k = [W.block((1.5, 1.2, 4.2), (0, 0, -1.0), (0.36, 0.19, 0.13), "plain"), W.block((1.8, 1.5, 0.35), (0, 0, 3.1), (0.40, 0.24, 0.17), "plain")]
    return Mesh.join(*k)


def now(t, w, h):
    """The lake as it is: calm, and a brick chimney standing in it."""
    l = W.land(R=W.CRATER_R, D=62, slump=1, level=0.0)
    cam = Camera((158 - 0.7 * t, -224, 2.6), (90, 60, 8), 50)
    return _see(cam, w, h, t, W.sky(16.6), l, Flow(rough=0.22), [_chimney().moved(rotation(35), (142, -196, 0))], True, later=True)


# --------------------------------------------------------------------------------------------------------------- a look at it
LOOK_AT = {dawn: (2,), rig_over: (1, 6, 9, 12), rig_gone: (2,), island: (3,), gardens: (3,), rig_night: (3,), rig_lean: (2, 16), headframe: (3,), rooms: (3,), station: (3,), flood: (1, 7), flashes: (0.5, 1.4), far_rooms: (3, 11),
           cage_up: (3, 9.3), johnson: (5,), turning: (3,), whirl: (4, 14), barges: (4,), shore_goes: (3, 7, 13), drains: (1, 7, 13), empty: (3,), air_shaft: (5,), waterfall: (4,), canal: (4,), refill: (3, 9), now: (4,)}


def main(names=(), w=960, h=540, path="renders/peigneur_shots.jpg") -> None:
    import time

    from PIL import Image, ImageDraw

    from explainer.lastten.render3d import develop
    cells = []
    for f, ts in LOOK_AT.items():
        if names and f.__name__ not in names:
            continue
        for t in ts:
            a = time.time()
            im = Image.fromarray(develop(f(t, w, h), vignette=0.16, grain=0.007, seed=1, bloom=0.5)[..., :3])
            ImageDraw.Draw(im).text((8, 6), f"{f.__name__} t={t}  {time.time() - a:.1f} s", fill=(255, 235, 120))
            print(f.__name__, t, round(time.time() - a, 1), flush=True)
            cells.append(im.resize((640, 360)))
    out = Image.new("RGB", (3 * 644, 364 * math.ceil(len(cells) / 3)), (12, 14, 20))
    for i, c in enumerate(cells):
        out.paste(c, (644 * (i % 3), 364 * (i // 3)))
    out.save(path, quality=88)


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])

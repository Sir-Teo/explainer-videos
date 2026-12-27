"""The moving pictures: each a function ``shot(t, w, h)`` of seconds since it began.  See world.py for what is made up in them.
``python -m videos.lastten.mco.shots [names] [seconds]`` draws a sheet of them."""

from __future__ import annotations

from dataclasses import replace
from functools import lru_cache

import numpy as np

from explainer.lastten import apollo as A
from explainer.lastten import orbiter as O
from explainer.lastten.heavens import EARTH, Body, facing, gas, heavens, motes, unit
from explainer.lastten.mars import MARS, body, mars, over
from explainer.lastten.render3d import Mesh, Shade, box, draw_mesh, puff, rotation
from videos.lastten.mco.world import (AHEAD, DAWN, DAYROOM, LAMPS, NIGHT, NIGHTROOM, NOON, aim, bigscreen, cape, desert, ease, hills, loose, people, shake, ship, stars_above)

DRAWN_WITH = ("heavens", "heavens_data", "mars", "orbiter", "apollo", "brush")
TAIL = np.array([0.0, 0.0, -1.62])                                       # where the engine's bell ends, in the ship's own axes


def _sky(cam, w, h, s, planet=None, stars=0.8, more=()):
    img = heavens(cam, w, h, s, list(more), stars)
    if planet is not None:
        mars(img, cam, planet, s)
    return img


def _engine(img, cam, turn, t, power=1.0, at=(0, 0, 0)):
    """The main engine alight: a hot bell, a pale fan that is gone within a few metres."""
    if power <= 0:
        return
    rng = np.random.default_rng(6)
    q = rng.uniform(0, 1, 620) ** 1.3
    b, k = rng.uniform(0, 2 * np.pi, 620), rng.uniform(0, 1, 620) ** 0.5
    r = (0.24 + 2.0 * q) * k
    p = TAIL + np.stack([r * np.cos(b), r * np.sin(b), -5.5 * q], -1)
    flick = 0.92 + 0.08 * np.sin(31 * t) * np.sin(17 * t)
    motes(img, cam, p @ np.asarray(turn).T + at, 0.16 + 0.75 * q, np.stack([0.95 - 0.25 * q, 0.72 - 0.10 * q, 0.62 + 0.30 * q], -1), power * flick * 0.050 * (1 - q) ** 1.6)
    c = np.array([[0, 0, -1.50], [0, 0, -1.40], [0, 0, -1.75]])
    motes(img, cam, c @ np.asarray(turn).T + at, np.array([0.24, 0.16, 0.34]), (1.0, 0.66, 0.38), power * flick * np.array([1.6, 2.2, 0.55]))


# ------------------------------------------------------------------------------------------------------------------ over Mars
def burning(t, w, h):
    """The engine in front, holding the ship back; the planet below."""
    s = (-0.45, -0.72, 0.42)
    cam = aim((6.2 - 0.09 * t, -8.6 - 0.02 * t, 4.6 + 0.03 * t), (1.3, 0.7, -0.35), 50)
    img = _sky(cam, w, h, s, over(34, 236 + 0.10 * t, 330))
    ship(img, cam, s, AHEAD, red=0.8)
    _engine(img, cam, AHEAD, t, float(ease(1.2, 1.9, t)))
    return img


def burning_near(t, w, h):
    """The same from behind and above, towards the edge of the planet."""
    s = (-0.30, 0.80, 0.42)
    cam = aim((-8.0 + 0.10 * t, 5.0, 4.0), (1.6, 0.8, -0.5), 54)
    img = _sky(cam, w, h, s, over(48, 250 + 0.08 * t, 380))
    ship(img, cam, s, AHEAD, red=0.8)
    _engine(img, cam, AHEAD, t, 1.0)
    return img


def occult(t, w, h, at: float = 6.0):
    """From where the Earth is: a spark that slides to the edge of the planet, and goes behind it."""
    s = (-0.62, 0.55, 0.22)
    cam = aim((0, 0, 0), (1, 0.075, 0.118), 13.5)
    b = body((1, 0, 0), 26_000, -12, 60)
    img = _sky(cam, w, h, s, b)
    c = unit(b.at)
    edge = np.arcsin(MARS / 26e6)
    e = edge + 0.0135 * (at - t) / 6.0 + (0.030 * ((at - t) / 6.0) ** 2 if t < at else 0)                # its angle from the planet's middle
    if t < at + 0.05:
        a = np.radians(28 + 3.0 * (at - t))
        d = c + np.tan(e) * (np.cos(a) * np.array([0, 0, 1.0]) + np.sin(a) * np.array([0, 1.0, 0]))
        k = float(np.clip((at - t) / 0.12, 0, 1))
        motes(img, cam, (unit(d) * 2.4e7)[None], 9_500.0, (1.0, 0.86, 0.66), 2.6 * k)
        motes(img, cam, (unit(d) * 2.4e7)[None], 42_000.0, (1.0, 0.62, 0.36), 0.30 * k)
    return img


def empty(t, w, h):
    """The other edge, where it ought to come out."""
    s = (-0.62, 0.55, 0.22)
    cam = aim((0, 0, 0), (1, -0.088 + 0.0004 * t, 0.100), 13.5)
    return _sky(cam, w, h, s, body((1, 0, 0), 26_000, -12, 60 - 0.05 * t))


def planet(t, w, h):
    """Mars, whole."""
    s = (-0.80, -0.52, 0.22)
    cam = aim((0, 0, 0), (1, 0.10, 0.0), 40)
    return 1.1 * _sky(cam, w, h, s, body((1, -0.02, 0), 13_600 - 30 * t, 14, -58 - 0.55 * t))


def planet_low(t, w, h):
    """Its long shadows: volcanoes, and the edge of night."""
    s = (0.28, -0.86, 0.38)
    cam = aim((0, 0, 0), (1.0, 0.22, -0.62), 58)
    return 1.15 * _sky(cam, w, h, s, over(4, 232 + 0.10 * t, 900))


def nearing(t, w, h):
    """The ship from behind, and what it has come for."""
    s = (-0.62, -0.60, 0.40)
    cam = aim((-10.5, -4.6 - 0.10 * t, 2.8), (0.6, 1.9, 0.10), 50)
    img = _sky(cam, w, h, s, body((1.0, 0.70, -0.16), 17_500 - 230 * t, 25, -80))
    ship(img, cam, s, rotation(168))
    return img


LIMB = 58.0                                                             # degrees north, where the pictures of heights are taken


def limb(t, w, h):
    """The edge of Mars from the side, held still, to measure heights against: 330 km from the bottom of the frame to the top."""
    s = (-0.80, 0.42, 0.42)
    far_ = 21_000_000.0
    fov = 2 * np.degrees(np.arctan(330_000 * 16 / 9 / 2 / far_))
    cam = aim((-far_, 0, 0), (0, 0, 0), fov)
    turn = facing(LIMB, 20 - 0.02 * t, (0, 0, 1), (-1, 0, 0))
    b = Body("mars", (0, 0, -MARS - 118_000.0), MARS, turn)
    img = _sky(cam, w, h, s, b, 0.7)
    return img


# ------------------------------------------------------------------------------------------------------------------- on the way
def cruise(t, w, h):
    """Between the planets, in sunlight."""
    s = (0.62, -0.60, 0.50)
    cam = aim((9.4 - 0.07 * t, -5.4 - 0.10 * t, 2.8), (0, 1.0, 0.05), 48)
    img = _sky(cam, w, h, s)
    ship(img, cam, s)
    return img


def front(t, w, h):
    """Square on, to point at: the box on one side, the wing on the other."""
    s = (0.80, -0.38, 0.46)
    cam = aim((14.0, 0.9 + 0.02 * t, 0.6), (0, 1.05, 0.0), 36)
    img = _sky(cam, w, h, s)
    ship(img, cam, s)
    return img


def small(t, w, h):
    """A long way off, by itself."""
    s = (0.72, -0.62, 0.42)
    cam = aim((27.0 + 0.4 * t, -19.0, 6.0), (0, 4.0, -1.0), 40)
    q = facing(10, 60, unit((34, -26, 8)))
    img = _sky(cam, w, h, s, None, 1.0, [Body("earth", tuple(unit((-1.0, 1.10, -0.10)) * 0.9e9), EARTH * 1.6, q)])
    ship(img, cam, s, rotation(-18))
    return img


def firing(t, w, h):
    """The little thrusters at the lower corners, one short puff after another."""
    s = (0.55, -0.62, 0.55)
    cam = aim((5.6 - 0.05 * t, -4.6, -2.9 + 0.03 * t), (0.15, 0.35, -0.45), 48)
    img = _sky(cam, w, h, s)
    r = rotation(0, 0.25 * np.sin(0.8 * t), 0.4 * np.sin(0.5 * t))
    ship(img, cam, s)
    for k, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        at = np.array([x * 0.96, y * 0.86, -0.98])
        s0 = (t - 0.6 - 0.35 * k) % 1.4
        if t < 0.6 + 0.35 * k:
            continue
        rng = np.random.default_rng(int(17 * k + (t - 0.6 - 0.35 * k) // 1.4))
        n = 170
        d = rng.standard_normal((n, 3)) * [0.20, 0.20, 0.10] + [0, 0, -1]
        v = rng.uniform(1.5, 7.0, n)
        age = np.clip(s0 - rng.uniform(0, 0.16, n), 0, None)
        p = at + d * (v * age)[:, None]
        motes(img, cam, p, 0.04 + 0.42 * age, (0.80, 0.88, 1.0), 0.32 * (age > 0) * np.exp(-3.2 * age) / (1 + 2.5 * age))
        motes(img, cam, at[None], 0.09, (0.85, 0.92, 1.0), 1.3 * float(s0 < 0.16))
    return img


def silver(t, w, h):
    """Close along the wing."""
    s = (0.72, -0.30, 0.62)
    cam = aim((3.6, 4.3 - 0.10 * t, -2.8 + 0.20 * t), (0, 1.75, 0.3 + 0.10 * t), 50)
    img = _sky(cam, w, h, s)
    ship(img, cam, s, power=0.62)
    return img


# -------------------------------------------------------------------------------------------------------------------- the ground
def liftoff(t, w, h):
    """The eleventh of December 1998."""
    z = 0.5 * 5.2 * max(0.0, t - 0.8) ** 2
    look = np.array((0, 0, 24 + 0.88 * z)) + shake(6 * t, 0.25)
    cam = aim((-150, -205, 9), look, 34)
    img = cape(cam, w, h, NOON)
    draw_mesh(img, cam, O.gantry(), NOON, 2)
    rng = np.random.default_rng(1)
    for k in range(300):                                                 # smoke along the ground
        born = 4.4 * k / 300 - 0.4
        s = t - born
        if s <= 0:
            continue
        side = 1 if k % 2 else -1
        x = side * (5 + 24 * s ** 0.72 * rng.uniform(0.4, 1.1)) + rng.normal(0, 3)
        puff(img, cam, (x, rng.normal(0, 10), 1 + 5 * s ** 0.8 * rng.uniform(0.2, 1.2)), 5 + 6.5 * s ** 0.75, tuple(np.array([0.95, 0.92, 0.88]) * rng.uniform(0.75, 1.05)), 0.34)
    trail = np.arange(0, max(0.0, z - 8), 3.0)
    for q in trail[-46:]:
        r2 = np.random.default_rng(int(q))
        old = t - 0.8 - np.sqrt(2 * q / 5.2)
        puff(img, cam, (r2.normal(0, 1.2), r2.normal(0, 1.2), q - 3), 2.4 + 3.6 * old ** 0.8, tuple(np.array([0.97, 0.94, 0.90]) * r2.uniform(0.85, 1.05)), 0.42)
    draw_mesh(img, cam, O.delta().moved(None, (0, 0, z)), NOON, 2)
    if t > 0.1:
        q = rng.uniform(0, 1, 420)
        long = 6 + min(34, 0.9 * z + 16 * min(1, t))
        p = np.stack([rng.normal(0, 1, 420) * (1.1 + 2.2 * q), rng.normal(0, 1, 420) * (1.1 + 2.2 * q), z - 1 - long * q - 2 * ((3 * t + 9 * rng.uniform(0, 1, 420)) % 1)], -1)
        p[:, 2] = np.maximum(p[:, 2], -0.5)
        motes(img, cam, p, 1.0 + 1.9 * q, np.stack([np.ones_like(q), 0.76 - 0.30 * q, 0.42 - 0.28 * q], -1), min(1, 3 * t) * 0.62 * (1 - 0.8 * q))
    return img


def _dish(img, cam, up, turn, sky, soft=True):
    m = O.antenna(up).moved(rotation(turn))
    draw_mesh(img, cam, hills(), sky, 2)
    draw_mesh(img, cam, m, sky, 2, shade=Shade(m, unit(sky.sun), 1800) if soft else None)


def listening(t, w, h):
    """A great dish at night, turned to one point in the sky."""
    cam = aim((-46 + 0.3 * t, -150, 7.0), (12, 0, 45 + 0.12 * t), 58)
    img = desert(cam, w, h, NIGHT)
    stars_above(img, cam, 1.1)
    _dish(img, cam, 38, 24, LAMPS)
    return img


def listening_near(t, w, h):
    """Up into the face of it."""
    cam = aim((64, -52 + 0.4 * t, 5.0), (3, 2, 44), 62)
    img = desert(cam, w, h, NIGHT)
    stars_above(img, cam, 1.1)
    _dish(img, cam, 38, -30, LAMPS)
    return img


def dawn(t, w, h):
    """And still nothing, by daylight."""
    cam = aim((-150, -78 + 0.5 * t, 9.0), (8, 6, 44), 50)
    img = desert(cam, w, h, DAWN)
    _dish(img, cam, 32, 60, DAWN)
    return img


# --------------------------------------------------------------------------------------------------------------------- the rooms
def _room(t, w, h, cam, sky, bad=0.0, uneasy=0.0, screen="way", empty=0.15, seed=0):
    img = np.empty((h, w, 3), np.float32)
    img[:] = (0.03, 0.03, 0.032)
    draw_mesh(img, cam, Mesh.join(O.office(bad), bigscreen(screen), people(t, uneasy=uneasy, empty=empty, seed=seed)), sky, 2, fog=False)
    return img


def pasadena(t, w, h):
    """The room at night, everybody at a screen."""
    return _room(t, w, h, aim((-2.2 + 0.07 * t, 2.6 - 0.08 * t, 2.15), (6.0, -0.4, 1.05), 58), NIGHTROOM)


def pasadena_uneasy(t, w, h):
    """The same room with a flat line on the wall."""
    return _room(t, w, h, aim((-1.8 + 0.06 * t, -2.9 + 0.09 * t, 1.95), (6.0, 0.6, 1.15), 54), NIGHTROOM, 0.6, 1.0, "flat")


def pasadena_low(t, w, h):
    """Among the desks, waiting."""
    return _room(t, w, h, aim((-1.9, -1.15 + 0.06 * t, 1.62), (6.0, 0.8, 1.20), 46), NIGHTROOM, 0.6, 0.6, "flat")


def denver(t, w, h):
    """Another room, by day, thirteen hundred kilometres away."""
    return _room(t, w, h, aim((-2.0, 3.9 - 0.07 * t, 1.80), (4.5, -1.3, 0.75), 58), DAYROOM, seed=3, empty=0.25)


def alone(t, w, h):
    """One desk late in the evening, over somebody's shoulder."""
    cam = aim((-1.35 + 0.035 * t, 0.66, 1.52), (0.75, -0.06, 0.92), 50)
    img = np.empty((h, w, 3), np.float32)
    img[:] = (0.012, 0.013, 0.017)
    m = Mesh.join(O.desk(5, ("dots", "list"), 0.8, 1.05), box((0.1, 9, 3.2), (3.2, 0, 1.6), (0.20, 0.20, 0.21)), box((9, 9, 0.05), (0, 0, -0.03), (0.09, 0.09, 0.10)),
                  O.person(41, 0.15, 3.0 * round(5 * np.sin(0.4 * t) / 3)).moved(rotation(-4), (-0.10, -0.16, 0)))
    draw_mesh(img, cam, m, NIGHTROOM, 2, fog=False)
    return img


# ---------------------------------------------------------------------------------------------------------------- what may have been
def _heat(img, cam, mesh: Mesh, t, k, seed=0, n=1500, long=26.0):
    """The air burning on whatever is in front, and streaming back from it (flight is to +x)."""
    if k <= 0:
        return
    rng = np.random.default_rng(90 + seed)
    v = mesh.v[rng.integers(0, len(mesh.v), n)]
    age = (rng.uniform(0, 1, n) + t * rng.uniform(0.9, 1.7, n)) % 1.0
    p = v + np.stack([-long * age ** 1.25, rng.normal(0, 0.5, n) * age, rng.normal(0, 0.5, n) * age], -1)
    motes(img, cam, p, 0.16 + 0.95 * age, np.stack([np.ones(n), 0.60 - 0.34 * age, 0.40 - 0.24 * age], -1), k * 0.055 * (1 - age) ** 1.5)
    ahead = np.flatnonzero(mesh.n[:, 0] > 0.55)                              # what faces the wind
    f = mesh.v[ahead[rng.integers(0, len(ahead), 520)]] + [0.10, 0, 0] if len(ahead) else mesh.v[:1]
    motes(img, cam, f, 0.15, (1.0, 0.72, 0.50), k * 0.10)
    z = (rng.uniform(0, 1, 90) + 1.9 * t) % 1.0
    motes(img, cam, v[:90] + np.stack([-1.4 * long * z, rng.normal(0, 1.2, 90) * z, rng.normal(0, 1.2, 90) * z], -1), 0.03, (1.0, 0.75, 0.4), k * 1.7 * (1 - z), 0.8)


def _hot(img, cam, mesh, s, k):
    """The ship in the light of its own fire, which stands in front of it."""
    c = np.array([1.0, 0.56, 0.28])
    sky = replace(A.space((0.90, -0.42, 0.12)), light=tuple(0.55 + 1.5 * k * c), shade=tuple(np.array([0.13, 0.10, 0.085]) + 0.12 * k * c))
    draw_mesh(img, cam, mesh, sky, 2, fog=False, shade=Shade(mesh, unit((0.90, -0.42, 0.12)), 1000))


def _low(t, w, h, cam, km=62.0):
    s = unit((0.97, 0.22, 0.10))
    return s, _sky(cam, w, h, s, over(68, 40 + 0.55 * t, km), 0.8)


def skim(t, w, h):
    """The first touch: a thin glow along the edges."""
    cam = aim(np.array((-6.4, -7.6, 2.9 + 0.04 * t)) + shake(9 * t, 0.012 + 0.03 * float(ease(2, 9, t))), (0.8, 0.8, 0.1), 50)
    s, img = _low(t, w, h, cam)
    r = AHEAD
    m, k = O.orbiter(0).moved(r), float(ease(0.5, 9.0, t))
    _hot(img, cam, m, s, 0.7 * k)
    _engine(img, cam, r, t, 0.8 * (1 - 0.6 * float(ease(5, 10, t))))
    _heat(img, cam, m, t, 0.55 * k)
    return img


@lru_cache(maxsize=1)
def _pieces():
    return O.bus(), Mesh.join(O.arm(), O.panel(1)), O.panel(0), O.panel(2)


def torn(t, w, h, at: float = 3.4):
    """The wing holds more air than the box: it drags the ship round, and goes."""
    s0 = t - at
    cam = aim(np.array((-5.2, -9.4, 2.9)) + shake(12 * t, 0.05 + 0.05 * float(np.exp(-max(0, s0)))), (0.2, 0.7, 0.0), 54)
    s, img = _low(t, w, h, cam, 58)
    yaw = 26 * float(ease(0.2, at, t)) ** 2 + (20 * s0 if s0 > 0 else 0)
    r = rotation(yaw, 0.35 * yaw, 0.5 * yaw) @ AHEAD
    b, a1, a2, a3 = _pieces()
    if s0 <= 0:
        m = Mesh.join(b, O.wing(0)).moved(r)
        _hot(img, cam, m, s, 1.0)
        _heat(img, cam, m, t, 0.75, n=1900)
        return img
    slow = 1 - np.exp(-0.9 * s0)
    m = b.moved(rotation(yaw + 30 * s0, 40 * s0, 24 * s0) @ AHEAD, (1.2 * slow, -0.6 * s0, -0.25 * s0))
    parts = [(m, 0.8, 1)]
    r0 = rotation(26, 9.1, 13) @ AHEAD
    for q, (p, v, spin) in enumerate(((a1, (-7.0, 2.0, 0.5), (150, 90, 60)), (a2, (-8.5, 1.0, -1.3), (-90, 170, 40)), (a3, (-10.0, 2.6, 1.8), (120, -140, 110)))):
        c = p.v.mean(0)
        m2 = p.moved(None, tuple(-c)).moved(rotation(*(np.array(spin) * s0)) @ r0, tuple(r0 @ c + np.array(v) * s0 * (0.4 + 0.6 * slow)))
        parts.append((m2, 0.9 * np.exp(-0.25 * s0), 2 + q))
    for p, _, _ in sorted(parts, key=lambda q: -np.linalg.norm(q[0].v.mean(0) - np.array(cam.eye))):
        _hot(img, cam, p, s, 0.9)
    for p, k, q in parts:
        _heat(img, cam, p, t, k, q, 750, 22)
    rng = np.random.default_rng(4)
    d = rng.standard_normal((420, 3)) * [3.0, 1.6, 1.6] + [-6.0, 1.0, 0]
    flick = 0.5 + 0.5 * np.sin(rng.uniform(6, 20, 420) * s0 + rng.uniform(0, 6, 420))
    motes(img, cam, r0 @ np.array([0, 1.2, 0]) + d * s0 * rng.uniform(0.3, 1.4, (420, 1)), 0.028, (1.0, 0.82, 0.6), 1.5 * flick * np.exp(-0.5 * s0), 0.8)
    if s0 < 0.5:
        motes(img, cam, (r0 @ np.array([0, 0.9, 0]))[None], 0.7 + 3 * s0, (1.0, 0.78, 0.5), 1.0 * np.exp(-8 * s0))
    return img


def streak(t, w, h):
    """From far away: a scratch of light along the edge of Mars, and then several."""
    s = unit((0.93, 0.34, 0.09))
    cam = aim((0, 0, 0), (1.0, -0.02, -0.27), 40)
    img = _sky(cam, w, h, s, over(70, 20, 210), 1.0)
    rng = np.random.default_rng(3)
    n = 13
    split = 2.6
    for q in range(n):
        lag, side, drop = (0, 0, 0) if q == 0 else (rng.uniform(4e3, 7e4), rng.normal(0, 6e3), rng.uniform(0, 1.0))
        s1 = max(0.0, t - split)
        x = 1.05e6
        y = 5.2e5 - 9.0e4 * t + lag * (1 - np.exp(-0.5 * s1))
        z = -210e3 + 62e3 - drop * 2.6e3 * s1 ** 1.6 - (x * x + y * y) / (2 * MARS)
        k = np.clip(t / 1.2, 0, 1) * (1.0 if q == 0 else 0.55 * np.clip(s1 * 1.5, 0, 1)) * np.exp(-(0.10 if q == 0 else rng.uniform(0.15, 0.5)) * s1)
        a = np.linspace(0, 1, 90)
        back = 1.3e5 * a * min(1.0, 0.2 + t / 3)
        p = np.stack([np.full(90, x), y + side + back, z + 0.03 * back], -1)
        motes(img, cam, p, 1500.0 + 2600 * a, np.stack([np.ones(90), 0.80 - 0.42 * a, 0.62 - 0.45 * a], -1), k * 0.95 * (1 - a) ** 2)
        motes(img, cam, p[:1], 4200.0, (1.0, 0.90, 0.75), 1.5 * k)
    return img


def adrift(t, w, h):
    """Or this: what was left of it, out again on the other side."""
    s = (0.30, -0.70, 0.45)
    cam = aim((10.0, -9.0 - 0.10 * t, 2.8), (0.2, 0.6, 0.3), 46)
    img = _sky(cam, w, h, s, body((-1.0, 1.05, -0.10), 30_000 + 500 * t, 10, 100), 1.0)
    m = O.bus()
    a = np.radians(9.0 * t)
    r = rotation(14 + 5.0 * t, 30) @ np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
    m = Mesh.join(m, O.arm())
    m = Mesh(m.v, m.f, m.n, m.c * np.array([0.42, 0.36, 0.32]), m.s * 0.4, m.o, m.m).moved(r)
    loose(img, cam, m, s, 0.1)
    return img


# --------------------------------------------------------------------------------------------------------------------- afterwards
@lru_cache(maxsize=1)
def _later():
    """Mars Reconnaissance Orbiter, roughly: a big dish, two wings, a telescope."""
    w = O.WHITE
    k = [box((2.0, 1.7, 2.6), (0, 0, 0), (0.30, 0.28, 0.27), 0.4), A.dish((0.2, 0, 2.6), (0.35, 0, 1.0), 1.5, w, 0.30), A.rod((0, 0, 1.3), (0.2, 0, 2.6), 0.10, O.GREY), box((2.1, 1.8, 0.3), (0, 0, -0.9), O.GOLD, 0.7),
         A.turned([(0, 0.45), (1.5, 0.45), (1.6, 0.40)], (0.12, 0.12, 0.13), 0.4, 28).moved(rotation(0, -90), (0.3, 0, -1.2)), box((0.4, 0.3, 0.3), (0.7, -0.6, -1.5), w), box((0.3, 0.3, 0.3), (0.7, 0.6, -1.5), (0.7, 0.6, 0.3), 0.5)]
    for s in (-1, 1):
        rng = np.random.default_rng(8)
        k += [A.rod((0, 0.8 * s, 0.4), (0, 1.5 * s, 0.7), 0.07, O.GREY)]
        k.append(Mesh.join(box((0.04, 5.3, 2.5), (0, 0, 0), (0.05, 0.05, 0.06), 0.3), O.tiles((0.025, -2.6, -1.2), (0, 5.2, 0), (0, 0, 2.4), 36, 18, lambda i, j: np.array([0.020, 0.034, 0.095]) * rng.uniform(0.7, 1.5), 0.05, 0.85)).moved(rotation(0, 0, -s * 14), (0, 4.1 * s, 1.1)))
    return Mesh.join(*k)


def later(t, w, h):
    """The one that came afterwards."""
    s = unit((0.62, -0.55, 0.56))
    cam = aim((9.5, -11.5 - 0.10 * t, 6.0), (0, 0.6, 0.3), 56)
    img = _sky(cam, w, h, s, over(12, 285 + 0.12 * t, 300))
    loose(img, cam, _later(), s, 0.8, 0.62)
    return img


def sundown(t, w, h):
    """The edge of Mars at the end of a day."""
    dip = np.arccos(MARS / (MARS + 240e3))
    low = -dip + 0.050 - 0.0034 * t
    s = unit((np.cos(low), 0.13, np.sin(low)))
    cam = aim((0, 0, 0), (1.0, 0.04, -0.33), 46)
    img = _sky(cam, w, h, s, over(66, 95 + 0.05 * t, 240), 1.0)
    k = float(np.clip((low + dip) / 0.0035 + 0.5, 0, 1))
    motes(img, cam, (s * 1e7)[None], 2.6e4, (1.0, 0.95, 0.88), 14.0 * k)
    motes(img, cam, (s * 1e7)[None], 2.2e5, (1.0, 0.72, 0.52), 0.55 * k)
    motes(img, cam, (s * 1e7)[None], 1.1e6, (0.75, 0.62, 0.62), 0.09 * k)
    return 1.1 * img


ALL = {f.__name__: f for f in (burning, burning_near, occult, empty, planet, planet_low, nearing, limb, cruise, front, small, firing, silver, liftoff, listening, listening_near, dawn, pasadena, pasadena_uneasy, pasadena_low, denver, alone,
                               skim, torn, streak, adrift, later, sundown)}


if __name__ == "__main__":
    import sys
    import time
    from pathlib import Path

    from PIL import Image

    from explainer.lastten.render3d import develop
    names = [n for n in sys.argv[1:] if n in ALL] or list(ALL)
    at = [float(n) for n in sys.argv[1:] if n not in ALL] or [1.0, 6.0]
    W, H = 640, 360
    sheet = Image.new("RGB", (W * 3, H * -(-len(names) * len(at) // 3)))
    for k, (n, t) in enumerate((n, t) for n in names for t in at):
        a = time.time()
        im = Image.fromarray(develop(ALL[n](t, W, H), vignette=0.16, grain=0.007, bloom=0.5)[..., :3])
        print(n, t, round(time.time() - a, 2))
        sheet.paste(im, (k % 3 * W, k // 3 * H))
    Path("renders").mkdir(exist_ok=True)
    sheet.save(f"renders/mco_shots{'_' + names[0] if len(names) < len(ALL) else ''}.jpg", quality=90)

"""The world the Gimli film flies through, for ``explainer.lastten.render3d``: the old airfield, the prairie, the lake.

Metres; the runway they landed on (32 left) runs along +x from its near end at the origin, +y is to the left of a pilot landing, z is
up.  East is therefore ahead-right turned: the runway heads 320 degrees.  The runway's length and the touchdown point are the inquiry's;
the second runway, the drag strip's rails, the tents and the shore are placed to give the report's description, not surveyed."""

from __future__ import annotations

import math

import numpy as np
from numba import njit

from explainer.lastten.render3d import Mesh, Sky, _hash, box, fbm, make_backdrop, smooth, tent

from .compute import GIMLI, RED_LAKE, RUNWAY_FT, RUNWAY_HEADING, sun

LONG = RUNWAY_FT * 0.3048       # 2,195 m
WIDE = 61.0
STRIP = (860.0, 1400.0)         # the drag strip on the runway's far half
CAMP = (1440.0, 1900.0)         # tents and caravans just beyond it
_H = math.radians(RUNWAY_HEADING)
EAST, NORTH = (math.sin(_H), -math.cos(_H)), (math.cos(_H), math.sin(_H))      # as (x, y) of this frame
E0, E1, N0, N1 = EAST[0], EAST[1], NORTH[0], NORTH[1]


def direction(azimuth: float, elevation: float) -> tuple:
    """A compass direction (degrees from north) as a unit vector of the runway's frame."""
    a, e = math.radians(azimuth), math.radians(elevation)
    east, north = math.sin(a) * math.cos(e), math.cos(a) * math.cos(e)
    return (east * E0 + north * N0, east * E1 + north * N1, math.sin(e))


@njit(cache=True)
def _shore(n: float) -> float:
    """Metres east of the airfield to the lake's western shore, at ``n`` metres north."""
    return 3300.0 + 700.0 * (fbm(n / 5200, 0.3, 21, 3.0) - 0.5) * 2 + 0.0


@njit(cache=True)
def _strip(e: float, half: float, foot: float) -> float:
    """How much of a pixel ``foot`` metres wide a line of half-width ``half`` at distance ``e`` covers."""
    f = max(foot, 0.05)
    a, b = max(-half, e - f / 2), min(half, e + f / 2)
    return max(0.0, b - a) / f


@njit(cache=True)
def ground(x, y, d, foot, out):
    e, n = x * E0 + y * E1, x * N0 + y * N1
    shore = _shore(n)
    if e > shore:
        w = 0.5 + 0.5 * fbm(e / 60, n / 25, 5, max(0.0, min(3.0, np.log2(max(1.0, 60 / foot)))))
        far = smooth(0, 900, e - shore)
        out[0], out[1], out[2] = 0.36 - 0.10 * far + 0.10 * (w - 0.7), 0.40 - 0.08 * far + 0.10 * (w - 0.7), 0.46 - 0.04 * far + 0.10 * (w - 0.7)
        sand = _strip(e - shore, 14, foot)
        out[0] += (0.72 - out[0]) * sand
        out[1] += (0.62 - out[1]) * sand
        out[2] += (0.46 - out[2]) * sand
        return
    # the prairie's section roads, a mile apart, and the fields between them
    mile = 1609.0
    i, j = int(np.floor(e / mile)), int(np.floor(n / mile))
    fe, fn = e - i * mile, n - j * mile
    a = int(fe / (mile / 2)) + 2 * int(fn / (mile / (1 + int(3 * _hash(i, j, 9)))))
    k = _hash(i * 7 + a, j * 13 + a, 4)
    if k < 0.30:
        c0, c1, c2 = 0.62, 0.52, 0.18                       # canola and ripening grain
    elif k < 0.62:
        c0, c1, c2 = 0.26, 0.36, 0.15
    elif k < 0.85:
        c0, c1, c2 = 0.36, 0.42, 0.18
    else:
        c0, c1, c2 = 0.13, 0.21, 0.11                       # woods
    t = fbm(e / 210, n / 210, 11, max(0.0, min(5.0, np.log2(max(1.0, 420 / foot)))))
    s = 0.72 + 0.56 * t
    road = max(_strip(min(fe, mile - fe), 6, foot), _strip(min(fn, mile - fn), 6, foot))
    near = -2600 < x < 3600 and -1500 < y < 1300
    if near:                                                # the airfield's own grass
        g = 1 - smooth(1100, 1500, abs(y + 100)) if abs(y + 100) > 1100 else 1.0
        g *= 1 - smooth(1900, 2600, abs(x - 700)) if abs(x - 700) > 1900 else 1.0
        c0, c1, c2 = c0 + (0.38 - c0) * g, c1 + (0.40 - c1) * g, c2 + (0.20 - c2) * g
        road *= 1 - g
    out[0] = c0 * s + (0.58 - c0 * s) * road
    out[1] = c1 * s + (0.53 - c1 * s) * road
    out[2] = c2 * s + (0.44 - c2 * s) * road
    if not near:
        return
    # two parallel runways, the taxiways between them and the apron
    patch = 0.88 + 0.24 * fbm(x / 9, y / 9, 31, max(0.0, min(4.0, np.log2(max(1.0, 18 / foot)))))
    for centre, half, long, tone in ((0.0, WIDE / 2, LONG, 0.47), (-215.0, 23.0, LONG, 0.40)):
        c = _strip(y - centre, half, foot) * _strip(x - long / 2, long / 2, foot * 2)
        if c > 0:
            v = tone * patch
            joint = max(_strip(np.mod(x, 15.0) - 7.5, 0.12, foot), _strip(np.mod(y - centre, 15.0) - 7.5, 0.12, foot))
            v *= 1 - 0.35 * joint
            q = 0.0
            q = max(q, _strip(y - centre, 0.5, foot) * (1.0 if np.mod(x, 60) < 36 else 0.0) * 0.55)
            q = max(q, _strip(abs(y - centre) - half + 1.6, 0.45, foot) * 0.6)
            if 12 < x < 58:                                 # what is left of the threshold's bars
                q = max(q, 0.55 * _strip(np.mod(y - centre, 5.6) - 2.8, 1.0, foot) * (abs(y - centre) < half - 3))
            if centre == 0.0 and 100 < x < 990:             # old rubber
                v *= 1 - 0.22 * np.exp(-((abs(y) - 5) / 5) ** 2)
            if centre == 0.0 and STRIP[0] < x < STRIP[1]:   # the drag strip's two black lanes
                v *= 1 - 0.40 * _strip(abs(y) - 5.0, 3.4, foot)
                q = max(q, 0.8 * _strip(x - STRIP[0] - 6, 1.0, foot) * (abs(y) < 10))
            for m in range(3):
                target = 0.72 + (0.70 - 0.72) * m
                bright = v * (1.04 - 0.04 * m) * (1 - q) + target * q
                out[m] = out[m] * (1 - c) + bright * c
    for tx in (20.0, 760.0, 1480.0, LONG - 20):
        c = _strip(x - tx, 11, foot) * (1.0 if -215 < y < -WIDE / 2 else 0.0)
        for m in range(3):
            out[m] = out[m] * (1 - c) + (0.38 - 0.015 * m) * patch * c
    if 500 < x < 1250 and -620 < y < -330:
        for m in range(3):
            out[m] = (0.42 - 0.015 * m) * patch


backdrop = make_backdrop(ground)


def evening(hour: float = 20.63, at=GIMLI, **kw) -> Sky:
    """The light at ``hour`` o'clock (CDT) on 23 July 1983: the sun where it stood."""
    el, az = sun(*at, hour)
    s = dict(sun=direction(az, el), zenith=(0.13, 0.30, 0.62), horizon=(1.02, 0.74, 0.48), haze=(0.86, 0.70, 0.58),
             glow=(1.05, 0.74, 0.42), light=(1.25, 0.92, 0.62), shade=(0.42, 0.46, 0.60), see=38_000.0)
    s.update(kw)
    return Sky(**s)


def cruise(hour: float = 20.17, **kw) -> Sky:
    """High over Red Lake: darker air above, a floor of cloud below."""
    s = dict(at=RED_LAKE, zenith=(0.03, 0.10, 0.32), horizon=(0.98, 0.68, 0.44), haze=(0.72, 0.62, 0.62), light=(1.12, 0.86, 0.66),
             shade=(0.34, 0.40, 0.58), cloud_top=3000.0, cover=0.86, see=110_000.0)
    s.update(kw)
    return evening(hour, **s)


def _camp() -> Mesh:
    rng = np.random.default_rng(1983)
    paint = [(0.80, 0.30, 0.18), (0.20, 0.42, 0.66), (0.86, 0.70, 0.25), (0.30, 0.55, 0.35), (0.88, 0.86, 0.80)]
    parts = []
    for x in np.arange(CAMP[0], CAMP[1], 17.0):
        for y in np.arange(-26, 27, 10.5):
            if rng.random() < 0.16:
                continue
            at = (x + rng.uniform(-3, 3), y + rng.uniform(-2, 2), 0)
            kind = rng.random()
            c = paint[rng.integers(len(paint))]
            if kind < 0.42:
                parts.append(tent((3.0, 4.0, 2.1), at, c))
            elif kind < 0.72:
                parts.append(box((6.4, 2.4, 2.3), (at[0], at[1], 1.55), (0.90, 0.88, 0.83)))
                parts.append(box((6.45, 2.45, 0.35), (at[0], at[1], 1.35), c))
            else:
                parts.append(box((4.6, 1.8, 0.75), (at[0], at[1], 0.65), c, 0.3))
                parts.append(box((2.4, 1.6, 0.6), (at[0] - 0.2, at[1], 1.3), (0.10, 0.12, 0.15), 0.5))
    return Mesh.join(*parts)


def _people(xs, ys, seed) -> Mesh:
    """Standing figures: legs, a body, a head, turned as they like."""
    from explainer.lastten.render3d import surface
    rng = np.random.default_rng(seed)
    th = np.linspace(0, 2 * np.pi, 13)
    parts = []

    def turned(x, y, rows, color, wide=1.0):
        p = [np.stack([x + r * np.cos(th), y + wide * r * np.sin(th), np.full(13, z)], 1) for z, r in rows]
        parts.append(surface(np.array(p), color, 0.03, flip=True))

    for x, y in zip(xs, ys):
        c = [(0.62, 0.20, 0.18), (0.20, 0.30, 0.52), (0.80, 0.76, 0.66), (0.25, 0.40, 0.32), (0.75, 0.58, 0.25)][rng.integers(5)]
        for side in (-0.10, 0.10):
            turned(x, y + side, ((0.0, 0.07), (0.45, 0.085), (0.88, 0.10)), (0.13, 0.15, 0.24))
        turned(x, y, ((0.84, 0.13), (1.1, 0.13), (1.38, 0.16), (1.46, 0.10), (1.50, 0.05)), c, 1.45)
        for side in (-0.27, 0.27):
            turned(x, y + side, ((0.86, 0.04), (1.1, 0.05), (1.42, 0.06)), c)
        a = np.linspace(0, np.pi, 9)
        turned(x, y, tuple((1.63 - 0.13 * np.cos(q), 0.105 * np.sin(q) + 0.001) for q in a), (0.72, 0.53, 0.42))
        turned(x - 0.02, y, tuple((1.66 - 0.115 * np.cos(q), 0.108 * np.sin(q) + 0.001) for q in a[4:]), (0.20, 0.13, 0.09))
    return Mesh.join(*parts)


def _rail() -> Mesh:
    """The guard rail down the middle of the drag strip."""
    a, b = STRIP
    posts = [box((0.16, 0.16, 0.75), (x, 0, 0.37), (0.45, 0.45, 0.46)) for x in np.arange(a, b + 1, 8)]
    beams = [box((8.0, 0.09, 0.32), (x + 4, 0, 0.62), (0.80, 0.81, 0.82), 0.3) for x in np.arange(a, b, 8)]
    return Mesh.join(*posts, *beams)


def _hangars() -> Mesh:
    return Mesh.join(*[box((62, 46, 13), (x, -395, 6.5), c) for x, c in ((610, (0.62, 0.60, 0.55)), (720, (0.55, 0.54, 0.50)),
                                                                          (830, (0.66, 0.63, 0.57)))],
                     box((14, 14, 21), (930, -350, 10.5), (0.75, 0.73, 0.68)))


def _trees() -> Mesh:
    rng = np.random.default_rng(7)
    parts = []
    for _ in range(420):
        x, y = rng.uniform(-900, 3000), rng.choice([rng.uniform(170, 420), rng.uniform(-760, -640)])
        h = rng.uniform(6, 13)
        for k in range(2):
            r = h * (0.30 - 0.1 * k)
            th = np.linspace(0, 2 * np.pi, 8)
            ring = [np.stack([x + q * np.cos(th), y + q * np.sin(th), np.full(8, z)], 1) for q, z in ((r, h * (0.12 + 0.3 * k)), (0.01, h * (0.62 + 0.38 * k)))]
            from explainer.lastten.render3d import surface
            parts.append(surface(np.array(ring), (0.13, 0.22, 0.10), 0.0, flip=True))
    return Mesh.join(*parts)


_made: dict = {}


def things() -> list[Mesh]:
    """What stands on the airfield, far to near for someone landing."""
    if not _made:
        rng = np.random.default_rng(3)
        n = 34
        _made["all"] = [_trees(), _hangars(), Mesh.join(_camp(), _people(rng.uniform(1425, 1890, n), rng.uniform(-24, 24, n), 5),
                                                       _people(rng.uniform(1000, 1400, 14), rng.choice([-26.0, 26.0], 14) + rng.uniform(-3, 3, 14), 6), _rail())]
    return _made["all"]


# ------------------------------------------------------------------------------------------------- an airport's apron
@njit(cache=True)
def apron(x, y, d, foot, out):
    """Concrete slabs, a taxi line and the grass beyond."""
    p = 0.86 + 0.28 * fbm(x / 7, y / 7, 12, max(0.0, min(5.0, np.log2(max(1.0, 14 / foot)))))
    v = 0.36 * p
    v *= 1 - 0.45 * max(_strip(np.mod(x, 7.5) - 3.75, 0.05, foot), _strip(np.mod(y, 7.5) - 3.75, 0.05, foot))
    stain = np.exp(-((x - 4) ** 2 / 90 + (abs(y) - 8) ** 2 / 14))
    v *= 1 - 0.30 * stain
    line = _strip(y, 0.14, foot)
    out[0], out[1], out[2] = v + (0.80 - v) * line, v * 0.99 + (0.62 - v) * line, v * 0.97 + (0.10 - v) * line
    if abs(x) > 260 or abs(y) > 200:
        g = 0.8 + 0.4 * fbm(x / 60, y / 60, 3, 3.0)
        out[0], out[1], out[2] = 0.16 * g, 0.21 * g, 0.10 * g


ramp = make_backdrop(apron)


def night() -> Sky:
    """An apron under floodlights: the lamp stands where the sun would."""
    return Sky(sun=(0.35, 0.62, 0.70), zenith=(0.012, 0.018, 0.045), horizon=(0.07, 0.075, 0.11), haze=(0.05, 0.055, 0.08), glow=(0.0, 0.0, 0.0),
               light=(0.95, 0.80, 0.58), shade=(0.16, 0.18, 0.28), see=1500.0)


def noon() -> Sky:
    return Sky(sun=(0.42, 0.55, 0.62), zenith=(0.13, 0.33, 0.72), horizon=(0.72, 0.83, 0.94), haze=(0.72, 0.80, 0.90), glow=(1.0, 0.96, 0.85),
               light=(1.05, 1.0, 0.92), shade=(0.42, 0.50, 0.62), see=9000.0)


def _truck(at, turn=0.0) -> Mesh:
    """A fuel truck: cab, tank, wheels, and the hose up to the wing."""
    from explainer.lastten.airliner import _wheel
    from explainer.lastten.render3d import rotation, surface
    th = np.linspace(0, 2 * np.pi, 29)
    ring = [np.stack([np.full(29, x), 1.15 * r * np.cos(th), 2.05 + 0.95 * r * np.sin(th)], 1) for x, r in
            ((-3.6, 0.01), (-3.6, 0.94), (-3.4, 1.0), (2.2, 1.0), (2.4, 0.94), (2.4, 0.01))]
    m = [surface(np.array(ring), (0.86, 0.87, 0.88), 0.4, flip=True), box((9.0, 1.9, 0.3), (0.6, 0, 0.95), (0.15, 0.16, 0.18)),
         box((2.0, 2.3, 1.2), (4.2, 0, 1.55), (0.76, 0.12, 0.11), 0.3), box((1.7, 2.2, 0.95), (4.1, 0, 2.6), (0.10, 0.13, 0.17), 0.6),
         box((1.8, 2.3, 0.12), (4.1, 0, 3.13), (0.76, 0.12, 0.11), 0.3)]
    m += [_wheel((x, y, 0.5), 0.5, 0.35) for x in (-2.6, -1.4, 4.0) for y in (-0.95, 0.95)]
    return Mesh.join(*m).moved(rotation(turn), at)


def _terminal() -> Mesh:
    wall = [box((150, 24, 11), (10, -74, 5.5), (0.62, 0.61, 0.58))]
    wall += [box((4.6, 0.3, 3.2), (x, -61.9, 6.6), (1.5, 1.32, 0.95) if (int(x) % 4) else (0.12, 0.15, 0.2), 0.4) for x in np.arange(-60, 82, 5.6)]
    return Mesh.join(*wall)


def ramp_things(truck: bool = True) -> list[Mesh]:
    key = f"ramp{truck}"
    if key not in _made:
        parts = [_terminal()]
        if truck:
            parts.append(_truck((2.5, 14.5, 0), 172))
        parts.append(_people([1.0, 2.2] if truck else [14.0], [8.6, 9.3] if truck else [6.0], 2))
        _made[key] = parts
    return _made[key]

"""The world the Gimli film flies through, for ``explainer.lastten.render3d``: the old airfield, the prairie, the lake.

Metres; the runway they landed on (32 left) runs along +x from its near end at the origin, +y is to the left of a pilot landing, z is
up.  East is therefore ahead-right turned: the runway heads 320 degrees.  The runway's length and the touchdown point are the inquiry's;
the second runway, the drag strip's rails, the tents and the shore are placed to give the report's description, not surveyed."""

from __future__ import annotations

import math

import numpy as np
from numba import njit

from explainer.lastten.render3d import Mesh, Sky, _hash, box, fbm, make_backdrop, smooth, surface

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
    wide, tall = 2 + int(3 * _hash(i, j, 8)), 2 + int(3 * _hash(i, j, 9))
    a = int(fe / (mile / wide)) + 5 * int(fn / (mile / tall))
    k = _hash(i * 7 + a, j * 13 + a, 4)
    if k < 0.30:
        c0, c1, c2 = 0.56, 0.48, 0.20                       # canola and ripening grain
    elif k < 0.62:
        c0, c1, c2 = 0.26, 0.36, 0.15
    elif k < 0.85:
        c0, c1, c2 = 0.36, 0.42, 0.18
    else:
        c0, c1, c2 = 0.13, 0.21, 0.11                       # woods
    t = fbm(e / 210, n / 210, 11, max(0.0, min(5.0, np.log2(max(1.0, 420 / foot)))))
    s = 0.72 + 0.56 * t
    if foot < 9:                                            # the rows a drill leaves, one way or the other
        across = e if _hash(i + a, j - a, 6) < 0.5 else n
        s *= 1 + 0.07 * (1 - foot / 9) * np.sin(across * 2 * np.pi / 18.0)
    edge = max(_strip(np.mod(fe, mile / wide) - 3, 3, foot), _strip(np.mod(fn, mile / tall) - 3, 3, foot))
    s *= 1 - 0.30 * edge
    road = max(_strip(min(fe, mile - fe), 6, foot), _strip(min(fn, mile - fn), 6, foot))
    near = -2600 < x < 3600 and -1500 < y < 1300
    if near:                                                # the airfield's own grass
        g = 1 - smooth(1100, 1500, abs(y + 100)) if abs(y + 100) > 1100 else 1.0
        g *= 1 - smooth(1350, 1750, abs(x - 950)) if abs(x - 950) > 1350 else 1.0
        c0, c1, c2 = c0 + (0.38 - c0) * g, c1 + (0.40 - c1) * g, c2 + (0.20 - c2) * g
        road *= 1 - g
    if near and foot < 6:                                   # what a near eye sees of a field: tufts, dry patches, clover
        o1 = max(0.0, min(3.0, np.log2(max(1.0, 7 / foot))))
        o2 = max(0.0, min(3.0, np.log2(max(1.0, 0.9 / foot))))
        dry = smooth(0.46, 0.72, fbm(x / 23, y / 23, 17, 3.0))
        c0, c1, c2 = c0 + (0.50 - c0) * 0.50 * dry, c1 + (0.44 - c1) * 0.50 * dry, c2 + (0.22 - c2) * 0.50 * dry
        close = 1 - smooth(60, 220, d)
        s *= (1 + 0.48 * (fbm(x / 3.5, y / 3.5, 13, o1) - 0.5) * (0.35 + 0.65 * close)) * (1 + 0.76 * close * (fbm(x / 0.22, y / 0.22, 14, o2) - 0.5))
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
             glow=(1.05, 0.74, 0.42), light=(1.25, 0.92, 0.62), shade=(0.42, 0.46, 0.60), see=38_000.0, high=0.85)
    s.update(kw)
    return Sky(**s)


def cruise(hour: float = 20.17, **kw) -> Sky:
    """High over Red Lake: darker air above, a floor of cloud below."""
    s = dict(at=RED_LAKE, zenith=(0.03, 0.10, 0.32), horizon=(0.98, 0.68, 0.44), haze=(0.72, 0.62, 0.62), light=(1.12, 0.86, 0.66),
             shade=(0.34, 0.40, 0.58), cloud_top=3000.0, cover=0.86, see=110_000.0, high=0.5, high_z=14_000.0)
    s.update(kw)
    return evening(hour, **s)


PAINTS = [(0.74, 0.16, 0.12), (0.16, 0.34, 0.60), (0.85, 0.62, 0.14), (0.22, 0.46, 0.30), (0.86, 0.84, 0.78), (0.14, 0.15, 0.18), (0.42, 0.52, 0.60)]
GLASS, RUBBER, CREAM = (0.06, 0.08, 0.11), (0.05, 0.05, 0.06), (0.90, 0.88, 0.82)


def _loft(sections, color, shine=0.3) -> Mesh:
    """A closed body through rounded cross-sections ``(x, half width, bottom, top)``: a car, a caravan, a truck's cab."""
    th = np.linspace(0, 2 * np.pi, 33)
    p = 3.2
    c, q = np.sign(np.cos(th)) * np.abs(np.cos(th)) ** (2 / p), np.sign(np.sin(th)) * np.abs(np.sin(th)) ** (2 / p)
    rows = [np.stack([np.full(33, x), w * c, (lo + hi) / 2 + (hi - lo) / 2 * q], 1) for x, w, lo, hi in sections]
    return surface(np.array(rows), color, shine, flip=sections[0][0] < sections[-1][0])


def _tyre(x, y, r=0.32, w=0.22) -> Mesh:
    from explainer.lastten.airliner import _wheel
    return _wheel((x, y, r), r, w)


def car(color, racer: bool = False) -> Mesh:
    """A saloon of the time, or one stripped for the drag strip, its nose towards +x."""
    b = 0.24 if not racer else 0.16
    body = [(-2.36, 0.70, b + 0.22, 0.72), (-2.32, 0.84, b + 0.06, 0.88), (-1.6, 0.90, b, 0.95), (0.7, 0.92, b, 0.93), (2.0, 0.89, b, 0.84), (2.32, 0.82, b + 0.06, 0.74), (2.38, 0.66, b + 0.2, 0.62)]
    cab = [(-1.55, 0.70, 0.88, 0.93), (-1.0, 0.74, 0.88, 1.36), (0.05, 0.74, 0.88, 1.40), (0.85, 0.74, 0.88, 0.94)]
    roof = [(-1.05, 0.62, 1.32, 1.40), (-0.5, 0.68, 1.34, 1.44), (0.05, 0.66, 1.34, 1.42)]
    m = [_loft(body, color, 0.45), _loft(cab, GLASS, 0.7), _loft(roof, color, 0.45)]
    m += [box((0.05, 0.05, 0.5), (x, y, 1.12), color, 0.3) for x in (-0.55,) for y in (-0.73, 0.73)]
    m += [box((0.10, 1.70, 0.12), (x, 0, 0.48), (0.72, 0.74, 0.77), 0.6) for x in (-2.38, 2.38)]
    m += [box((0.05, 0.30, 0.14), (2.37, y, 0.66), (0.95, 0.94, 0.86), 0.5) for y in (-0.58, 0.58)]
    m += [box((0.05, 0.36, 0.13), (-2.36, y, 0.70), (0.62, 0.06, 0.05), 0.4) for y in (-0.55, 0.55)]
    big = 0.42 if racer else 0.32
    m += [_tyre(1.42, y, 0.30) for y in (-0.80, 0.80)] + [_tyre(-1.40, y, big, 0.40 if racer else 0.22) for y in (-0.78, 0.78)]
    if racer:
        m += [box((0.9, 0.5, 0.22), (1.25, 0, 1.0), (0.10, 0.10, 0.11), 0.3), box((4.3, 0.34, 0.012), (0.2, 0, 0.945), (0.92, 0.91, 0.86), 0.3),
              *[box((0.02, 0.62, 0.52), (-0.1 + 0.0 * y, 0, 0.6), color) for y in ()],
              *[box((0.72, 0.02, 0.42), (-0.25, y, 0.62), (0.94, 0.93, 0.90)) for y in (-0.925, 0.925)]]
    return Mesh.join(*m)


def caravan(stripe, awning: bool = False) -> Mesh:
    """A travel trailer: rounded ends, a coloured band, windows, a door, and perhaps an awning out."""
    n = 1.24
    body = [(-3.05, 0.95 * n, 1.05, 2.2), (-2.95, n * 0.99, 0.72, 2.52), (-2.6, n, 0.58, 2.66), (2.35, n, 0.58, 2.66), (2.85, n * 0.99, 0.80, 2.42), (3.02, 0.94 * n, 1.05, 2.0)]
    m = [_loft(body, CREAM, 0.35)]
    for y in (-n - 0.004, n + 0.004):
        m += [box((5.4, 0.02, 0.30), (-0.1, y, 1.16), stripe, 0.3), box((5.4, 0.02, 0.05), (-0.1, y, 1.40), stripe, 0.3),
              box((1.15, 0.03, 0.62), (-1.75, y, 1.92), (0.62, 0.64, 0.66), 0.4), box((1.05, 0.04, 0.52), (-1.75, y, 1.92), GLASS, 0.8),
              box((0.95, 0.03, 0.56), (1.55, y, 1.92), (0.62, 0.64, 0.66), 0.4), box((0.85, 0.04, 0.46), (1.55, y, 1.92), GLASS, 0.8)]
    m += [box((0.70, 0.03, 1.72), (0.25, n + 0.008, 1.52), (0.80, 0.79, 0.74), 0.3), box((0.34, 0.04, 0.34), (0.25, n + 0.012, 2.0), GLASS, 0.8),
          box((0.62, 0.34, 0.06), (0.25, n + 0.26, 0.40), (0.30, 0.31, 0.33)), box((0.04, 1.5, 0.62), (3.0, 0, 1.75), GLASS, 0.8),
          box((1.2, 0.10, 0.10), (3.5, 0, 0.55), (0.25, 0.26, 0.28)), box((0.36, 0.36, 0.34), (3.4, 0, 0.78), (0.78, 0.79, 0.80), 0.4),
          box((0.6, 0.6, 0.18), (-0.9, 0, 2.74), (0.80, 0.80, 0.78))]
    m += [_tyre(x, y, 0.36, 0.22) for x in (-0.65, 0.15) for y in (-1.10, 1.10)]
    if awning:
        a = np.array([[[-2.3, n, 2.55], [1.9, n, 2.55]], [[-2.3, n + 2.3, 2.12], [1.9, n + 2.3, 2.12]]])
        t = np.linspace(0, 1, 15)
        g = np.stack([a[0, 0] * (1 - k) + a[0, 1] * k for k in t]), np.stack([a[1, 0] * (1 - k) + a[1, 1] * k for k in t])
        for k in range(14):
            quad = np.array([[g[0][k], g[0][k + 1]], [g[1][k], g[1][k + 1]]])
            m.append(surface(quad, stripe if k % 2 else (0.92, 0.91, 0.86), 0.05))
        m += [box((0.05, 0.05, 2.12), (x, n + 2.3, 1.06), (0.75, 0.76, 0.78), 0.3) for x in (-2.3, 1.9)]
    return Mesh.join(*m)


def ridge(size, color) -> Mesh:
    """A ridge tent with its flaps open and its ropes out, the opening towards +x."""
    x, y, z = size
    t = np.linspace(-1, 1, 9)
    parts = []
    for side in (-1, 1):
        rows = np.array([[[x / 2 * u, 0, z * (1 - 0.05 * (1 - u * u))] for u in t], [[x / 2 * u, side * y * 0.27, z * 0.52 - 0.04 * (1 - u * u)] for u in t],
                         [[x / 2 * u, side * y / 2, 0.02] for u in t]])
        m = surface(rows, color, 0.03, flip=side < 0)
        parts.append(m.painted("canvas", np.stack([np.tile((t + 1) / 2, 3), np.zeros(27), m.v[:, 2] / z], 1)))
    dark = tuple(0.62 * k for k in color)
    for end in (-1, 1):
        for a, b in ((-1, -0.12), (0.12, 1)) if end > 0 else ((-1, 1),):
            tri = np.array([[[end * x / 2, a * y / 2, 0.02], [end * x / 2, b * y / 2, 0.02]], [[end * x / 2, a * y * 0.01, z], [end * x / 2, b * y * 0.01, z]]])
            parts.append(surface(tri, dark, 0.02))
    parts.append(box((0.02, y * 0.30, z * 0.8), (x / 2 - 0.05, 0, z * 0.4), (0.03, 0.03, 0.035)))
    return Mesh.join(*parts)


def dome(r, color) -> Mesh:
    a, th = np.linspace(0, np.pi / 2, 9), np.linspace(0, 2 * np.pi, 29)
    p = np.stack([np.stack([r * np.cos(k) * np.cos(th), r * np.cos(k) * np.sin(th), np.full(29, 0.78 * r * np.sin(k))], 1) for k in a])
    second = tuple(min(1.0, 0.55 * c + 0.40) for c in color)
    paint = lambda v: np.where((np.mod(np.arctan2(v[:, 1], v[:, 0]) * 3 / np.pi, 1) < 0.5)[:, None], color, second)  # noqa: E731
    return Mesh.join(surface(p, paint, 0.05), box((0.03, 0.8, 0.9), (r * 0.90, 0, 0.42), (0.04, 0.04, 0.05)).moved(None, (-0.02, 0, 0)))


def chair(color) -> Mesh:
    m = [box((0.46, 0.50, 0.04), (0, 0, 0.42), color), box((0.05, 0.50, 0.50), (-0.24, 0, 0.70), color)]
    m += [box((0.03, 0.03, 0.42), (x, y, 0.21), (0.75, 0.76, 0.78), 0.4) for x in (-0.22, 0.22) for y in (-0.25, 0.25)]
    return Mesh.join(*m)


def table() -> Mesh:
    m = [box((0.75, 1.6, 0.05), (0, 0, 0.74), (0.55, 0.40, 0.26)), box((0.26, 1.6, 0.05), (-0.62, 0, 0.44), (0.52, 0.38, 0.25)), box((0.26, 1.6, 0.05), (0.62, 0, 0.44), (0.52, 0.38, 0.25))]
    m += [box((1.2, 0.07, 0.07), (0, y, 0.40), (0.42, 0.30, 0.2)) for y in (-0.6, 0.6)] + [box((0.07, 0.07, 0.74), (x, y, 0.37), (0.42, 0.30, 0.2)) for x in (-0.3, 0.3) for y in (-0.6, 0.6)]
    m += [box((0.34, 0.24, 0.24), (0.05, 0.4, 0.88), (0.72, 0.14, 0.12), 0.2), box((0.09, 0.09, 0.20), (-0.1, -0.3, 0.86), (0.20, 0.42, 0.55), 0.3)]
    return Mesh.join(*m)


def person(coat, trousers=(0.13, 0.15, 0.24), hair=(0.20, 0.13, 0.09), sitting: bool = False, tall: float = 1.0, stride: float = 0.0, reach: float = 0.0, load=None) -> Mesh:
    """Somebody, facing +x.  ``stride`` swings the legs and arms (for a run), ``reach`` lifts the right arm to point (0..1)."""
    from explainer.lastten.airliner import _rod
    skin = (0.72, 0.53, 0.42)
    th = np.linspace(0, 2 * np.pi, 15)
    up = 0.44 if sitting else 0.86
    parts = []

    def turned(rows, color, wide=1.0, lean=0.0):
        p = [np.stack([r * np.cos(th) + lean * z, wide * r * np.sin(th), np.full(15, z)], 1) for z, r in rows]
        parts.append(surface(np.array(p), color, 0.03, flip=True))

    def limb(a, b, r, color):
        parts.append(_rod(a, b, r, color))
        parts[-1].s[:] = 0.03
    for side in (-1, 1):
        y = 0.095 * side
        if sitting:
            limb((0, y, up + 0.04), (0.42, y, up + 0.04), 0.085, trousers)
            limb((0.42, y, up + 0.06), (0.46, y, 0.08), 0.065, trousers)
            foot = (0.52, y, 0.05)
        else:
            s = 0.36 * stride * side
            knee = (0.5 * s + 0.10 * abs(stride), y, 0.46)
            foot = (s - (0.10 * abs(stride) if s < 0 else 0), y, 0.06 + (0.16 * abs(stride) if s < 0 else 0))
            limb((0, y, up + 0.04), knee, 0.092, trousers)
            limb(knee, foot, 0.068, trousers)
            foot = (foot[0] + 0.05, y, foot[2] - 0.01)
        parts.append(box((0.26, 0.10, 0.09), foot, (0.10, 0.09, 0.09)))
    lean = 0.10 * abs(stride)
    turned(((up - 0.02, 0.125), (up + 0.22, 0.125), (up + 0.48, 0.155), (up + 0.58, 0.12), (up + 0.62, 0.055)), coat, 1.42, 0.0)
    for side in (-1, 1):
        a = np.array([0.0, 0.215 * side, up + 0.53])
        lift = reach if side < 0 else 0.0
        s = -0.32 * stride * side
        el = a + (1 - lift) * np.array([s * 0.6 + 0.03, 0.05 * side, -0.27]) + lift * np.array([0.27, 0, 0.02])
        ha = el + (1 - lift) * np.array([s * 0.7 + (0.22 if sitting else 0.10 + 0.16 * abs(stride)), 0.0, -0.10 if sitting else -0.21 + 0.10 * abs(stride)]) + lift * np.array([0.26, 0, 0.05])
        limb(a, el, 0.052, coat)
        limb(el, ha, 0.040, skin)
        if load is not None and side < 0:
            parts.append(_rod(ha + [0.02, 0, 0.02], ha + [0.02, 0, -0.42], 0.085, load))
    q = np.linspace(0, np.pi, 11)
    turned(((up + 0.58, 0.05), (up + 0.70, 0.05)), skin)
    turned(tuple((up + 0.78 - 0.125 * np.cos(k), 0.098 * np.sin(k) + 0.001) for k in q), skin, 0.88)
    for m in [surface(np.array([np.stack([0.107 * np.sin(k) * np.cos(th) - 0.018, 0.098 * np.sin(k) * np.sin(th), np.full(15, up + 0.795 + 0.122 * np.cos(k))], 1) for k in q[1:7]]), hair, 0.05)]:
        parts.append(m)
    whole = Mesh.join(*parts)
    whole.v = whole.v * tall
    if lean:
        whole.v[:, 0] += lean * whole.v[:, 2]
    return whole


HAIR = [(0.20, 0.13, 0.09), (0.09, 0.07, 0.06), (0.50, 0.36, 0.18), (0.35, 0.20, 0.12), (0.62, 0.60, 0.57)]


def _somebody(rng, **kw) -> Mesh:
    return person(PAINTS[rng.integers(len(PAINTS))], [(0.13, 0.15, 0.24), (0.32, 0.28, 0.22), (0.16, 0.22, 0.36)][rng.integers(3)], HAIR[rng.integers(5)], **kw)


def _camp() -> Mesh:
    """The families' field: caravans and tents in two rows with a lane between them, cars, tables, and people sitting outside."""
    from explainer.lastten.render3d import rotation
    rng = np.random.default_rng(1983)
    parts = []

    def put(m, x, y, turn):
        parts.append(m.moved(rotation(turn), (x, y, 0)))
    for x in np.arange(CAMP[0], CAMP[1], 11.5):
        for side in (-1, 1):
            for row in (0, 1):
                if rng.random() < (0.10 if row == 0 else 0.35):
                    continue
                px, py = x + rng.uniform(-1.5, 1.5), side * (12.5 + 9.5 * row) + rng.uniform(-0.8, 0.8)
                face = -90 * side                                               # towards the lane
                kind, c = rng.random(), PAINTS[rng.integers(5)]
                if kind < 0.40:
                    put(caravan(c, awning=rng.random() < 0.6), px, py, (180 if side > 0 else 0) + rng.uniform(-6, 6))
                    if rng.random() < 0.6:
                        put(car(PAINTS[rng.integers(7)]), px + 6.0, py + side * 0.6, rng.uniform(-12, 12) + 90 * rng.integers(2))
                elif kind < 0.62:
                    put(ridge((3.2, 2.5, 1.9), c), px, py, face + rng.uniform(-12, 12))
                elif kind < 0.80:
                    put(dome(1.55, c), px, py, face + rng.uniform(-25, 25))
                else:
                    put(car(PAINTS[rng.integers(7)], racer=rng.random() < 0.45), px, py, rng.uniform(0, 360))
                if row == 0:                                                    # who sits outside it
                    if rng.random() < 0.5:
                        put(table(), px + 1.0, py - side * 4.0, rng.uniform(-20, 20))
                    for k in range(rng.integers(1, 4)):
                        qx, qy, turn = px - 2.4 + 1.15 * k + rng.uniform(-0.2, 0.2), py - side * (3.6 + rng.uniform(-0.3, 0.5)), rng.uniform(140, 215)
                        put(chair(PAINTS[rng.integers(5)]), qx, qy, turn)
                        if rng.random() < 0.85:
                            put(_somebody(rng, sitting=True, tall=rng.uniform(0.92, 1.04)), qx, qy, turn)
                    if rng.random() < 0.45:
                        put(_somebody(rng, tall=rng.choice([0.68, 0.98, 1.04])), px + rng.uniform(-3, 3), side * rng.uniform(4.6, 6.8), rng.uniform(120, 240))
    return Mesh.join(*parts)


def _people(xs, ys, seed, turn=180.0) -> Mesh:
    """Standing figures, facing about ``turn``."""
    from explainer.lastten.render3d import rotation
    rng = np.random.default_rng(seed)
    return Mesh.join(*[_somebody(rng, tall=rng.uniform(0.95, 1.05)).moved(rotation(turn + rng.uniform(-50, 50)), (x, y, 0)) for x, y in zip(xs, ys)])


def _pits() -> Mesh:
    """Beside the drag strip: racing cars, their crews, and people watching from the grass."""
    from explainer.lastten.render3d import rotation
    rng = np.random.default_rng(143)
    parts = []
    for x in np.arange(1010, 1400, 27.0):
        for side in (-1, 1):
            if rng.random() < 0.65:
                parts.append(car(PAINTS[rng.integers(7)], racer=rng.random() < 0.7).moved(rotation(rng.uniform(-14, 14) + 90 * side), (x, side * rng.uniform(38, 44), 0)))
                parts.append(_people([x + 2.6, x + 3.6], [side * 36.5, side * 37.2], int(x) + side, 90 * side))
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
    """Spruces and poplars along the edges of the field."""
    rng = np.random.default_rng(7)
    parts = []
    th = np.linspace(0, 2 * np.pi, 10)
    for _ in range(520):
        x, y = rng.uniform(-900, 3000), rng.choice([rng.uniform(170, 420), rng.uniform(-760, -640)])
        h = rng.uniform(6, 14)
        tone = rng.uniform(0.75, 1.25)
        if rng.random() < 0.62:                                     # a spruce: whorls of branches
            for k in range(5):
                r = h * (0.23 - 0.04 * k) * rng.uniform(0.85, 1.15)
                w = r * (1 + 0.18 * rng.uniform(-1, 1, 10))
                w[-1] = w[0]
                z = h * (0.10 + 0.17 * k)
                ring = [np.stack([x + q * np.cos(th), y + q * np.sin(th), np.full(10, zz) - (0.03 * h if q is w else 0)], 1) for q, zz in ((w, z), (0.02, z + 0.30 * h))]
                parts.append(surface(np.array(ring), tuple(tone * c for c in (0.10, 0.17, 0.09)), 0.0, flip=True))
        else:                                                       # a poplar: a few round masses on a pale stem
            parts.append(box((0.28, 0.28, 0.45 * h), (x, y, 0.22 * h), (0.42, 0.38, 0.30)))
            for k in range(4):
                a = np.linspace(0, np.pi, 6)
                r, zc = h * rng.uniform(0.15, 0.21), h * (0.42 + 0.14 * k)
                dx, dy = rng.uniform(-0.09, 0.09, 2) * h
                w = 1 + 0.16 * rng.uniform(-1, 1, (6, 10))
                w[:, -1] = w[:, 0]
                p = np.stack([np.stack([x + dx + r * w[i] * np.sin(q) * np.cos(th), y + dy + r * w[i] * np.sin(q) * np.sin(th), zc - 1.1 * r * np.cos(q) * np.ones(10)], 1) for i, q in enumerate(a)])
                parts.append(surface(p, tuple(tone * c for c in (0.19, 0.26, 0.10)), 0.0, flip=True))
    return Mesh.join(*parts)


_made: dict = {}


def things() -> list[Mesh]:
    """What stands on the airfield, far to near for someone landing."""
    if "all" not in _made:
        _made["all"] = [_trees(), _hangars(), Mesh.join(_camp(), _pits(), _rail())]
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
               light=(1.05, 1.0, 0.92), shade=(0.42, 0.50, 0.62), see=9000.0, high=0.9)


def late() -> Sky:
    """Early evening in July: a low warm sun, long shadows."""
    return Sky(sun=(-0.62, 0.62, 0.42), zenith=(0.14, 0.27, 0.58), horizon=(0.92, 0.78, 0.58), haze=(0.82, 0.72, 0.60), glow=(1.0, 0.80, 0.48),
               light=(1.18, 0.98, 0.72), shade=(0.38, 0.44, 0.58), see=9000.0, high=0.9)


LAMPS = [(-46.0, -50.0), (4.0, -52.0), (54.0, -50.0)]


def _truck(at, turn=0.0) -> Mesh:
    """A fuel truck: cab, tank, wheels, and the hose up to the wing."""
    from explainer.lastten.airliner import _rod
    from explainer.lastten.render3d import rotation
    th = np.linspace(0, 2 * np.pi, 33)
    ring = [np.stack([np.full(33, x), 1.15 * r * np.cos(th), 2.05 + 0.95 * r * np.sin(th)], 1) for x, r in
            ((-3.6, 0.01), (-3.6, 0.90), (-3.52, 0.97), (-3.4, 1.0), (2.2, 1.0), (2.32, 0.97), (2.4, 0.90), (2.4, 0.01))]
    red, grey, dark = (0.76, 0.12, 0.11), (0.62, 0.64, 0.67), (0.13, 0.14, 0.16)
    m = [surface(np.array(ring), (0.86, 0.87, 0.88), 0.5, flip=True), box((9.2, 1.5, 0.26), (0.6, 0, 0.92), dark)]
    m += [surface(np.array([np.stack([np.full(33, x), 1.17 * np.cos(th), 2.05 + 0.97 * np.sin(th)], 1) for x in (a, a + 0.10)]), grey, 0.5, flip=True) for a in (-2.6, -0.7, 1.2)]
    m += [box((5.4, 0.5, 0.05), (-0.6, 0, 3.05), grey, 0.3), box((5.8, 0.02, 0.16), (-0.6, 1.17, 2.05), red, 0.3), box((5.8, 0.02, 0.16), (-0.6, -1.17, 2.05), red, 0.3)]
    m += [_loft([(3.0, 1.08, 0.80, 3.05), (3.08, 1.14, 0.74, 3.14), (4.35, 1.14, 0.74, 3.10), (4.75, 1.13, 0.74, 2.15), (5.35, 1.08, 0.74, 1.95), (5.45, 0.98, 0.80, 1.80)], red, 0.45)]
    m += [box((1.05, 0.03, 0.78), (3.78, y, 2.48), GLASS, 0.8) for y in (-1.145, 1.145)]
    pane = np.array([[[4.42, -0.96, 2.98], [4.42, 0.96, 2.98]], [[4.80, -0.96, 2.20], [4.80, 0.96, 2.20]]])
    m += [surface(pane, GLASS, 0.8), surface(pane, GLASS, 0.8, flip=True), box((0.14, 2.2, 0.26), (5.48, 0, 0.92), grey, 0.5), box((0.05, 1.2, 0.5), (5.46, 0, 1.42), dark, 0.3)]
    m += [box((0.06, 0.28, 0.24), (5.47, y, 1.40), (0.95, 0.94, 0.86), 0.5) for y in (-0.82, 0.82)] + [box((0.3, 0.3, 0.18), (3.6, 0, 3.2), (1.3, 0.62, 0.08), 0.3)]
    m += [box((1.3, 0.5, 0.8), (0.4, y, 0.95), grey, 0.3) for y in (-1.0, 1.0)]
    m += [_tyre(x, y, 0.5, 0.36) for x in (-2.7, -1.6, 4.1) for y in (-0.95, 0.95)]
    hose = np.stack([np.linspace(0.4, 0.9, 13), np.linspace(1.2, 4.4, 13), 0.9 + 2.75 * np.linspace(0, 1, 13) ** 2 - 0.55 * np.sin(np.pi * np.linspace(0, 1, 13))], 1)
    m += [_rod(tuple(a), tuple(b), 0.055, (0.05, 0.05, 0.06)) for a, b in zip(hose[:-1], hose[1:])]
    return Mesh.join(*m).moved(rotation(turn), at)


def _terminal(dark: bool = True) -> Mesh:
    wall = [box((150, 24, 11), (10, -74, 5.5), (0.62, 0.61, 0.58)), box((151, 25, 0.7), (10, -74, 11.2), (0.44, 0.44, 0.43)), box((150, 0.4, 1.0), (10, -61.8, 3.4), (0.40, 0.41, 0.42)),
            box((40, 14, 6), (30, -76, 14), (0.55, 0.54, 0.52))]
    for x in np.arange(-60, 82, 5.6):
        lit = int(x) % 4
        wall += [box((4.6, 0.3, 3.2), (x, -61.9, 6.6), ((1.5, 1.32, 0.95) if dark else (0.20, 0.27, 0.34)) if lit else (0.12, 0.15, 0.2), 0.7), box((0.12, 0.36, 3.2), (x, -61.85, 6.6), (0.36, 0.36, 0.36)),
                 box((4.6, 0.36, 0.12), (x, -61.85, 6.9), (0.36, 0.36, 0.36))]
    for x in np.arange(-52, 80, 22.4):                              # doors for the baggage carts below
        wall.append(box((5.0, 0.3, 2.7), (x, -61.8, 1.35), (0.20, 0.22, 0.25)))
    for x, y in LAMPS:
        wall += [box((0.35, 0.35, 17), (x, y, 8.5), (0.45, 0.46, 0.48)), box((3.6, 0.5, 0.8), (x, y, 17.4), (1.6, 1.45, 1.1) if dark else (0.70, 0.71, 0.72))]
    return Mesh.join(*wall)


def _cart(at, turn) -> Mesh:
    """A baggage tractor and two carts."""
    from explainer.lastten.render3d import rotation
    rng = np.random.default_rng(5)
    m = [box((2.4, 1.3, 0.7), (0, 0, 0.75), (0.80, 0.62, 0.12), 0.3), box((0.9, 1.2, 0.7), (-0.6, 0, 1.35), (0.16, 0.17, 0.19)), *[_tyre(x, y, 0.32) for x in (-0.8, 0.8) for y in (-0.55, 0.55)]]
    for k in (1, 2):
        x = -3.6 * k
        m += [box((2.8, 1.5, 0.14), (x, 0, 0.62), (0.40, 0.42, 0.45), 0.3), *[_tyre(x + a, y, 0.24) for a in (-0.9, 0.9) for y in (-0.55, 0.55)]]
        m += [box(tuple(rng.uniform((0.5, 0.35, 0.35), (0.8, 0.6, 0.65))), (x + rng.uniform(-1.0, 1.0), rng.uniform(-0.4, 0.4), 0.95 + 0.5 * (i > 3)), [(0.25, 0.16, 0.10), (0.12, 0.18, 0.30), (0.40, 0.10, 0.09), (0.15, 0.15, 0.16)][i % 4])
              for i in range(7)]
    return Mesh.join(*m).moved(rotation(turn), at)


def ramp_things(truck: bool = True) -> list[Mesh]:
    key = f"ramp{truck}"
    if key not in _made:
        parts = [_terminal(not truck)]
        if truck:
            parts.append(_truck((2.5, 14.5, 0), 172))
        parts.append(_cart((-21.0, 9.5, 0), 24))
        parts.append(_people([12.2, 13.5] if truck else [14.0], [13.4, 13.9] if truck else [6.0], 2, 90.0))
        _made[key] = parts
    return _made[key]

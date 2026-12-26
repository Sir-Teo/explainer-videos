"""Commercial Street, Boston, in January 1919, for ``explainer.lastten.street``: the tank, the elevated railway, the freight sheds, the city's paving
yard, the houses under Copp's Hill, the wharf and the harbour, and the molasses let go among them.

Metres; x east, y north, z up, the street at z = 0; the origin is the middle of the tank.  Where things stand is read off the plan "Layout of
devastated region near molasses tank" in *Engineering News-Record*, 15 May 1919, p. 974 (``at`` turns its pixels into metres); see GUESSED for the rest."""

from __future__ import annotations

import math
from functools import lru_cache
from pathlib import Path

import numpy as np

from explainer.lastten import street as K
from explainer.lastten.render3d import Camera, Mesh, Shade, Sky, box, rotation, surface
from explainer.lastten.street import facade, flat, gabled, heights, of, prism, sky_light, slabbed
from explainer.lastten.syrup import run

FT = 0.3048
R, HIGH, FULL = 45 * FT, 50 * FT, (48 + 10 / 12) * FT           # 90 feet across, about 50 high, 48 feet 10 inches of molasses
GUESSED = ("the look of every house, and which of them stood where on the side of the hill", "the shape of the tank's roof", "how many courses of plates it had and where their seams ran",
           "the colours of the cars and the sheds", "how the shell came apart, piece by piece", "how deep the molasses was at any one spot", "where people, carts and trucks were")


def at(px, py):
    """A point of the plan in metres."""
    return np.array([(px - 383) / 3.5, (1585 - py) / 3.5])


def line(*p):
    return np.array([at(*q) for q in p])


NORTH_KERB = line((100, 1719), (150, 1665), (195, 1628), (230, 1612), (290, 1617), (370, 1643), (433, 1672), (500, 1697), (567, 1727), (685, 1757), (900, 1822), (1100, 1880))
SOUTH_KERB = line((180, 1772), (187, 1716), (218, 1690), (273, 1690), (340, 1717), (400, 1740), (470, 1768), (540, 1797), (660, 1842), (880, 1915), (1080, 1975))
BENTS = list(zip(line((195, 1628), (240, 1612), (290, 1617), (370, 1643), (433, 1672), (500, 1697), (567, 1727), (630, 1743), (690, 1759), (755, 1779), (820, 1799), (885, 1818)),
                 line((187, 1716), (218, 1690), (273, 1690), (340, 1717), (400, 1740), (470, 1768), (540, 1797), (600, 1820), (660, 1842), (725, 1864), (790, 1886), (855, 1907))))
DECK, SPRING = 6.6, 5.3                                       # the rails and the foot of the girders, metres up
SHORE = line((-300, 1430), (100, 1358), (340, 1310), (575, 1268))
SLIP = line((575, 1268), (548, 1405), (605, 1420), (655, 1310), (690, 1255))


# ------------------------------------------------------------------------------------------------------------------ light
def sky(kind: str = "noon") -> Sky:
    """``noon``: high grey cloud, as on the day; ``summer``: a clear evening; ``dusk``: the light going, the same day; ``night``; ``dawn``."""
    if kind == "summer":
        return Sky(sun=(-0.50, -0.72, 0.52), zenith=(0.22, 0.38, 0.62), horizon=(0.80, 0.79, 0.74), haze=(0.72, 0.73, 0.73), glow=(1.0, 0.82, 0.55), light=(2.3, 1.85, 1.30), shade=(1.05, 1.15, 1.36), see=2600, high=0.45, high_z=5000)
    if kind == "dusk":
        return Sky(sun=(-0.7, -0.6, 0.10), zenith=(0.105, 0.125, 0.175), horizon=(0.30, 0.27, 0.27), haze=(0.20, 0.20, 0.23), glow=(0.40, 0.30, 0.24), light=(0.10, 0.09, 0.08), shade=(1.65, 1.72, 2.0), see=900, high=0.8, high_z=1500)
    if kind == "night":
        return Sky(sun=(-0.5, -0.6, 0.3), zenith=(0.018, 0.024, 0.045), horizon=(0.060, 0.060, 0.075), haze=(0.045, 0.047, 0.060), glow=(0.07, 0.06, 0.06), light=(0.22, 0.26, 0.37), shade=(0.62, 0.74, 1.05), see=700, high=0.6, high_z=1500)
    if kind == "dawn":
        return Sky(sun=(0.85, -0.45, 0.16), zenith=(0.26, 0.33, 0.45), horizon=(0.90, 0.72, 0.56), haze=(0.72, 0.63, 0.58), glow=(1.0, 0.72, 0.45), light=(1.3, 0.90, 0.58), shade=(1.05, 1.10, 1.28), see=1500, high=0.7, high_z=2500)
    return Sky(sun=(0.12, -0.86, 0.46), zenith=(0.60, 0.635, 0.68), horizon=(0.80, 0.80, 0.79), haze=(0.72, 0.735, 0.75), glow=(0.92, 0.90, 0.86), light=(0.75, 0.70, 0.62), shade=(2.65, 2.66, 2.72), see=1500, high=0.9, high_z=1800)


# ------------------------------------------------------------------------------------------------------------------ ground
def hill(x, y):
    """The street and the wharf are level; behind the houses the ground goes up to Copp's Hill."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    south = np.interp(x, SOUTH_KERB[1:, 0], SOUTH_KERB[1:, 1])
    d = south - 7 - y
    return 13.0 * np.clip((d - 10) / 75, 0, 1) ** 1.2 * np.clip((x + 190) / 60, 0, 1)


def _strip(a, b, z, color, kind) -> Mesh:
    a, b = np.asarray(a, float), np.asarray(b, float)
    n = len(a)
    v = np.concatenate([np.column_stack([a, np.full(n, z)]), np.column_stack([b, np.full(n, z)])])
    i = np.arange(n - 1)
    f = np.concatenate([np.stack([i, i + n, i + n + 1], 1), np.stack([i, i + n + 1, i + 1], 1)])
    return Mesh(v, f, np.tile([0.0, 0, 1], (2 * n, 1)), np.tile(np.asarray(color, float), (2 * n, 1)), np.full(2 * n, 0.02), v.copy(), np.full(2 * n, kind))


def resample(p, step=4.0):
    p = np.asarray(p, float)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    q = np.linspace(0, s[-1], max(2, int(s[-1] / step)))
    return np.stack([np.interp(q, s, p[:, 0]), np.interp(q, s, p[:, 1])], 1)


@lru_cache(maxsize=2)
def ground(today: bool = False) -> Mesh:
    parts = []
    n, s = resample(NORTH_KERB, 4), None
    a, b = resample(NORTH_KERB, (np.linalg.norm(np.diff(NORTH_KERB, axis=0), axis=1).sum()) / 60), resample(SOUTH_KERB[1:], np.linalg.norm(np.diff(SOUTH_KERB[1:], axis=0), axis=1).sum() / 60)
    k = min(len(a), len(b))
    a, b = a[:k], b[:k]
    out = (b - a) / np.linalg.norm(b - a, axis=1, keepdims=True)
    parts.append(_strip(a, b, 0.0, (0.235, 0.228, 0.215), K.SETTS))
    parts.append(_strip(b, b + 4.2 * out, 0.14, (0.33, 0.315, 0.295), K.PAVEMENT))
    parts.append(_strip(a - 2.6 * out, a, 0.14, (0.33, 0.315, 0.295), K.PAVEMENT))
    parts.append(_kerb(a, 0.14))
    parts.append(_kerb(b, 0.14))
    # the yard and the wharf, up to the water's edge
    edge = np.concatenate([SHORE, SLIP[1:4], np.array([[95, 82], [260, 70.0]])])
    top = resample(np.concatenate([[[-260, 52.0]], edge]), 3.0)
    low = np.column_stack([top[:, 0], np.interp(top[:, 0], NORTH_KERB[:, 0], NORTH_KERB[:, 1]) - 1])
    m = _strip(low, top, 0.02, (0.215, 0.195, 0.17) if not today else (0.135, 0.185, 0.07), K.YARD if not today else K.GRASS)
    parts.append(m)
    quay = np.concatenate([[[-260, 52.0]], edge])
    for p, q in zip(quay[:-1], quay[1:]):
        parts.append(facade(q, p, -3.2, 0.32, (0.17, 0.14, 0.11), K.SHED, 3))
        parts.append(slabbed(p, q, 0.6, 0.02, 0.32, (0.24, 0.20, 0.16), K.TIMBER))
    # south of the street the land rises
    g = np.linspace(-330, 420, 76), np.linspace(-420, 0, 60)
    x, y = np.meshgrid(*g, indexing="ij")
    lim = np.interp(x, b[:, 0], (b + 4.0 * out)[:, 1])
    y = np.where(y > lim, lim, y)
    m = surface(np.dstack([x, y, hill(x, y) + 0.12]), (0.22, 0.212, 0.20), 0.02)
    parts.append(of(m, K.PAVEMENT))
    parts.append(flat([(-900, -420), (900, -420), (900, -20), (-900, -20)], -0.4, (0.22, 0.21, 0.2), K.YARD))
    if not today:                                                                         # the tracks: two lines of rail in the street, sidings to the sheds
        for f in (0.17, 0.62):
            mid = resample(_soft(a + f * (b - a), 3), 2.5)
            out = np.gradient(mid, axis=0)
            out = np.stack([out[:, 1], -out[:, 0]], 1) / np.linalg.norm(out, axis=1, keepdims=True)
            for o in (-0.72, 0.72):
                parts.append(_strip(mid + (o - 0.04) * out, mid + (o + 0.04) * out, 0.012, (0.42, 0.42, 0.44), 0))
        for path in (line((225, 1640), (238, 1590), (225, 1540), (190, 1430), (168, 1375)), line((210, 1640), (232, 1575), (270, 1520), (300, 1470)),
                     line((470, 1400), (440, 1530), (438, 1600), (445, 1650), (470, 1690))):
            p = resample(_soft(path), 1.5)
            d = np.gradient(p, axis=0)
            d = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1, keepdims=True)
            for o in (-0.72, 0.72):
                parts.append(_strip(p + (o - 0.05) * d, p + (o + 0.05) * d, 0.05, (0.36, 0.34, 0.33), 0))
    return Mesh.join(*parts)


def _soft(p, k=3):
    for _ in range(k):
        q = np.empty((2 * len(p) - 2, 2))
        q[0::2], q[1::2] = 0.75 * p[:-1] + 0.25 * p[1:], 0.25 * p[:-1] + 0.75 * p[1:]
        p = np.concatenate([p[:1], q, p[-1:]])
    return p


def _kerb(p, z):
    return Mesh.join(*[slabbed(a, b, 0.22, 0, z + 0.01, (0.40, 0.39, 0.37), K.CONCRETE) for a, b in zip(p[:-1], p[1:])])


@lru_cache(maxsize=1)
def harbour() -> Mesh:
    g = np.r_[-900, -400, -200, -100:140:30j, 200, 400, 900], np.r_[30:120:10j, 160, 240, 400, 700, 1000]
    x, y = np.meshgrid(*g, indexing="ij")
    return of(surface(np.dstack([x, y, 0 * x - 1.9]), (0.05, 0.06, 0.065), 0.5), K.SEA)


# -------------------------------------------------------------------------------------------------------------- the tank
def shell(high: float = HIGH, r: float = R, a0: float = 0.0, a1: float = 2 * np.pi, k: int = 96, low: float = 0.0) -> Mesh:
    """The wall of the tank, or a part of it."""
    th = np.linspace(a0, a1, k + 1)
    zs = np.linspace(low, high, max(2, int((high - low) / 2.2) + 1))
    p = np.array([np.stack([r * np.cos(th), r * np.sin(th), np.full(k + 1, z)], 1) for z in zs])
    m = surface(p, (0.3, 0.3, 0.3), 0.1, flip=True)
    return of(m, K.PLATES, np.stack([np.tile(th * R, len(zs)), np.zeros(len(m.v)), np.repeat(zs, k + 1)], 1), 0.1)


def cone(z: float = HIGH, rise: float = 2.1, r: float = R + 0.25) -> Mesh:
    th = np.linspace(0, 2 * np.pi, 97)
    rs = np.linspace(r, 0.02, 7)
    p = np.array([np.stack([q * np.cos(th), q * np.sin(th), np.full(97, z + rise * (1 - (q / r) ** 1.3))], 1) for q in rs])
    m = surface(p, (0.19, 0.18, 0.175), 0.08)
    return Mesh(m.v, m.f, np.where(m.n[:, 2:] < 0, -m.n, m.n), m.c, m.s, m.v.copy(), np.full(len(m.v), K.ROOF))


@lru_cache(maxsize=4)
def tank(courses: int = 7, roof: bool = True) -> Mesh:
    z = HIGH * courses / 7
    parts = [flat([(1.05 * R * math.cos(a), 1.05 * R * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 49)[:-1]], 0.35, (0.42, 0.41, 0.39), K.CONCRETE)]
    parts += [facade((1.05 * R * math.cos(b), 1.05 * R * math.sin(b)), (1.05 * R * math.cos(a), 1.05 * R * math.sin(a)), 0, 0.35, (0.42, 0.41, 0.39), K.CONCRETE) for a, b in zip(np.linspace(0, 2 * np.pi, 49)[1:], np.linspace(0, 2 * np.pi, 49)[:-1])]
    if courses:
        parts.append(shell(z))
    if roof:
        parts.append(cone())
        th = np.linspace(0, 2 * np.pi, 49)
        for h in (0.55, 1.05):
            for a, b in zip(th[:-1], th[1:]):
                parts.append(_rod((R * math.cos(a), R * math.sin(a), HIGH + h), (R * math.cos(b), R * math.sin(b), HIGH + h), 0.03))
        for a in th[:-1:2]:
            parts.append(_rod((R * math.cos(a), R * math.sin(a), HIGH), (R * math.cos(a), R * math.sin(a), HIGH + 1.05), 0.03))
        ang = math.radians(150)                                                           # an iron ladder up one side
        c, s = math.cos(ang), math.sin(ang)
        for o in (-0.25, 0.25):
            parts.append(_rod(((R + .25) * c - o * s, (R + .25) * s + o * c, 0.3), ((R + .25) * c - o * s, (R + .25) * s + o * c, HIGH + 1), 0.03))
        for z in np.arange(0.6, HIGH + 0.6, 0.38):
            parts.append(_rod(((R + .25) * c + .25 * s, (R + .25) * s - .25 * c, z), ((R + .25) * c - .25 * s, (R + .25) * s + .25 * c, z), 0.018))
        m = 20 * 0.0254                                                                   # the round manhole cover near the ground, on the street side
        ang = math.radians(-112)
        c, s = math.cos(ang), math.sin(ang)
        t = np.linspace(0, 2 * np.pi, 25)
        v = np.array([[(R + 0.08) * c - m * math.cos(a) * s, (R + 0.08) * s + m * math.cos(a) * c, 1.25 + m * math.sin(a)] for a in t[:-1]])
        parts.append(Mesh(v, np.array([[0, i, i + 1] for i in range(1, 23)]), np.tile([c, s, 0], (24, 1)), np.tile([0.16, 0.10, 0.07], (24, 1)), np.full(24, 0.2)))
    return Mesh.join(*parts)


def _rod(a, b, r, color=(0.10, 0.095, 0.09), k=5) -> Mesh:
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / max(np.linalg.norm(b - a), 1e-9)
    s = np.cross(d, [0, 0, 1.0]) if abs(d[2]) < 0.9 else np.cross(d, [1.0, 0, 0])
    s /= np.linalg.norm(s)
    u = np.cross(s, d)
    th = np.linspace(0, 2 * np.pi, k + 1)[:-1]
    n = np.cos(th)[:, None] * s + np.sin(th)[:, None] * u
    i, j = np.arange(k), (np.arange(k) + 1) % k
    r = np.broadcast_to(r, (2,)) if np.ndim(r) else (r, r)
    return Mesh(np.concatenate([a + r[0] * n, b + r[1] * n]), np.concatenate([np.stack([i, j, j + k], 1), np.stack([i, j + k, i + k], 1)]), np.concatenate([n, n]), np.tile(np.asarray(color, float), (2 * k, 1)), np.full(2 * k, 0.05))


# ------------------------------------------------------------------------------------------------------------- the elevated
PAINTED = (0.085, 0.105, 0.095)


def rail_line():
    """The middle of the two tracks, evenly, and which way it goes."""
    mid = np.array([0.42 * n + 0.58 * s for n, s in BENTS])
    ends = np.array([mid[0] + (mid[0] - mid[1]) * 1.0 + [0, -60], mid[0] + (mid[0] - mid[1]) * 0.6 + [0, -14]])
    far = np.array([mid[-1] + (mid[-1] - mid[-2]) * q for q in (4, 9)])
    return resample(_soft(np.concatenate([ends, mid, far]), 2), 2.0)


def _bent(k: int) -> Mesh:
    n, s = BENTS[k]
    d = (s - n) / np.linalg.norm(s - n)
    parts = []
    for p, w in ((n + 0.6 * d, 1), (s - 0.6 * d, -1)):
        parts.append(slabbed(p - 0.2 * d, p + 0.2 * d, 0.42, 0, SPRING, PAINTED, K.IRON, k))
        parts.append(slabbed(p - 0.4 * d, p + 0.4 * d, 0.8, 0, 0.3, (0.3, 0.29, 0.28), K.CONCRETE, k))
        for q in range(4):                                                                 # a curved bracket under the girder
            a0, a1 = q * math.pi / 8, (q + 1) * math.pi / 8
            f = lambda a: np.r_[p + w * d * (0.2 + 1.7 * (1 - math.cos(a))), SPRING - 1.7 + 1.7 * math.sin(a)]
            parts.append(_rod(f(a0), f(a1), 0.11, PAINTED))
    parts.append(slabbed(n, s, 0.40, SPRING, SPRING + 0.95, PAINTED, K.IRON, k))
    return Mesh.join(*parts)


@lru_cache(maxsize=8)
def deck(sag: float = 0.0) -> Mesh:
    """Girders, ties and rails.  ``sag`` 0..1: how far the piece by the tank has come down and been pushed out of line."""
    p = rail_line()
    q = np.linspace(0, 1, len(p))
    d = np.gradient(p, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    side = np.stack([-d[:, 1], d[:, 0]], 1)
    hit = np.linalg.norm(p - 0.5 * (BENTS[3][0] + BENTS[3][1]), axis=1)
    w = np.clip(1 - hit / 19, 0, 1)
    w = w * w * (3 - 2 * w) * sag
    p = p - side * (2.4 * w)[:, None] * np.sign(side[:, 1:])
    z = -3.3 * w
    parts = []

    def ribbon(o0, o1, z0, z1, color, kind, up=True):
        a, b = p + side * o0, p + side * o1
        n = len(p)
        v = np.concatenate([np.column_stack([a, z + z0]), np.column_stack([b, z + z1])])
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
        i = np.arange(n - 1)
        f = np.concatenate([np.stack([i, i + n, i + n + 1], 1), np.stack([i, i + n + 1, i + 1], 1)])
        nn = np.tile([0, 0, 1.0 if up else -1.0], (2 * n, 1)) if z0 == z1 else np.tile(np.column_stack([side, 0 * z]), (2, 1))
        own = np.column_stack([np.tile(s, 2), np.zeros(2 * n), np.repeat([0.0, max(abs(o1 - o0), abs(z1 - z0))], n)])
        parts.append(Mesh(v, f, nn, np.tile(np.asarray(color, float), (2 * n, 1)), np.full(2 * n, 0.03), own, np.full(2 * n, kind)))
    for o in (-3.9, -1.0, 1.0, 3.9):                                                        # plate girders under the rails, with their flanges
        ribbon(o, o, SPRING + 0.1, DECK - 0.2, PAINTED, K.IRON)
        ribbon(o - 0.2, o + 0.2, SPRING + 0.1, SPRING + 0.1, PAINTED, K.IRON, False)
    ribbon(-4.3, 4.3, DECK - 0.1, DECK - 0.1, (0.155, 0.125, 0.10), K.TIES)
    for o in (-4.4, 4.4):
        ribbon(o, o, DECK - 0.35, DECK + 0.12, (0.13, 0.11, 0.09), K.TIMBER)
    for t in (-2.1, 2.1):
        for o in (-0.72, 0.72):
            ribbon(t + o - 0.04, t + o + 0.04, DECK + 0.06, DECK + 0.06, (0.44, 0.43, 0.43), 0)
            ribbon(t + o, t + o, DECK - 0.1, DECK + 0.06, (0.17, 0.12, 0.10), 0)
    # bracing between the girders, seen from the street
    for k in range(0, len(p) - 2, 2):
        parts.append(_rod((*(p[k] - 3.9 * side[k]), SPRING + 0.3 + z[k]), (*(p[k + 2] + 3.9 * side[k + 2]), SPRING + 0.3 + z[k + 2]), 0.06, PAINTED))
    return Mesh.join(*parts)


@lru_cache(maxsize=4)
def bents(sheared: bool = False) -> Mesh:
    if not sheared:
        return Mesh.join(*[_bent(k) for k in range(len(BENTS))])
    parts = [_bent(k) for k in range(len(BENTS)) if k != 3]
    n, s = BENTS[3]
    d = (s - n) / np.linalg.norm(s - n)
    m = _bent(3)
    keep = np.where((m.v[:, :2] - n) @ d > 12)[0]
    lean = m.v.copy()
    c = (m.v[:, :2] - s) @ d
    lean[:, 2] = np.maximum(0.1, m.v[:, 2] - np.clip(-c, 0, 40) * 0.17)
    m = Mesh(lean, m.f[np.isin(m.f, keep).all(1)], m.n, m.c, m.s, m.o, m.m)
    a = n + 0.6 * d                                                                        # the column itself, cut near its foot and folded back under the track
    fold = [slabbed(a - 0.2 * d, a + 0.2 * d, 0.42, 0, 0.7, PAINTED, K.IRON, 3), _rod((*(a + 1.0 * d), 0.8), (*(a + 5.0 * d), 3.3), 0.24, PAINTED, 4), _rod((*(n + 0.2 * d), 3.0), (*(s - 8 * d), SPRING), 0.4, PAINTED, 4)]
    return Mesh.join(*parts, m, *fold)


def rail_at(s: float, track: float = 2.1):
    """A point on the line, ``s`` metres along it from its western end: place and heading in degrees."""
    p = rail_line()
    c = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    s = min(max(s, 2.0), c[-1] - 2.0)
    f = lambda q: np.array([np.interp(q, c, p[:, 0]), np.interp(q, c, p[:, 1])])
    d = f(s + 1) - f(s - 1)
    d /= np.linalg.norm(d)
    return f(s) + track * np.array([-d[1], d[0]]), math.degrees(math.atan2(d[1], d[0]))


CAR_LONG = 14.4


@lru_cache(maxsize=2)
def car(front: bool = False) -> Mesh:
    """An elevated car, its floor over the origin, along x."""
    L, B, green = CAR_LONG, 2.62, (0.115, 0.055, 0.045)
    p = [(-L / 2, -B / 2), (L / 2, -B / 2), (L / 2, B / 2), (-L / 2, B / 2)]
    parts = [facade(p[0], p[1], 0, 2.35, green, K.CAR, 1), facade(p[2], p[3], 0, 2.35, green, K.CAR, 2), facade(p[1], p[2], 0, 2.35, green, K.CAR, 3, 0.45), facade(p[3], p[0], 0, 2.35, green, K.CAR, 4, 0.45)]
    y = np.linspace(-1, 1, 9)
    g = np.array([[(x, 1.42 * v, 2.35 + 0.62 * (1 - v ** 4) ** 0.7 * (1 if abs(x) < L / 2 else 0.35)) for v in y] for x in (-L / 2 - 0.35, -L / 2 + 0.7, L / 2 - 0.7, L / 2 + 0.35)])
    parts.append(surface(g, (0.17, 0.165, 0.155), 0.08, flip=False))
    parts[-1].n = np.where(parts[-1].n[:, 2:] < 0, -parts[-1].n, parts[-1].n)
    parts.append(box((L, B, 0.24), (0, 0, -0.10), (0.05, 0.045, 0.04)))
    for x in (-4.9, 4.9):
        parts.append(box((2.5, 1.9, 0.35), (x, 0, -0.45), (0.04, 0.04, 0.04)))
        for dx in (-0.8, 0.8):
            for s in (-0.75, 0.75):
                parts.append(_disc((x + dx, s, -0.42), 0.42, (0, 1, 0), (0.07, 0.065, 0.06)))
    for s in (-0.55, 0.55):
        parts.append(box((0.06, 0.24, 0.24), (L / 2 + 0.03, s, 2.0), (1.9, 1.7, 1.25)))
    return Mesh.join(*parts)


def _disc(c, r, n, color, k=14, thick=0.12) -> Mesh:
    n = np.asarray(n, float)
    a = _rod(np.asarray(c) - n * thick / 2, np.asarray(c) + n * thick / 2, r, color, k)
    v = np.concatenate([a.v[:k], a.v[k:]])
    f = np.concatenate([[[0, i, i + 1] for i in range(1, k - 1)], [[k, k + i + 1, k + i] for i in range(1, k - 1)]])
    caps = Mesh(v, np.array(f), np.concatenate([np.tile(-n, (k, 1)), np.tile(n, (k, 1))]), np.tile(np.asarray(color, float), (2 * k, 1)), np.full(2 * k, 0.05))
    return Mesh.join(a, caps)


def train(s: float, cars: int = 3, track: float = 2.1, back: bool = False) -> Mesh:
    """A train whose first car's nose is ``s`` metres along the line."""
    out = []
    for k in range(cars):
        q = s - (k + 0.5) * (CAR_LONG + 0.7) * (-1 if back else 1)
        (a, _), (b, _) = rail_at(q - 4.9, track), rail_at(q + 4.9, track)
        h = math.degrees(math.atan2(*(b - a)[::-1])) + (180 if back else 0)
        out.append(car().moved(rotation(h), (*(0.5 * (a + b)), DECK + 0.92)))
    return Mesh.join(*out)


# --------------------------------------------------------------------------------------------------------------- buildings
RED, DARKRED, BUFF, PLUM = (0.30, 0.175, 0.135), (0.235, 0.135, 0.108), (0.39, 0.325, 0.24), (0.215, 0.14, 0.125)
GREYWOOD, CREAM, PAINT_GREEN = (0.26, 0.245, 0.225), (0.50, 0.46, 0.38), (0.17, 0.205, 0.165)


@lru_cache(maxsize=1)
def buildings() -> dict:
    """What stands near the tank: name -> (mesh, how much molasses against it brings it down; 0: it stands)."""
    b = {}
    b["shed"] = (gabled(0.5 * (at(265, 1338) + at(290, 1415)), 0.5 * (at(510, 1290) + at(492, 1378)), 23.5, 0, 6.5, 3.4, (0.25, 0.225, 0.19), (0.15, 0.145, 0.14), K.SHED, 5), 0)
    for name, p, q, wide, seed in (("B", (135, 1434), (194, 1606), 12.5, 21), ("C", (241, 1409), (281, 1533), 11.5, 22), ("D", (441, 1399), (415, 1527), 12.5, 23)):
        b[name] = (gabled(at(*p), at(*q), wide, 0, 4.6, 1.9, (0.30, 0.17, 0.125) if name != "C" else (0.27, 0.24, 0.20), (0.16, 0.15, 0.145), K.SHED, seed), 0 if name != "D" else 3.8)
    b["lean"] = (gabled(at(305, 1415), at(323, 1477), 6.5, 0, 3.4, 1.0, GREYWOOD, (0.15, 0.14, 0.13), K.SHED, 24), 0)
    b["tool house"] = (gabled(at(420, 1652), at(446, 1642), 6.0, 0, 3.0, 1.3, PAINT_GREEN, (0.14, 0.13, 0.125), K.SHED, 25), 0.8)
    b["office"] = (gabled(at(480, 1672), at(512, 1604), 8.6, 0, 6.0, 2.3, CREAM, (0.17, 0.16, 0.155), K.BOARDS, 26), 1.6)
    b["blacksmith"] = (gabled(at(513, 1601), at(533, 1558), 8.6, 0, 4.0, 1.9, GREYWOOD, (0.16, 0.15, 0.14), K.SHED, 27), 1.3)
    b["stable"] = (gabled(at(487, 1610), at(507, 1566), 9.5, 0, 6.2, 2.6, (0.31, 0.165, 0.12), (0.17, 0.155, 0.15), K.SHED, 28), 1.6)
    b["carpenter"] = (gabled(at(535, 1554), at(560, 1500), 8.6, 0, 4.2, 1.9, (0.33, 0.29, 0.22), (0.15, 0.145, 0.14), K.SHED, 29), 1.3)
    b["firehouse"] = (gabled(at(554, 1492), at(566, 1432), 11.0, 0, 8.6, 2.6, (0.45, 0.42, 0.36), (0.15, 0.15, 0.155), K.BOARDS, 30), 2.4)
    b["pier house"] = (gabled(at(640, 1500), at(690, 1385), 9.0, 0, 5.0, 2.0, (0.36, 0.33, 0.27), (0.16, 0.15, 0.15), K.BOARDS, 31), 0)
    b["frame house"] = (gabled(at(392, 1748), at(402, 1790), 7.6, 0, 8.8, 2.6, (0.43, 0.40, 0.33), (0.15, 0.14, 0.135), K.BOARDS, 33), 1.3)
    return b


@lru_cache(maxsize=1)
def houses() -> Mesh:
    """The brick side of Commercial Street and the hill behind it, and farther off the North End."""
    rng = np.random.default_rng(1919)
    parts = []
    s = resample(SOUTH_KERB[2:], 1.0)
    d = np.gradient(s, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    out = np.stack([d[:, 1], -d[:, 0]], 1)
    frame = 0.5 * (at(392, 1748) + at(402, 1790))
    i, k = 2, 0
    while i < len(s) - 20:
        w = int(rng.integers(7, 15))
        a, b = s[i] + 4.3 * out[i], s[min(i + w, len(s) - 1)] + 4.3 * out[min(i + w, len(s) - 1)]
        mid = 0.5 * (a + b)
        if np.linalg.norm(mid - frame) < 10.5:                                              # the wooden house stands here
            i += 3
            continue
        deep, high = rng.uniform(13, 19), 3.2 * rng.integers(3, 6) + 1.1
        n = np.array([(b - a)[1], -(b - a)[0]]) / np.linalg.norm(b - a)
        col = np.array([RED, DARKRED, PLUM, BUFF, RED][int(rng.integers(5))]) * rng.uniform(0.85, 1.12)
        parts.append(prism([a, a + n * deep, b + n * deep, b], 0, high, col, kind=K.BRICKS, seed=int(rng.integers(3, 90))))
        for q in range(int(rng.integers(1, 3))):
            c = a + (b - a) * rng.uniform(0.15, 0.85) + n * deep * rng.uniform(0.25, 0.8)
            parts.append(slabbed(c - 0.7 * d[i], c + 0.7 * d[i], 0.6, high - 0.4, high + rng.uniform(0.9, 1.8), DARKRED, K.PLAINBRICK, k))
        i += w + (0 if rng.random() < 0.85 else 3)
        k += 1
    turn = rotation(math.degrees(math.atan2(*(SOUTH_KERB[7] - SOUTH_KERB[4])[::-1])))[:2, :2]
    for row in range(1, 9):                                                                # streets of houses up the hill
        x = -230.0
        while x < 330:
            w = rng.uniform(8, 17)
            c = np.array([x + w / 2, -28.0 - row * rng.uniform(24, 26)])
            c = turn @ c + [0, -28]
            x += w + (0.0 if rng.random() < 0.88 else 6.0)
            if c[1] > np.interp(c[0], s[:, 0], s[:, 1]) - 34 or c[0] < -150 and c[1] > -80:
                continue
            z, high = float(hill(*c)), 3.2 * rng.integers(3, 6) + 1
            p = [c + turn @ np.array(q) for q in ((-w / 2, -6), (w / 2, -6), (w / 2, 6), (-w / 2, 6))]
            col = np.array([RED, DARKRED, PLUM, BUFF, RED, CREAM][int(rng.integers(6))]) * rng.uniform(0.8, 1.1)
            parts.append(prism(p, z - 2, z + high, col, kind=K.BRICKS, seed=int(rng.integers(1, 30)) * 3, edge=0.5 if row < 4 else 0))
            if row < 6:
                q = c + turn @ np.array([rng.uniform(-w / 3, w / 3), rng.uniform(-4, 4)])
                parts.append(slabbed(q - [0.6, 0], q + [0.6, 0], 0.6, z + high - 0.4, z + high + rng.uniform(0.9, 1.7), DARKRED, K.PLAINBRICK, 1))
    for x0, x1, y0, y1 in ((-420, -120, 0, 90), (-420, -150, -110, -30), (130, 420, 5, 55), (190, 460, -190, -95)):      # wharves and warehouses up and down the shore
        x = x0
        while x < x1:
            w, y = rng.uniform(16, 34), rng.uniform(y0, y1 - 14)
            z = float(hill(x, y))
            parts.append(prism([(x, y), (x + w, y), (x + w, y + rng.uniform(12, 22)), (x, y + 14)], z - 1, z + rng.uniform(7, 19), np.array([RED, DARKRED, BUFF, GREYWOOD][int(rng.integers(4))]) * rng.uniform(.8, 1.05), kind=K.BRICKS, seed=3 * int(rng.integers(30)), edge=0.5))
            x += w * rng.uniform(0.5, 1.2)
    p = turn @ np.array([20.0, -170.0])                                                    # the white steeple up behind Copp's Hill
    z = float(hill(*p))
    parts.append(prism([p + q for q in ((-3, -3), (3, -3), (3, 3), (-3, 3))], z, z + 30, RED, kind=K.PLAINBRICK, seed=4))
    for w0, w1, z0, z1 in ((2.4, 2.4, 30, 36), (1.7, 1.7, 36, 41), (1.6, 0.05, 41, 54)):
        q = np.linspace(0, 2 * np.pi, 9)
        parts.append(surface(np.array([[(p[0] + r * math.cos(a), p[1] + r * math.sin(a), z + h) for a in q] for r, h in ((w0, z0), (w1, z1))]), (0.72, 0.71, 0.68), 0.03, True))
    return Mesh.join(*parts)


@lru_cache(maxsize=1)
def far_shore() -> Mesh:
    """Charlestown and its Navy Yard over the water: sheds, chimneys, cranes and masts, grey with distance."""
    rng = np.random.default_rng(12)
    parts = [flat([(-900, 470), (900, 540), (900, 1400), (-900, 1400)], 0.6, (0.22, 0.21, 0.2), K.YARD), facade((900, 540), (-900, 470), -3, 0.7, (0.25, 0.23, 0.2), K.PLAINBRICK)]
    parts[-1] = facade((-900, 470), (900, 540), -3, 0.7, (0.25, 0.23, 0.2), K.PLAINBRICK)
    x = -880.0
    while x < 880:
        for row in range(4):
            w, dp, hi = rng.uniform(18, 60), rng.uniform(12, 22), rng.uniform(7, 19)
            y = 492 + 0.039 * x + row * 48 + rng.uniform(0, 16)
            parts.append(prism([(x, y), (x + w, y), (x + w, y + dp), (x, y + dp)], 0, hi + 5 * row, np.array([RED, DARKRED, BUFF, GREYWOOD][int(rng.integers(4))]) * 0.9, kind=K.PLAINBRICK if rng.random() < .4 else K.BRICKS, seed=3 * int(rng.integers(30)), edge=0))
        if rng.random() < 0.35:
            cx, cy, hh = x + rng.uniform(0, 40), 540 + 0.039 * x + rng.uniform(0, 90), rng.uniform(32, 58)
            parts.append(_rod((cx, cy, 0), (cx, cy, hh), (1.9, 1.2), (0.26, 0.15, 0.115), 8))
        x += rng.uniform(34, 62)
    for x in np.arange(-300, 420, 85.0):                                                    # grey ships lying at the piers
        x += rng.uniform(-20, 20)
        parts.append(steamer(80, (0.30, 0.32, 0.34)).moved(rotation(rng.uniform(80, 100)), (x, 440 + 0.039 * x, -1.9), 0.8))
    return Mesh.join(*parts)


@lru_cache(maxsize=4)
def steamer(long: float = 86.0, color=(0.055, 0.05, 0.055)) -> Mesh:
    """A plain cargo steamer, bow towards +x, floating at z = 0."""
    s, wide, high = np.linspace(-1, 1, 25), 6.4, 4.6
    rings = []
    for q in s:
        b = wide * (1 - abs(q) ** (3.2 if q > 0 else 5)) ** 0.62 + 0.02
        z1 = high + 1.6 * max(0, q) ** 3 + 0.7 * max(0, -q) ** 3
        rings.append([(q * long / 2 + (1.6 * q * u if abs(q) == 1 else 0), v * b, z) for v, z, u in ((-1, z1, 1), (-1, 1.2, 0), (-0.92, -1.0, 0), (0.92, -1.0, 0), (1, 1.2, 0), (1, z1, 1))])
    g = np.array(rings)
    c = lambda v: np.where(v[:, 2:] < 0.5, np.array([[0.24, 0.07, 0.05]]), np.asarray(color)[None])
    hull = surface(g, c, 0.05)
    parts = [hull]
    deck_ = np.array([[(q[0][0], q[0][1], q[0][2] - 0.9), (q[-1][0], q[-1][1], q[-1][2] - 0.9)] for q in rings])
    m = surface(deck_, (0.30, 0.25, 0.19), 0.02)
    m.n[:] = (0, 0, 1)
    parts.append(of(m, K.WHARF))
    white = (0.62, 0.60, 0.55) if color[0] < 0.2 else (0.36, 0.38, 0.40)
    for x, l, b, z0, z1 in ((-0.02 * long, 0.17 * long, 9.6, 3.6, 6.6), (0.0, 0.12 * long, 8.2, 6.6, 9.0), (0.035 * long, 4.2, 9.8, 9.0, 11.2), (-0.42 * long, 0.09 * long, 7, 3.9, 6.6), (0.40 * long, 0.09 * long, 6.4, 4.2, 6.4)):
        parts.append(of(box((l, b, z1 - z0), (x, 0, 0.5 * (z0 + z1)), white, 0.05), 0))
    parts.append(_rod((-0.05 * long, 0, 8), (-0.055 * long, 0, 16.5), 1.25, (0.20, 0.09, 0.05), 16))
    parts.append(_rod((-0.0545 * long, 0, 14.6), (-0.055 * long, 0, 16.6), 1.29, (0.04, 0.04, 0.04), 16))
    for x in (-0.27 * long, 0.23 * long):
        parts.append(_rod((x, 0, 3), (x - 0.4, 0, 23), (0.26, 0.12), (0.36, 0.27, 0.17), 7))
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(_rod((x, 0, 5.5), (x + sx * 9, sy * 2.4, 13.5), (0.13, 0.08), (0.36, 0.27, 0.17), 5))
            parts.append(_rod((x - 0.3, 0, 21), (x + sx * 9, 2.4, 13.5), 0.025, k=3))
            parts.append(_rod((x - 0.3, 0, 21), (x + sx * 0.14 * long, 0, 5), 0.025, k=3))
        for sx in (-1, 1):
            parts.append(box((7, 5, 1.1), (x + sx * 6.5, 0, 4.4), (0.20, 0.16, 0.12)))
    return Mesh.join(*parts)


def tanker() -> Mesh:
    """The steamer at the wharf, where the plan has its "molasses ship"."""
    a, b = at(340, 1296), at(556, 1244)
    h = math.degrees(math.atan2(*(b - a)[::-1]))
    n = np.array([-(b - a)[1], (b - a)[0]]) / np.linalg.norm(b - a)
    return steamer().moved(rotation(h), (*(0.5 * (a + b) + 5.0 * n), -1.9))


# ------------------------------------------------------------------------------------------------------------- small things
SKIN = (0.46, 0.31, 0.22)


def folk(seed: int = 0, who: str = "man", stride: float = 0.0, pose: str = "stand") -> Mesh:
    """Somebody in the clothes of 1919, facing +x.  ``who``: man, woman, child, sailor, police; ``stride``: -1..1, a step; ``pose``: stand, carry, bend, sit."""
    from videos.lastten.vasa.world import tube, turned
    rng = np.random.default_rng(seed)
    coat = np.array([(0.075, 0.075, 0.085), (0.13, 0.10, 0.075), (0.10, 0.105, 0.115), (0.17, 0.145, 0.11), (0.09, 0.085, 0.075), (0.115, 0.075, 0.065)][int(rng.integers(6))]) * rng.uniform(0.85, 1.3)
    legs = np.array([(0.07, 0.068, 0.07), (0.12, 0.105, 0.085), (0.09, 0.09, 0.10)][int(rng.integers(3))])
    if who == "sailor":
        coat, legs = np.array((0.040, 0.044, 0.062)), np.array((0.040, 0.044, 0.062))
    if who == "police":
        coat, legs = np.array((0.04, 0.05, 0.085)), np.array((0.04, 0.05, 0.08))
    k, sit, lean = [], pose == "sit", 0.55 if pose == "bend" else 0.04 + 0.05 * abs(stride)
    long = 0.52 if who in ("man", "police") and rng.random() < 0.7 or who == "police" else 0.80
    if who == "woman":
        k.append(turned([(0.235, 0.16), (0.215, 0.45), (0.17, 0.80), (0.135, 1.02)], legs * 1.2, 14))
        for s in (-1, 1):
            k.append(box((0.23, 0.08, 0.09), (0.06 + 0.16 * stride * s, 0.08 * s, 0.05), (0.03, 0.026, 0.024)))
    else:
        for s in (-1, 1):
            f = 0.34 * stride * s
            if sit:
                k.append(tube([(0, 0.10 * s, 0.48), (0.42, 0.12 * s, 0.50), (0.46, 0.12 * s, 0.06)], (0.10, 0.08, 0.06), legs, 7))
                f = 0.46
            else:
                k.append(tube([(0, 0.09 * s, 0.94), (0.5 * f + 0.05 * abs(stride), 0.10 * s, 0.50), (f, 0.10 * s, 0.07)], (0.10, 0.078, 0.062), legs, 7))
            k.append(box((0.27, 0.10, 0.10), (f + 0.05, 0.10 * s, 0.05), (0.035, 0.03, 0.026)))
    z = -0.45 if sit else 0.0
    up = [turned([(0.19 if long < 0.7 else 0.165, long), (0.165, 0.95), (0.150, 1.08), (0.185, 1.34), (0.13, 1.47), (0.06, 1.52)], coat, 12, squash=1.22)]
    up.append(turned([(0, 1.50), (0.055, 1.51), (0.075, 1.58), (0.097, 1.68), (0.09, 1.76), (0, 1.80)], np.array(SKIN) * rng.uniform(0.85, 1.1), 10).moved(np.eye(3), (0.015, 0, 0)))
    hair = np.array([(0.05, 0.035, 0.025), (0.11, 0.07, 0.04), (0.18, 0.17, 0.16)][int(rng.integers(3))])
    if who == "woman":
        up.append(turned([(0, 1.62), (0.09, 1.60), (0.12, 1.68), (0.112, 1.77), (0, 1.83)], hair, 9).moved(np.eye(3), (-0.03, 0, 0)))
        up.append(turned([(0.19, 1.755), (0.185, 1.775), (0.12, 1.785), (0.115, 1.86), (0, 1.88)], coat * 0.8 + 0.02, 12))
    elif who == "sailor":
        up.append(turned([(0.10, 1.72), (0.135, 1.80), (0.125, 1.83), (0, 1.84)], (0.045, 0.05, 0.085), 11))
        up.append(turned([(0.20, 1.40), (0.10, 1.505)], (0.05, 0.065, 0.12), 11, squash=1.2))
    elif who == "police":
        up.append(turned([(0.125, 1.70), (0.115, 1.73), (0.11, 1.84), (0.06, 1.92), (0, 1.94)], (0.035, 0.04, 0.07), 11))
        up.append(box((0.02, 0.05, 0.06), (0.19, 0.08, 1.30), (0.6, 0.55, 0.4)))
    elif rng.random() < 0.72 or who == "child":                                            # a flat cap
        up.append(turned([(0.098, 1.70), (0.135, 1.755), (0.13, 1.79), (0, 1.825)], np.array([(0.12, 0.10, 0.085), (0.07, 0.07, 0.075), (0.16, 0.135, 0.10)][int(rng.integers(3))]), 11).moved(np.eye(3), (0.02, 0, 0)))
        up.append(box((0.09, 0.14, 0.015), (0.13, 0, 1.725), (0.07, 0.06, 0.055)))
    else:                                                                                  # a bowler
        up.append(turned([(0.155, 1.735), (0.15, 1.75), (0.105, 1.755), (0.10, 1.83), (0.05, 1.875), (0, 1.88)], (0.035, 0.033, 0.033), 12))
    for s in (-1, 1):
        sw = -0.28 * stride * s
        if pose == "carry":
            el, ha = (0.08, 0.26 * s, 1.14), (0.32, 0.20 * s, 1.08)
        elif pose == "bend":
            el, ha = (0.16, 0.24 * s, 1.10), (0.36, 0.14 * s, 0.90)
        elif pose == "point" and s < 0:
            el, ha = (0.24, -0.26, 1.36), (0.52, -0.26, 1.46)
        else:
            el, ha = (0.5 * sw - 0.01, 0.255 * s, 1.14), (sw + 0.05, 0.245 * s, 0.90)
        up.append(tube([(0, 0.175 * s, 1.40), el, ha], (0.068, 0.056, 0.042), coat, 7))
        up.append(turned([(0, -0.05), (0.042, 0), (0, 0.06)], np.array(SKIN), 6).moved(np.eye(3), ha))
    m = Mesh.join(*up)
    hip = np.array([0, 0, 0.95])
    m = Mesh((m.v - hip) @ rotation(0, -math.degrees(lean), 0).T + hip + [0, 0, z], m.f, m.n @ rotation(0, -math.degrees(lean), 0).T, m.c, m.s, m.o, m.m)
    m = Mesh.join(*k, m)
    size = {"child": rng.uniform(0.70, 0.78), "woman": 0.94}.get(who, rng.uniform(0.97, 1.05))
    return m.moved(np.eye(3), (0, 0, 0), size)


@lru_cache(maxsize=4)
def horse(seed: int = 0) -> Mesh:
    from videos.lastten.vasa.world import tube
    c = np.array([(0.13, 0.075, 0.045), (0.20, 0.12, 0.07), (0.10, 0.09, 0.085)][seed % 3])
    k = [tube([(-0.85, 0, 1.22), (-0.70, 0, 1.25), (-0.2, 0, 1.18), (0.35, 0, 1.20), (0.70, 0, 1.28)], (0.10, 0.30, 0.33, 0.31, 0.20), c, 12),
         tube([(0.55, 0, 1.36), (0.85, 0, 1.70), (1.02, 0, 1.98)], (0.22, 0.15, 0.11), c, 9), tube([(1.0, 0, 2.02), (1.2, 0, 1.90), (1.46, 0, 1.66)], (0.115, 0.105, 0.065), c, 8),
         tube([(-0.88, 0, 1.38), (-1.05, 0, 1.10), (-1.04, 0, 0.62)], (0.05, 0.07, 0.03), c * 0.35, 6), tube([(0.50, 0, 1.55), (0.78, 0, 1.86), (0.98, 0, 2.12)], (0.05, 0.06, 0.03), c * 0.35, 5)]
    for x in (-0.68, 0.52):
        for s in (-1, 1):
            b = 0.10 if x < 0 else 0.0
            k.append(tube([(x, 0.17 * s, 1.15), (x - b, 0.17 * s, 0.62), (x + 0.02, 0.17 * s, 0.10), (x + 0.05, 0.17 * s, 0.0)], (0.15, 0.075, 0.05, 0.065), c * 0.85, 7))
    for s in (-1, 1):
        k.append(tube([(0.98, 0.06 * s, 2.06), (1.0, 0.07 * s, 2.20)], (0.035, 0.012), c, 5))
    return Mesh.join(*k)


def _wheel(at_, r, color=(0.24, 0.10, 0.06), spokes=10) -> Mesh:
    th = np.linspace(0, 2 * np.pi, 19)
    p = np.stack([at_[0] + r * np.cos(th), np.full(19, at_[1]), at_[2] + r * np.sin(th)], 1)
    k = [_rod(p[i], p[i + 1], 0.045, (0.06, 0.055, 0.05), 5) for i in range(18)]
    k += [_rod(at_, p[int(i * 18 / spokes)], 0.028, color, 4) for i in range(spokes)]
    return Mesh.join(*k, _disc(at_, 0.10, (0, 1, 0), color, 8, 0.2))


@lru_cache(maxsize=4)
def wagon(seed: int = 0) -> Mesh:
    """A delivery wagon and its horse, heading +x."""
    c = [(0.16, 0.20, 0.15), (0.26, 0.10, 0.07), (0.30, 0.24, 0.13)][seed % 3]
    k = [box((3.4, 1.7, 0.16), (0, 0, 1.02), (0.22, 0.17, 0.12)), box((3.4, 0.07, 0.55), (0, 0.82, 1.35), c), box((3.4, 0.07, 0.55), (0, -0.82, 1.35), c), box((0.07, 1.7, 0.55), (-1.68, 0, 1.35), c), box((0.5, 1.5, 0.12), (1.45, 0, 1.85), (0.2, 0.15, 0.1))]
    rng = np.random.default_rng(seed)
    for q in range(7):
        k.append(of(box((0.62, 0.5, 0.5), (-1.25 + 0.62 * (q % 4), 0.35 if q < 4 else -0.35, 1.36 + rng.uniform(0, .05)), (0.33, 0.25, 0.16)), K.TIMBER))
    for x, r in ((-1.05, 0.62), (1.05, 0.50)):
        for s in (-0.95, 0.95):
            k.append(_wheel((x, s, r), r))
    for s in (-0.45, 0.45):
        k.append(_rod((1.6, s, 0.95), (3.9, s, 1.15), 0.035, (0.2, 0.14, 0.08)))
    k.append(horse(seed).moved(np.eye(3), (3.15, 0, 0)))
    k.append(folk(50 + seed, "man", 0, "sit").moved(np.eye(3), (1.35, 0, 1.45)))
    return Mesh.join(*k)


@lru_cache(maxsize=4)
def truck(seed: int = 0) -> Mesh:
    """A motor truck of about 1917, heading +x."""
    c = [(0.10, 0.13, 0.12), (0.20, 0.07, 0.055), (0.13, 0.12, 0.10)][seed % 3]
    k = [box((5.2, 0.8, 0.18), (0, 0, 0.75), (0.05, 0.045, 0.04)), of(box((3.1, 1.95, 0.12), (-1.05, 0, 0.98), (0.24, 0.18, 0.12)), K.TIMBER), box((3.1, 0.06, 1.15), (-1.05, 0.97, 1.6), c), box((3.1, 0.06, 1.15), (-1.05, -0.97, 1.6), c), box((0.06, 1.95, 1.15), (-2.58, 0, 1.6), c),
         box((0.06, 1.95, 1.35), (0.52, 0, 1.7), c), box((1.25, 1.75, 0.55), (1.0, 0, 1.12), c), box((1.75, 2.0, 0.07), (0.75, 0, 2.42), (0.05, 0.05, 0.05)), box((1.15, 0.86, 0.72), (2.15, 0, 1.22), c), box((0.1, 0.80, 0.74), (2.76, 0, 1.22), (0.33, 0.30, 0.22), 0.3)]
    for s in (-0.8, 0.8):
        k += [_rod((1.5, s, 1.4), (1.5, s, 2.4), 0.03), _wheel((-1.6, s * 1.1, 0.5), 0.5, (0.27, 0.23, 0.13)), _wheel((2.1, s * 1.02, 0.46), 0.46, (0.27, 0.23, 0.13)), box((1.2, 0.26, 0.04), (2.1, s * 1.02, 1.0), (0.04, 0.04, 0.04)), _disc((2.7, s * 0.62, 1.42), 0.13, (1, 0, 0), (0.55, 0.52, 0.42), 10)]
    k.append(folk(60 + seed, "man", 0, "sit").moved(np.eye(3), (0.85, 0.35, 0.92)))
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def yard_things() -> Mesh:
    """Lamp posts, poles, barrels, crates, heaps of paving stone, freight cars on the sidings."""
    rng = np.random.default_rng(3)
    k = []
    for q in range(1, len(SOUTH_KERB) - 1):
        d = SOUTH_KERB[q + 1] - SOUTH_KERB[q]
        n = int(np.linalg.norm(d) // 26) + 1
        for j in range(n):
            p = SOUTH_KERB[q] + d * (j + 0.5) / n
            p = p + 0.8 * np.array([d[1], -d[0]]) / np.linalg.norm(d)
            k += [_rod((*p, 0), (*p, 3.6), (0.07, 0.045), (0.05, 0.06, 0.055), 7), box((0.32, 0.32, 0.45), (*p, 3.85), (0.55, 0.52, 0.42)), box((0.4, 0.4, 0.06), (*p, 4.12), (0.04, 0.04, 0.04))]
    for a, h in (((575, 1600), 60), ((600, 1560), 62), ((625, 1490), 65), ((590, 1640), 60)):  # paving stone and lumber in the city's yard
        p = at(*a)
        for q in range(26):
            k.append(of(box((0.5, 0.32, 0.32), (*(p + rng.normal(0, 1.5, 2)), 0.16 + 0.3 * (q % 3)), np.array((0.36, 0.35, 0.33)) * rng.uniform(0.8, 1.1)), K.CONCRETE))
    for a in ((455, 1560), (470, 1510), (350, 1500), (340, 1440), (375, 1470)):
        p = at(*a)
        for q in range(7):
            o = p + rng.uniform(-1.6, 1.6, 2)
            k.append(_barrel().moved(np.eye(3), (*o, 0)))
    for a, b, c in (((190, 1470), (205, 1530), (0.20, 0.085, 0.06)), ((213, 1535), (228, 1585), (0.15, 0.13, 0.11)), ((452, 1420), (444, 1478), (0.17, 0.15, 0.12))):
        a, b = at(*a), at(*b)
        h = math.degrees(math.atan2(*(b - a)[::-1]))
        m = [gabled((-5, 0), (5, 0), 2.6, 1.0, 3.5, 0.35, c, (0.14, 0.13, 0.12), K.SHED, 41, 0.1), box((10, 2.0, 0.3), (0, 0, 0.85), (0.05, 0.045, 0.04))]
        m += [_disc((x, s, 0.45), 0.42, (0, 1, 0), (0.06, 0.055, 0.05)) for x in (-3.8, -2.4, 2.4, 3.8) for s in (-0.75, 0.75)]
        k.append(Mesh.join(*m).moved(rotation(h), (*(0.5 * (a + b)), 0.05)))
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def _barrel() -> Mesh:
    from videos.lastten.vasa.world import turned
    return turned([(0.24, 0), (0.29, 0.2), (0.30, 0.42), (0.29, 0.65), (0.24, 0.85), (0, 0.85)], (0.23, 0.16, 0.10), 10)


# ------------------------------------------------------------------------------------------------------------- let go
X0, Y0, STEP, NX, NY = -150.0, -110.0, 1.0, 320, 220
EVERY, LONG = 0.1, 46.0


def _cache() -> Path:
    import hashlib
    here = [Path(__file__), Path(__file__).parents[3] / "explainer/lastten/syrup.py"]
    key = hashlib.sha256(b"".join(p.read_bytes() for p in here)).hexdigest()[:12]
    p = Path(__file__).parents[3] / ".cache" / "lastten" / f"syrup_{key}.npz"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


@lru_cache(maxsize=1)
def flood() -> dict:
    """The molasses from the moment the wall goes, every ``EVERY`` seconds: depth, speed, when each building fell, and where the wreckage was carried."""
    path = _cache()
    b = buildings()
    names = list(b)
    if path.exists():
        z = np.load(path)
        return {"h": z["h"], "s": z["s"], "gone": dict(zip(names, z["gone"])), "track": z["track"], "from": z["origin"]}
    name = np.zeros((NY, NX), int)
    for k, n in enumerate(names, 1):
        name[heights([b[n][0]], X0, Y0, STEP, NX, NY) > 1.0] = k
    solid = (heights([houses()], X0, Y0, STEP, NX, NY) > 3.0) | (name > 0)
    x, y = np.meshgrid(X0 + (np.arange(NX) + 0.5) * STEP, Y0 + (np.arange(NY) + 0.5) * STEP)
    r = np.hypot(x, y)
    solid[r < R + 1.5] = False
    name[r < R + 1.5] = 0
    h0 = np.where(r < R, FULL, 0.0)
    h0 *= math.pi * R * R * FULL / h0.sum()
    shore = np.interp(x, np.r_[SHORE[:, 0], 76, 95], np.r_[SHORE[:, 1], 78, 82])
    slip = (x > 49) & (x < 76) & (y > 50)
    sea = (y > shore) | slip
    ground_ = np.where(sea, -2.6, hill(x, y))
    rng = np.random.default_rng(8)
    start, origin = [], []
    for k, n in enumerate(names, 1):
        if b[n][1] > 0:
            j, i = np.nonzero(name == k)
            q = rng.integers(0, len(i), 90)
            start += [np.stack([i[q] + rng.random(90), j[q] + rng.random(90)], 1)]
            origin += [k] * 90
    h, s, gone, tr = run(h0, ground_, solid, name, [0] + [b[n][1] for n in names], sea, STEP, EVERY, LONG, planks=np.concatenate(start))
    tr = tr * STEP + [X0, Y0]
    np.savez_compressed(path, h=h, s=s, gone=gone[1:], track=tr.astype(np.float32), origin=np.array(origin))
    return flood_again()


def flood_again():
    flood.cache_clear()
    return flood()


def _frame(t):
    f = flood()
    q = min(max(t / EVERY, 0), len(f["h"]) - 1.001)
    k, u = int(q), q - int(q)
    return f["h"][k].astype(np.float32) * (1 - u) + f["h"][k + 1].astype(np.float32) * u, f["s"][k].astype(np.float32) * (1 - u) + f["s"][k + 1].astype(np.float32) * u


def depth_at(x, y, t):
    h, _ = _frame(t)
    return h[np.clip(((np.asarray(y) - Y0) / STEP).astype(int), 0, NY - 1), np.clip(((np.asarray(x) - X0) / STEP).astype(int), 0, NX - 1)]


@lru_cache(maxsize=1)
def _been():
    return np.maximum.accumulate(flood()["h"][::5].astype(np.float32), axis=0)


def been(t: float):
    """How high it has stood over each cell up to ``t``, for ``street.render``."""
    if t <= 0:
        return None
    b = _been()
    return b[min(int(t / EVERY / 5), len(b) - 1)], X0, Y0, STEP


def molasses(t: float, box_=None, fine: int = 2, setting: float = 0.0) -> Mesh | None:
    """Its surface ``t`` seconds after the wall went, on a grid ``fine`` times finer than the flow's, with the lumps and folds that grid cannot hold."""
    from scipy.ndimage import gaussian_filter, zoom
    h, s = _frame(t)
    i0, i1, j0, j1 = 0, NX, 0, NY
    if box_:
        i0, i1, j0, j1 = [int(np.clip(v, 0, m)) for v, m in ((box_[0] - X0, NX), (box_[1] - X0, NX), (box_[2] - Y0, NY), (box_[3] - Y0, NY))]
    h, s = h[j0:j1, i0:i1], s[j0:j1, i0:i1]
    wet = h > 0.03
    if not wet.any():
        return None
    # let the edge reach half a cell over what is dry, so that it meets walls and thins to nothing on open ground
    g, m = gaussian_filter(np.where(wet, h, 0), 0.7), gaussian_filter(wet.astype(np.float32), 0.7)
    h = np.where(wet, 0.45 * h + 0.55 * g / np.maximum(m, 0.05), g / np.maximum(m, 0.05) * np.clip((m - 0.10) / 0.3, 0, 1))
    if fine > 1:
        h, s, m = zoom(h, fine, order=1, grid_mode=True, mode="nearest"), zoom(s, fine, order=1, grid_mode=True, mode="nearest"), zoom(m, fine, order=1, grid_mode=True, mode="nearest")
    ny, nx = h.shape
    x, y = X0 + i0 + (np.arange(nx) + 0.5) / fine, Y0 + j0 + (np.arange(ny) + 0.5) / fine
    xx, yy = np.meshgrid(x, y)
    from videos.lastten.vasa.world import noise
    fast = np.clip(s / 9, 0, 1)
    lump = noise(xx / 3.4 - 0.5 * t, yy / 3.4 + 0.4 * t, 5, 3.0) - 0.5
    h = h * (1 + lump * 0.75 * fast * np.clip(h, 0, 1.0)) + lump * 0.10 * np.clip(h / 0.3, 0, 1)
    base = np.where((yy > 40) & (h > 0), np.minimum(0.03, 0.03), 0.03)
    z = base + np.maximum(h, 0) + hill(xx, yy)
    p = np.dstack([xx, yy, z]).transpose(1, 0, 2)
    keep = (h > 0.012) & (m > 0.12)
    k = np.arange(nx * ny).reshape(nx, ny)
    kk = keep.T
    cell = kk[:-1, :-1] | kk[1:, :-1] | kk[1:, 1:] | kk[:-1, 1:]
    a, b, c, d = k[:-1, :-1][cell], k[1:, :-1][cell], k[1:, 1:][cell], k[:-1, 1:][cell]
    if not len(a):
        return None
    f = np.concatenate([np.stack([a, b, c], 1), np.stack([a, c, d], 1)])
    zx, zy = np.gradient(p[..., 2], 1 / fine)
    n = np.dstack([-zx, -zy, np.ones_like(zx)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    used, inv = np.unique(f, return_inverse=True)
    own = np.dstack([h.T, s.T, 0 * h.T]).reshape(-1, 3)[used]
    return Mesh(p.reshape(-1, 3)[used], inv.reshape(f.shape), n.reshape(-1, 3)[used], np.tile([0.05, 0.02, 0.01], (len(used), 1)), np.full(len(used), 0.6), own, np.full(len(used), K.MOLASSES))


@lru_cache(maxsize=1)
def _planks():
    rng = np.random.default_rng(77)
    n = len(flood()["from"])
    size = np.stack([rng.uniform(1.2, 5.0, n), rng.uniform(0.14, 0.34, n), rng.uniform(0.04, 0.12, n)], 1)
    big = rng.random(n) < 0.12
    size[big] = np.stack([rng.uniform(2.0, 4.5, big.sum()), rng.uniform(1.0, 2.4, big.sum()), np.full(big.sum(), 0.12)], 1)
    col = np.array([(0.25, 0.20, 0.14), (0.33, 0.27, 0.19), (0.16, 0.13, 0.10), (0.38, 0.34, 0.27)])[rng.integers(0, 4, n)]
    return size, col, rng.uniform(0, 360, n), rng.uniform(-90, 90, n), rng.normal(0, 13, (n, 2)), rng.random(n)


def wreckage(t: float, still: bool = False) -> Mesh | None:
    """Boards and beams of what has fallen, riding on it."""
    f = flood()
    names = list(buildings())
    size, col, a0, spin, tip, r = _planks()
    q = min(max(t / EVERY, 0), len(f["track"]) - 1.001)
    k, u = int(q), q - int(q)
    p = f["track"][k] * (1 - u) + f["track"][k + 1] * u
    when = np.array([f["gone"][names[i - 1]] for i in f["from"]])
    on = (when >= 0) & (t > when + 0.15 * r)
    if not on.any():
        return None
    d = depth_at(p[:, 0], p[:, 1], t)
    out = []
    for i in np.nonzero(on)[0]:
        age = min(t - when[i], 7.0)
        fall = max(0.0, 1 - (t - when[i]) / 0.9)
        rot = rotation(a0[i] + spin[i] * (1 - math.exp(-age / 3)), float(tip[i, 0]) + 40 * fall * (r[i] - 0.5), float(tip[i, 1]))
        z = d[i] * 0.96 + 0.04 + 5.0 * r[i] * fall * (1 - fall) + 2.8 * fall * r[i]
        out.append(of(box(size[i], (0, 0, 0), col[i]), K.STAINED).moved(rot, (p[i, 0], p[i, 1], z + float(hill(p[i, 0], p[i, 1])))))
    return Mesh.join(*out)


def falling(t: float) -> list:
    """The buildings as they stand, lean and go under at ``t``."""
    f, out = flood()["gone"], []
    for n, (m, _) in buildings().items():
        g = f[n]
        if g < 0 or t < g:
            out.append(m)
            continue
        u = (t - g) / 1.5
        if u < 1:
            c = m.v[:, :2].mean(0)
            away = c / np.linalg.norm(c)
            v = m.v.copy()
            up = np.clip(v[:, 2] / 9, 0, 1)
            v[:, :2] += away * (3.5 * u ** 1.5 + 5.0 * u ** 2 * up[:, None] ** 1.2)
            v[:, 2] = v[:, 2] * (1 - u ** 1.7) - 0.4 * u
            out.append(Mesh(v, m.f, m.n, m.c, m.s, m.o, m.m))
    return out


PIECES = ((-2.75, -1.85, 17.0, 1.15), (-1.85, -1.05, 15.0, 1.0), (-1.05, -0.2, 25.0, 1.15), (-0.2, 0.9, 27.0, 1.2), (0.9, 1.9, 22.0, 0.9), (1.9, 2.75, 24.0, 1.1), (2.75, 3.533, 23.0, 1.0))


def torn(t: float) -> Mesh:
    """The shell in pieces, ``t`` seconds after it opened: each is pushed out, uncurls and goes down."""
    out = []
    for k, (a0, a1, far, quick) in enumerate(PIECES):
        n, mid = 24, 0.5 * (a0 + a1)
        go = far * (1 - math.exp(-max(0.0, t) * 1.25 * quick))
        u = min(1.0, max(0.0, t) / (2.0 / quick))
        u = u * u * (3 - 2 * u)
        curl = 1 - 0.75 * u if k not in (0, 1) else 1 + 0.5 * u                           # two pieces wrap themselves round the railway's columns
        th = np.linspace(a0, a1, n + 1)
        zs = np.linspace(0, HIGH, 9)
        r = R / curl
        d = np.array([math.cos(mid), math.sin(mid)])
        s = np.array([-d[1], d[0]])
        ang = (th - mid) * curl
        lean = u * (1.53 - 0.04 * (k % 3))
        g = np.empty((9, n + 1, 3))
        for q, z in enumerate(zs):
            wave = 0.7 * u * np.sin(2.1 * ang * 3 + k + 0.35 * z)
            radial = r * np.cos(ang) - r + R + go + z * math.sin(lean) + 0.0 * wave
            g[q, :, :2] = d[None] * radial[:, None] + s[None] * (r * np.sin(ang))[:, None]
            g[q, :, 2] = 0.25 + z * math.cos(lean) + np.abs(wave) * 0.8 + 0.9 * u * (1 - np.cos(ang)) * 2 * (1 if curl < 1 else 2.2)
        m = surface(g, (0.3, 0.3, 0.3), 0.12, flip=True)
        out.append(of(m, K.PLATES, np.stack([np.tile(th * R, 9), np.zeros(len(m.v)), np.repeat(zs, n + 1)], 1), 0.15))
    drop = min(1.0, max(0.0, t) / 1.9) ** 2                                                # the roof comes down where it stood
    c = cone(HIGH * (1 - drop) + 0.6 + 0.4 * drop, 2.1)
    v = c.v.copy()
    v[:, 2] += drop * (1.3 * np.sin(v[:, 0] / 4.1) + 1.0 * np.cos(v[:, 1] / 3.3 + 1))
    v[:, 2] = np.maximum(v[:, 2], 0.4)
    out.append(Mesh(v, c.f, c.n, c.c, c.s, c.o, c.m))
    return Mesh.join(*out)


# ------------------------------------------------------------------------------------------------------------- put together
@lru_cache(maxsize=1)
def _lit(kind: str = "before"):
    """The sky's light in the streets, with the tank or without it."""
    ms = [m for m, _ in buildings().values()] + [houses(), yard_things()]
    if kind == "before":
        ms.append(tank())
    s = heights(ms, -190, -190, 1.0, 420, 320)
    x, y = np.meshgrid(-190 + np.arange(420) + 0.5, -190 + np.arange(320) + 0.5)
    s = np.maximum(s, np.where(y < 0, hill(x, y), 0))
    slab = heights([deck()], -190, -190, 1.0, 420, 320) > 3
    return sky_light(s, -190, -190, 1.0, slab, DECK)


@lru_cache(maxsize=2)
def lighting(kind: str = "before"):
    return _lit(kind)


@lru_cache(maxsize=2)
def town() -> Mesh:
    """All that never moves."""
    return Mesh.join(ground(), harbour(), houses(), yard_things(), far_shore())


def before(buildings_: bool = True) -> list:
    return [town(), tank(), deck(), bents()] + ([m for m, _ in buildings().values()] if buildings_ else [])

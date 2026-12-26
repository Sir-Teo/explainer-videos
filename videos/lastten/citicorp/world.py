"""Midtown Manhattan in the summer of 1978, for ``explainer.lastten.city``: the tower at Lexington Avenue and 53rd Street, the church under its corner,
and the streets round it.

Metres; x across town (east), y uptown, z up, the pavement at z = 0; the origin is the middle of the tower.  The city's grid is laid square to the axes: its
real north lies 29 degrees to the left of ``y``.  The tower's measures are the Landmarks Commission's (LP-2582, 2016) and NIST's; see GUESSED for the rest."""

from __future__ import annotations

import math
from functools import lru_cache

import numpy as np

from explainer.lastten import city as X
from explainer.lastten.city import CARS, CONCRETE, DARK, GLASS, GRANITE, PLAIN, RIBBON, SILVER, STEEL, STONE, TREES, City, bar, block, box, solid
from explainer.lastten.render3d import Sky

HALF, FOOT, TOP = 23.9, 34.8, 279.0            # half of 157 feet; the underside, over 100 feet up; 915 feet
COL = 3.66                                     # half of 24 feet
STOREY, TIER = X.STOREY, 8 * X.STOREY
BASE = FOOT + 5.2                              # the first office floor
GUESSED = ("every building but the tower, its church and a few landmarks", "the street furniture, the cars and the people", "the crown's exact line", "which windows were lit", "where welders were on a given night",
           "the church's inside", "the damper's machinery", "the house on the island")

ALU = (0.60, 0.615, 0.63)
PITCH = 79.2
AVENUES = {"Eleventh": (-2110, 15), "Tenth": (-1870, 15), "Ninth": (-1625, 15), "Eighth": (-1380, 15), "Seventh": (-1106, 15), "Sixth": (-832, 15), "Fifth": (-522, 15), "Madison": (-367, 12), "Park": (-212, 21),
           "Lexington": (-56.5, 11.4), "Third": (98, 15), "Second": (314, 15), "First": (542, 15), "York": (700, 14)}
STREET = 9.15                                  # half of 60 feet
RIVER = (762.0, 1330.0)


def street(n: float) -> float:
    """The middle of a numbered street (53rd runs along the tower's south side)."""
    return (n - 53.5) * PITCH


# --------------------------------------------------------------------------------------------------------------------- light
def sky(kind: str = "day") -> Sky:
    if kind == "night":
        return Sky(sun=(-0.35, -0.8, 0.45), zenith=(0.022, 0.026, 0.050), horizon=(0.150, 0.112, 0.108), haze=(0.080, 0.064, 0.068), glow=(0.02, 0.02, 0.03), light=(0.03, 0.035, 0.05), shade=(0.15, 0.16, 0.235), see=5200, high=0.55, high_z=1500)
    if kind == "storm":                                                                      # before dawn, a lid of cloud coming up from the sea
        return Sky(sun=(0.80, -0.55, 0.10), zenith=(0.085, 0.10, 0.155), horizon=(0.46, 0.33, 0.31), haze=(0.21, 0.18, 0.20), glow=(0.75, 0.42, 0.28), light=(0.10, 0.07, 0.06), shade=(0.40, 0.42, 0.57), see=4600, high=1.0, high_z=1300)
    if kind == "dusk":
        return Sky(sun=(-0.90, 0.22, 0.10), zenith=(0.16, 0.22, 0.40), horizon=(0.98, 0.68, 0.52), haze=(0.50, 0.42, 0.45), glow=(1.25, 0.78, 0.42), light=(1.30, 0.78, 0.45), shade=(0.62, 0.64, 0.85), see=5200, high=0.6, high_z=5000)
    if kind == "clear":                                                                      # the morning after
        return Sky(sun=(0.72, -0.52, 0.42), zenith=(0.17, 0.36, 0.72), horizon=(0.86, 0.95, 1.02), haze=(0.78, 0.87, 0.97), glow=(1.0, 0.92, 0.72), light=(3.0, 2.7, 2.15), shade=(1.15, 1.32, 1.68), see=11000, high=0.15, high_z=7000)
    if kind == "grey":
        return Sky(sun=(0.2, -0.75, 0.6), zenith=(0.62, 0.65, 0.70), horizon=(0.88, 0.89, 0.90), haze=(0.76, 0.78, 0.81), glow=(0.9, 0.88, 0.84), light=(0.6, 0.57, 0.52), shade=(2.3, 2.34, 2.45), see=3800, high=0.9, high_z=1500)
    if kind == "studio":
        return Sky(sun=(-0.55, -0.45, 0.70), zenith=(0.020, 0.024, 0.034), horizon=(0.045, 0.052, 0.068), haze=(0.035, 0.040, 0.052), glow=(0.03, 0.03, 0.04), light=(1.25, 1.16, 1.0), shade=(0.30, 0.34, 0.46), see=1500)
    s = Sky(sun=(0.42, -0.62, 0.60), zenith=(0.21, 0.39, 0.68), horizon=(0.90, 0.95, 0.98), haze=(0.82, 0.87, 0.93), glow=(1.0, 0.94, 0.80), light=(3.0, 2.75, 2.3), shade=(1.25, 1.38, 1.68), see=6500, high=0.5, high_z=6000)
    if kind == "west":                                                                       # the same, after lunch
        s.sun = (-0.66, -0.34, 0.56)
    if kind in ("west", "evening"):                                                           # the street's own shade, as an eye sees it
        s.shade = (1.75, 1.90, 2.25)
    if kind == "evening":
        s.sun, s.light, s.glow = (-0.80, 0.33, 0.42), (3.0, 2.55, 1.95), (1.0, 0.90, 0.68)
    return s


# --------------------------------------------------------------------------------------------------------------------- the city
STONES = ((0.36, 0.32, 0.27), (0.42, 0.38, 0.31), (0.30, 0.20, 0.15), (0.27, 0.165, 0.125), (0.33, 0.30, 0.27), (0.38, 0.34, 0.30), (0.25, 0.18, 0.15))
GLASSES = ((0.16, 0.18, 0.19), (0.24, 0.25, 0.25), (0.13, 0.16, 0.17), (0.30, 0.30, 0.29))


def _height(x, y, rng):
    """How tall a house is likely to be: midtown, the edges, the side streets."""
    n = y / PITCH + 53.5
    mid = math.exp(-((x + 330) / 430) ** 2) * math.exp(-((n - 49.5) / 8.5) ** 2)
    down = math.exp(-((x + 900) / 700) ** 2) * math.exp(-((n + 14) / 12) ** 2)
    slim = 0.32 * math.exp(-((n - 35) / 9) ** 2) * math.exp(-((x + 650) / 500) ** 2)
    k = max(mid, down, slim)
    h = 16 + 14 * rng.random() + k * (30 + 135 * rng.random() ** 1.4)
    if rng.random() < 0.10 and n > 30:
        h = max(h, 55 + 45 * rng.random())
    return h


def _house(b, x0, y0, x1, y1, h, rng):
    seed = int(rng.integers(1, 9000))
    modern = rng.random() < (0.55 if h > 70 else 0.22)
    if modern:
        kind = (GLASS, DARK, RIBBON, GLASS)[int(rng.integers(4))]
        c = np.array(GLASSES[int(rng.integers(4))]) if kind != DARK else np.array((0.075, 0.062, 0.052))
        if kind == RIBBON:
            c = np.array((0.42, 0.41, 0.38))
        c = c * rng.uniform(0.85, 1.15)
        if h > 60 and rng.random() < 0.6:                                                    # a slab on a base
            b.append(box(x0, y0, 0, x1, y1, 18 + 6 * rng.random(), kind, seed, c))
            m = 0.12 * (x1 - x0), 0.12 * (y1 - y0)
            x0, y0, x1, y1 = x0 + m[0], y0 + m[1], x1 - m[0], y1 - m[1]
        b.append(box(x0, y0, 0, x1, y1, h, kind, seed, c))
    else:
        kind, c = STONE, np.array(STONES[int(rng.integers(len(STONES)))]) * rng.uniform(0.85, 1.15)
        if h > 48:                                                                           # the zoning law of 1916: set back as it goes up
            for f, k in ((0.52, 0.0), (0.76, 0.11), (0.90, 0.20), (1.0, 0.28)):
                b.append(box(x0 + k * (x1 - x0), y0 + k * (y1 - y0), 0, x1 - k * (x1 - x0), y1 - k * (y1 - y0), h * f, kind, seed, c))
            k = 0.28
            x0, y0, x1, y1 = x0 + k * (x1 - x0), y0 + k * (y1 - y0), x1 - k * (x1 - x0), y1 - k * (y1 - y0)
        else:
            b.append(box(x0, y0, 0, x1, y1, h, kind, seed, c))
    w = min(x1 - x0, y1 - y0)
    if w > 7:                                                                                # a bulkhead or a water tank
        q, r = rng.uniform(0.25, 0.6), rng.uniform(0.25, 0.6)
        s = min(4.5, 0.22 * w)
        b.append(box(x0 + q * (x1 - x0) - s, y0 + r * (y1 - y0) - s, h, x0 + q * (x1 - x0) + s, y0 + r * (y1 - y0) + s, h + rng.uniform(3, 6), PLAIN, seed, c * 0.8))


def _landmarks():
    b = []
    y = street
    b += [box(-191, -26, 0, -70, 26, 13, GLASS, 11, (0.34, 0.36, 0.36)), box(-184, -15, 0, -84, 15, 162, GLASS, 12, (0.34, 0.36, 0.36))]                                # the bank's older building, across Lexington
    b += [box(-160, y(52.5) - 13, 0, -124, y(52.5) + 13, 157, DARK, 13, (0.085, 0.060, 0.042)), box(-124, y(52.5) - 28, 0, -72, y(52.5) + 28, 17, DARK, 13, (0.085, 0.060, 0.042))]  # the Seagram Building
    b += [box(-292, y(53.5) - 27, 0, -234, y(53.5) + 27, 9, GLASS, 14, (0.17, 0.27, 0.27)), box(-292, y(53.5) + 9, 0, -234, y(53.5) + 26, 94, GLASS, 14, (0.17, 0.27, 0.27))]          # Lever House
    b += [box(-282, y(44.2), 0, -142, y(44.2) + 38, 246, STONE, 15, (0.38, 0.36, 0.33))]                                                                                 # the airline's tower over the station
    c = (0.42, 0.41, 0.40)                                                                    # the Chrysler Building
    cx, cy = -12, y(42.55)
    for s, h in ((30, 95), (17, 235), (13, 262), (9.5, 277), (6, 290), (2.8, 303), (0.9, 319)):
        b.append(box(cx - s, cy - s, 0, cx + s, cy + s, h, STONE if s > 14 else PLAIN, 16, c if s > 14 else (0.58, 0.59, 0.60)))
    cx, cy = -578, y(33.5)                                                                     # the Empire State Building
    for sx, sy, h in ((64, 28, 25), (52, 25, 95), (42, 21, 250), (34, 18, 300), (25, 15, 320), (9, 9, 350), (5, 5, 381), (1.2, 1.2, 443)):
        b.append(box(cx - sx, cy - sy, 0, cx + sx, cy + sy, h, STONE if h < 330 else PLAIN, 17, (0.43, 0.41, 0.37)))
    b += [box(-745, y(49.5) - 16, 0, -640, y(49.5) + 16, 200, STONE, 18, (0.42, 0.40, 0.35)), box(-735, y(49.5) - 11, 0, -655, y(49.5) + 11, 259, STONE, 18, (0.42, 0.40, 0.35))]            # Rockefeller Center
    b += [box(608, y(43.5) - 11, 0, 690, y(43.5) + 11, 154, GLASS, 19, (0.20, 0.27, 0.27)), box(640, y(45.0) - 40, 0, 735, y(45.0) + 30, 22, PLAIN, 19, (0.5, 0.49, 0.46))]                   # the United Nations
    b += [box(-485, y(58.5) - 18, 0, -400, y(58.5) + 18, 215, RIBBON, 20, (0.55, 0.54, 0.50))]
    b += [box(-1760, -5560, 0, -1696, -5496, 417, GLASS, 21, (0.40, 0.40, 0.38)), box(-1660, -5650, 0, -1596, -5586, 415, GLASS, 22, (0.40, 0.40, 0.38))]                                 # downtown, the two towers
    return b


def _near():
    """Its own block and the ones that look at it."""
    b = []
    y = street
    b += [box(28, -30.4, 0, 52, 29, 28, RIBBON, 31, (0.52, 0.53, 0.54)), box(52, 0, 0, 83, 30.4, 24, RIBBON, 32, (0.52, 0.53, 0.54)), box(40, 4, 24, 76, 26, 28, RIBBON, 33, (0.52, 0.53, 0.54))]                         # shops, six storeys
    b += [box(52, -30.4, 0, 83, 0, 66, GLASS, 34, (0.30, 0.30, 0.29))]                                                                                                     # 880 Third Avenue
    b += [box(-45, y(52.5) - 30, 0, 20, y(52.5) + 30, 74, STONE, 35, (0.34, 0.29, 0.24)), box(22, y(52.5) - 30, 0, 82, y(52.5) + 30, 118, GLASS, 36, (0.22, 0.23, 0.23))]
    b += [box(-45, y(54.5) - 30, 0, -4, y(54.5) + 30, 62, STONE, 37, (0.40, 0.34, 0.28)), box(-3, y(54.5) - 30, 0, 38, y(54.5) + 30, 38, STONE, 38, (0.29, 0.19, 0.145)), box(39, y(54.5) - 30, 0, 83, y(54.5) + 30, 104, DARK, 39, (0.09, 0.075, 0.06))]
    b += [box(-190, y(54.5) - 30, 0, -128, y(54.5) + 30, 95, STONE, 40, (0.42, 0.38, 0.31)), box(-126, y(54.5) - 30, 0, -69, y(54.5) + 30, 58, STONE, 41, (0.29, 0.18, 0.13))]
    b += [box(114, -30, 0, 160, 30, 88, GLASS, 42, (0.18, 0.20, 0.21)), box(114, y(52.5) - 30, 0, 170, y(52.5) + 30, 132, RIBBON, 43, (0.40, 0.39, 0.36)), box(114, y(54.5) - 30, 0, 156, y(54.5) + 30, 71, GLASS, 44, (0.24, 0.25, 0.25))]
    return b


NEAR = {(i, j) for i in ("Lexington", "Park", "Third") for j in (52, 53, 54)}


@lru_cache(maxsize=4)
def houses(site: bool = True):
    rng = np.random.default_rng(1978)
    b = _landmarks() + (_near() if site else [q for q in _near() if not (-46 < q[0] < 83 and -31 < q[1] < 31)])
    taken = np.array([q[:6] for q in b])
    names = list(AVENUES)
    xs = [AVENUES[n] for n in names]
    edges = [(-2330, 10)] + xs + [(752, 0)]
    for (xa, wa), (xb, wb) in zip(edges[:-1], edges[1:]):
        x0, x1 = xa + wa, xb - wb
        for n in range(-22, 98):
            y0, y1 = street(n) + STREET, street(n + 1) - STREET
            if n >= 59 and -1390 < xa < -530 and xb <= -500:                                  # Central Park
                continue
            if n < 0 and (xa < -2000 or xa > 300):                                            # the island narrows
                continue
            if n < -10 and (xa < -1900 or xa > -400):
                continue
            x = x0
            while x < x1 - 8:
                end = x < x0 + 1 or x1 - x < 45
                w = min(x1 - x, rng.uniform(24, 44) if end else rng.uniform(12, 34))
                if x1 - x - w < 12:
                    w = x1 - x
                for lo, hi in (((y0, y1),) if end and rng.random() < 0.45 else ((y0, (y0 + y1) / 2 - 1.5), ((y0 + y1) / 2 + 1.5, y1))):
                    if not ((taken[:, 0] < x + w) & (taken[:, 3] > x) & (taken[:, 1] < hi) & (taken[:, 4] > lo)).any() and not (-62 < x + w and x < 84 and -31 < hi and lo < 31):
                        h = _height(x + w / 2, (lo + hi) / 2, rng) * (1.0 if end else 0.72)
                        _house(b, x + 0.05, lo, x + w - 0.05, hi, h, rng)
                x += w
    # across the river: the island in it, and Queens, low
    b += [box(960, -900, 0, 1070, 2300, 2.5, TREES, 50, (0.07, 0.10, 0.045))]
    for k in range(26):
        x, yy, h = rng.uniform(975, 1045), -700 + 110 * k, rng.uniform(12, 55)
        b.append(box(x - 9, yy - 26, 0, x + 9, yy + 26, h, RIBBON, 51 + k, (0.33, 0.27, 0.23)))
    for _ in range(5200):
        x, yy = 1345 + 3600 * rng.random() ** 1.3, rng.uniform(-4200, 4200)
        s, t, h = rng.uniform(9, 30), rng.uniform(9, 30), 7 + 9 * rng.random() + (25 * rng.random() if rng.random() < 0.06 else 0)
        b.append(box(x - s, yy - t, 0, x + s, yy + t, h, STONE, int(rng.integers(9000)), np.array(STONES[int(rng.integers(7))]) * 0.95, 0.7))
    for _ in range(1500):                                                                    # and New Jersey
        x, yy = -3700 - 2600 * rng.random(), rng.uniform(-5200, 5200)
        s, t, h = rng.uniform(12, 40), rng.uniform(12, 40), 7 + 12 * rng.random()
        b.append(box(x - s, yy - t, 0, x + s, yy + t, h, STONE, int(rng.integers(9000)), np.array(STONES[int(rng.integers(7))]), 0.7))
    b.append(box(-1365, street(59) + STREET, 0, -538, street(97), 7, TREES, 60, (0.055, 0.085, 0.035)))
    for x in (-20.5, 52.0):                                                                    # a few street trees
        pass
    return np.array([[*q[:6], q[6], q[7], *q[8:12]] for q in b], float)


# --------------------------------------------------------------------------------------------------------------------- the tower
@lru_cache(maxsize=64)
def tower(top: float = TOP, church: str = "new", legs: float = 1.0):
    """The tower up to ``top`` metres, on its four columns.  ``church``: ``new``, ``old`` or ``none``."""
    s = []
    if legs > 0:
        z = FOOT * legs if legs < 1 else FOOT + 0.02
        for x, y in ((HALF - COL, 0), (-HALF + COL, 0), (0, HALF - COL), (0, -HALF + COL)):
            s.append(block(x - COL, y - COL, 0, x + COL, y + COL, z, SILVER, ALU, seed=1))
        q = 10.5
        s.append(solid([(math.cos(a), math.sin(a), 0, q) for a in np.arange(8) * math.pi / 4 + 0] + [(0, 0, -1, 0), (0, 0, 1, z)], SILVER, tuple(0.8 * c for c in ALU), seed=2))
    if top > FOOT + 0.5:
        more = [(0, -1, 1, TOP - (HALF - 5.5))] if top >= TOP else []                          # the slope faces south, with a level strip along its north side
        s.append(block(-HALF, -HALF, FOOT, HALF, HALF, min(top, TOP), SILVER, ALU, more, seed=3, group=1))
    s += {"new": _new_church, "old": _old_church, "none": list}[church]()
    return s


def _new_church():
    g = (0.40, 0.375, 0.345)
    x0, x1, y0, y1, h, c = -44.0, -13.5, 3.0, 29.6, 22.3, 0.55
    x1m, d = (x0 + x1) / 2, math.hypot(x1 - x0, y1 - y0)
    n = np.array([(y1 - y0) / d, (x1 - x0) / d])                                               # across the slit, which runs from the street corner to the opposite one
    m = n @ [x0, y1] if False else 0.0
    n = np.array([(y1 - y0), (x1 - x0)]) / d
    m = float(n @ [(x0 + x1) / 2, (y0 + y1) / 2])
    s = []
    for sg in (-1, 1):
        a = (sg * n[0], sg * n[1])
        side = [(-a[0], -a[1], 0, -sg * m - c)]
        roof = [(0.62 * a[0], 0.62 * a[1], 1, h + 0.62 * (sg * m + c))]
        s.append(block(x0, y0, 0, x1, y1, h + 1, GRANITE, g, side + roof, seed=5))
    s.append(block(x0 + 0.3, y0 + 0.3, 0, x1 - 0.3, y1 - 0.3, h - 1.2, PLAIN, (0.05, 0.05, 0.055), [(n[0], n[1], 0, m + c), (-n[0], -n[1], 0, -m + c)], seed=6))
    return s


def _old_church():
    g, r = (0.40, 0.375, 0.32), (0.13, 0.12, 0.13)
    x0, x1, y0, y1 = -44.5, -20.0, 12.5, 29.8                                                    # 56 by 80 feet
    ym = (y0 + y1) / 2
    s = [block(x0 + 3.2, y0, 0, x1, y1, 22, GRANITE, g, [(0, 1, 0.80, y1 + 0.80 * 11.5), (0, -1, 0.80, -y0 + 0.80 * 11.5)], seed=7)]
    s.append(block(x0 + 3.4, y0 - 0.3, 11.2, x1 + 0.2, y1 + 0.3, 22.4, PLAIN, r, [(0, 1, 0.80, y1 + 0.80 * 11.9), (0, -1, 0.80, -y0 + 0.80 * 11.9)], seed=8))
    for sg in (1, -1):                                                                         # the coping of the gable, one slope at a time
        k = sg * ym + (y1 - y0) / 2 + 0.80 * 11.9
        s.append(block(x0 + 2.6, ym if sg > 0 else y0, 11.2, x0 + 3.6, y1 if sg > 0 else ym, 23.0, PLAIN, r, [(0, sg, 0.80, k), (0, -sg, -0.80, -k + 0.7)], seed=8))
    for y, h in ((y0 + 2.6, 24.0), (y1 - 2.6, 31.0)):
        s.append(block(x0, y - 2.7, 0, x0 + 5.4, y + 2.7, h, GRANITE, g, seed=9))
        s.append(solid([(1, 0, 0.32, x0 + 5.4 + 0.32 * h), (-1, 0, 0.32, -x0 + 0.32 * h), (0, 1, 0.32, y + 2.7 + 0.32 * h), (0, -1, 0.32, -y + 2.7 + 0.32 * h), (0, 0, -1, -h)], PLAIN, r, seed=9))
    s.append(block(x0 + 3.1, ym - 2.4, 6.5, x0 + 3.5, ym + 2.4, 17, PLAIN, (0.05, 0.06, 0.09), [(0, 1, 0.55, ym + 9.2), (0, -1, 0.55, -ym + 9.2)], seed=9))
    for q in range(5):                                                                         # windows down the side
        s.append(block(x0 + 7.0 + 3.6 * q, y1 - 0.1, 3.5, x0 + 8.5 + 3.6 * q, y1 + 0.06, 9.5, PLAIN, (0.05, 0.06, 0.09), [(1, 0, 0.6, x0 + 7.75 + 3.6 * q + 5.7), (-1, 0, 0.6, -x0 - 7.75 - 3.6 * q + 5.7)], seed=9))
    return s


BRACE, POST = (0.95, 0.30, 0.10), (0.42, 0.46, 0.52)


@lru_cache(maxsize=64)
def frame(tiers: int = 6, glow: float = 0.45, hot: tuple = (), floors: bool = True, deep: float = 0.5):
    """The steel that holds it up: in each of six tiers of eight storeys a V on every side, down to the mast over the column.  ``hot``: joints lit up."""
    b = []
    for k in range(tiers):
        z0, z1 = BASE + k * TIER, BASE + (k + 1) * TIER
        for f in range(4):
            p = lambda u, z: _face(f, u, z, deep)
            for s in (-1, 1):
                b.append(bar(p(0, z0), p(s * (HALF - deep), z1), 0.62, BRACE, glow))
            b.append(bar(p(0, z0), p(0, z1), 0.75, (0.62, 0.66, 0.72), 0.12))
            b.append(bar(p(-HALF + deep, z1), p(HALF - deep, z1), 0.32, POST, 0.05))
            if floors:
                for q in range(0, 8):
                    b.append(bar(p(-HALF + deep, z0 + q * STOREY), p(HALF - deep, z0 + q * STOREY), 0.10, POST, 0.02))
    for f in range(4):
        b.append(bar(_face(f, 0, 0, deep), _face(f, 0, BASE, deep), 1.1, (0.62, 0.66, 0.72), 0.12))
    for x, y in hot:
        b.append(bar(x, y, 1.6, (1.0, 0.85, 0.5), 2.5))
    return b


def _face(f, u, z, inside=0.0):
    r = HALF - inside
    return [(r, u, z), (u, r, z), (-r, u, z), (u, -r, z)][f]


def joints():
    """Where the braces are bolted: (face, metres along it, height), some two hundred of them."""
    out = []
    for f in range(4):
        for k in range(6):
            for s in (-1, 1):
                for q in (0.03, 0.27, 0.52, 0.77, 0.97):
                    out.append((f, s * q * (HALF - 0.5), BASE + (k + q) * TIER))
    return out


# --------------------------------------------------------------------------------------------------------------------- what moves
PAINTS = ((0.45, 0.44, 0.42), (0.05, 0.05, 0.055), (0.22, 0.035, 0.03), (0.05, 0.08, 0.16), (0.30, 0.26, 0.17), (0.10, 0.14, 0.10), (0.55, 0.53, 0.48))
CAB = (0.80, 0.42, 0.03)


def traffic(t: float, near: float = 700.0, much: float = 1.0, eye=(0, 0)):
    """Cars as boxes, and their lamps: (boxes, sprites).  Lexington runs downtown, Third uptown, Park both ways."""
    rng = np.random.default_rng(5)
    boxes, lamps = [], []
    for name, (x, w) in AVENUES.items():
        ways = {"Lexington": (-1,), "Third": (1,), "Park": (-1, 1), "Second": (-1,), "First": (1,), "Madison": (1,), "Fifth": (-1,)}.get(name, (1, -1))
        road = 2 * (w - 4.2)
        lanes = max(3, int(road / 3.4))
        for lane in range(lanes):
            way = ways[0] if len(ways) == 1 else ways[lane * 2 // lanes]
            xx = x - road / 2 + (lane + 0.5) * road / lanes
            long, n = 7600.0, int(7600 / 34 * much * (0.7 if lane in (0, lanes - 1) else 1))
            y = rng.uniform(0, long, n)
            v = 8.0 + 2.5 * rng.random(n)
            y = np.sort((y // 9) * 9)
            who = rng.random(n)
            yy = (y + way * t * v.mean() + 0.6 * np.sin(0.2 * t + y)) % long - long * 0.45
            for q in range(n):
                _car(boxes, lamps, xx, yy[q], 0, way, who[q], rng, near, eye)
    for n in range(36, 72):                                                                     # across town
        way, y0 = (1 if n % 2 == 0 else -1), street(n)
        m = int(46 * much)
        x, who = rng.uniform(0, 2600, m), rng.random(m)
        x = (x + way * t * 6.0) % 2600 - 1700
        for q in range(m):
            _car(boxes, lamps, x[q], y0 + (1.8 if q % 2 else -1.8), 1, way, who[q], rng, near, eye)
    return boxes, lamps


def _car(boxes, lamps, x, y, across, way, who, rng, near, eye):
    c = CAB if who < 0.34 else PAINTS[int(who * 97) % len(PAINTS)]
    big = who > 0.965
    l, w, h = (5.3, 0.95, 0.85) if big else (2.35, 0.92, 0.72)
    dx, dy = (l, w) if across else (w, l)
    d = math.hypot(x - eye[0], y - eye[1])
    if d < near and x < 740:
        if big:
            boxes.append(box(x - dx, y - dy, 0.4, x + dx, y + dy, 3.0, PLAIN, 1, (0.42, 0.44, 0.45)))
        else:
            boxes.append(box(x - dx, y - dy, 0.25, x + dx, y + dy, 0.85, PLAIN, 1, c))
            o = 0.15 * l * -way
            q, r = (1.25, 0.8) if across else (0.8, 1.25)
            ox, oy = (o, 0) if across else (0, o)
            boxes.append(box(x + ox - q, y + oy - r, 0.1, x + ox + q, y + oy + r, 1.38, CARS, 1, c))
    for s in (-0.62, 0.62):
        for e, col, r in ((way, (1.5, 1.35, 1.0), 0.32), (-way, (1.1, 0.05, 0.02), 0.22)):
            p = (x + e * (l + 0.05), y + s) if across else (x + s, y + e * (l + 0.05))
            lamps.append((*p, 0.7, *col, r))


def lanterns(eye=(0, 0), far=4200.0):
    """The heads of the street lamps."""
    s = []
    for x, w in AVENUES.values():
        for k in range(-150, 110):
            y = 32.0 * k
            if math.hypot(x - eye[0], y - eye[1]) < far:
                for sg in (-1, 1):
                    s.append((x + sg * (w - 4.6), y, 9.0, 1.5, 0.95, 0.42, 0.42))
    for n in range(20, 97):
        for k in range(-60, 20):
            x = 38.0 * k
            if math.hypot(x - eye[0], street(n) - eye[1]) < far * 0.6:
                s.append((x, street(n) + 5.6, 9.0, 1.4, 0.88, 0.40, 0.36))
    rng = np.random.default_rng(3)                                                              # Queens, as points
    for _ in range(5200):
        s.append((1345 + 5200 * rng.random(), rng.uniform(-6000, 6000), 9.0, *((1.3, 0.80, 0.36) if rng.random() < 0.75 else (0.9, 1.0, 1.1)), 0.5))
    for _ in range(2600):
        s.append((-3650 - 4000 * rng.random(), rng.uniform(-6500, 6500), 9.0, *((1.3, 0.80, 0.36) if rng.random() < 0.75 else (0.9, 1.0, 1.1)), 0.5))
    return s


def person(x, y, seed=0, turn=0.0, stride=0.0):
    """Somebody a good way off, made of a few boxes."""
    r = np.random.default_rng(seed)
    top = [(0.55, 0.54, 0.50), (0.30, 0.10, 0.08), (0.12, 0.16, 0.30), (0.45, 0.36, 0.22), (0.10, 0.10, 0.11), (0.42, 0.45, 0.50), (0.16, 0.26, 0.17)][int(r.integers(7))]
    legs = [(0.07, 0.07, 0.09), (0.20, 0.17, 0.12), (0.09, 0.12, 0.20)][int(r.integers(3))]
    c, s, k = math.cos(turn), math.sin(turn), r.uniform(0.93, 1.05)
    out = []
    for sg in (-1, 1):
        px, py = x + 0.26 * stride * sg * c - 0.09 * sg * s, y + 0.26 * stride * sg * s + 0.09 * sg * c
        out.append(box(px - 0.085, py - 0.085, 0, px + 0.085, py + 0.085, 0.86 * k, PLAIN, 1, legs))
    a, b = 0.14 + 0.09 * abs(s), 0.14 + 0.09 * abs(c)
    out.append(box(x - a, y - b, 0.84 * k, x + a, y + b, 1.46 * k, PLAIN, 1, top))
    out.append(box(x - 0.10, y - 0.10, 1.50 * k, x + 0.10, y + 0.10, 1.76 * k, PLAIN, 1, (0.42, 0.28, 0.20) if r.random() < 0.6 else (0.17, 0.10, 0.07)))
    return out


def crowd(t, n=60, seed=0, at=((-62, 30), (-48, -41)), pace=1.3):
    """People going along the pavements round the tower."""
    r = np.random.default_rng(seed)
    out = []
    lines = (((-47.0, -200), (-47.0, 200)), ((-65.5, 200), (-65.5, -200)), ((-200, -32.5), (90, -32.5)), ((-160, -46.5), (90, -46.5)), ((-160, 32.0), (90, 32.0)), ((-36, -30), (-28, 60)), ((-46, -20), (40, -14)))
    for k in range(n):
        (a, b), way = lines[int(r.integers(len(lines)))], (1 if r.random() < 0.5 else -1)
        a, b = np.array(a, float), np.array(b, float)
        l = np.linalg.norm(b - a)
        d = (b - a) / l * way
        s = (r.uniform(0, l) + way * pace * t * r.uniform(0.85, 1.15)) % l
        p = a + (b - a) * s / l + np.array([-d[1], d[0]]) * r.uniform(-1.3, 1.3)
        out += person(p[0], p[1], seed * 100 + k, math.atan2(d[1], d[0]), math.sin(5.0 * t + k))
    return out


@lru_cache(maxsize=16)
def city(top: float = TOP, church: str = "new", steel: bool = False, near: bool = True, tiers: int = 6, legs: float = 1.0) -> City:
    return City(houses(church == "new" and near), tower(top, church, legs), frame(tiers) if steel else (), list(AVENUES.values()), PITCH)


def awake(t: float = 0.0, busy=(3, 11, 12, 27, 28, 29, 30, 36, 44), base: float = 0.05):
    """How brightly each storey is lit at night: a few are being worked on."""
    f = np.full(60, base)
    for k in busy:
        f[k] = 0.75
    return f


def lots() -> list:
    """The block as it was before the bank bought it, parcel by parcel: row houses, a garage, an apartment house (the shapes are guesses)."""
    rng = np.random.default_rng(31)
    b = []
    x = -45.0
    while x < 52:
        w = min(rng.uniform(6.5, 11), 52 - x)
        for lo, hi in ((-30.4, -4), (3, 30.4)):
            if lo > 0 and x < -14:
                continue
            h = rng.uniform(13, 21) + (18 if rng.random() < 0.10 else 0)
            _house(b, x + 0.04, lo, x + w - 0.04, hi, h, rng)
        x += w
    b.append(box(-19.5, 12.5, 0, -14.2, 30.3, 17, STONE, 77, (0.38, 0.35, 0.30)))                # the parish house
    return b


def model_city() -> City:
    """The neighbourhood in card on the wind tunnel's turntable."""
    h = houses()
    mid = np.hypot((h[:, 0] + h[:, 3]) / 2, (h[:, 1] + h[:, 4]) / 2)
    return City(h[mid < 246], tower(), (), list(AVENUES.values()), PITCH)


# --------------------------------------------------------------------------------------------------------------------- indoors and out of town
from explainer.lastten import street as K                                                        # noqa: E402
from explainer.lastten.render3d import Mesh, box as lump, rotation, surface                       # noqa: E402

STEELRED, PLY = (0.30, 0.085, 0.050), (0.50, 0.355, 0.20)


def man(pose="stand", coat=(0.12, 0.16, 0.26), legs=(0.09, 0.11, 0.17), head="hair", seed=0, sway=0.0) -> Mesh:
    """Somebody in working clothes of 1978, facing +x.  ``head``: hair, hat (a hard hat) or mask (a welder's)."""
    from videos.lastten.vasa.world import tube, turned
    r = np.random.default_rng(seed)
    skin = np.array([(0.46, 0.31, 0.22), (0.20, 0.12, 0.08), (0.36, 0.23, 0.15)][int(r.integers(3))])
    k, dz, lean = [], 0.0, {"reach": 14, "kneel": 12, "bend": 34}.get(pose, 2)
    for s in (-1, 1):
        if pose == "kneel":
            p = [(0, 0.11 * s, 0.94), (0.40, 0.14 * s, 0.86), (0.36, 0.14 * s, 0.47)] if s > 0 else [(0, 0.11 * s, 0.94), (0.10, 0.13 * s, 0.50), (-0.36, 0.13 * s, 0.50)]
        elif pose == "sit":
            p = [(0, 0.10 * s, 0.94), (0.42, 0.13 * s, 0.94), (0.46, 0.13 * s, 0.50)]
        else:
            p = [(0, 0.09 * s, 0.94), (0.03, 0.11 * s, 0.50), (0.0, 0.12 * s, 0.07)]
        k.append(tube(p, (0.105, 0.082, 0.066), legs, 9))
        q = p[-1]
        k.append(lump((0.27, 0.10, 0.10), (q[0] + 0.05, q[1], q[2] - 0.02), (0.07, 0.05, 0.035)))
    if pose in ("kneel", "sit"):
        dz = -0.42
    up = [turned([(0.150, 0.86), (0.165, 0.95), (0.158, 1.10), (0.190, 1.34), (0.13, 1.47), (0.06, 1.52)], coat, 14, squash=1.25)]
    up.append(turned([(0, 1.50), (0.055, 1.51), (0.075, 1.58), (0.097, 1.68), (0.09, 1.76), (0, 1.80)], skin, 12).moved(np.eye(3), (0.015, 0, 0)))
    if head == "hair":
        c = [(0.05, 0.035, 0.025), (0.12, 0.075, 0.04), (0.22, 0.21, 0.20)][int(r.integers(3))]
        up.append(turned([(0.075, 1.56), (0.112, 1.64), (0.116, 1.74), (0.07, 1.815), (0, 1.83)], c, 12).moved(np.eye(3), (-0.025, 0, 0)))
    elif head == "hat":
        up.append(turned([(0.155, 1.725), (0.15, 1.74), (0.125, 1.75), (0.12, 1.80), (0.075, 1.86), (0, 1.88)], (0.62, 0.42, 0.06), 14))
    else:
        up.append(turned([(0.110, 1.62), (0.118, 1.70), (0.115, 1.78), (0.06, 1.85), (0, 1.86)], (0.20, 0.17, 0.13), 12))
        up.append(turned([(0.10, 1.50), (0.128, 1.55), (0.135, 1.68), (0.125, 1.80), (0.08, 1.84)], (0.055, 0.055, 0.06), 12).moved(np.eye(3), (0.045, 0, 0)))
        up.append(lump((0.02, 0.12, 0.055), (0.185, 0, 1.70), (0.01, 0.03, 0.02), 0.5))
    a = {"reach": ((0.30, 0.24, 1.16), (0.58, 0.10, 1.12)), "kneel": ((0.28, 0.24, 1.12), (0.56, 0.09, 1.10)), "bend": ((0.20, 0.24, 1.06), (0.42, 0.12, 0.92)), "sit": ((0.20, 0.25, 1.12), (0.42, 0.16, 1.06))}.get(pose)
    for s in (-1, 1):
        el, ha = a or ((0.0 + 0.05 * sway * s, 0.255, 1.14), (0.08 + 0.1 * sway * s, 0.24, 0.90))
        if pose == "point" and s < 0:
            el, ha = (0.26, 0.26, 1.34), (0.55, 0.24, 1.42)
        up.append(tube([(0, 0.18 * s, 1.40), (el[0], el[1] * s, el[2]), (ha[0], ha[1] * s, ha[2])], (0.070, 0.058, 0.046), coat, 9))
        up.append(turned([(0, -0.05), (0.045, 0), (0, 0.06)], (0.30, 0.22, 0.12) if head == "mask" else skin, 7).moved(np.eye(3), (ha[0], ha[1] * s, ha[2])))
    m = Mesh.join(*up)
    hip, turn = np.array([0, 0, 0.95]), rotation(0, -lean, 0)
    m = Mesh((m.v - hip) @ turn.T + hip, m.f, m.n @ turn.T, m.c, m.s, m.o, m.m)
    m = Mesh.join(*k, m)
    return Mesh(m.v + [0, 0, dz], m.f, m.n, m.c, m.s, m.o, m.m)


def steel(a, b, deep=0.42, wide=0.40, thick=0.045, color=STEELRED, side=(0, 1, 0)) -> Mesh:
    """A rolled beam between two points: two flanges and a web.  ``side``: which way the web faces."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    y = np.asarray(side, float) - np.dot(side, d) * d
    y /= np.linalg.norm(y)
    z = np.cross(d, y)
    rot, l = np.stack([d, y, z], 1), np.linalg.norm(b - a)
    parts = [lump((l, thick * 0.8, deep), (l / 2, 0, 0), color, 0.12)] + [lump((l, wide, thick), (l / 2, 0, s * deep / 2), color, 0.12) for s in (-1, 1)]
    m = Mesh.join(*parts)
    return Mesh(m.v @ rot.T + a, m.f, m.n @ rot.T, m.c, m.s, m.v.copy(), np.full(len(m.v), 0))


@lru_cache(maxsize=1)
def floor30() -> Mesh:
    """An office behind the tower's windows, at night; the windows are along y = 0, the room lies towards +y."""
    p = []
    carpet, wall = (0.155, 0.085, 0.040), (0.44, 0.41, 0.36)
    X0, X1, D = -16.0, 16.0, 14.0
    p.append(lump((X1 - X0, D, 0.1), (0, D / 2, -0.05), carpet, 0.0))
    p.append(lump((X1 - X0, D, 0.1), (0, D / 2, 2.80), (0.42, 0.41, 0.39), 0.0))
    p.append(lump((X1 - X0, 0.16, 0.86), (0, 0, 0.43), wall))                                  # below and above the strip of glass
    p.append(lump((X1 - X0, 0.16, 0.36), (0, 0, 2.62), wall))
    for x in np.arange(X0, X1 + 0.1, 1.52):
        p.append(lump((0.05, 0.08, 1.6), (x, 0, 1.65), (0.30, 0.30, 0.31), 0.2))
    for x in (X0, X1):
        p.append(lump((0.1, D, 2.8), (x, D / 2, 1.4), wall))
    p.append(lump((X1 - X0, 0.1, 2.8), (0, D, 1.4), wall))
    for x in np.arange(-12.6, 13, 3.6):                                                         # light troughs; those near the work are off
        for y in (4.5, 8.5):
            on = 1.5 if x > 5 or x < -8 else 0.06
            p.append(lump((1.2, 0.28, 0.03), (x, y, 2.745), (1.3 * on, 1.2 * on, 0.95 * on)))
    desk, dark = (0.26, 0.15, 0.075), (0.07, 0.07, 0.075)
    for i, (x, y, a) in enumerate(((-6.2, 5.6, 0), (-10.0, 3.0, 0), (5.4, 3.6, 0), (9.4, 3.4, 0), (6.6, 7.4, 90), (-11, 7.6, 0), (10.8, 7.6, 0))):
        q = [lump((1.7, 0.80, 0.045), (0, 0, 0.74), desk, 0.15), lump((0.42, 0.72, 0.70), (-0.60, 0, 0.36), dark), lump((0.42, 0.72, 0.70), (0.60, 0, 0.36), dark)]
        q += [lump((0.42, 0.34, 0.16), (0.1, 0.02, 0.84), (0.36, 0.38, 0.33) if i % 2 else (0.45, 0.16, 0.08)), lump((0.30, 0.02, 0.18), (0.1, 0.10, 0.98), (0.72, 0.70, 0.64)), lump((0.22, 0.18, 0.07), (-0.55, 0.1, 0.80), (0.05, 0.05, 0.05))]
        q += [lump((0.24, 0.30, 0.05 + 0.02 * i), (0.60, -0.1, 0.78), (0.66, 0.63, 0.56))]
        q += [lump((0.46, 0.46, 0.09), (0.1, 0.75, 0.46), (0.50, 0.20, 0.05)), lump((0.44, 0.07, 0.46), (0.1, 0.99, 0.80), (0.50, 0.20, 0.05)), lump((0.07, 0.07, 0.42), (0.1, 0.75, 0.21), dark)]
        p.append(Mesh.join(*q).moved(rotation(a), (x, y, 0)))
    for x, y in ((-14.8, 1.0), (14.6, 1.0)):                                                    # rubber plants
        r = np.random.default_rng(int(x * 10) + 200)
        p.append(lump((0.42, 0.42, 0.40), (x, y, 0.20), (0.55, 0.53, 0.48)))
        for _ in range(26):
            a, z, l = r.uniform(0, 6.28), r.uniform(0.6, 1.75), r.uniform(0.18, 0.38)
            p.append(lump((l, 0.13, 0.012), (0, 0, 0), (0.035, 0.09, 0.028), 0.2).moved(rotation(math.degrees(a), r.uniform(-20, 50)), (x + 0.25 * math.cos(a), y + 0.25 * math.sin(a), z)))
    rng = np.random.default_rng(9)                                                              # the city outside
    for _ in range(900):
        x, y, z = rng.uniform(-260, 260), -rng.uniform(70, 330), rng.uniform(-90, 28)
        c = rng.uniform(0.25, 1.1)
        p.append(lump((1.6, 0.2, 1.2), (x, y, z), (c, 0.8 * c, 0.5 * c)))
    return Mesh.join(*p)


HOUSE = (-3.4, 1.9)                                                                              # the plywood house: from x to x; it is 2.3 deep and open on this side


@lru_cache(maxsize=1)
def plywood() -> Mesh:
    x0, x1 = HOUSE
    p = [K.of(lump((x1 - x0, 0.03, 0.9), ((x0 + x1) / 2, 0.14, 0.45), PLY), K.TIMBER)]
    sheet = lambda size, at: K.of(lump(size, at, PLY), 0)
    for q, (size, at) in enumerate((((0.03, 2.2, 2.62), (x0, 1.2, 1.31)), ((0.03, 2.2, 2.62), (x1, 1.2, 1.31)), ((x1 - x0, 2.2, 0.03), ((x0 + x1) / 2, 1.2, 2.63)), ((1.22, 0.03, 2.62), (x0 + 0.61, 2.3, 1.31)), ((0.95, 0.03, 2.62), (x1 - 0.48, 2.3, 1.31)))):
        p.append(sheet(size, at))
    for x in (x0 + 1.22, x1 - 0.95, x0, x1):                                                     # the studs
        p.append(lump((0.05, 0.10, 2.62), (x, 2.33, 1.31), (0.60, 0.45, 0.27)))
    p.append(lump((x1 - x0 + 0.1, 0.10, 0.06), ((x0 + x1) / 2, 2.33, 2.60), (0.60, 0.45, 0.27)))
    p.append(steel((-3.1, 0.52, 0.15), (1.9, 0.52, 2.85), 0.46, 0.40))                             # the brace, bared
    p.append(lump((1.5, 2.6, 0.012), (0.2, 3.6, 0.008), (0.55, 0.53, 0.48)))                       # a sheet on the carpet, sacks, a cylinder and cables
    p.append(lump((0.9, 0.6, 0.45), (3.0, 1.0, 0.22), (0.55, 0.54, 0.50)))
    p.append(lump((1.1, 0.12, 1.5), (-4.1, 0.45, 0.75), (0.60, 0.59, 0.55)).moved(rotation(8), (0, 0, 0)))
    p.append(lump((0.75, 0.55, 0.72), (2.75, 2.6, 0.38), (0.08, 0.16, 0.10)))
    from videos.lastten.vasa.world import tube
    p.append(tube([(2.4, 2.6, 0.5), (1.8, 2.9, 0.05), (0.9, 3.0, 0.03), (0.4, 2.4, 0.03), (0.35, 1.6, 0.04)], (0.02,) * 5, (0.03, 0.03, 0.03), 6))
    return Mesh.join(*p)


def seam(u):
    """Where the arc is, ``u`` of the way along the plate, in the plywood house."""
    a = np.array([-3.1, 0.52, 0.15]) + (np.array([1.9, 0.52, 2.85]) - np.array([-3.1, 0.52, 0.15])) * (0.40 + 0.22 * u)
    return a + [0, 0.10, 0.12]


# the joint, seen close: along x, lying on its side
@lru_cache(maxsize=2)
def joint() -> Mesh:
    p = [steel((-4, 0, 0), (-0.012, 0, 0), 0.62, 0.52, 0.06, STEELRED, (0, 0, 1)), steel((0.012, 0, 0), (4, 0, 0), 0.62, 0.52, 0.06, STEELRED, (0, 0, 1))]
    for s in (-1, 1):
        p.append(lump((1.25, 0.030, 0.44), (0, s * 0.355, 0), (0.24, 0.10, 0.07), 0.15))
        for x in (-0.50, -0.34, -0.18, 0.18, 0.34, 0.50):
            for z in (-0.14, 0.14):
                p.append(_bolt((x, s * 0.37, z), s))
    return Mesh.join(*p)


def _bolt(at, s) -> Mesh:
    th = np.arange(7) * math.pi / 3
    r = 0.030
    c = (0.30, 0.27, 0.25)
    ring = np.array([[(at[0] + r * math.cos(a), at[1] + s * y, at[2] + r * math.sin(a)) for a in th] for y in (0, 0.030)])
    m = surface(ring, c, 0.3, flip=s < 0)
    v = np.vstack([ring[1][:-1]])
    cap = Mesh(v, np.array([[0, i, i + 1] for i in range(1, 5)]), np.tile([0, s, 0.0], (6, 1)), np.tile(c, (6, 1)), np.full(6, 0.3))
    return Mesh.join(m, cap)


def bead(u: float, hot: float = 0.35) -> Mesh:
    """The weld along the top edge of the new plate, laid as far as ``u`` (0..1), still glowing where it is new."""
    n = max(2, int(150 * u))
    x = -0.86 + 1.72 * np.linspace(0, max(u, 0.01), n)
    th = np.linspace(-0.3, math.pi / 2 + 0.3, 6)
    r = 0.022 * (1 + 0.16 * np.sin(170 * x))
    p = np.stack([np.repeat(x[:, None], 6, 1), 0.389 + r[:, None] * np.sin(th), 0.198 + r[:, None] * np.cos(th)], 2)
    m = surface(p, (0.20, 0.19, 0.19), 0.35, flip=True)
    d = (x[-1] - x) / hot
    g = np.exp(-4.0 * d)[:, None] * np.array([3.4, 1.0, 0.16]) + np.exp(-18.0 * d)[:, None] * np.array([1.5, 1.9, 1.2])
    m.c = m.c + np.repeat(g, 6, 0)
    return m


NEWPLATE = lump((1.72, 0.051, 0.40), (0, 0.396, 0), (0.27, 0.275, 0.29), 0.25)                     # two inches thick


# the machine under the slope of the roof
@lru_cache(maxsize=1)
def damper_room() -> Mesh:
    p = [K.of(lump((26, 26, 0.2), (0, 0, -0.1), (0.24, 0.24, 0.235)), K.CONCRETE), lump((10.9, 10.9, 0.16), (0, 0, 0.08), (0.09, 0.09, 0.095), 0.5)]
    for x in np.arange(-12, 12.1, 4):
        p.append(steel((x, -12.6, 0), (x, -12.6, 9), 0.4, 0.4, 0.05, (0.20, 0.20, 0.20)))
        p.append(steel((x, -12.8, 8.0 - 0.0), (x, 12.8, 8.0 + 0.0), 0.6, 0.3, 0.05, (0.20, 0.20, 0.20), (0, 0, 1)))
        p.append(steel((-12.6, x, 0), (-12.6, x, 9), 0.4, 0.4, 0.05, (0.20, 0.20, 0.20)))
    p += [lump((26, 0.1, 9), (0, -12.95, 4.5), (0.30, 0.30, 0.29)), lump((0.1, 26, 9), (-12.95, 0, 4.5), (0.30, 0.30, 0.29)), lump((26, 26, 0.1), (0, 0, 8.5), (0.15, 0.15, 0.15))]
    for x, y in ((-6, -8), (6, -8), (-6, 4), (6, 4)):
        p.append(lump((2.4, 0.2, 0.05), (x, y, 7.55), (2.2, 2.2, 2.0)))
    for s in np.arange(-6.5, 6.6, 1.3):                                                             # a rail round it
        for a, b in (((s, 6.6), 0), ((6.6, s), 0)):
            p.append(lump((0.05, 0.05, 1.05), (*a, 0.52), (0.60, 0.46, 0.05)))
    for z in (0.55, 1.05):
        p += [lump((13.2, 0.05, 0.05), (0, 6.6, z), (0.60, 0.46, 0.05)), lump((0.05, 13.2, 0.05), (6.6, 0, z), (0.60, 0.46, 0.05))]
    p.append(lump((2.2, 0.7, 1.7), (9.2, -5.5, 0.85), (0.20, 0.27, 0.30)))
    for k in range(6):
        p.append(lump((0.09, 0.02, 0.09), (8.4 + 0.3 * k, -5.13, 1.35), (0.2, 1.1, 0.3) if k % 3 else (1.2, 0.5, 0.1)))
    return Mesh.join(*p)


def damper(dx: float, dy: float) -> Mesh:
    """The block, 30 feet square and some 400 tons, slid that far from the middle, with its springs and pistons."""
    from videos.lastten.vasa.world import tube
    p = [K.of(lump((9.14, 9.14, 1.9), (dx, dy, 1.13), (0.46, 0.455, 0.44)), K.CONCRETE)]
    for s in (-1, 1):
        p.append(lump((9.3, 0.14, 0.3), (dx, dy + s * 4.6, 1.2), (0.45, 0.33, 0.04)))
        p.append(lump((0.14, 9.3, 0.3), (dx + s * 4.6, dy, 1.2), (0.45, 0.33, 0.04)))
    for s in (-2.6, 2.6):
        a, b = np.array([-12.4, s, 1.3]), np.array([dx - 4.6, dy + s, 1.3])
        th = np.linspace(0, 2 * np.pi * 9, 130)
        w = np.linspace(0, 1, 130)[:, None]
        p.append(tube(a + (b - a) * w + 0.42 * np.stack([0 * th, np.cos(th), np.sin(th)], 1), np.full(130, 0.055), (0.13, 0.22, 0.34), 6))
        a, b = np.array([s, -12.4, 1.3]), np.array([dx + s, dy - 4.6, 1.3])
        p.append(tube([a, (a + b) / 2], (0.26, 0.26), (0.30, 0.31, 0.32), 14))
        p.append(tube([(a + b) / 2, b], (0.11, 0.11), (0.62, 0.62, 0.62), 12))
    return Mesh.join(*p)


# the lake in Maine
@lru_cache(maxsize=1)
def island() -> Mesh:
    from videos.lastten.vasa.world import tree
    rng = np.random.default_rng(12)
    th, r = np.linspace(0, 2 * np.pi, 61), np.linspace(0, 1, 15)
    e = 1 + 0.10 * np.sin(3 * th + 1) + 0.06 * np.sin(7 * th)
    f = lambda q: 5.5 * (1 - q ** 2.4) - 0.6
    g = np.array([[(q * 118 * e[i] * math.cos(a), q * 74 * e[i] * math.sin(a), f(q) + 0.5 * rng.normal() * (0.05 < q < 0.97) * (i not in (0, 60))) for i, a in enumerate(th)] for q in r])
    p = [surface(g[::-1], (0.105, 0.10, 0.060), 0.0)]
    p[0].n = np.where(p[0].n[:, 2:] < 0, -p[0].n, p[0].n)
    for _ in range(150):
        a, q = rng.uniform(0, 6.283), rng.uniform(0.1, 0.95) ** 0.6
        x, y = q * 112 * math.cos(a), q * 70 * math.sin(a)
        if -22 < x < 26 and y < -6:                                                                  # a clearing before the house
            continue
        p.append(tree(rng, (x, y, f(q) - 0.3), rng.uniform(9, 19), str(rng.choice(["spruce", "pine", "spruce", "birch"])), 1))
    for _ in range(60):
        a = rng.uniform(0, 6.283)
        i = int(a / (2 * np.pi) * 60)
        s = rng.uniform(0.5, 1.7)
        p.append(lump((s * 1.4, s, s * 0.8), (0, 0, 0), (0.20, 0.19, 0.18)).moved(rotation(rng.uniform(0, 90), rng.uniform(-20, 20)), (118 * e[i] * 0.985 * math.cos(a), 74 * e[i] * 0.985 * math.sin(a), 0.1)))
    w, z = (0.20, 0.145, 0.10), 3.9
    p += [lump((13, 7.5, 3.0), (2, -22, z + 1.5), w), lump((14.4, 0.2, 0.15), (2, -26.6, z + 0.1), w)]
    for s in (-1, 1):                                                                                # the roof
        v = np.array([[-5.6, -22 + s * 4.6, z + 2.7], [9.6, -22 + s * 4.6, z + 2.7], [9.6, -22, z + 5.4], [-5.6, -22, z + 5.4]])
        p.append(Mesh(v, np.array([[0, 1, 2], [0, 2, 3]]), np.tile([0, s * 0.5, 0.86], (4, 1)), np.tile([0.075, 0.07, 0.07], (4, 1)), np.zeros(4)))
    p.append(lump((1.1, 1.1, 2.6), (6.5, -20.5, z + 5.4), (0.22, 0.20, 0.19)))
    for x, on in ((-2.6, 0.0), (0.2, 2.4), (3.0, 2.4), (6.4, 0.0)):
        p.append(lump((1.5, 0.08, 1.25), (x, -25.8, z + 1.65), (0.03 + on, 0.035 + 0.66 * on, 0.04 + 0.30 * on)))
    for k in range(9):
        p.append(lump((1.7, 1.55, 0.09), (8, -61 - 1.7 * k, 0.75), (0.30, 0.26, 0.21)))
    for k in range(5):
        for s in (-0.7, 0.7):
            p.append(lump((0.13, 0.13, 1.7), (8 + s, -61 - 3.4 * k, 0.1), (0.18, 0.15, 0.12)))
    return Mesh.join(*p)


@lru_cache(maxsize=1)
def far_hills() -> Mesh:
    p = []
    for k, (r, high, c) in enumerate(((2600, 95, (0.055, 0.075, 0.075)), (1500, 34, (0.040, 0.058, 0.042)))):
        th = np.linspace(0.05, 3.1, 260)
        rng = np.random.default_rng(k)
        z = high * (0.55 + 0.30 * np.sin(5 * th + k) + 0.22 * np.sin(11 * th + 2 * k) + 0.12 * np.sin(23 * th)) + rng.uniform(0, 5, 260)
        g = np.array([np.stack([r * np.cos(th), r * np.sin(th), np.full(260, -2.0)], 1), np.stack([(r + 30) * np.cos(th), (r + 30) * np.sin(th), np.maximum(z, 4)], 1)])
        m = surface(g, c, 0.0)
        m.n[:] = (0, -0.5, 0.86)
        p.append(m)
    return Mesh.join(*p)


@lru_cache(maxsize=1)
def outboard() -> Mesh:
    """A small motorboat, heading +x, with one man in the stern."""
    x = np.linspace(-2.2, 2.4, 13)
    half = 0.85 * np.clip(1 - np.clip((x - 0.4) / 2.05, 0, 1) ** 2.2, 0.02, 1)
    g = []
    for a, b in ((1.0, 0.62), (0.86, 0.15), (0.0, -0.12), (-0.86, 0.15), (-1.0, 0.62)):
        g.append(np.stack([x + 0.10 * (b > 0.5) * (x > 1), a * half, b + 0.16 * np.clip(x / 2.4, 0, 1) ** 2], 1))
    m = surface(np.array(g), (0.42, 0.42, 0.40), 0.2)
    p = [m, lump((0.3, 1.5, 0.05), (-0.4, 0, 0.42), (0.35, 0.25, 0.15)), lump((0.3, 1.5, 0.05), (-1.5, 0, 0.42), (0.35, 0.25, 0.15)), lump((0.34, 0.30, 0.55), (-2.35, 0, 0.78), (0.10, 0.12, 0.16))]
    p.append(man("sit", (0.50, 0.49, 0.46), (0.16, 0.15, 0.13), "hair", 2).moved(np.eye(3), (-1.55, 0.1, -0.05)))
    return Mesh.join(*p)

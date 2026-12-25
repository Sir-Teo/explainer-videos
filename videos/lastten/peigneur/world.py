"""Lake Peigneur in November 1980 for ``explainer.lastten.basin``: the lake, the drilling rig, the island with its mine and gardens, the canal, and the
hole that opened under them.

Metres; x east, y north, z up, the lake's level before the accident at z = 0; the origin is the rig.  A reconstruction: the sizes follow the
federal report (the lake about a mile and a half across and 4 to 15 feet deep, under 11 feet at the rig, the crater about 1,500 feet, the whirlpool a quarter
of a mile, 65 acres of shore), and where single houses, trees, barges and people stand is made up (see GUESSED)."""

from __future__ import annotations

import math
from functools import lru_cache

import numpy as np
from numba import njit, prange

from explainer.lastten.basin import Flow, Grid, Land, Swirl, make_land
from explainer.lastten.brush import _mix, fbm, smooth
from explainer.lastten.render3d import Camera, Mesh, Shade, Sky, box, puff, rotation, surface
from videos.lastten.vasa.world import beam, block, tree, tube, turned

LAKE, RADIUS = (-780.0, 700.0), 1200.0
RIG_DEPTH = 3.1                     # under 11 feet
CRATER_R = 228.0                    # about 1,500 feet across
WHIRL_R = 201.0                     # a quarter of a mile across
MINE = (470.0, 430.0)
HOUSE = (150.0, -215.0)
MOUTH, CANAL_DIR = (-330.0, -410.0), (-0.40, -0.9165)
GUESSED = ("where on the lake's edge the rig, the mine, the house and the canal lie", "the shapes and colours of the rig, the tug, the barges and the houses",
           "where single trees stand", "the weather", "how the ground looked as it slid")


# ------------------------------------------------------------------------------------------------------------------ light
def sun(hour: float) -> np.ndarray:
    """Where the sun stood on 20 November at this clock time (Central), as (east, north, up)."""
    lat, dec = math.radians(29.98), math.radians(-19.7)
    a = math.radians(15 * (hour + 0.106 - 12))
    return np.array([-math.cos(dec) * math.sin(a), math.cos(lat) * math.sin(dec) - math.sin(lat) * math.cos(dec) * math.cos(a),
                     math.sin(lat) * math.sin(dec) + math.cos(lat) * math.cos(dec) * math.cos(a)])


def sky(hour: float = 9.0) -> Sky:
    s = sun(hour)
    k = float(np.clip((s[2] - 0.02) / 0.42, 0, 1)) ** 0.7
    mix = lambda a, b: tuple(np.array(a) * (1 - k) + np.array(b) * k)
    return Sky(sun=tuple(s), zenith=mix((0.17, 0.25, 0.42), (0.13, 0.28, 0.56)), horizon=mix((0.92, 0.63, 0.44), (0.70, 0.78, 0.86)), haze=mix((0.72, 0.57, 0.50), (0.66, 0.72, 0.78)),
               glow=mix((1.0, 0.66, 0.36), (1.0, 0.92, 0.78)), light=mix((1.05, 0.72, 0.45), (1.62, 1.47, 1.26)), shade=mix((0.27, 0.30, 0.40), (0.50, 0.57, 0.68)), high=0.55, high_z=7000, see=9000)


def night() -> Sky:
    """Before dawn: a sky with a little blue in it, and no sun."""
    return Sky(sun=(-0.3, 0.5, 0.6), zenith=(0.007, 0.012, 0.030), horizon=(0.028, 0.034, 0.055), haze=(0.020, 0.024, 0.038), glow=(0.02, 0.025, 0.04), light=(0.035, 0.045, 0.070),
               shade=(0.016, 0.020, 0.034), high=0.25, see=6000)


# ------------------------------------------------------------------------------------------------------------------- land
@njit(cache=True)
def _base(x, y):
    """The ground before the accident."""
    d = 1200.0 - np.sqrt((x + 780) ** 2 + (y - 700) ** 2) + 46 * (fbm(x / 170, y / 170, 11, 3.0) - 0.5) * 2        # metres inside the shore
    if d > 0:
        z = -0.25 - 2.95 * smooth(0, 75, d) - 1.2 * smooth(200, 900, d) - 0.25 * (fbm(x / 60, y / 60, 12, 3.0) - 0.5)
    else:
        z = -0.25 + 1.55 * smooth(0, 16, -d)
        hill = np.exp(-(((x - 420) / 420) ** 2 + ((y - 20) / 520) ** 2))                                          # Jefferson Island
        z += 17.5 * hill * smooth(10, 260, -d) + 0.7 * (fbm(x / 90, y / 90, 13, 3.0) - 0.5)
    u, v = x + 330, y + 410                                                                                    # the canal
    a, o = u * -0.40 + v * -0.9165, -u * -0.9165 + v * -0.40
    o += 14 * np.sin(a / 260) * smooth(100, 500, a)
    if a > -90:
        k = 1 - smooth(17, 27, abs(o))
        bank = np.exp(-((abs(o) - 36) / 9) ** 2) * smooth(0, 50, a)
        z = z + 1.3 * bank
        z = z * (1 - k) + min(z, -3.7) * k
    return z


@njit(cache=True, parallel=True)
def _grid(n, x0, y0, step):
    z = np.empty((n, n))
    for j in prange(n):
        for i in range(n):
            z[j, i] = _base(x0 + i * step, y0 + j * step)
    return z


@njit(cache=True, parallel=True)
def _rags(n, x0, y0, step):
    a = np.empty((n, n, 2))
    for j in prange(n):
        for i in range(n):
            x, y = x0 + i * step, y0 + j * step
            a[j, i, 0] = fbm(x / 95, y / 95, 21, 4.0) * 2 - 1
            a[j, i, 1] = fbm(x / 22, y / 22, 22, 3.0) * 2 - 1
    return a


SIZES = {"coarse": (1000, -4000.0, -4000.0, 8.0), "fine": (1000, -625.0, -625.0, 1.25)}


@lru_cache(maxsize=2)
def _still(which: str):
    return _grid(*SIZES[which]), _rags(*SIZES[which])


@njit(cache=True, parallel=True, fastmath=True)
def _change(z0, rag, x0, y0, step, R, D, slump, level, bowl, wr, stream, canal):
    n = z0.shape[0]
    z, w = np.empty((n, n)), np.empty((n, n))
    for j in prange(n):
        for i in range(n):
            x, y = x0 + i * step, y0 + j * step
            r = np.sqrt(x * x + y * y)
            b, a1, a2 = z0[j, i], rag[j, i, 0], rag[j, i, 1]
            g = b
            u, v = x + 330, y + 410
            a, o = u * -0.40 + v * -0.9165, -u * -0.9165 + v * -0.40
            # the bed the canal's water cuts for itself from the mouth to the hole
            q = -(x * 330 + y * 410) / 526.3 if stream > 0 else -1.0
            side = (x * 410 - y * 330) / 526.3 + 9 * np.sin(q / 60) + 5 * a2
            bed = 0.0
            if stream > 0 and 0 < q < 560:
                bed = 1 - smooth(13, 21, abs(side))
                g -= 1.7 * stream * bed
            if slump > 0 and b > -0.6:                                                 # the shore goes, in slices, down below the lake
                edge = 430 * (0.35 + 0.65 * slump) * (1 + 0.20 * a1) - r
                k = smooth(0, 9, edge) * (0.55 + 0.45 * smooth(0, 60, edge))
                g -= k * (b + 2.2 + 2.6 * smooth(0, 150, edge) + 2.2 * a2) * min(1.0, 1.6 * slump)
            if R > 0:
                e = R * (1 + 0.13 * a1 + 0.05 * a2) - r
                if e > 0:
                    e2 = e / max(R, 1.0)
                    g -= D * (0.42 * smooth(0, 0.085, e2 + 0.012 * a2) + 0.24 * smooth(0.16, 0.30, e2 + 0.03 * a2) + 0.34 * smooth(0.36, 0.85, e2)) + 2.0 * a2 * smooth(0, 0.1, e2)
            s = level
            if bowl > 0:
                s -= bowl * (0.55 / (1 + (r / (0.30 * wr)) ** 2) + 0.45 * (1 - smooth(0.1, 1.35, r / wr)))
                held = smooth(-5.0, -2.5, level) * (1 - smooth(-0.9, -0.2, b))              # while there is a lake, its bed is worn down under the slope
                g += held * (min(g, s - 0.8) - g)
                if r < 1.5 * wr:                                                        # and what runs over an edge covers it
                    s = max(s, min(level, g + (0.7 + 0.5 * a2) * (1 - smooth(1.2, 1.5, r / wr))))
            if canal > -900 and a > -40 and abs(o + 14 * np.sin(a / 260) * smooth(100, 500, a)) < 40:
                s = max(s, canal)
            if stream > 0 and bed > 0.05:
                s = max(s, g + 0.75 * bed * stream)
            z[j, i], w[j, i] = g, s
    return z, w


def land(R=0.0, D=0.0, slump=0.0, level=0.0, bowl=0.0, whirl=WHIRL_R, stream=0.0, canal=-999.0) -> Land:
    """The land and the water at one moment.  ``R``, ``D``: the crater's radius and depth; ``slump`` 0..1: how much of the shore has slid; ``level``: the
    lake's; ``bowl``: how far the middle of the whirlpool hangs; ``stream`` 0..1: the canal running in;
    ``canal``: its level."""
    out = []
    for q in ("coarse", "fine"):
        z0, rag = _still(q)
        n, x0, y0, step = SIZES[q]
        z, w = _change(z0, rag, x0, y0, step, float(R), float(D), float(slump), float(level), float(bowl), float(whirl), float(stream), float(canal))
        out.append(Grid(z, w, x0, y0, step))
    return Land(*out)


@lru_cache(maxsize=1)
def before() -> Land:
    return land()


@njit(cache=True)
def _paint(x, y, z, z0, up, foot, c):
    n = fbm(x / 14, y / 14, 31, max(1.0, min(5.0, np.log2(max(1.01, 14 / max(foot, 0.05))))))
    m = fbm(x / 130, y / 130, 32, 3.0)
    if z0 < -0.2:                                                                   # the bed of the lake: grey-brown mud, cracked and rippled
        c[0], c[1], c[2] = 0.275, 0.225, 0.165
        _mix(c, smooth(0.45, 0.75, n), 0.195, 0.165, 0.130)
        _mix(c, 0.5 * smooth(0.55, 0.8, m), 0.350, 0.295, 0.215)
    else:
        c[0], c[1], c[2] = 0.205, 0.225, 0.105                                      # rough grass, some of it dry
        _mix(c, smooth(0.45, 0.70, m), 0.330, 0.295, 0.160)
        _mix(c, 0.55 * smooth(0.45, 0.75, n), 0.135, 0.160, 0.075)
        d = np.sqrt((x + 780) ** 2 + (y - 700) ** 2)
        if d > 2300:                                                                # cane fields
            f = fbm(np.floor(x / 420), np.floor(y / 260), 33, 1.0)
            _mix(c, 0.55, 0.24 + 0.17 * f, 0.25 + 0.07 * f, 0.125)
        _mix(c, 1 - smooth(0.15, 0.75, z0), 0.17, 0.145, 0.10)                      # the wet edge
        gx, gy = x - 150, y + 215                                                   # lawns and paths round the house
        _mix(c, 0.75 * (1 - smooth(120, 190, np.sqrt(gx * gx + gy * gy))), 0.225, 0.250, 0.130)
        road = abs(y - 300 - 60 * np.sin(x / 170))
        _mix(c, (1 - smooth(3, 4.5 + foot, road)) * smooth(250, 280, x), 0.42, 0.39, 0.34)
        mx, my = x - 470, y - 430                                                   # the mine's yard
        _mix(c, 0.9 * (1 - smooth(85, 115, max(abs(mx), abs(my)) + 14 * (n - 0.5))), 0.43, 0.415, 0.39)
    gone = z0 - z
    if gone > 0.4:                                                                  # what the slide has laid open: brown clay over grey and red beds
        layer = fbm((z0 - gone) / 2.4 + 0.5 * n, m * 3, 34, 3.0)
        k = smooth(0.4, 1.6, gone) * (0.35 + 0.65 * smooth(0.97, 0.75, up))
        _mix(c, k, 0.34 + 0.20 * (layer - 0.5), 0.225 + 0.15 * (layer - 0.5), 0.140 + 0.11 * (layer - 0.5))
        _mix(c, k * 0.6 * smooth(0.60, 0.72, layer), 0.46, 0.41, 0.33)
        _mix(c, 0.45 * k * smooth(12, 40, gone), 0.17, 0.165, 0.155)


view = make_land(_paint)


# ----------------------------------------------------------------------------------------------------------------- things
STEEL, RUST, YELLOW, WHITE = (0.30, 0.31, 0.32), (0.30, 0.15, 0.09), (0.62, 0.42, 0.08), (0.72, 0.71, 0.67)


@lru_cache(maxsize=4)
def rig(lit: bool = False, tower: bool = True) -> Mesh:
    """The drilling platform, a wooden deck on piles with engines, pumps and tanks (``tower`` False), or what stands on it: the drill floor on its
    steel legs and the derrick.  z = 0 is the lake's level."""
    k, rng = [], np.random.default_rng(20)
    for i in range(11):
        for j in range(7):
            x, y = -20 + 4.0 * i, -12 + 4.0 * j
            k.append(beam((x, y, -9), (x, y, 3.0), 0.19, (0.17, 0.125, 0.085), k=6))
        k.append(beam((-20 + 4.0 * i, -12.6, 2.9), (-20 + 4.0 * i, 12.6, 2.9), 0.2, (0.20, 0.15, 0.10), k=4))
    k.append(block((44, 27, 0.35), (0, 0, 3.05), (0.31, 0.245, 0.17)))
    deck, k = k, []
    sx, sy, base = 9.0, 0.0, 7.4                                                                       # the substructure and the drill floor
    for dx in (-5, 5):
        for dy in (-5, 5):
            k.append(beam((sx + dx, sy + dy, 3.4), (sx + dx, sy + dy, base), 0.26, YELLOW, k=4))
        k += [beam((sx + dx, -5, 3.4), (sx + dx, 5, base), 0.12, YELLOW, k=4), beam((sx + dx, 5, 3.4), (sx + dx, -5, base), 0.12, YELLOW, k=4)]
    k.append(block((12.5, 12.5, 0.4), (sx, sy, base), STEEL, "plain"))
    top = base + 0.4 + 43.0                                                                            # about 150 feet from deck to crown
    leg = lambda q, u: np.array([sx + q[0] * (4.4 - 3.5 * u), sy + q[1] * (4.4 - 3.5 * u), base + 0.4 + 43.0 * u])
    cs = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    red, wht = (0.52, 0.10, 0.07), (0.70, 0.69, 0.66)
    for n in range(11):
        a, b, col = n / 11, (n + 1) / 11, red if n % 4 < 2 else wht
        for q in range(4):
            c, d = cs[q], cs[(q + 1) % 4]
            k += [beam(leg(c, a), leg(c, b), 0.20, col, k=4), beam(leg(c, b), leg(d, b), 0.10, col, k=3), beam(leg(c, a), leg(d, b), 0.075, col, k=3), beam(leg(d, a), leg(c, b), 0.075, col, k=3)]
    k.append(block((2.6, 2.6, 0.9), (sx, sy, top), STEEL, "plain"))
    k.append(block((3.8, 2.2, 0.25), (sx - 2.0, sy, base + 26.0), STEEL, "plain"))                     # the derrickman's board
    k += [beam((sx + q, sy, top), (sx + q, sy, base + 13), 0.045, (0.12, 0.12, 0.12), k=3) for q in (-0.35, 0.35)]
    k += [block((1.2, 0.9, 2.2), (sx, sy, base + 11), YELLOW, "plain"), beam((sx, sy, base + 11), (sx, sy, base + 0.4), 0.10, STEEL, k=6)]
    k += [beam((sx - 3.0 + 0.22 * (i % 8), sy + 2.0 + 0.22 * (i // 8), base + 0.5), (sx - 2.6 + 0.1 * (i % 8), sy + 1.0 + 0.1 * (i // 8), base + 27.0), 0.07, (0.20, 0.19, 0.18), k=3) for i in range(24)]
    k.append(block((4.6, 3.0, 2.7), (sx - 8.8, sy - 2.5, base - 0.2), WHITE, "plain"))                 # the doghouse
    up, k = k, deck
    k += [block((6.0, 2.4, 2.6), (-3.5 - 7.0 * i, 6.5, 3.4), (0.20, 0.27, 0.33) if i else (0.42, 0.13, 0.08), "plain") for i in range(2)]
    k += [turned([(0, 0), (1.7, 0), (1.7, 4.6), (0, 5.0)], WHITE if i % 2 else STEEL, 14).moved(np.eye(3), (-17.5 + 4.2 * i, -8.0, 3.4)) for i in range(4)]
    k.append(block((11, 3.0, 2.2), (-6, -1.0, 3.4), (0.36, 0.35, 0.33), "plain"))
    k += [beam((-20 + 0, -3 + 0.32 * i, 3.8 + 0.3 * j), (-9, -3 + 0.32 * i, 3.8 + 0.3 * j), 0.14, RUST, k=5) for i in range(9) for j in range(3) if rng.random() < 0.94]
    k += [beam((x, y, 3.4), (x, y, 4.5), 0.045, YELLOW, k=3) for x in np.arange(-21, 22, 3.0) for y in (-13.2, 13.2)] + [beam((-21, y, 4.5), (21, y, 4.5), 0.045, YELLOW, k=3) for y in (-13.2, 13.2)]
    if lit:
        for u in np.linspace(0.05, 1.0, 9):
            for q in cs[:2] + cs[2:]:
                p = leg(q, u)
                up.append(box((0.35, 0.35, 0.35), p, (4.5, 3.9, 2.9)))
        k += [box((0.5, 0.5, 0.4), (x, y, 7.6), (4.5, 3.9, 2.7)) for x in (-20, -7, 20) for y in (-12.5, 12.5)]
    return Mesh.join(*(up if tower else k))


def _tip(m: Mesh, deg: float, towards: float, foot, down: float) -> Mesh:
    """Lean something over by ``deg`` towards a heading, round its ``foot``, and lower it."""
    h, a = math.radians(towards), math.radians(deg)
    ax = np.array([-math.sin(h), math.cos(h), 0.0])
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    rot = np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
    p = np.asarray(foot, float)
    return m.moved(rot, p - rot @ p - np.array([0, 0, down]))


FALLS = -128.0                     # the way the derrick goes over, degrees from east


def rig_at(tilt: float = 0.0, down: float = 0.0, lit: bool = False, deck: float = 0.0, sunk: float = 0.0, tower: bool = True) -> Mesh:
    """The rig with its derrick leaning ``tilt`` degrees and ``down`` metres lower, on a platform that leans ``deck`` degrees and has sunk by ``sunk``."""
    ms = [_tip(rig(lit, False), deck, FALLS, (9, 0, 0), sunk)]
    if tower and down < 70:
        ms.append(_tip(rig(lit, True), tilt, FALLS, (9 - 3, -4, 3.0), down))
    return Mesh.join(*ms)


@lru_cache(maxsize=8)
def barge(kind: int = 0) -> Mesh:
    c = [(0.22, 0.10, 0.07), (0.14, 0.16, 0.18), (0.26, 0.13, 0.08), (0.17, 0.18, 0.17)][kind % 4]
    L, B, H = 42.0, 10.5, 2.3
    prof = [(-L / 2, 0.9), (-L / 2 + 3.5, -1.0), (L / 2 - 3.5, -1.0), (L / 2, 0.9), (L / 2, H - 1), (-L / 2, H - 1)]
    p = np.array([[(x, s * B / 2, z) for x, z in prof] for s in (-1, 1)])
    v, fs, ns = [], [], []
    for s in (0, 1):
        q = len(v)
        v += list(p[s])
        ns += [(0, -1 if s == 0 else 1, 0)] * 6
        fs += [[q, q + i, q + i + 1] for i in range(1, 5)]
    for i in range(6):
        a, b = p[0][i], p[0][(i + 1) % 6]
        n = np.cross(b - a, [0, 1, 0])
        q = len(v)
        v += [a, b, p[1][(i + 1) % 6], p[1][i]]
        ns += [n / np.linalg.norm(n)] * 4
        fs += [[q, q + 1, q + 2], [q, q + 2, q + 3]]
    hull = Mesh(np.array(v), np.array(fs), np.array(ns, float), np.tile(np.array(c), (len(v), 1)), np.full(len(v), 0.04))
    k, rng = [hull], np.random.default_rng(kind)
    if kind % 4 == 0:
        k += [beam((-14, -3.4 + 0.33 * i, 1.55 + 0.29 * j), (13, -3.4 + 0.33 * i, 1.55 + 0.29 * j), 0.15, (0.33, 0.20, 0.13), k=5) for i in range(20) for j in range(3)]
    elif kind % 4 == 1:
        k += [turned([(0, 0), (2.2, 0), (2.2, 3.4), (0, 3.8)], STEEL, 14).moved(np.eye(3), (-13 + 6.5 * i, 0, 1.3)) for i in range(5)]
    elif kind % 4 == 2:
        k += [block((9, 3.2, 3.0), (-9, 0, 1.3), WHITE, "plain"), block((4, 3, 2.4), (4, 1.5, 1.3), (0.55, 0.30, 0.07), "plain"), block((3, 2, 1.6), (11, -1, 1.3), STEEL, "plain")]
    else:
        k += [block((2.4, 2.4, 1.2 + rng.random()), (-15 + 3.3 * i, 1.6 * (-1) ** i, 1.3), (0.40, 0.33, 0.22), "plain") for i in range(9)]
    k += [turned([(0, 0), (0.22, 0), (0.22, 0.6), (0, 0.6)], (0.05, 0.05, 0.05), 8).moved(np.eye(3), (x, y, 1.3)) for x in (-19, 19) for y in (-4.4, 4.4)]
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def tug() -> Mesh:
    t = np.linspace(-1, 1, 15)
    half = 3.1 * np.maximum(0.05, 1 - np.maximum(0, t) ** 2.6) ** 0.7
    g = np.array([[(9.0 * u, s * h * f, z) for z, f in ((-0.6, 0.75), (0.6, 0.95), (1.6 + 0.9 * max(0, u) ** 2, 1.03))] for s, _ in ((-1, 0),) for u, h in zip(t, half)])
    k = [surface(g, (0.10, 0.11, 0.13), 0.05), surface(g * [1, -1, 1], (0.10, 0.11, 0.13), 0.05)]
    deck = np.array([[(9.0 * u, s * h * 1.0, 1.45 + 0.9 * max(0, u) ** 2) for s in (-1, 1)] for u, h in zip(t, half)])
    k += [surface(deck, (0.33, 0.12, 0.08), 0.02), block((7, 3.8, 2.5), (-0.5, 0, 1.5), WHITE, "plain"), block((3.0, 3.2, 2.4), (1.2, 0, 4.0), WHITE, "plain"), block((3.05, 3.25, 0.8), (1.2, 0, 5.0), (0.05, 0.07, 0.09), "plain"),
          block((3.4, 3.6, 0.2), (1.2, 0, 6.4), (0.5, 0.12, 0.08), "plain"), beam((-2.4, 0, 4.0), (-2.4, 0, 7.4), 0.35, (0.08, 0.08, 0.08), k=8), beam((1.2, 0, 6.5), (1.2, 0, 9.6), 0.05, STEEL, k=4)]
    k += [turned([(0, 0), (0.45, 0.0), (0.45, 0.25), (0, 0.25)], (0.03, 0.03, 0.03), 9).moved(rotation(0, 90, 0), (9.1 - 0.4 * abs(y), y, 1.5)) for y in (-1.2, 0, 1.2)]
    return Mesh.join(*k)


def man(coat=(0.25, 0.28, 0.36), pose="stand", hat=(0.7, 0.62, 0.12), turn=0.0, legs=(0.10, 0.12, 0.17), arm=0.0) -> Mesh:
    """Somebody in work clothes, facing +x, feet at the origin.  ``pose``: stand, sit, point; ``arm``: how far the right arm is raised, 0..1."""
    sit = pose == "sit"
    z = -0.45 if sit else 0.0
    k = []
    for s in (-1, 1):
        k.append(tube([(0, 0.10 * s, 0.92 + z), (0.42, 0.13 * s, 0.90 + z), (0.46, 0.13 * s, 0.45 + z)] if sit else [(0, 0.10 * s, 0.92), (0.03, 0.13 * s, 0.48), (0, 0.14 * s, 0.05)], (0.105, 0.075, 0.06), legs, 7))
        a = arm if s < 0 else 0.0
        hand = np.array([0.18 + 0.42 * a, 0.27 * s, 0.98 + 0.55 * a + z])
        k.append(tube([(0, 0.21 * s, 1.44 + z), (0.05 + 0.2 * a, 0.29 * s, 1.18 + 0.12 * a + z), hand], (0.075, 0.06, 0.05), coat, 6))
        k.append(turned([(0, -0.05), (0.05, 0), (0, 0.06)], (0.45, 0.30, 0.21), 7).moved(np.eye(3), hand))
        k.append(box((0.27, 0.10, 0.10), (0.05 + (0.44 if sit else 0), 0.14 * s, 0.05 + (0.38 + z if sit else 0)), (0.05, 0.04, 0.035)))
    k.append(turned([(0, 0.88), (0.155, 0.90), (0.165, 1.10), (0.20, 1.38), (0.13, 1.50), (0.055, 1.54), (0.05, 1.60)], coat, 11, squash=1.25).moved(np.eye(3), (0, 0, z)))
    k.append(turned([(0, 1.56), (0.075, 1.60), (0.10, 1.70), (0.09, 1.79), (0, 1.84)], (0.47, 0.32, 0.22), 10).moved(np.eye(3), (0.01, 0, z)))
    if hat is not None:
        k.append(turned([(0.155, 1.745), (0.15, 1.755), (0.118, 1.765), (0.112, 1.84), (0.06, 1.89), (0, 1.90)], hat, 12, shine=0.1).moved(np.eye(3), (0.01, 0, z)))
    return Mesh.join(*k).moved(rotation(turn))


@lru_cache(maxsize=1)
def skiff() -> Mesh:
    """A flat aluminium fishing boat with an outboard motor, two people and their rods."""
    t = np.linspace(-1, 1, 13)
    half = 0.80 * np.maximum(0.12, 1 - np.maximum(0, t - 0.1) ** 2 * 1.05)
    rows = lambda s: np.array([[(2.5 * u, s * h * f, z + 0.18 * max(0, u) ** 2) for f, z in ((0.0, -0.10), (0.78, -0.10), (1.0, 0.42), (1.05, 0.45), (0.97, 0.42), (0.74, -0.02))] for u, h in zip(t, half)])
    k = [surface(rows(s), (0.30, 0.34, 0.31), 0.12) for s in (-1, 1)]
    k += [box((0.05, 1.45, 0.52), (-2.5, 0, 0.16), (0.28, 0.32, 0.30)), box((0.35, 1.45, 0.05), (-1.4, 0, 0.30), (0.42, 0.40, 0.34)), box((0.35, 1.5, 0.05), (0.7, 0, 0.30), (0.42, 0.40, 0.34)),
          box((0.35, 0.32, 0.5), (-2.72, 0, 0.72), (0.06, 0.06, 0.07)), box((0.12, 0.10, 0.9), (-2.72, 0, 0.1), (0.10, 0.10, 0.11)), box((0.5, 0.35, 0.3), (-0.3, 0.3, 0.12), (0.55, 0.10, 0.08))]
    k += [man((0.36, 0.13, 0.09), "sit", (0.16, 0.20, 0.13), 0).moved(rotation(150), (-1.35, 0, -0.10)), man((0.13, 0.17, 0.24), "sit", (0.46, 0.42, 0.34), 0).moved(rotation(35), (0.68, 0, -0.10))]
    k += [beam((-1.5, 0.35, 0.65), (-3.0, 2.8, 2.0), 0.014, (0.25, 0.16, 0.08), 0.005, 4), beam((1.0, 0.3, 0.65), (3.1, 2.5, 1.9), 0.014, (0.25, 0.16, 0.08), 0.005, 4)]
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def shrimper() -> Mesh:
    """A Louisiana shrimp boat: a white hull high at the bow, a wheelhouse, a mast and two outriggers held upright."""
    t = np.linspace(-1, 1, 17)
    half = 2.5 * np.maximum(0.02, 1 - np.maximum(0, t) ** 2.4) ** 0.75
    top = 1.3 + 1.5 * np.maximum(0, t) ** 2
    g = lambda s: np.array([[(7.0 * u * (0.90 + 0.10 * f), s * h * f, z0 + (tp - z0) * q) for f, q in ((0.0, 0), (0.62, 0.16), (0.90, 0.5), (1.0, 1.0))] for u, h, tp in zip(t, half, top) for z0 in (-0.9,)])
    k = [surface(g(s), (0.70, 0.70, 0.67), 0.06) for s in (-1, 1)]
    k += [surface(np.array([[(7.0 * u, s * h * 0.97, tp - 0.15) for s in (-1, 1)] for u, h, tp in zip(t, half, top)]), (0.30, 0.34, 0.33), 0.02)]
    k += [block((0.12, 4.6, 2.1), (-7.0, 0, -0.75), (0.66, 0.66, 0.63), "plain"), block((3.6, 3.0, 2.3), (1.6, 0, 1.2), WHITE, "plain"), block((3.65, 3.05, 0.65), (1.6, 0, 2.4), (0.06, 0.08, 0.10), "plain"), block((4.2, 3.5, 0.15), (1.6, 0, 3.5), (0.16, 0.30, 0.42), "plain"),
          beam((-0.8, 0, 1.2), (-0.8, 0, 9.0), 0.09, STEEL, k=6), beam((-0.8, 0, 6.8), (-6.4, 0, 5.2), 0.06, STEEL, k=5), box((1.6, 1.4, 0.9), (-3.5, 0, 1.6), (0.35, 0.22, 0.12))]
    k += [beam((-0.8, s * 1.9, 1.3), (-1.4, s * 3.7, 9.8), 0.07, STEEL, k=5) for s in (-1, 1)] + [beam((-0.8, 0, 9.0), (-1.4, s * 3.7, 9.8), 0.025, (0.1, 0.1, 0.1), k=3) for s in (-1, 1)]
    net = np.array([[(-1.4 - 0.2 * j, 3.3 * (1 - 0.12 * j) + 0.15 * math.sin(3 * i), 9.2 - 1.2 * i) for j in range(4)] for i in range(6)])
    k += [surface(net * [1, s, 1], (0.10, 0.22, 0.16), 0) for s in (-1, 1)]
    k += [surface(np.array([[(7.0 * u * 0.985, s * h * 0.985, tp - 0.32 + q) for q in (0, 0.2)] for u, h, tp in zip(t, half * 1.03, top)]), (0.12, 0.26, 0.42), 0.05) for s in (-1, 1)]
    return Mesh.join(*k)


def _roofed(L, B, H, wall, roof, rise=0.45, over=0.5) -> list:
    """A plain house with a pitched roof along x."""
    r = B / 2 * rise * 2
    k = [block((L, B, H), (0, 0, 0), wall, "plain")]
    for s in (-1, 1):
        p = np.array([[(x, 0, H + r), (x, s * (B / 2 + over), H - over * rise * 2)] for x in (-L / 2 - over, L / 2 + over)], float)
        k.append(surface(p, roof, 0.02))
        x = s * L / 2
        k.append(Mesh(np.array([(x, -B / 2, H), (x, B / 2, H), (x, 0, H + r)], float), np.array([[0, 1, 2]]), np.array([(s, 0, 0)] * 3, float), np.tile(np.array(wall, float), (3, 1)), np.zeros(3)))
    return k


@lru_cache(maxsize=1)
def house() -> Mesh:
    """The owners' home by the water, with a gallery and two chimneys (its look is made up)."""
    k = _roofed(26, 13, 6.6, (0.56, 0.44, 0.35), (0.16, 0.15, 0.15), 0.40)
    k += [block((26, 3.4, 0.25), (0, -8.1, 3.4), WHITE, "plain"), block((26.5, 3.8, 0.25), (0, -8.2, 6.6), (0.20, 0.19, 0.19), "plain"), block((26, 3.4, 0.4), (0, -8.1, 0), (0.45, 0.42, 0.38), "plain")]
    k += [beam((x, -9.6, 0.2), (x, -9.6, 6.6), 0.21, WHITE, k=8) for x in np.linspace(-12.5, 12.5, 8)]
    for x in np.linspace(-10.5, 10.5, 6):
        for z in (0.9, 4.0):
            for y in (-6.53, 6.53):
                k += [box((1.25, 0.06, 1.9), (x, y, z + 0.95), (0.04, 0.05, 0.065), 0.25), box((0.5, 0.08, 1.95), (x - 0.92, y, z + 0.95), (0.08, 0.14, 0.11)), box((0.5, 0.08, 1.95), (x + 0.92, y, z + 0.95), (0.08, 0.14, 0.11))]
    for x in (-13.03, 13.03):
        k += [box((0.06, 1.2, 1.9), (x, y, z + 0.95), (0.04, 0.05, 0.065), 0.25) for y in (-3, 3) for z in (0.9, 4.0)]
    k += [block((1.4, 1.1, 5.0), (x, 1.5, 6.6), (0.36, 0.19, 0.13), "plain") for x in (-9, 9)]
    return Mesh.join(*k).moved(np.eye(3), (0, 0, 0.2))


def greenhouse() -> Mesh:
    k = []
    th = np.linspace(0, np.pi, 9)
    for i in range(8):
        g = np.array([[(x, 4 * math.cos(a), 3.6 * math.sin(a) ** 0.8) for a in th] for x in (-11 + 2.75 * i, -8.4 + 2.75 * i)])
        k.append(surface(g, (0.50, 0.58, 0.58), 0.45))
        k += [beam((-11 + 2.75 * i, 4.03 * math.cos(a), 3.65 * math.sin(a) ** 0.8), (-11 + 2.75 * i, 4.03 * math.cos(b), 3.65 * math.sin(b) ** 0.8), 0.07, WHITE, k=3) for a, b in zip(th, th[1:])]
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def mine_yard() -> Mesh:
    """The salt mine above ground: a headframe over the shaft, the mill, silos, a conveyor, and the lower housing of the air shaft (all made up)."""
    k = []
    for a, b in (((-4, -4), (-2, -2)), ((4, -4), (2, -2)), ((4, 4), (2, 2)), ((-4, 4), (-2, 2))):
        k.append(beam((*a, 0), (*b, 34), 0.45, STEEL, k=5))
    lv = np.linspace(0, 34, 8)
    for z0, z1 in zip(lv, lv[1:]):
        r0, r1 = 4 - 2 * z0 / 34, 4 - 2 * z1 / 34
        q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        for i in range(4):
            (a, b), (c, d) = q[i], q[(i + 1) % 4]
            k += [beam((a * r1, b * r1, z1), (c * r1, d * r1, z1), 0.2, STEEL, k=4), beam((a * r0, b * r0, z0), (c * r1, d * r1, z1), 0.14, STEEL, k=4)]
    k += [beam((-3, 0, 33), (-19, 0, 0), 0.45, STEEL, k=5)]
    th = np.linspace(0, 2 * np.pi, 21)
    for y in (-1.1, 1.1):                                                                 # the wheels
        k += [beam((2.6 * math.cos(a), y, 36 + 2.6 * math.sin(a)), (2.6 * math.cos(b), y, 36 + 2.6 * math.sin(b)), 0.16, (0.12, 0.12, 0.12), k=4) for a, b in zip(th, th[1:])]
        k += [beam((0, y, 36), (2.6 * math.cos(a), y, 36 + 2.6 * math.sin(a)), 0.07, (0.2, 0.2, 0.2), k=3) for a in th[:-1:4]]
        k.append(beam((-1.5, y, 38.4), (-24, y, 4), 0.05, (0.08, 0.08, 0.08), k=3))
    k += [block((9, 9, 6), (0, 0, 0), (0.52, 0.52, 0.50), "plain")]
    k += [m.moved(np.eye(3), (-28, 0, 0)) for m in _roofed(12, 9, 6, (0.48, 0.47, 0.44), (0.30, 0.19, 0.15))]
    k += [m.moved(rotation(90), (32, 6, 0)) for m in _roofed(46, 20, 17, (0.55, 0.55, 0.53), (0.36, 0.37, 0.38))]
    k += [m.moved(np.eye(3), (30, 50, 0)) for m in _roofed(40, 18, 9, (0.50, 0.49, 0.45), (0.35, 0.21, 0.15))]
    k += [turned([(5.5, 0), (5.5, 21), (0, 24)], (0.62, 0.61, 0.58), 20).moved(np.eye(3), (54, -28 + 12.5 * i, 0)) for i in range(4)]
    k += [beam((3, 0, 24), (32, 4, 18), 1.2, (0.45, 0.45, 0.44), k=4), beam((36, 14, 19), (54, 10, 25), 1.0, (0.45, 0.45, 0.44), k=4)]
    k += [turned([(3.0, 0), (3.0, 3.5), (2.6, 3.5), (2.6, 1.0), (0, 1.0)], (0.50, 0.50, 0.48), 18).moved(np.eye(3), (-22, 38, 0))]       # the air shaft's collar
    k += [turned([(9, 0), (4, 5), (0, 8)], (0.78, 0.78, 0.76), 14).moved(np.eye(3), p) for p in ((8, -44, 0), (24, -50, 0))]                  # salt
    k += [box((0.12, 0.10, 16.5), (22.0 - 0.05, -17 + 2.3 * i, 8.3), (0.44, 0.44, 0.42)) for i in range(21)] + [box((0.14, 4.4, 5.0), (21.95, y, 2.5), (0.17, 0.18, 0.19)) for y in (-8, 14)]
    k += [box((0.14, 2.6, 1.1), (21.95, -12 + 6.0 * i, 12.6), (0.07, 0.09, 0.11), 0.2) for i in range(6)]
    k += [box((1.3, 0.12, 1.2), (-32.5 + 3.2 * i, -4.55, 3.6), (0.95, 0.72, 0.38), 0.1) for i in range(4)] + [box((3.4, 0.14, 3.8), (0, -4.55, 1.9), (0.09, 0.09, 0.10)), box((9.2, 0.1, 0.5), (0, -4.56, 5.3), (0.62, 0.42, 0.08))]
    rng = np.random.default_rng(4)
    for i in range(16):
        c = [(0.5, 0.08, 0.06), (0.1, 0.2, 0.4), (0.6, 0.58, 0.5), (0.12, 0.13, 0.12), (0.45, 0.33, 0.08)][int(rng.integers(5))]
        x, y = -52 + 3.0 * (i % 8), -30 - 9 * (i // 8)
        k += [box((1.9, 4.6, 0.85), (x, y, 0.75), c, 0.15), box((1.6, 2.2, 0.6), (x, y - 0.1, 1.45), (0.05, 0.06, 0.08), 0.2)]
    return Mesh.join(*k)


AIR_SHAFT = (MINE[0] - 22, MINE[1] + 38)


@lru_cache(maxsize=1)
def _planted():
    """Every tree on the land: (position, mesh), with a mark for those near enough to go down."""
    rng, base, out = np.random.default_rng(80), before(), []
    tries = 0
    while len(out) < 620 and tries < 40000:
        tries += 1
        near = len(out) < 330
        x, y = (rng.uniform(60, 760), rng.uniform(-620, 560)) if near else (rng.normal(-700, 1500), rng.normal(600, 1500))
        z = float((base.fine if max(abs(x), abs(y)) < 600 else base.coarse).at(x, y))
        if z < 0.75 or math.hypot(x - HOUSE[0], y - HOUSE[1]) < 26 or max(abs(x - MINE[0] - 5), abs(y - MINE[1])) < 92 or abs(y - 300 - 60 * math.sin(x / 170)) < 9:
            continue
        if fbm(x / 120, y / 120, 91, 2.0) < (0.46 if near else 0.40):
            continue
        kind = str(rng.choice(["oak", "oak", "oak", "birch", "bush"])) if near else str(rng.choice(["oak", "birch", "bush"]))
        high = rng.uniform(11, 19) if kind == "oak" else rng.uniform(9, 15) if kind == "birch" else rng.uniform(2, 4)
        out.append(((x, y, z), tree(rng, (0, 0, 0), high, kind, 1 if math.hypot(x, y) < 700 else 0)))
    for x, y in ((98, -160), (112, -262), (196, -168), (205, -262), (70, -205)):                           # the old oaks round the house
        z = float(base.fine.at(x, y))
        out.append(((x, y, z), tree(rng, (0, 0, 0), rng.uniform(15, 19), "oak", 2)))
    return out


def _on(l: Land, x, y, what="z"):
    return float((l.fine if max(abs(x), abs(y)) < 600 else l.coarse).at(x, y, what))


def shore_things(l: Land, later: bool = False) -> list:
    """Trees, the house and the gardens' glass, standing on the land as it is: what the ground has dropped goes down and leans with it,
    and ``later`` it is gone."""
    out = []
    for q, ((x, y, z0), m) in enumerate(_planted()):
        r = math.hypot(x, y)
        z = _on(l, x, y) if r < 640 else z0
        d = z0 - z
        if d < 0.3:
            out.append(m.moved(np.eye(3), (x, y, z)))
        elif d < 26 and not later:                                                                                       # sliding: it leans towards the hole
            a = min(80.0, d * 5.5 + 11 * math.sin(q * 2.4) * min(1, d))
            head = math.degrees(math.atan2(-y, -x))
            out.append(m.moved(rotation(head, -a, 0), (x, y, z - 0.03 * d)))
    x, y = HOUSE
    base = _on(before(), x, y)
    d = base - _on(l, x, y)
    if not later:
        out.append(house().moved(rotation(35, -min(9.0, 1.1 * d), 2.0 * min(1, d / 5)), (x, y, base - min(d, 6.1))))
    for x, y, a in ((232, -118, 20), (246, -88, 20), (258, -58, 20)):
        d = _on(before(), x, y) - _on(l, x, y)
        if d < 5:
            out.append(greenhouse().moved(rotation(a, 0, min(25, 6 * d)), (x, y, _on(l, x, y) - 0.4 * d)))
    return out


@lru_cache(maxsize=1)
def far_things() -> Mesh:
    x, y = MINE
    return mine_yard().moved(np.eye(3), (x, y, float(before().fine.at(x, y)) - 0.3))


def shaded(m: Mesh, s: Sky, n: int = 2600) -> Shade:
    return Shade(m, np.asarray(s.sun, float), n)


__all__ = ["Camera", "Flow", "Mesh", "Sky", "Swirl", "puff", "rotation"]

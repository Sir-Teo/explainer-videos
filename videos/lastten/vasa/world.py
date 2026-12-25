"""Stockholm in August 1628, for ``explainer.lastten.render3d``: the harbour, the castle Tre Kronor, the town, the cliffs, the islands,
the people on the shores, the shipyard the year before, and the harbour's floor.

Metres; x is east, y north, z up, the water at z = 0; the origin is where Vasa lay below the castle.  Headings are degrees counter-clockwise
from +x, as in ``render3d.rotation``.  The places are the modern ones, simplified; outlines, houses, ships and people are placed to give the
town of the time, not surveyed, and the castle's shape is put together from what is written about it (see GUESSED).

    sky(17.0), route(s), things(), ordered(cam, t), crowd("quay", t), bed(cam, w, h, t, meshes), yard(t), yard_view(w, h, t)

``python -m videos.lastten.vasa.world [names]`` writes ``renders/vasa_world.jpg``, a sheet of test pictures."""

from __future__ import annotations

import math
from functools import lru_cache

import numpy as np
from numba import njit, prange

from explainer.lastten.brush import _hash, fbm, smooth
from explainer.lastten.paint_town import PITCH, wall_code
from explainer.lastten.render3d import Camera, Mesh, Shade, Sky, _raster, puff, rotation, surface
from explainer.lastten.sea import Water, scene

LAT, LON = 59.3262, 18.0762         # the origin
DATE = 20                           # August 1628 as we count; 10 August in the old calendar
BECKHOLMEN, KASTELLHOLMEN, LUSTHOLMEN, BLASIEHOLMEN = (1397.0, -590.0), (784.0, -400.0), (415.0, -50.0), (170.0, 400.0)
WRECK = (1340.0, -812.0)            # about 120 m south of Beckholmen's shore, in 32 m
CASTLE = (-165.0, 70.0)
GUESSED = ("the castle's heights and the number of its gables", "the heights of the church towers", "where single houses, ships, cranes and trees stand",
           "the clothes' colours", "where on Blasieholmen the slip lay", "how much cloud there was")


# ------------------------------------------------------------------------------------------------------- the light and the way
def sun(hour: float, lat: float = LAT) -> np.ndarray:
    """Where the sun stands on the day at a local solar time, as a unit vector (x east, y north, z up)."""
    n = 212 + DATE
    dec = math.radians(23.45) * math.sin(math.radians(360 * (284 + n) / 365))
    a, p = math.radians(15 * (hour - 12)), math.radians(lat)
    return np.array([-math.cos(dec) * math.sin(a), math.sin(dec) * math.cos(p) - math.cos(dec) * math.cos(a) * math.sin(p),
                     math.sin(dec) * math.sin(p) + math.cos(dec) * math.cos(a) * math.cos(p)])


@lru_cache(maxsize=16)
def sky(hour: float = 17.0) -> Sky:
    """A fair afternoon with broken light cloud; after 18.5 it turns to evening (the sun sets about 19.4)."""
    s = sun(hour)
    low = 1 - min(1.0, max(0.0, (s[2] - 0.10) / 0.45))                                 # 0 at noon, 1 towards evening
    mix = lambda a, b: tuple(x + (y - x) * low for x, y in zip(a, b))
    red = float(1 - ease(0.05, 0.26, s[2]))                                           # and 1 at sunset
    more = lambda a, b: tuple((x + (y - x) * red) * (1.10 - 0.10 * red) for x, y in zip(a, b))
    return Sky(sun=tuple(s), zenith=more(mix((0.24, 0.45, 0.80), (0.26, 0.45, 0.78)), (0.16, 0.25, 0.46)), horizon=more(mix((0.98, 1.08, 1.16), (1.16, 1.12, 1.04)), (1.05, 0.68, 0.44)),
               haze=more(mix((0.92, 1.01, 1.09), (1.12, 1.09, 1.03)), (0.66, 0.52, 0.46)), glow=more(mix((1.25, 1.18, 1.05), (1.35, 1.14, 0.82)), (1.25, 0.72, 0.36)),
               light=more(mix((1.30, 1.23, 1.10), (1.45, 1.20, 0.88)), (1.10, 0.62, 0.36)) if s[2] > 0 else (0, 0, 0),
               shade=more(mix((0.84, 0.91, 1.02), (0.92, 0.96, 1.03)), (0.40, 0.43, 0.56)), see=11000, high=0.62, high_z=5200.0)


@lru_cache(maxsize=1)
def winter_sky() -> Sky:
    """A pale day in February, for the shipyard in snow: a low sun behind thin cloud."""
    return Sky(sun=tuple(np.array([-0.45, -0.80, 0.33]) / np.linalg.norm([-0.45, -0.80, 0.33])), zenith=(0.46, 0.55, 0.68), horizon=(1.02, 1.02, 1.00), haze=(0.98, 0.99, 1.00), glow=(1.12, 1.07, 1.00),
               light=(0.66, 0.62, 0.56), shade=(0.74, 0.80, 0.92), see=4500, high=0.8, high_z=5200.0)


_WAY = np.array([(0, 0), (12, -60), (36, -180), (50, -330), (50, -470), (64, -580), (150, -664), (330, -704), (680, -752), (1000, -789), WRECK], float)


@lru_cache(maxsize=1)
def _way():
    from scipy.interpolate import CubicSpline
    k = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_WAY, axis=0), axis=1))]
    c = CubicSpline(k, _WAY)
    u = np.linspace(0, k[-1], 2000)
    q = c(u)
    return u, np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))], c


def route(s: float) -> tuple:
    """(x, y, heading) at the share ``s`` of the way: 0 at the mooring, SET_SAIL where the sails were set below the cliffs, 1 where she sank."""
    u, d, c = _way()
    p = np.interp(np.clip(s, 0, 1) * d[-1], d, u)
    x, y = c(p)
    a, b = c(p, 1)
    return float(x), float(y), math.degrees(math.atan2(b, a))


ROUTE = route
WAY_LONG = 1910.0                   # metres in all: warped along the quays to SET_SAIL, then about 1,300 m under sail
SET_SAIL = 0.32


# ------------------------------------------------------------------------------------------------------------------ building
@njit(cache=True)
def _fb(x, y, seed, octaves):
    out = np.empty(x.size)
    for k in range(x.size):
        out[k] = fbm(x[k], y[k], seed, octaves)
    return out


def noise(x, y, seed=0, octaves=3.0):
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float))
    return _fb(x.ravel(), y.ravel(), seed, float(octaves)).reshape(x.shape)


def ease(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


_NUM = {"plain": 0, "rock": 40, "ground": 41, "wall": 42, "logs": 43, "brick": 44, "tiles": 45, "copper": 46, "shingles": 47, "quay": 48, "planks": 49,
        "leaves": 50, "cloth": 51, "strakes": 52, "spar": 53, "gable": 54, "log gable": 55, "brick gable": 56, "snow": 57}


class Kit:
    """Collects flat pieces and whole meshes, and joins them."""

    def __init__(self):
        self.q, self.ms = [], []

    def quad(self, p, color, own=None, paint="plain", shine=0.02):
        self.q.append((p, own if own is not None else ((0, 0, 0),) * 4, color, _NUM[paint], shine))

    def add(self, *ms):
        self.ms += ms
        return self

    def mesh(self) -> Mesh:
        ms = list(self.ms)
        if self.q:
            p, o = np.array([q[0] for q in self.q], float), np.array([q[1] for q in self.q], float)
            k = len(p)
            n = np.cross(p[:, 2] - p[:, 0], p[:, 3] - p[:, 1])
            n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
            i = 4 * np.arange(k)[:, None]
            ms.append(Mesh(p.reshape(-1, 3), np.concatenate([i + [0, 1, 2], i + [0, 2, 3]]), np.repeat(n, 4, 0), np.repeat([q[2] for q in self.q], 4, 0).astype(float),
                           np.repeat([float(q[4]) for q in self.q], 4), o.reshape(-1, 3), np.repeat([q[3] for q in self.q], 4).astype(np.int64)))
        out = Mesh.join(*ms)
        a = out.f                                                                     # nothing without an area
        area = np.linalg.norm(np.cross(out.v[a[:, 1]] - out.v[a[:, 0]], out.v[a[:, 2]] - out.v[a[:, 0]]), axis=1)
        out.f = a[area > 1e-7]
        return out


def beam(a, b, r, color, r2=None, k=6, paint="spar", shine=0.02, seed=0.0) -> Mesh:
    """A round of timber (or a limb, or a rope) from ``a`` to ``b``."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    ln = np.linalg.norm(d)
    f = d / max(ln, 1e-9)
    s = np.cross(f, [0, 0, 1.0]) if abs(f[2]) < 0.95 else np.cross(f, [1.0, 0, 0])
    s /= np.linalg.norm(s)
    u = np.cross(s, f)
    th = np.linspace(0, 2 * np.pi, k + 1)[:-1]
    ring = np.cos(th)[:, None] * s + np.sin(th)[:, None] * u
    r2 = r if r2 is None else r2
    v = np.concatenate([a + r * ring, b + r2 * ring, [b]])
    i = np.arange(k)
    j = (i + 1) % k
    fs = np.concatenate([np.stack([i, j, j + k], 1), np.stack([i, j + k, i + k], 1), np.stack([i + k, j + k, np.full(k, 2 * k)], 1)])
    own = np.concatenate([np.stack([np.zeros(k), np.full(k, seed), r * th], 1), np.stack([np.full(k, ln), np.full(k, seed), r * th], 1), [[ln, seed, 0]]])
    return Mesh(v, fs, np.concatenate([ring, ring, [f]]), np.tile(np.asarray(color, float), (2 * k + 1, 1)), np.full(2 * k + 1, shine), own, np.full(2 * k + 1, _NUM[paint]))


def block(size, at, color, paint="planks", turn=0.0, seed=0) -> Mesh:
    """A box of timber or stone, painted along its longest side; ``at`` is the middle of its foot."""
    x, y, z = np.asarray(size, float) / 2
    k = Kit()
    for ax, sg in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1)):
        a, b = [q for q in range(3) if q != ax]
        h = (x, y, z)
        p = []
        for ua, ub in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            v = [0.0] * 3
            v[ax], v[a], v[b] = sg * h[ax], ua * h[a], ub * h[b]
            p.append((v[0], v[1], v[2] + z))
        own = [(q[a], q[b] + 0.4 * ax, seed) if paint in ("planks",) else (q[a], seed, q[2] if ax < 2 else q[b]) for q in p]
        k.quad(p, color, own, paint)
    return k.mesh().moved(rotation(turn), at)


def turned(rows, color, k=12, paint="plain", seed=0, shine=0.02, squash=1.0, own=None) -> Mesh:
    """A round body from (radius, height) rows."""
    th = np.linspace(0, 2 * np.pi, k + 1)
    p = np.array([np.stack([r * np.cos(th), squash * r * np.sin(th), np.full(k + 1, z)], 1) for r, z in rows])
    m = surface(p, color, shine)
    if paint != "plain":
        w = max(r for r, _ in rows)
        up = np.r_[0, np.cumsum(np.hypot(*np.diff(np.array(rows), axis=0).T))]
        m.o = np.stack([np.tile((th - np.pi) * w, len(rows)), np.full(len(m.v), float(seed)), np.repeat(up if own is None else own, k + 1)], 1)
        m.m[:] = _NUM[paint]
    return m


# ------------------------------------------------------------------------------------------------------------------- houses
PLASTER = [(0.56, 0.515, 0.435), (0.54, 0.455, 0.335), (0.49, 0.39, 0.295), (0.60, 0.57, 0.50), (0.44, 0.32, 0.25), (0.51, 0.445, 0.36), (0.45, 0.415, 0.36)]
TILE, COPPER, SHINGLE, LOGS, BRICK = (0.300, 0.170, 0.125), (0.235, 0.285, 0.245), (0.235, 0.22, 0.197), (0.235, 0.198, 0.158), (0.29, 0.170, 0.130)
STONE, OAK, PINE, TAR = (0.47, 0.44, 0.40), (0.34, 0.265, 0.19), (0.60, 0.46, 0.29), (0.085, 0.07, 0.06)


def house(long, wide, high, seed=0, wall="wall", color=(0.7, 0.64, 0.53), roof="tiles", gable="plain", chimneys=1, dormers=0, bay=2.7, below=2.0, both=True) -> Mesh:
    """A house with its ridge along x and its middle at the origin; its floor at z = 0, its walls going ``below`` it.
    ``gable``: plain, stepped, curved, or hip; ``both``: also on the end at -x."""
    k = Kit()
    rng = np.random.default_rng(1000 + seed)
    L, W, rise = long / 2, wide / 2, PITCH * wide / 2
    rc = {"tiles": TILE, "copper": COPPER, "shingles": SHINGLE}[roof]
    rc = tuple(np.array(rc) * rng.uniform(0.80, 1.20) * (1 + rng.uniform(-1, 1) * np.array([0.10, 0.0, -0.10])))
    n = max(1, math.ceil(long / 70))                                                  # long fronts in pieces
    for sg in (-1, 1):
        for q in range(n):
            a, b = -L + long * q / n, -L + long * (q + 1) / n
            code, h = wall_code(b - a, max(1, round((b - a) / bay)), high, seed + 3 * q + (sg > 0)), (b - a) / 2
            pts = [(a, -below), (b, -below), (b, high), (a, high)]
            k.quad([(x, sg * W, z) for x, z in pts], color, [(x - (a + b) / 2, code, z) for x, z in pts], wall)
    gp = {"wall": "gable", "logs": "log gable", "brick": "brick gable"}[wall]
    code = wall_code(wide, max(1, round(wide / bay)), high, seed + 7)
    over = 0.35
    for sg in ((1, -1) if both else (1,)):
        pts = [(-W, -below), (W, -below), (W, high), (-W, high)]
        k.quad([(sg * L, y, z) for y, z in pts], color, [(y, code, z) for y, z in pts], gp)
        if gable == "hip":
            continue
        if gable == "plain":
            prof = [(W, high), (0.0, high + rise)]
        elif gable == "stepped":
            m = max(4, round(rise / 1.3))
            prof = []
            for q in range(m):
                w = W * (1 - q / m) + 0.12
                prof += [(w, high + rise * (q - (0.35 if q else 0)) / m + (0.0 if q == 0 else 0.55)), (w, high + rise * (q + 0.65) / m + 0.55)]
            prof += [(W / m * 0.55, prof[-1][1]), (W / m * 0.55, prof[-1][1] + 1.0)]
        else:                                                                         # curved, after the Dutch fashion
            prof = [(W + 0.1, high), (W + 0.1, high + 0.9)]
            for a in np.linspace(0, np.pi / 2, 5):
                prof.append((W * (1.0 - 0.36 * np.sin(a)), high + 0.9 + rise * 0.40 * (1 - np.cos(a))))
            prof.append((W * 0.60, high + 0.95 + rise * 0.40))
            for a in np.linspace(0, np.pi / 2, 5):
                prof.append((W * 0.60 * (1 - 0.55 * np.sin(a)), high + 1.0 + rise * (0.40 + 0.40 * (1 - np.cos(a)))))
            prof += [(W * 0.30, high + 1.0 + rise * 0.82), (W * 0.24, high + 1.0 + rise * 0.95), (0.0, high + 1.2 + rise * 1.05)]
        x0, x1 = sg * L, sg * (L - (0.0 if gable == "plain" else 0.55))
        if gable != "plain":
            x0 += sg * 0.06
        for (w0, z0), (w1, z1) in zip(prof, prof[1:]):
            if z1 > z0:
                for x in {x0, x1}:
                    pts = [(-w0, z0), (w0, z0), (w1, z1), (-w1, z1)]
                    k.quad([(x, y, z) for y, z in pts], color, [(y, code, z) for y, z in pts], gp)
            if gable != "plain":
                for sy in (-1, 1):
                    k.quad([(x0, sy * w0, z0), (x1, sy * w0, z0), (x1, sy * w1, z1), (x0, sy * w1, z1)], tuple(0.85 * np.array(color)))
    ov = over if gable == "plain" else -0.06
    slope = math.hypot(W + over, PITCH * (W + over))
    ridge = high + rise
    cut = 0.0 if gable != "hip" else W
    m = n if gable == "hip" or long < 9 else max(n, min(4, round(long / 6)))              # old roofs sag between their gables
    dip = rng.uniform(0.02, 0.09, m + 1) * min(1.6, long / 12) if m > n or m > 1 else np.zeros(m + 1)
    dip[[0, -1]] = 0.0
    low = 0.5 * rng.uniform(0, 1, (2, m + 1)) * dip
    for sg in (-1, 1):
        e = high - PITCH * over
        for q in range(m):
            a, b = -L - ov + (2 * L + 2 * ov) * q / m, -L - ov + (2 * L + 2 * ov) * (q + 1) / m
            ra, rb = (a + cut if q == 0 else a), (b - cut if q == m - 1 else b)
            ea, eb = e - low[max(0, sg)][q], e - low[max(0, sg)][q + 1]
            k.quad([(a, sg * (W + over), ea), (b, sg * (W + over), eb), (rb, 0, ridge - dip[q + 1]), (ra, 0, ridge - dip[q])], rc, [(a, seed % 97, 0), (b, seed % 97, 0), (rb, seed % 97, slope), (ra, seed % 97, slope)], roof)
            k.quad([(a, sg * (W + over), ea), (b, sg * (W + over), eb), (b, sg * (W + over - 0.03), eb - 0.13), (a, sg * (W + over - 0.03), ea - 0.13)], (0.10, 0.082, 0.066))      # the edge of the eaves
            if gable != "hip":                                                              # ridge tiles
                k.quad([(ra, sg * 0.17, ridge - dip[q] - 0.09), (rb, sg * 0.17, ridge - dip[q + 1] - 0.09), (rb, 0, ridge - dip[q + 1] + 0.10), (ra, 0, ridge - dip[q] + 0.10)], tuple(0.84 * np.array(rc)))
        if gable == "plain":                                                              # boards along the gable's edges
            for x in (-L - ov, L + ov):
                k.quad([(x, sg * (W + over), e), (x, 0, ridge), (x, 0, ridge - 0.24), (x, sg * (W + over), e - 0.24)], (0.17, 0.135, 0.10) if seed % 2 else (0.30, 0.27, 0.23))
        if gable == "hip":
            x = sg * (L + ov)
            k.quad([(x, -W - over, e), (x, W + over, e), (x - sg * cut, 0, ridge), (x - sg * cut, 0, ridge)], rc,
                   [(-W, seed % 97, 0), (W, seed % 97, 0), (0, seed % 97, slope), (0, seed % 97, slope)], roof)
    for q in range(chimneys):
        x, w = (q + 0.5 + rng.uniform(-0.2, 0.2)) / chimneys * long * 0.8 - 0.4 * long, rng.uniform(0.7, 1.05)
        y = rng.choice((-1, 1)) * rng.uniform(0.2, 0.7)
        z = ridge - PITCH * abs(y)
        for a, b, c, d in ((-w, -w, w, -w), (w, -w, w, w), (w, w, -w, w), (-w, w, -w, -w)):
            pts = [(x + a / 2, y + b / 2, z - 1.2), (x + c / 2, y + d / 2, z - 1.2), (x + c / 2, y + d / 2, z + 1.5), (x + a / 2, y + b / 2, z + 1.5)]
            k.quad(pts, BRICK if seed % 3 else (0.42, 0.385, 0.33), [(0, 0, 0), (w, 0, 0), (w, 0, 2.7), (0, 0, 2.7)], "brick")
            k.quad([(x + a * 0.62, y + b * 0.62, z + 1.22), (x + c * 0.62, y + d * 0.62, z + 1.22), (x + c * 0.62, y + d * 0.62, z + 1.42), (x + a * 0.62, y + b * 0.62, z + 1.42)], (0.20, 0.13, 0.105) if seed % 3 else (0.34, 0.31, 0.27))
        k.quad([(x - w / 2, y - w / 2, z + 1.5), (x + w / 2, y - w / 2, z + 1.5), (x + w / 2, y + w / 2, z + 1.5), (x - w / 2, y + w / 2, z + 1.5)], (0.05, 0.045, 0.04))
    for q in range(dormers):
        x = -L + long * (q + 0.5) / dormers
        for sg in (-1, 1):
            z, h, w, y0 = high + 0.10 * rise, 1.5, 0.75, W * 0.9
            y1, y2 = W - (z + h - high) / PITCH, W - (z + h + w - high) / PITCH
            c = wall_code(2 * w, 0, 90, seed)
            k.quad([(x - w, sg * y0, z), (x + w, sg * y0, z), (x + w, sg * y0, z + h), (x - w, sg * y0, z + h)], color, [(-w, c, 5), (w, c, 5), (w, c, 6), (-w, c, 6)], wall)
            k.quad([(x - w * 0.55, sg * (y0 + 0.02), z + 0.35), (x + w * 0.55, sg * (y0 + 0.02), z + 0.35), (x + w * 0.55, sg * (y0 + 0.02), z + 1.25), (x - w * 0.55, sg * (y0 + 0.02), z + 1.25)], (0.05, 0.06, 0.075), None, "plain", 0.2)
            k.quad([(x - w, sg * y0, z + h), (x + w, sg * y0, z + h), (x, sg * y0, z + h + w), (x, sg * y0, z + h + w)], color)
            for s2 in (-1, 1):
                k.quad([(x + s2 * w, sg * y0, z), (x + s2 * w, sg * y0, z + h), (x + s2 * w, sg * y1, z + h), (x + s2 * w, sg * y1, z + h)], tuple(0.8 * np.array(color)))
                k.quad([(x + s2 * (w + 0.15), sg * (y0 + 0.15), z + h - 0.12), (x, sg * (y0 + 0.15), z + h + w), (x, sg * y2, z + h + w), (x + s2 * (w + 0.15), sg * y1, z + h - 0.12)], rc,
                       [(0, 1, 0), (0, 1, 1.1), (2, 1, 1.1), (2, 1, 0)], roof)
    return k.mesh()


def tower(r, high, rows, seed=0, color=(0.7, 0.66, 0.58), bays=8, k=20, wall="wall", cap="copper", below=3.0) -> Mesh:
    """A round tower and its cap, given as (radius, height above the wall) rows."""
    code = wall_code(min(99.0, 2 * np.pi * r), bays, min(high, 60), seed)
    body = turned([(r * 1.05, -below), (r * 1.02, high * 0.3), (r, high)], color, k, wall, code, own=[-below, high * 0.3, high])
    roof = turned([(a, high + b) for a, b in rows], COPPER if cap == "copper" else TILE, k, cap, seed + 1, 0.05)
    return Mesh.join(body, roof)


def _square(half, foot, high, spire, seed, color, wall="brick", corner=True, cap=COPPER) -> Mesh:
    """A square church tower with a steep spire on it."""
    k = Kit()
    code = wall_code(2 * half, 2, min(high, 95), seed)
    for a, b in ((0, 1), (0, -1), (1, 1), (1, -1)):
        pts = [(-half, foot), (half, foot), (half, high), (-half, high)]
        k.quad([((b * half, y, z) if a == 0 else (y, b * half, z)) for y, z in pts], color, [(y, code, z) for y, z in pts], wall)
    h2 = half * 1.06
    ring = [(np.cos(t), np.sin(t)) for t in np.linspace(0, 2 * np.pi, 9)[:-1] + np.pi / 8]
    rows = [(h2 * 1.08, high), (h2 * 0.55, high + spire * 0.22), (h2 * 0.30, high + spire * 0.52), (0.06, high + spire)]
    for (r0, z0), (r1, z1) in zip(rows, rows[1:]):
        for q in range(8):
            (a, b), (c, d) = ring[q], ring[(q + 1) % 8]
            k.quad([(r0 * a, r0 * b, z0), (r0 * c, r0 * d, z0), (r1 * c, r1 * d, z1), (r1 * a, r1 * b, z1)], cap, [(0, seed, z0), (0.76 * r0, seed, z0), (0.76 * r1, seed, z1), (0, seed, z1)], "copper")
    k.quad([(-half, -half, high), (half, -half, high), (half, half, high), (-half, half, high)], cap)
    if corner:
        for a in (-1, 1):
            for b in (-1, 1):
                k.add(turned([(0.75, 0), (0.75, 1.5), (0.02, 6.0)], cap, 6, "copper", seed).moved(None, (a * (half - 0.6), b * (half - 0.6), high)))
    k.add(beam((0, 0, high + spire - 0.5), (0, 0, high + spire + 2.6), 0.10, (0.72, 0.55, 0.20), shine=0.5), turned([(0.02, 0), (0.42, 0.4), (0.02, 0.8)], (0.85, 0.62, 0.20), 8, shine=0.6).moved(None, (0, 0, high + spire + 0.2)))
    return k.mesh()


def _crown(r=0.9) -> Mesh:
    """One of the three gilded crowns."""
    g = (0.95, 0.68, 0.22)
    m = [turned([(r * 0.8, 0), (r * 0.8, 0.28 * r), (r, 0.45 * r)], g, 10, shine=0.7)]
    for t in np.linspace(0, 2 * np.pi, 7)[:-1]:
        p = np.array([np.cos(t), np.sin(t), 0])
        m.append(beam(r * p + [0, 0, 0.4 * r], 1.18 * r * p + [0, 0, 1.15 * r], 0.20 * r, g, 0.03, 4, "plain", 0.7))
    return Mesh.join(*m)


def castle() -> Mesh:
    """Tre Kronor with the keep's middle at (0, 0): long ranges round two courts, curved and stepped gables, round corner towers, the keep with its
    copper hood, lantern and spire carrying three crowns.  Its floor is z = 0."""
    k = Kit()
    W1, W2, W3 = (0.60, 0.565, 0.49), (0.56, 0.505, 0.415), (0.52, 0.45, 0.36)

    def range_(long, wide, high, at, turn, seed, color=W1, gable="curved", roof="copper", dormers=0, chimneys=3, below=8.0):
        k.add(house(long, wide, high, seed, "wall", color, roof, gable, chimneys, dormers, 3.7, below).moved(rotation(turn), at))
    for y, ln, h, c, q in ((-39, 46, 14.6, W1, 0), (4, 41, 17.9, (0.57, 0.53, 0.45), 1), (45, 42, 13.4, (0.54, 0.475, 0.385), 2)):      # the front to the water, of three ages
        range_(ln, 15, h, (84 - 0.7 * q, y, 0), 90, 5090 + 100 * q, c, dormers=(3, 4, 3)[q], chimneys=2)
    for y, w, h in ((-45, 12.5, 15.2), (-24, 10.5, 15.2), (5, 15, 18.6), (47, 12, 15.0)):       # its tall gables, looking east
        range_(9, w, h, (88, y, 0), 0, 590 + int(w * h) % 3, W1, "curved" if w > 14 else "stepped", chimneys=0)
    range_(118, 14, 15.0, (24, 61, 0), 0, 5290, W2, "stepped", dormers=8, chimneys=4)
    range_(120, 14, 14.0, (22, -57, 0), 0, 5390, W2, "stepped", "tiles", 8, 4)
    range_(104, 13, 13.0, (-30, 3, 0), 90, 5490, W3, "stepped", "tiles", 6, 3)                 # between the courts
    range_(100, 12, 9.0, (-108, 2, 0), 90, 5590, W3, "stepped", "tiles", 5, 3)                 # round the outer court
    range_(70, 12, 9.5, (-70, 58, 0), 0, 5690, W3, "stepped", "tiles", 4, 2)
    range_(70, 12, 9.0, (-70, -54, 0), 0, 5790, W3, "stepped", "shingles", 4, 2)
    range_(40, 13, 18.0, (52, 40, 0), 0, 5890, W1, "curved", "copper", 0, 0)                  # the church of John III and its ridge turret
    k.add(_square(1.7, 22.5, 30, 13, 9, W1, "wall", False).moved(None, (52, 40, 0)))
    onion = [(6.9, 0), (7.1, 0.5), (6.6, 2.2), (5.0, 4.2), (3.0, 5.6), (2.2, 6.4), (2.2, 9.0), (2.7, 9.4), (2.2, 10.8), (1.0, 12.2), (0.35, 13.2), (0.10, 18.5)]
    for q, (x, y) in enumerate(((92, 66), (92, -62))):
        k.add(tower(6.3 - 0.5 * q, 17.5 + 4.0 * q, onion, 590 + q, W1, 6, 24, below=8).moved(None, (x, y, 0)))
    k.add(tower(4.6, 15.0, [(5.0, 0), (5.1, 0.4), (3.2, 5), (0.1, 13)], 597, W3, 5, 16, below=8).moved(None, (-112, 58, 0)), tower(4.6, 14.0, [(5.0, 0), (5.1, 0.4), (3.2, 5), (0.1, 13)], 598, W3, 5, 16, below=8).moved(None, (-112, -54, 0)))
    kr, kh = 8.6, 44.0                                                               # the keep
    code = wall_code(2 * np.pi * kr, 7, 60, 691)
    k.add(turned([(kr * 1.08, -8), (kr * 1.03, 12), (kr, 30), (kr, kh - 5)], W1, 32, "wall", code, own=[-8, 12, 30, kh - 5]))
    k.add(turned([(kr, kh - 5), (kr + 1.1, kh - 3.6), (kr + 1.1, kh)], W1, 32, "wall", wall_code(61, 0, 70, 695), own=[43.2, 45.1, 48.8]))
    for t in np.linspace(0, 2 * np.pi, 17)[:-1]:                                        # openings of the gallery
        a, o = np.array([-math.sin(t), math.cos(t), 0]), np.array([math.cos(t), math.sin(t), 0]) * (kr + 1.13)
        for w, z0, z1, x_, col in ((0.62, kh - 2.75, kh - 0.75, 0.0, (0.34, 0.32, 0.28)), (0.46, kh - 2.60, kh - 0.90, 0.03, (0.030, 0.030, 0.032))):
            k.quad([tuple(o * (1 + x_ / 9) + a * u + [0, 0, z]) for u, z in ((-w, z0), (w, z0), (w, z1), (-w, z1))], col)
    for t in np.linspace(0, 2 * np.pi, 25)[:-1]:                                        # the stones that carry the gallery
        k.add(block((1.0, 0.45, 1.4), (0, 0, 0), STONE, "plain").moved(rotation(math.degrees(t)), ((kr + 0.45) * math.cos(t), (kr + 0.45) * math.sin(t), kh - 5.0)))
    k.add(turned([(kr + 1.7, kh), (kr + 1.7, kh + 0.35), (kr + 0.9, kh + 2.0), (kr - 1.2, kh + 4.4), (kr - 4.0, kh + 6.4), (kr - 5.0, kh + 7.8), (kr - 5.1, kh + 8.8)], COPPER, 32, "copper", 3, 0.06))
    z = kh + 8.8
    k.add(turned([(3.5, 0), (3.5, 0.9), (3.1, 0.95), (3.1, 5.6)], W1, 16, "wall", wall_code(20, 8, 60, 691), own=[0.1, 0.7, 0.8, 5.4]).moved(None, (0, 0, z)))
    k.add(turned([(3.9, 0), (3.9, 0.3), (3.4, 1.6), (2.0, 3.0), (1.0, 3.9), (0.9, 5.0), (1.25, 5.6), (0.9, 6.2), (0.42, 7.2), (0.28, 12), (0.12, 20)], COPPER, 16, "copper", 5, 0.06).moved(None, (0, 0, z + 5.6)))
    for y, ln, h in ((-39, 46, 14.6), (4, 41, 17.9), (45, 42, 13.4)):                     # courses of stone along the front, and its cornice
        for z_, o in ((5.9, 0.10), (h - 0.32, 0.22)):
            k.add(block((ln, 0.5, 0.26), (91.35 + o, y, z_), STONE, "plain", 90))
    for h, r in ((9.0, 1.15), (14.0, 1.0), (19.4, 0.95)):
        k.add(_crown(r).moved(None, (0, 0, z + 5.6 + h)))
    return k.mesh()


# ------------------------------------------------------------------------------------------------------------- trees and forest
GREEN = {"oak": (0.165, 0.198, 0.080), "birch": (0.210, 0.240, 0.104), "pine": (0.118, 0.148, 0.080), "spruce": (0.080, 0.108, 0.062), "bush": (0.155, 0.176, 0.082)}


@lru_cache(maxsize=96)
def _tree(kind: str, variant: int, fine: int = 2) -> Mesh:
    """A tree one metre high: a stem, limbs, and at their ends clusters of leaves, each a small triangle.  Kinds: oak (a broad crown), birch,
    pine (a high crown on a red stem), spruce, bush.  ``fine``: 2 for near, 1, or 0 for far away."""
    rng = np.random.default_rng(hash_(kind) + 31 * variant)
    c0 = np.array(GREEN[kind]) * rng.uniform(0.88, 1.14)
    n = {"oak": (12, 18, 30), "birch": (10, 14, 22), "pine": (8, 10, 15), "spruce": (9, 13, 20), "bush": (4, 6, 9)}[kind][fine]
    q = np.arange(n) + 0.5
    ang = q * 2.39996 + rng.uniform(0, 6) + rng.normal(0, 0.25, n)
    if kind in ("oak", "bush"):                                                        # clusters over an uneven dome
        up = np.clip(1 - 1.50 * q / n, -0.5, 1)
        r = np.sqrt(np.maximum(0, 1 - up ** 2)) * rng.uniform(0.72, 1.10, n)
        if kind == "oak":                                                              # an old one that has stood free: its boughs begin low, and it is as broad as it is high
            up = np.clip(1 - 1.80 * q / n, -0.8, 1)
            r = np.sqrt(np.maximum(0, 1 - 0.75 * np.abs(up) ** 2.6)) * np.where(q < n / 6, 0.45, 1) * np.where(q % 4 < 1, 0.35, 1) * rng.uniform(0.85, 1.12, n)
        lop = 1 + 0.22 * np.cos(ang - rng.uniform(0, 6))
        at = np.stack([0.33 * r * lop * np.cos(ang), 0.33 * r * lop * np.sin(ang), (0.62 if kind == "bush" else 0.56) + 0.30 * up * rng.uniform(0.85, 1.05, n)], 1)
        size, flat = rng.uniform(0.105, 0.155, n) * (1.25 if kind == "bush" and fine == 0 else (1.65, 1.40, 1.20)[fine] if kind == "oak" else 1.0), 0.80
        if kind == "bush":
            at, size = at * [1.5, 1.5, 1.0] - [0, 0, 0.36], size * 1.9
    elif kind == "birch":                                                              # a narrow, loose crown that hangs
        h = 0.24 + 0.68 * (q / n)
        r = 0.175 * np.sin(np.pi * np.clip((h - 0.06) / 1.00, 0, 1)) ** 0.8 * rng.uniform(0.45, 1.20, n)
        at = np.stack([r * np.cos(ang), r * np.sin(ang), h], 1)
        size, flat = rng.uniform(0.060, 0.095, n) * (1.95, 1.60, 1.35)[fine], 1.20
    elif kind == "pine":                                                               # cushions over the upper half of a bare stem
        h = 0.42 + 0.50 * (q / n) ** 0.8
        r = (0.20 - 0.30 * (h - 0.42)) * rng.uniform(0.5, 1.20, n)
        at = np.stack([r * np.cos(ang), r * np.sin(ang), h], 1)
        size, flat = rng.uniform(0.070, 0.115, n) * (1.75, 1.50, 1.30)[fine], 0.65
    else:                                                                              # tiers of boughs that droop
        h = 0.14 + 0.80 * q / n
        r = 0.150 * (1 - h) * rng.uniform(0.6, 1.0, n)
        at = np.stack([r * np.cos(ang), r * np.sin(ang), h], 1)
        size, flat = (0.105 * (1.10 - h) + 0.018) * rng.uniform(0.9, 1.15, n), 0.70
    mid = at.mean(0)
    wide = np.linalg.norm((at - mid) * [1, 1, 0.8], axis=1).max() + 1e-6
    ms = []
    m = (12, 34, 84)[fine]                                                              # leaves to a cluster
    leaf = {"oak": 0.036, "birch": 0.027, "pine": 0.028, "spruce": 0.025, "bush": 0.055}[kind] * (1.7, 1.05, 0.68)[fine]
    d = rng.normal(size=(n, m, 3))
    d /= np.linalg.norm(d, axis=2, keepdims=True)
    far = rng.uniform(0.35, 1.0, (n, m, 1)) ** 0.5 * (1 + 0.28 * (rng.random((n, m, 1)) > 0.86))
    p = at[:, None] + d * far * size[:, None, None] * [1, 1, flat]
    if kind == "spruce":
        p[..., 2] -= 0.55 * (np.hypot(p[..., 0], p[..., 1]) - 0.02)
    if kind == "birch":
        p[..., 2] -= 0.35 * np.maximum(0, np.linalg.norm(p[..., :2], axis=2) - 0.09)
    a, b = rng.normal(size=(2, n, m, 3))
    a, b = [w / np.linalg.norm(w, axis=2, keepdims=True) for w in (a, b)]
    s = leaf * rng.uniform(0.6, 1.25, (n, m, 1))
    v = np.stack([p - s * a, p + s * a * 0.8, p + s * 1.3 * b], 2).reshape(-1, 3)
    out = (p - mid) / wide
    nn = 0.70 * d + 0.95 * out + [0, 0, 0.30]
    nn /= np.linalg.norm(nn, axis=2, keepdims=True)
    lit = np.clip(0.50 + 0.46 * np.linalg.norm(out, axis=2) + 0.26 * d[..., 2] * far[..., 0] + 0.22 * out[..., 2], 0.25, 1.15) * rng.uniform(0.72, 1.28, (n, m))     # it is dark inside and underneath
    c = c0 * lit[..., None] * (1 + rng.normal(0, 0.05, (n, m, 1)) * [2.0, 0.5, 0])
    k = n * m
    ms.append(Mesh(v, np.arange(3 * k).reshape(k, 3), np.repeat(nn.reshape(-1, 3), 3, 0), np.repeat(c.reshape(-1, 3), 3, 0), np.zeros(3 * k)))
    th, ph = np.linspace(0, 2 * np.pi, 6), np.linspace(0.1, np.pi - 0.1, 4)
    ball = np.stack([np.sin(ph)[:, None] * np.cos(th), np.sin(ph)[:, None] * np.sin(th), np.repeat(np.cos(ph)[:, None], 6, 1)], 2)
    for (x, y, z), r in zip(at, size):                                                  # and one does not see through the middle of it
        ms.append(surface(np.array([x, y, z]) * [0.86, 0.86, 1] + ((0.50 if kind in ("oak", "bush") else 0.34) if fine == 2 else 0.66) * r * ball * [1, 1, flat] * rng.uniform(0.8, 1.2, (4, 1, 1)) - ([0, 0, 0.55 * math.hypot(x, y)] if kind == "spruce" else 0), c0 * (0.36 if fine == 2 else 0.55), 0.0))
    crown = Mesh.join(*ms)
    crown.s[:], crown.m[:] = 0.0, _NUM["leaves"]
    crown.o = crown.v * 11.0 + variant * 7.3
    if kind == "bush":
        return crown
    r0, bark, top = {"oak": (0.030, (0.125, 0.108, 0.090), .60), "birch": (0.012, (0.42, 0.41, 0.38), .90), "pine": (0.0155, (0.25, 0.145, 0.088), .90), "spruce": (0.013, (0.13, 0.10, 0.078), .8)}[kind]
    j = rng.normal(0, 0.012 if kind != "oak" else 0.03, (3, 2))
    knee = [np.array([0, 0, -0.04]), np.array([*j[0] * 0.5, top * 0.35]), np.array([*j[1], top * 0.7]), np.array([*j[2], top])]
    ks = 7 if fine == 2 else 5
    limbs = [tube(knee, [r0 * 1.35, r0 * 0.92, r0 * 0.7, r0 * 0.25], bark, ks)]
    if fine and kind in ("oak", "pine", "birch"):
        for i in rng.permutation(n)[:(7 if fine == 2 else 4)]:
            z = float(np.clip(at[i, 2] - (0.24 if kind == "oak" else 0.07), 0.2 * top, top * 0.95))
            f = z / top
            a = np.array([np.interp(f, (0, .35, .7, 1), [w[q_] for w in knee]) for q_ in (0, 1)] + [z])
            limbs.append(tube([a, 0.5 * (a + at[i]) + [0, 0, -0.02], at[i]], [r0 * 0.45, r0 * 0.30, 0.004], bark, 4))
    stem = Mesh.join(*limbs)
    stem.o, stem.m[:] = np.stack([stem.v[:, 2] * 10, np.full(len(stem.v), 0.3), np.arctan2(stem.v[:, 1], stem.v[:, 0])], 1), _NUM["spar"]
    if kind == "pine":                                                                 # grey below, red above
        stem.c = np.where(stem.v[:, 2:] < 0.35, np.array([0.13, 0.115, 0.10]), stem.c)
    return Mesh.join(crown, stem)


def hash_(s: str) -> int:
    return sum(ord(c) * (k + 1) for k, c in enumerate(s))


def tree(rng, at, high, kind="oak", fine=2) -> Mesh:
    m = _tree(kind, int(rng.integers(6)), int(fine)).moved(rotation(rng.uniform(0, 360), 0, float(rng.normal(0, 2.0))), at, high)
    m.o = m.o + rng.uniform(0, 60)
    m.c = m.c * rng.uniform(0.86, 1.16)
    return m


def boulder(rng, r) -> Mesh:
    """A block that has come down, about ``r`` metres across half; its foot is under the ground."""
    th, ph = np.linspace(0, 2 * np.pi, 8), np.linspace(0.05, np.pi - 0.3, 6)
    d = np.stack([np.sin(ph)[:, None] * np.cos(th), np.sin(ph)[:, None] * np.sin(th), np.repeat(np.cos(ph)[:, None], 8, 1)], 2)
    cut = rng.normal(size=(9, 3))
    cut /= np.linalg.norm(cut, axis=1, keepdims=True)
    reach = 1.0 / np.maximum((d @ cut.T / rng.uniform(0.62, 0.95, 9)).max(2), 0.8)         # a ball with flat faces cut on it
    reach[:, -1] = reach[:, 0]
    return surface(d * reach[..., None] * r * np.array([rng.uniform(0.9, 1.5), rng.uniform(0.7, 1.1), rng.uniform(0.6, 0.95)]), (0.0, rng.uniform(0.3, 0.8), -0.55), 0.02).moved(rotation(rng.uniform(0, 360)))


def grounded(m: Mesh) -> Mesh:
    """The same mesh as rock that knows where in the world it lies."""
    return Mesh(m.v, m.f, m.n, m.c, m.s, m.v.copy(), np.full(len(m.v), _NUM["rock"]))


def forest(line, deep, high, base, seed, step=9.0, rows=7) -> Mesh:
    """The canopy of a wood seen from afar, along ``line`` and ``deep`` metres wide; ``base(x, y)`` is the ground."""
    p = _curve(np.asarray(line, float), step)
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    nn = np.stack([-t[:, 1], t[:, 0]], 1)
    rng = np.random.default_rng(seed)
    v = np.linspace(0, 1, rows)
    q = p[:, None] + nn[:, None] * (deep * v)[None, :, None]
    q = q + rng.uniform(-0.35, 0.35, q.shape) * step * np.array([1.0, 0.6])
    z = base(q[..., 0], q[..., 1])
    lump = rng.uniform(0.62, 1.12, z.shape) * high
    lump[:, 0] = -1.0
    top = np.dstack([q, z + lump])
    m = surface(top, (0.078, 0.098, 0.050), 0.0)
    m.o, m.m[:] = m.v * [0.45, 0.45, 0.45], _NUM["leaves"]
    m.c = m.c * rng.uniform(0.75, 1.3, (len(m.c), 1)) * [1, 1, 0.9]
    return m


# --------------------------------------------------------------------------------------------------------------------- land
def _curve(p, step, closed=False):
    """A smooth line through the points, a point every ``step`` metres."""
    from scipy.interpolate import PchipInterpolator, CubicSpline
    p = np.asarray(p, float)
    if closed:
        p = np.vstack([p, p[:1]])
    k = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    c = CubicSpline(k, p, bc_type="periodic") if closed else PchipInterpolator(k, p)
    return c(np.linspace(0, k[-1], max(4, int(round(k[-1] / step)) + 1)))


class Land:
    """A piece of country: a shore line and, for each of its points, a point inland; between them the ground, finest near the water.
    ``high(d, x, y)``: the height ``d`` metres from the shore.  ``carve(grid, inland, d)`` may push the ground about once it is made."""

    def __init__(self, shore, back, high, step=3.0, coarse=None, near=(), rows=10, closed=False, jag=3.0, seed=1, grass=None, bare=None, carve=None):
        p = _curve(shore, step, closed)
        b = np.broadcast_to(np.asarray(back, float), p.shape).copy() if np.ndim(back) == 1 else _curve(back, 1.0)
        if len(b) != len(p):
            i = np.linspace(0, len(b) - 1, len(p))
            b = np.stack([np.interp(i, np.arange(len(b)), b[:, q]) for q in (0, 1)], 1)
        if coarse:                                                                    # (from x, to x, n): outside them only every nth point
            keep = (p[:, 0] > coarse[0]) & (p[:, 0] < coarse[1]) | (np.arange(len(p)) % coarse[2] == 0)
            p, b = p[keep], b[keep]
        u = b - p
        far = np.linalg.norm(u, axis=1)
        u /= far[:, None]
        j = 0.9 * (noise(p[:, 0] / 58, p[:, 1] / 58, seed + 7, 2.0) - 0.5) * (jag > 5) + 0.5 * (noise(p[:, 0] / 19, p[:, 1] / 19, seed, 2.0) - 0.5) + 0.25 * (noise(p[:, 0] / 6, p[:, 1] / 6, seed + 1, 2.0) - 0.5)
        if closed:
            w = np.minimum(np.arange(len(p)), len(p) - 1 - np.arange(len(p))) / 14
            j *= np.clip(w, 0, 1)
        p = p + u * (jag * j)[:, None]
        near = np.asarray(near if len(near) else (-5, -2, -0.8, 0, 0.7, 1.5, 2.5, 4, 6, 9, 13, 18, 25), float)
        g = np.linspace(0, 1, rows + 1)[1:] ** 1.35
        d = np.hstack([np.tile(near, (len(p), 1)), near[-1] + (far[:, None] - near[-1]) * g[None]])
        xy = p[:, None] + u[:, None] * d[..., None]
        z = high(d, xy[..., 0], xy[..., 1])
        self.grid = np.dstack([xy, z])
        shape = self.grid if carve is None else carve(self.grid, u, d)                 # what is seen; ``at`` keeps to the ground before it was carved
        m = surface(shape, (0, 0, 0), 0.02)
        m.n *= np.where((m.n * np.concatenate([-0.35 * np.repeat(u, d.shape[1], 0), np.ones((len(m.v), 1))], 1)).sum(1) < 0, -1, 1)[:, None]
        if carve is not None:                                                          # a broken face has edges: light each of its triangles more by itself
            v, c = m.v[m.f], np.cross(m.v[m.f[:, 1]] - m.v[m.f[:, 0]], m.v[m.f[:, 2]] - m.v[m.f[:, 0]])
            c /= np.linalg.norm(c, axis=1, keepdims=True) + 1e-12
            nn = m.n[m.f]
            c *= np.where((c * nn.sum(1)).sum(1) < 0, -1, 1)[:, None]
            nn = nn + 1.1 * (1 - ease(0.72, 0.95, nn[..., 2:])) * c[:, None]
            m = Mesh(v.reshape(-1, 3), np.arange(3 * len(v)).reshape(-1, 3), (nn / np.linalg.norm(nn, axis=2, keepdims=True)).reshape(-1, 3), m.c[m.f].reshape(-1, 3), m.s[m.f].ravel(), m.o[m.f].reshape(-1, 3), m.m[m.f].ravel())
            d = d.ravel()[surface(shape, (0, 0, 0)).f].ravel()
        x, y, zz = m.v.T
        flat = ease(0.62, 0.93, m.n[:, 2]) * ease(0.5, 1.8, zz)
        gr = flat if grass is None else np.clip(grass(x, y, zz, flat, d.ravel()), 0, 1)
        m.c = np.stack([gr, 0.25 + 0.5 * noise(x / 40, y / 40, seed + 5, 3.0), np.zeros(len(x)) if bare is None else bare(x, y, zz, d.ravel())], 1)
        m.o, m.m[:] = m.v.copy(), _NUM["rock"]
        self.mesh = m
        self.p, self.u = p, u

    @property
    def z(self):
        if not hasattr(self, "_z"):
            from scipy.interpolate import LinearNDInterpolator
            g = self.grid.reshape(-1, 3)
            self._z = LinearNDInterpolator(g[:, :2], g[:, 2], 0.0)
        return self._z

    def at(self, x, y) -> float:
        return float(self.z(x, y))


def _sliced(m: Mesh, lines) -> Mesh:
    """The same surface with every triangle that crosses one of these lines cut in two or three there; ``lines``: (0 for x or 1 for y, where)."""
    a = np.hstack([m.v, m.n, m.c, m.s[:, None], m.o, m.m[:, None]]).astype(float)[m.f]    # every triangle with its own corners
    for ax, at in lines:
        side = a[:, :, ax] > at
        cut = side.any(1) & ~side.all(1)
        t, sd = a[cut], side[cut]
        one = np.where(sd.sum(1) == 1, sd.argmax(1), (~sd).argmax(1))                    # the corner that is alone on its side
        i = np.arange(len(t))
        p, q, r = t[i, one], t[i, (one + 1) % 3], t[i, (one + 2) % 3]
        def g(u, w):
            back = ((u[:, :3] - w[:, :3]) @ [1.0, 1.618, 0.707] > 0)[:, None]                # from the same end whichever triangle asks: no slits
            u, w = np.where(back, w, u), np.where(back, u, w)
            return u + ((at - u[:, ax]) / (w[:, ax] - u[:, ax]))[:, None] * (w - u)
        pq, pr = g(p, q), g(p, r)
        a = np.concatenate([a[~cut], np.stack([p, pq, pr], 1), np.stack([pq, q, r], 1), np.stack([pq, r, pr], 1)])
    b = a.reshape(-1, a.shape[2])
    return Mesh(b[:, :3], np.arange(len(b)).reshape(-1, 3), b[:, 3:6], b[:, 6:9], b[:, 9], b[:, 10:13], np.rint(b[:, 13]).astype(m.m.dtype))


def _parts(m: Mesh, key, lines=()) -> dict:
    """Cut a mesh into pieces by ``key(x, y)`` of each triangle's middle, sliced first along ``lines`` where the pieces meet."""
    over = 0.4                                                                        # the pieces are drawn one by one: a strip in both hides the joint
    if lines:
        m = _sliced(m, [(ax, at + w) for ax, at in lines for w in (0, over)])
    mid = m.v[m.f].mean(1)[:, :2]
    of = lambda p: np.array([key(a, b) for a, b in p])
    k, also = of(mid), [of(mid - over * np.eye(2)[ax]) for ax in sorted({ax for ax, _ in lines})]
    same = lambda k, q: (k == np.asarray(q)).all(-1) if k.ndim > 1 else k == q
    out = {}
    for q in sorted(set(map(tuple, k.tolist())) if k.ndim > 1 else set(k.tolist())):
        f = m.f[np.any([same(w, q) for w in (k, *also)], 0)]
        use, inv = np.unique(f, return_inverse=True)
        out[q] = Mesh(m.v[use], inv.reshape(f.shape), m.n[use], m.c[use], m.s[use], m.o[use], m.m[use])
    return out


# ------------------------------------------------------------------------------------------------------------ the city island
QUAY = np.array([(200, -64), (120, -30), (50, -15), (-20, -14), (-130, -4), (-250, 6), (-360, 3), (-470, -10), (-560, -36), (-625, -85)], float)[::-1]
QUAY_Z = 1.85


def quay_x(y):
    """The quay's edge at ``y``."""
    from scipy.interpolate import PchipInterpolator
    if not hasattr(quay_x, "f"):
        quay_x.f = PchipInterpolator(QUAY[:, 0], QUAY[:, 1])
    return quay_x.f(y)


def _city_high(d, x, y):
    hill = 12.5 * ease(28, 190, d) * ease(-640, -480, y)
    return np.where(d < 0, 1.6 * d, 1.70 * ease(0, 1.2, d)) + hill + 0.12 * (noise(x / 8, y / 8, 3, 2.0) - 0.5) * (d > 2)


@lru_cache(maxsize=1)
def city_land() -> Land:
    ys = np.linspace(196, -622, 26)
    east = [(float(quay_x(y)) - 1.2, y) for y in ys]
    west = [(-170, -655), (-270, -640), (-370, -540), (-440, -390), (-452, -230), (-440, -90), (-432, 60), (-370, 170), (-260, 225), (-150, 236)]
    return Land(east + west, (-255, -150), _city_high, 4.0, None, (-3, -0.8, 0, 0.5, 1.2, 4, 9, 16, 26, 40, 58), 8, True, 0.6, 5,
                grass=lambda x, y, z, flat, d: 0.35 * (x < -400), bare=lambda x, y, z, d: np.where(z > 1.2, 1.0, 0.0))


def _city_key(x, y):
    if y > -14:
        return (0 if x < -345 else 1 if x < -58 else 2, 5)
    return (0 if x < -290 else 1 if x < -165 else 2, 4 if y > -130 else 3 if y > -250 else 2 if y > -370 else 1 if y > -490 else 0)


def crane(reach=7.0, turn=0.0) -> Mesh:
    """A harbour crane: a post in a house of boards that turns with it, a slanting jib with its struts, a man-high wheel, a rope and a hook."""
    k = Kit()
    c = (0.30, 0.24, 0.18)
    k.add(block((1.0, 1.0, 2.6), (0, 0, 0), c, seed=3), beam((0, 0, 0), (0, 0, 9.0), 0.30, c, 0.24, 8))
    k.add(house(4.4, 3.4, 2.6, 71, "logs", (0.36, 0.28, 0.20), "shingles", chimneys=0, below=0.0, bay=3.0).moved(None, (-1.6, 0, 2.6)))
    tip = np.array([reach, 0, 10.5])
    for y in (-0.55, 0.55):
        k.add(beam((-0.6, y, 4.4), tip + [0, 0.35 * y, 0], 0.17, c, 0.12), beam((0.2, y, 8.4), tip + [0, 0.35 * y, 0], 0.09, c, 0.07))
        for f in (0.35, 0.6, 0.82):
            k.add(beam(np.array([0.2, y, 8.4]) * (1 - f) + tip * f, np.array([-0.6, y, 4.4]) * (1 - f) + tip * f, 0.06, c))
        t = np.linspace(0, 2 * np.pi, 19)
        for a, b in zip(t, t[1:]):
            q = lambda s: (-1.8 + 1.9 * np.cos(s), 1.9 * np.sign(y) + 0.2 * y, 4.2 + 1.9 * np.sin(s))
            k.add(beam(q(a), q(b), 0.09, c, k=4))
        for s in t[:-1:2]:
            k.add(beam((-1.8, 1.9 * np.sign(y) + 0.2 * y, 4.2), (-1.8 + 1.9 * np.cos(s), 1.9 * np.sign(y) + 0.2 * y, 4.2 + 1.9 * np.sin(s)), 0.06, c, k=4))
    k.add(beam(tip, tip - [0, 0, 6.6], 0.035, (0.42, 0.36, 0.26), k=4), beam(tip - [0, 0, 6.6], tip - [0, 0, 7.1], 0.13, (0.2, 0.18, 0.17), k=5))
    return k.mesh().moved(rotation(turn))


def barrel(r=0.33, h=0.85, color=(0.42, 0.31, 0.20)) -> Mesh:
    m = turned([(0.0, h * 0.97), (r * 0.80, h * 0.97), (r * 0.82, h), (r, h * 0.68), (r * 1.02, h * 0.5), (r, h * 0.32), (r * 0.84, 0)], color, 14, "spar")
    m.o = np.stack([m.v[:, 2], np.arctan2(m.v[:, 1], m.v[:, 0]).round(1), 3 * np.arctan2(m.v[:, 1], m.v[:, 0])], 1)
    out = lambda z: r * float(np.interp(z, (0, 0.32, 0.5, 0.68, 1), (0.84, 1, 1.02, 1, 0.82))) + 0.008
    hoops = [turned([(out(a), h * a), (out(b), h * b)], (0.25, 0.20, 0.145), 14) for a, b in ((0.02, 0.07), (0.10, 0.15), (0.27, 0.32), (0.68, 0.73), (0.85, 0.90), (0.93, 0.98))]
    return Mesh.join(m, *hoops)


def stack(long=7.0, wide=2.6, high=1.6, seed=0, logs=False) -> Mesh:
    """Sawn boards, or logs, stacked for shipping."""
    rng = np.random.default_rng(seed)
    if logs:
        ms, r = [], 0.19
        for row in range(max(2, int(high / 0.33))):
            for q in range(int(wide / 0.4) - row):
                if q >= 0:
                    y = -wide / 2 + 0.2 * row + 0.4 * q + r
                    e, lit = rng.uniform(-0.3, 0.3), rng.uniform(0.75, 1.1)
                    ms.append(beam((-long / 2 + e, y, r + 0.33 * row), (long / 2 + e, y, r + 0.33 * row), r, np.array((0.30, 0.225, 0.160)) * lit, r * 0.88, 14, seed=rng.uniform(0, 9)))
                    for x, rr, out in ((long / 2 + e, r * 0.88, 1), (-long / 2 + e, r, -1)):              # sawn ends, with their rings and heart
                        for f, col, w in ((1.0, (0.20, 0.15, 0.105), 0.004), (0.90, (0.47, 0.36, 0.235), 0.008), (0.62, (0.41, 0.30, 0.19), 0.012), (0.55, (0.46, 0.345, 0.22), 0.016), (0.24, (0.34, 0.235, 0.145), 0.020)):
                            t = np.linspace(0, 2 * np.pi, 15)[:-1]
                            v = np.r_[[[x + out * w, y, r + 0.33 * row]], np.stack([np.full(14, x + out * w), y + f * rr * np.cos(t), r + 0.33 * row + f * rr * np.sin(t)], 1)]
                            ms.append(Mesh(v, np.array([(0, 1 + i, 1 + (i + 1) % 14) for i in range(14)]), np.tile([float(out), 0, 0], (15, 1)), np.tile(np.array(col) * lit, (15, 1)), np.zeros(15)))
        return Mesh.join(*ms)
    k, z = Kit(), 0.12
    while z < high:
        h = 0.30
        for q in range(4):                                                            # four boards deep between the laths
            k.add(block((long * rng.uniform(0.94, 1.0), wide * rng.uniform(0.95, 1), h / 4 - 0.008), (rng.uniform(-0.1, 0.1), 0, z + q * h / 4), np.array(PINE) * rng.uniform(0.62, 1.0), seed=int(rng.integers(90))))
        for x in (-0.38, 0, 0.38):
            k.add(block((0.10, wide * 0.96, 0.07), (x * long, 0, z + h), OAK, "plain"))
        z += h + 0.07
    return k.mesh()


def cart(seed=0) -> Mesh:
    k = Kit()
    for y in (-0.75, 0.75):
        t = np.linspace(0, 2 * np.pi, 21)
        for a, b in zip(t, t[1:]):
            k.add(beam((0.62 * np.cos(a), y, 0.62 + 0.62 * np.sin(a)), (0.62 * np.cos(b), y, 0.62 + 0.62 * np.sin(b)), 0.055, OAK, k=4))
        for a in t[:-1:2]:
            k.add(beam((0, y, 0.62), (0.6 * np.cos(a), y, 0.62 + 0.6 * np.sin(a)), 0.03, OAK, k=4))
        k.add(beam((-1.2, 0.6 * y, 0.80), (3.0, 0.6 * y, 0.62), 0.05, OAK, k=5), block((2.3, 0.05, 0.42), (0, 0.8 * y, 0.82), OAK))
    k.add(block((2.3, 1.2, 0.08), (0, 0, 0.76), OAK), beam((0, -0.75, 0.62), (0, 0.75, 0.62), 0.05, OAK))
    if seed % 2:
        for x in (-0.7, 0.05, 0.75):
            k.add(barrel().moved(None, (x, 0, 0.84)))
    else:
        r, t, w = np.random.default_rng(seed), np.linspace(0, 2 * np.pi, 19), np.array([0.0, 0.15, 0.32, 0.46, 0.60, 0.72, 0.80])      # hay
        g = np.dstack([1.12 * np.outer(np.cos(1.9 * w), np.cos(t)), 0.66 * np.outer(np.cos(1.7 * w), np.sin(t)), np.repeat(w[:, None], 19, 1)])
        g = g + 0.22 * (np.dstack([noise(4 * np.cos(t) + 9 * w[:, None], 4 * np.sin(t) + q, 78, 3.0) for q in (0, 20, 40)]) - 0.5)
        k.add(surface(g + [-0.1, 0, 0.84], (0.33, 0.275, 0.155), 0.0))
        for _ in range(110):
            i, j = r.integers(1, 7), r.integers(0, 18)
            p, d = g[i, j] + [-0.1, 0, 0.84], r.normal(0, 0.13, 3)
            k.add(beam(p - 0.3 * d, p + d, 0.007, np.array((0.40, 0.335, 0.19)) * r.uniform(0.6, 1.2), k=3, paint="plain"))
    return k.mesh()


def sacks(rng, n=5) -> Mesh:
    ms = []
    for q in range(n):
        t, w = np.linspace(0, 2 * np.pi, 13), np.array([-1, -0.96, -0.80, -0.45, 0, 0.45, 0.78, 0.90, 0.945, 1.0, 1.09])
        fat = np.array([0.02, 0.45, 0.80, 0.97, 1.0, 0.95, 0.70, 0.36, 0.17, 0.24, 0.30])[:, None] * (1 + 0.10 * noise(3 * np.cos(t) + 9 * q, 3 * np.sin(t) + 4 * w[:, None], 77, 2.0))
        g = np.dstack([np.broadcast_to(0.44 * w[:, None], fat.shape), 0.27 * fat * np.cos(t), np.maximum(-0.13, 0.185 * fat * np.sin(t))])
        g[:, -1] = g[:, 0]
        m = _cloth(surface(g, np.array((0.40, 0.345, 0.25)) * rng.uniform(0.75, 1.12), 0.0), int(rng.integers(90)), 0.42, 1.0)
        low, on = q < (n + 1) // 2, q - (n + 1) // 2
        at = (0.12 * rng.uniform(-1, 1), 0.52 * q, 0.13) if low else (0.10 * rng.uniform(-1, 1), 0.52 * on + 0.27, 0.42)
        ms.append(m.moved(rotation(rng.normal(0, 13) + 180 * (rng.random() < 0.5), rng.normal(0, 4), 0), at))
    return Mesh.join(*ms)


@lru_cache(maxsize=1)
def _city() -> dict:
    """The city island in pieces: ground, quay, castle, churches and some five hundred houses."""
    rng = np.random.default_rng(1628)
    land = city_land()
    cells = {k: [m] for k, m in _parts(land.mesh, _city_key, [(1, q) for q in (-14, -130, -250, -370, -490)] + [(0, q) for q in (-345, -290, -165, -58)]).items()}

    def put(m, x, y, z=None, turn=0.0):
        z = land.at(x, y) if z is None else z
        cells.setdefault(_city_key(x, y), []).append(m.moved(rotation(turn), (x, y, z)))
    # the quay: a front of logs behind posts, a deck of boards, then trodden ground
    ys = np.arange(-616, 190.1, 3.0)
    ex = quay_x(ys)
    k = {}
    for q in range(len(ys) - 1):
        a, b, xa, xb = ys[q], ys[q + 1], ex[q], ex[q + 1]
        for kit in [k.setdefault(w, Kit()) for w in {_city_key(-20.0, (a + b) / 2), _city_key(-20.0, (a + b) / 2 - 3.0)}]:      # a bay more than its own: see ``_parts``
            kit.quad([(xa, a, -0.6), (xb, b, -0.6), (xb, b, QUAY_Z), (xa, a, QUAY_Z)], (0.33, 0.275, 0.21), [(a + 616, 0, -0.6), (b + 616, 0, -0.6), (b + 616, 0, QUAY_Z), (a + 616, 0, QUAY_Z)], "quay")
            for w0, w1 in ((0, 3), (3, 6), (6, 9)):
                kit.quad([(xa - w0, a, QUAY_Z), (xb - w0, b, QUAY_Z), (xb - w1, b, QUAY_Z), (xa - w1, a, QUAY_Z)], (0.43, 0.375, 0.30), [(-w0, a, 4), (-w0, b, 4), (-w1, b, 4), (-w1, a, 4)], "planks")
            kit.quad([(xa + 0.12, a, QUAY_Z - 0.05), (xb + 0.12, b, QUAY_Z - 0.05), (xb + 0.12, b, QUAY_Z + 0.22), (xa + 0.12, a, QUAY_Z + 0.22)], (0.36, 0.29, 0.21), [(a, 0, 7), (b, 0, 7), (b, 0.2, 7), (a, 0.2, 7)], "planks")
            kit.quad([(xa + 0.12, a, QUAY_Z + 0.22), (xb + 0.12, b, QUAY_Z + 0.22), (xb - 0.22, b, QUAY_Z + 0.22), (xa - 0.22, a, QUAY_Z + 0.22)], (0.42, 0.35, 0.26), [(a, 0, 7), (b, 0, 7), (b, 0.2, 7), (a, 0.2, 7)], "planks")
            h, dx, dy = np.random.default_rng(q).uniform(-1, 1, 3)
            kit.add(beam((xa + 0.26 + 0.04 * dx, a + 0.3 * dy, -0.6), (xa + 0.20, a + 0.4 * dy + 0.12 * dx, QUAY_Z + (0.62 if q % 4 == 0 else 0.0) + 0.22 * h), 0.155 + 0.03 * dy, np.array((0.21, 0.175, 0.135)) * (1 + 0.25 * h), 0.14 + 0.03 * dy, k=9, seed=q))
            if q % 6 == 3:                                                               # bollards
                kit.add(beam((xa - 0.8, a, QUAY_Z), (xa - 0.8, a, QUAY_Z + 0.75), 0.17, (0.27, 0.21, 0.15), 0.21, 8, seed=q))
    for key, kit in k.items():
        cells[key].append(kit.mesh())
    # things that stand on it, in heaps, with room to walk between
    for y in np.arange(-590, 175, 9.0):
        if abs(y) < 5:
            continue
        x = float(quay_x(y))
        for row in (rng.uniform(5.5, 9), rng.uniform(12, 19)):
            what, at, tn = rng.random(), (x - row, y + rng.uniform(-3, 3)), rng.uniform(-12, 12) + 90
            z = QUAY_Z if row < 8.8 else None
            if what < 0.26:
                put(stack(rng.uniform(5, 8), rng.uniform(1.8, 3), rng.uniform(0.8, 2.3) if row > 11 or not -92 < y < -46 else 0.7, int(rng.integers(99))), *at, z, tn)      # low where the film's camera looks over them
            elif what < 0.36:
                put(stack(rng.uniform(6, 9), 2.6, 1.3, int(rng.integers(99)), True), *at, z, tn)
            elif what < 0.62:
                for _ in range(int(rng.integers(4, 10))):
                    put(barrel(color=np.array((0.42, 0.31, 0.20)) * rng.uniform(0.7, 1.15)), at[0] + rng.normal(0, 0.9), at[1] + rng.normal(0, 1.1), z)
            elif what < 0.74:
                put(cart(int(rng.integers(9))), *at, z, rng.uniform(0, 360))
            elif what < 0.86:
                put(sacks(rng, 6), *at, z, rng.uniform(0, 360))
            elif row > 11:
                put(house(rng.uniform(5, 8), rng.uniform(3.6, 4.6), 2.5, int(rng.integers(90)), "logs", np.array(LOGS) * rng.uniform(0.8, 1.3), "shingles", chimneys=0, below=0.3), at[0] - 1, at[1], None, 90)
    for y, tn in ((-34, 5), (-178, -20), (-330, 12), (-468, -8)):
        put(crane(turn=tn), float(quay_x(y)) - 3.0, y, QUAY_Z)
    # the castle on its rock, a walled garden below it
    cx, cy = CASTLE
    put(castle(), cx, cy, 8.6)
    k = Kit()
    for (x, y, sx, sy, top) in ((cx - 14, cy + 2, 226, 142, 8.6), (-74, cy - 2, 34, 118, 4.6)):
        for ax, sg in ((0, 1), (0, -1), (1, 1), (1, -1)):
            n = 5
            ln = sy if ax == 0 else sx
            for q in range(n):
                a, b = ln * (q / n - 0.5), ln * ((q + 1) / n - 0.5)
                e = (sx if ax == 0 else sy) / 2
                pts = [(a, 0.0, 1.3), (b, 0.0, 1.3), (b, top + 0.9, 0), (a, top + 0.9, 0)]
                pts = [(t + (np.sign(t) * o if abs(t) > ln / 2 - 0.01 else 0), z, o) for t, z, o in pts]             # the corners meet
                k.quad([((x + sg * (e + o), y + t, z) if ax == 0 else (x + t, y + sg * (e + o), z)) for t, z, o in pts], STONE, [(t, wall_code(90, 0, 60, 41 + q), z + 3) for t, z, o in pts], "wall")
        for sg in (-1, 1):                                                             # a coping, which tells the garden's wall from the one behind it
            k.add(block((0.8, sy + 0.8, 0.24), (x + sg * sx / 2, y, top + 0.86), np.array(STONE) * 1.25, "plain"), block((sx + 0.8, 0.8, 0.24), (x, y + sg * sy / 2, top + 0.86), np.array(STONE) * 1.25, "plain"))
        n = 12
        for i in range(n):
            for j in range(n):
                p = [(x + sx * (i + a) / n - sx / 2, y + sy * (j + b) / n - sy / 2, top) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
                k.quad(p, (0.70 if sx < 60 else 0.0, 0.5, 0.35 if sx < 60 else 1.0), p, "rock")
    cells[_city_key(cx, cy)].append(k.mesh())
    for _ in range(16):
        put(tree(rng, (0, 0, 0), rng.uniform(4, 7), "oak"), rng.uniform(CASTLE[0] + 102.5, -59.5), rng.uniform(16, 122), 4.6)
    # houses: gables to the water, in rows that follow the quay
    for row in range(17):
        y = 0.0 if row < 15 else 150.0
        y -= rng.uniform(12, 18)
        while y > -632:
            w = rng.uniform(7, 11.5)
            deep = rng.uniform(15, 20)
            x = float(quay_x(np.clip(y - w / 2, -620, 190))) - 32 - 23.5 * row - deep / 2 + rng.uniform(-1.5, 1.5) * (row > 0) + 2.0
            yy = y - w / 2
            inside = _inside(x, yy, 13)
            free = not (-385 < x < -278 and -72 < yy < -14) and not (-292 < x < -205 and -262 < yy < -208) and not (-330 < x < -275 and -165 < yy < -105) and not (x > -345 and yy > -14)
            if inside and free:
                floors = int(rng.choice([2, 3, 3, 4], p=[0.22, 0.38, 0.25, 0.15])) if row else int(rng.choice([2, 3, 4], p=[0.3, 0.45, 0.25]))
                kind = rng.random()
                sd = int(rng.integers(9999))
                if kind < 0.17:
                    m = house(deep, w, 2.9 * min(floors, 2) + 0.6, sd, "logs", np.array(LOGS) * rng.uniform(0.8, 1.35), "shingles", chimneys=1)
                elif kind < 0.30:
                    m = house(deep, w, 3.1 * floors + 0.9, sd, "brick", np.array(BRICK) * rng.uniform(0.85, 1.15), "tiles", rng.choice(["stepped", "plain"]), 2)
                else:
                    m = house(deep, w, 3.1 * floors + 0.9, sd, "wall", np.array(PLASTER[rng.integers(7)]) * rng.uniform(0.88, 1.06), "tiles" if rng.random() < 0.88 else "copper",
                              rng.choice(["stepped", "plain", "curved"], p=[0.40, 0.42, 0.18]), int(rng.integers(1, 3)))
                put(m, x, yy, None, float(np.degrees(np.arctan2(-(quay_x(np.clip(yy + 5, -625, 195)) - quay_x(np.clip(yy - 5, -625, 195))), 10))) * (row < 8))
            y -= w + (rng.uniform(2.6, 4.5) if rng.random() < 0.24 else 0.0)
    # the great church, the German church
    put(house(56, 26, 13.5, 700, "brick", BRICK, "copper", "stepped", 0, 0, 5.5), -330, -44)
    put(_square(5.6, -1, 38, 30, 21, BRICK), -364, -44)
    put(house(34, 18, 12, 701, "brick", np.array(BRICK) * 1.05, "tiles", "stepped", 0, 0, 5.0), -240, -235)
    put(_square(4.2, -1, 27, 27, 22, BRICK), -260, -235)
    return {k: Kit().add(*v).mesh() for k, v in cells.items()}


def _inside(x, y, margin):
    """Is a point on the city island, ``margin`` metres or more from the water?"""
    p = city_land().p
    a, b = p, np.roll(p, -1, 0)
    hit = ((a[:, 1] > y) != (b[:, 1] > y)) & (x < (b[:, 0] - a[:, 0]) * (y - a[:, 1]) / np.where(b[:, 1] == a[:, 1], 1e-9, b[:, 1] - a[:, 1]) + a[:, 0])
    return bool(hit.sum() % 2) and np.hypot(p[:, 0] - x, p[:, 1] - y).min() > margin


# --------------------------------------------------------------------------------------------------------- Sodermalm's cliffs
SODER = [(-1500, -560), (-900, -640), (-560, -735), (-330, -712), (-215, -722), (-120, -770), (100, -822), (386, -866), (640, -918), (850, -978), (935, -1050), (1030, -1080), (1120, -1050),
         (1300, -1085), (1500, -1150), (1690, -1225), (1800, -1235), (2000, -1160), (2300, -1110), (2700, -1060), (3300, -900), (4200, -760)]


def _cliff_top(x):
    return np.interp(x, [-1500, -900, -560, -330, -215, -150, -60, 60, 300, 560, 780, 880, 950, 1040, 1120, 1250, 1500, 1690, 1770, 1840, 2000, 2400, 3300, 4200],
                     [24, 30, 30, 9, 7, 12, 28, 37, 34, 38, 34, 24, 7, 6, 14, 27, 24, 12, 8, 16, 32, 28, 30, 26])


def _grain(i, j):
    """A number from 0 to 1 for each cell."""
    return noise(np.asarray(i) + 0.0, np.asarray(j) + 0.0, 51, 1.0)


def _blocks(p, q, size, seed):
    """Which block of a broken face a point belongs to: a number from 0 to 1 for each (cells of uneven size, a brick's bond)."""
    j = np.floor(q / size + 0.7 * _grain(np.floor(p / (3.1 * size)), seed))
    i = np.floor(p / (1.5 * size) + 0.5 * (j % 2) + 0.6 * _grain(j, seed + 3))
    return _grain(3.7 * i + 0.31, 5.3 * j + seed)


def _soder_high(d, x, y):
    top = _cliff_top(x) * (0.86 + 0.28 * noise(x / 75, 0.3, 52, 2.0))
    steep = ease(9, 20, top)
    e = d + 10 * (noise(x / 26, y / 26, 41, 3.0) - 0.5) * steep * ease(0, 5, d) + 4 * (noise(x / 9, y / 9 + 0.03 * d, 42, 2.0) - 0.5) * steep * ease(1, 6, d)
    e = e - 7 * steep * ease(0.56, 0.75, noise(x / 38, 0.7, 50, 2.0)) * ease(1, 7, d)       # clefts that run back into it
    foot = np.where(d < 0, 0.9 * d, 2.8 * ease(0, 6, d) * (0.6 + 0.8 * noise(x / 5, y / 5, 43, 2.0)))
    face = 0.86 * ease(4.0, 14.5, e) + 0.14 * ease(13, 75, e)
    gentle = ease(0, 130, d)
    z = foot + (top - 2.8) * (face * steep + gentle * (1 - steep))
    # ledges: the face climbs in steps of uneven height, each with its own reach
    h = 5.2 + 2.6 * noise(x / 45, 1.7, 53, 2.0)
    s = z / h + 1.3 * noise(x / 30, 0.2, 44, 2.0)
    k = s - np.floor(s)
    ledge = (np.floor(s) + ease(0.12, 0.88, k)) * h - 1.3 * noise(x / 30, 0.2, 44, 2.0) * h
    z = z + 0.80 * (ledge - z) * steep * ease(3, 7, z) * (1 - ease(20, 40, d)) * ease(0.30, 0.60, noise(x / 22, z / 9, 54, 2.0))
    return z + (2.6 * (noise(x / 17, y / 17, 45, 3.0) - 0.5) + 9 * (noise(x / 130, y / 130, 46, 2.0) - 0.5)) * ease(12, 60, d)


def _soder_carved(g, u, d):
    """Set the rows evenly up the face, then push it out and in by blocks, so that it has edges and overhangs."""
    g = g.copy()
    a, b = int(np.searchsorted(d[0], 3.0)), int(np.searchsorted(d[0], 23.0))
    for q in range(len(g)):
        p = g[q, a:b + 1]
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
        w = np.linspace(0, s[-1], len(s))
        g[q, a:b + 1] = np.stack([np.interp(w, s, p[:, c]) for c in range(3)], 1)
    x, y, z = g[..., 0], g[..., 1], g[..., 2]
    r = np.arange(g.shape[1])[None]
    steep = ease(9, 20, _cliff_top(x)) * ease(a, a + 3, r) * (1 - ease(b - 5, b, r))
    h0 = z - 0.17 * x
    a_, h = x + 0.22 * z + 1.5 * noise(x / 9, z / 9, 55, 2.0), h0 + 1.5 * noise(x / 9, z / 9, 56, 2.0)
    out = 2.9 * (_blocks(a_, h, 5.4, 57) - 0.5) + 1.6 * (_blocks(a_ + 0.3 * h, h, 2.6, 61) - 0.5) + 1.2 * (noise(a_ / 3, h / 3, 58, 3.0) - 0.5) + 3.5 * (noise(x / 21, z / 40, 59, 2.0) - 0.5)
    return g - np.dstack([u[:, :1] * np.ones_like(x), u[:, 1:] * np.ones_like(x), 0 * x]) * (out * steep)[..., None]


@lru_cache(maxsize=1)
def soder_land() -> Land:
    shore = np.array(SODER, float)
    back = shore + [0, -420]
    rows = np.r_[-5, -1.5, 0, 0.8, 1.8, 3, 4.2, 5.2, np.arange(6, 17.1, 0.4), 17.7, 18.6, 19.6, 21, 23, 25, 28, 32, 38, 50, 70]
    return Land(shore, back, _soder_high, 1.7, (-90, 1080, 7), rows, 5, False, 9.0, 31,
                grass=lambda x, y, z, flat, d: flat * ease(2.0, 4.0, z) * (0.42 + 0.58 * ease(18, 45, d)) + 0.9 * ease(4, 9, z) * (noise(x / 9, z / 5, 47, 2.0) - 0.40) * (1 - ease(20, 40, d)),
                bare=lambda x, y, z, d: -ease(9, 20, _cliff_top(x)) * ease(1.0, 3.5, z) * (1 - ease(17, 34, d)),
                carve=_soder_carved)


SODER_CUTS = (-560, -250, -60, 120, 300, 480, 660, 850, 1080, 1320, 1700, 2300, 3000)


def _soder_key(x, y):
    return int(np.searchsorted(SODER_CUTS, x))


@lru_cache(maxsize=1)
def _soder() -> dict:
    rng = np.random.default_rng(27)
    land = soder_land()
    cells = {k: [m] for k, m in _parts(land.mesh, _soder_key, [(0, q) for q in SODER_CUTS]).items()}

    def put(m, x, y, z=None, turn=0.0):
        cells[_soder_key(x, y)].append(m.moved(rotation(turn), (x, y, land.at(x, y) if z is None else z)))

    def off(x, d):
        i = int(np.argmin(np.abs(land.p[:, 0] - x)))
        return land.p[i] + land.u[i] * d
    # small wooden houses along the brow and up the slope behind; more by the lock
    for x in np.arange(-520, 1050, 17.0):
        for d in (rng.uniform(34, 48), rng.uniform(60, 85), rng.uniform(95, 140)):
            low = _cliff_top(x) < 14
            if rng.random() > (0.75 if low or x < 40 else 0.34):
                continue
            px, py = off(x + rng.uniform(-5, 5), d if not low else 0.7 * d)
            red = rng.random() < 0.3
            col = np.array((0.175, 0.078, 0.058) if red else LOGS) * rng.uniform(0.85, 1.35)
            put(house(rng.uniform(7, 12), rng.uniform(4.8, 6.4), rng.uniform(2.7, 4.4), int(rng.integers(999)), "logs", col, "shingles", chimneys=1, below=3.0), px, py, land.at(px, py) - 0.1, rng.uniform(-25, 25) + 90 * (rng.random() < 0.4))
    # the sheds at the shore where ships were loaded (Tranbodarna), with jetties
    for x in np.arange(-190, 60, 13.0):
        px, py = off(x, rng.uniform(5, 7.5))
        put(house(rng.uniform(8, 11), rng.uniform(6, 8), rng.uniform(3.0, 5.0), int(rng.integers(999)), "logs", np.array(LOGS) * rng.uniform(0.75, 1.3), "shingles", chimneys=0, below=4.0), px, py, 1.8, rng.uniform(70, 88))
        if rng.random() < 0.55:
            jx, jy = off(x + 5, -7)
            put(block((3.0, 15, 0.3), (0, 0, 0), (0.42, 0.35, 0.27)), jx, jy, 1.0, 10)
            for a in (-1.3, 1.3):
                for b in (-7, -3, 1, 5):
                    put(beam((a, b, -1.5), (a, b, 1.6), 0.13, (0.22, 0.18, 0.14)), jx, jy, 0.0, 10)
    for x in (930, 985, 1050):                                                       # by the bay of Tegelviken, the tile works
        px, py = off(x, 28)
        put(house(20, 8, 3.6, x, "logs", LOGS, "tiles", chimneys=1), px, py, None, rng.uniform(-10, 30))
    for x in np.r_[rng.uniform(-500, 1100, 46), rng.uniform(1100, 1900, 26)]:
        px, py = off(x, rng.uniform(26, 130))
        put(tree(rng, (0, 0, 0), rng.uniform(6, 12), rng.choice(["birch", "pine", "oak"], p=[.45, .35, .2]), 1 if 0 < px < 1000 else 0), px, py)
    for x in rng.uniform(40, 880, 150):                                                # what clings to the ledges and hangs over the brow
        for _ in range(12):
            d = rng.uniform(7, 30)
            px, py = off(x, d)
            if land.at(*off(x, d + 1.2)) - land.at(*off(x, d - 0.4)) < 1.8 or d > 27:         # level enough to root
                break
        small = d < 19 or rng.random() < 0.6
        put(tree(rng, (0, 0, -0.25), rng.uniform(0.9, 2.2) if small else rng.uniform(2.5, 5.5), "bush" if small else str(rng.choice(["birch", "pine"])), 0 if small else 1), px, py)
    fallen = []
    for x in np.r_[rng.uniform(40, 880, 230), rng.uniform(1120, 1650, 50)]:               # blocks that have come down, lying at the foot
        px, py = off(x, rng.uniform(-0.8, 6.0))
        r = min(1.9, 0.30 + rng.exponential(0.42))
        fallen.append((x, boulder(rng, r).moved(None, (px, py, max(-0.2, land.at(px, py)) + 0.15 * r))))
    for x, m in fallen:
        cells[_soder_key(x, 0)].append(grounded(m))
    out = {k: Kit().add(*v).mesh() for k, v in cells.items()}
    h = lambda x, y: np.nan_to_num(land.z(x, y))
    for x0, x1 in ((-560, 100), (100, 900), (900, 1700), (1700, 2700), (2700, 4200)):            # the woods behind close the view
        line = [(x, float(np.interp(x, [q[0] for q in SODER], [q[1] for q in SODER])) - (215 if x0 < 900 else 60 if x0 > 1600 else 105)) for x in np.linspace(x1, x0, 12)]
        out[("wood", x0)] = forest(line, 150, 11, h, 600 + x0, 11.0 if x0 < 1700 else 16.0, 6)
    return out


# --------------------------------------------------------------------------------------------------------------- the islands
def _isle(centre, shape, high, seed, step=3.0, rows=9, flat=30.0, grass=0.0, jag=22.0):
    """A low rocky island from a list of (bearing from +x in degrees, distance) points."""
    pts = [(centre[0] + r * math.cos(math.radians(a)), centre[1] + r * math.sin(math.radians(a))) for a, r in shape]

    def h(d, x, y):
        n, m = noise(x / 24, y / 24, seed + 3, 3.0), noise(x / 7, y / 7, seed + 4, 3.0)
        rise = 1 - np.exp(-np.maximum(d, 0) / flat)
        return np.where(d < 0, 0.45 * d, 0) + rise * high * (0.35 + 1.3 * n) + 2.6 * (m - 0.42) * ease(0.5, 5, d) * (1 - 0.5 * ease(20, 50, d)) + 0.5 * ease(0, 2.5, d)
    return Land(pts, centre, h, step, None, (), rows, True, jag, seed, grass=lambda x, y, z, fl, d: fl * (0.20 + grass + 0.75 * ease(7, 30, d)) - 0.9 * ease(0.52, 0.66, noise(x / 21, y / 21, seed + 9, 3.0)))


@lru_cache(maxsize=1)
def beckholmen() -> Land:
    return _isle(BECKHOLMEN, [(0, 165), (35, 125), (70, 95), (110, 98), (145, 130), (180, 170), (210, 140), (245, 100), (275, 92), (310, 112), (335, 140)], 9.0, 201, 2.4)


@lru_cache(maxsize=1)
def kastellholmen() -> Land:
    return _isle(KASTELLHOLMEN, [(0, 120), (45, 112), (90, 105), (135, 118), (180, 112), (225, 98), (270, 105), (315, 112)], 13.0, 221, 3.2)


@lru_cache(maxsize=1)
def lustholmen() -> Land:
    return _isle(LUSTHOLMEN, [(0, 165), (40, 215), (75, 270), (100, 280), (130, 225), (165, 175), (195, 175), (230, 205), (255, 250), (280, 262), (310, 215), (340, 170)], 15.0, 241, 5.5, 9, 45.0, 0.25)


@lru_cache(maxsize=1)
def blasieholmen() -> Land:
    pts = [(315, 262), (352, 330), (356, 420), (330, 540), (300, 700), (60, 720), (-10, 560), (-20, 430), (30, 330), (110, 262), (215, 232)]

    def h(d, x, y):
        flat = np.where(d < 0, 0.30 * d, 0.055 * np.minimum(d, 34) + 0.35 * ease(0, 2.0, d))
        return flat + 4.2 * ease(45, 140, d) * (0.2 + 1.2 * noise(x / 40, y / 40, 263, 2.0)) + 0.3 * (noise(x / 6, y / 6, 264, 2.0) - 0.5) * (d > 1)
    return Land(pts, (165, 470), h, 4.0, None, (-6, -2, 0, 1.5, 4, 8, 13, 19, 26, 34, 44), 6, True, 6.0, 261,
                grass=lambda x, y, z, fl, d: 0.75 * ease(12, 40, d) + 0.2, bare=lambda x, y, z, d: np.maximum(ease(2, 5, d) * (1 - 0.8 * ease(30, 60, d)) * (x > 180), 1.0 * (np.hypot(x - 280, y - 372) < 62) * (z > -0.5)))


@lru_cache(maxsize=1)
def djurgarden() -> Land:
    shore = [(2700, 900), (1700, 640), (1150, 520), (930, 380), (862, 230), (905, 60), (975, -110), (1090, -260), (1230, -345), (1420, -390), (1640, -430), (1900, -545), (2150, -590), (2500, -560), (3000, -470), (3700, -330)]
    back = [(2700, 850), (2000, 480), (1600, 330), (1500, 270), (1500, 180), (1540, 100), (1580, 40), (1640, 0), (1700, 0), (1780, 0), (1900, 0), (2050, 0), (2200, 0), (2500, 0), (3000, 0), (3700, -60)]

    def h(d, x, y):
        return np.where(d < 0, 0.4 * d, 0) + (1 - np.exp(-np.maximum(d, 0) / 70)) * (6 + 24 * noise(x / 210, y / 210, 283, 3.0)) + 1.6 * (noise(x / 13, y / 13, 284, 2.0) - 0.42) * ease(1, 6, d)
    return Land(shore, back, h, 8.0, None, (-6, -2, 0, 1.5, 4, 8, 14, 22, 34, 50), 9, False, 16.0, 281, grass=lambda x, y, z, fl, d: fl * (0.35 + 0.7 * ease(8, 24, d)))


@lru_cache(maxsize=1)
def _isles() -> dict:
    """Name -> (land, its pieces): the islands with their trees and few houses."""
    out = {}

    def grown(name, land, trees, kinds, houses=0, seed=0, fine=2, key=None, tall=(7, 14), lo=8.0, avoid=None, lines=(), groves=0.0):
        rng = np.random.default_rng(seed)
        g = land.grid.reshape(-1, 3)
        dry = g[(g[:, 2] > 1.6)]
        parts = _parts(land.mesh, key, lines) if key else {0: land.mesh}
        cells = {k: [m] for k, m in parts.items()}
        at = lambda x, y: key(x, y) if key else 0
        leafy = fine if callable(fine) else lambda x, y: fine
        spots = []
        if land.grid[0, -1, 0] == land.grid[5, -1, 0]:                                 # a clump on the middle, where the rings of the ground meet
            for _ in range(9):
                x, y = land.grid[0, -1, :2] + rng.normal(0, 7, 2)
                cells.setdefault(at(x, y), []).append(tree(rng, (x, y, land.at(x, y) - 0.2), rng.uniform(*tall), str(rng.choice(kinds)), leafy(x, y)))
        for q in range(houses + trees):
            for _ in range(30):
                x, y = dry[rng.integers(len(dry))][:2] + rng.uniform(-6, 6, 2)
                if q > houses + 9 and rng.random() < groves:                              # most trees stand near another one
                    x, y = np.array(spots[houses + int(rng.integers(len(spots) - houses))][:2]) + rng.normal(0, 11, 2)
                z = land.at(x, y)
                near = min((math.hypot(x - a, y - b) for a, b, r in spots), default=99)
                if z > 1.5 and near > (8 if q < houses else 4) and not (avoid and avoid(x, y)) and np.hypot(land.p[:, 0] - x, land.p[:, 1] - y).min() > lo:
                    break
            else:
                continue
            spots.append((x, y, 1))
            if q < houses:
                m = house(rng.uniform(7, 13), rng.uniform(5, 6.5), rng.uniform(2.7, 4.2), int(rng.integers(999)), "logs", np.array(LOGS if rng.random() < 0.7 else (0.175, 0.078, 0.058)) * rng.uniform(0.8, 1.3), "shingles", chimneys=1, below=2.0)
                cells.setdefault(at(x, y), []).append(m.moved(rotation(rng.uniform(0, 180)), (x, y, z)))
            else:
                cells.setdefault(at(x, y), []).append(tree(rng, (x, y, z - 0.15), rng.uniform(*tall), str(rng.choice(kinds)), leafy(x, y)))
        n = {"beckholmen": 90, "kastellholmen": 70, "lustholmen": 150, "djurgarden": 50}.get(name, 0)
        for q in range(2 * n):                                                          # juniper and sallow in the hollows; stones the ice left
            i = int(rng.integers(len(land.p)))
            d0 = rng.uniform(9, 60) if q < n else rng.exponential(5.0)
            x, y = land.p[i] + land.u[i] * d0
            z = land.at(x, y)
            if q < n and z > 1.5:
                cells.setdefault(at(x, y), []).append(tree(rng, (x, y, z - 0.15), rng.uniform(0.7, 2.4), "bush", 1 if name[0] in "bk" else 0))
            elif q >= n and z > -0.3:
                r = min(1.3, 0.18 + rng.exponential(0.25))
                cells.setdefault(at(x, y), []).append(grounded(boulder(rng, r).moved(None, (x, y, z + 0.1 * r))))
        out[name] = {k: Kit().add(*v).mesh() for k, v in cells.items()}
    grown("beckholmen", beckholmen(), 34, ["birch", "pine", "pine", "oak"], 3, 5, 1, tall=(5, 11), lo=11)
    grown("kastellholmen", kastellholmen(), 26, ["birch", "pine", "oak"], 1, 6, 1, tall=(5, 11), lo=12)
    grown("lustholmen", lustholmen(), 90, ["oak", "oak", "birch", "pine"], 5, 7, 0, tall=(8, 15), key=lambda x, y: 0 if y > 60 else 1 if y > -120 else 2, lo=9, lines=[(1, 60), (1, -120)])
    grown("blasieholmen", blasieholmen(), 40, ["birch", "oak"], 44, 8, 0, tall=(6, 11), lo=30, avoid=lambda x, y: x > 205 and 235 < y < 470 or x > 185 and 325 < y < 420, key=lambda x, y: 0 if y < 480 else 1, lines=[(1, 480)])
    near = lambda x, y: 1 if math.hypot(x - 1470, y + 460) < 260 else 0       # where she comes up and is docked in 1961
    grown("djurgarden", djurgarden(), 320, ["oak", "oak", "oak", "oak", "birch", "birch", "pine", "spruce"], 9, 9, near, lambda x, y: int(np.searchsorted([1150, 1500, 1950, 2500], x)), (10, 19), 14, avoid=lambda x, y: math.hypot(x - 1449, y + 438) < 80, lines=[(0, q) for q in (1150, 1500, 1950, 2500)], groves=0.72)
    return out


# ------------------------------------------------------------------------------------------------------------- the far shores
@lru_cache(maxsize=1)
def _far() -> dict:
    """Riddarholmen, Norrmalm, the east bank of the bay, and the wooded hills that close the view."""
    out, rng = {}, np.random.default_rng(77)
    r = _isle((-650, -170), [(0, 95), (45, 130), (90, 190), (135, 130), (180, 95), (225, 120), (270, 185), (315, 130)], 5.0, 301, 7.0, 5)
    ms = [r.mesh]
    for q in range(20):
        a = rng.uniform(0, 2 * np.pi)
        x, y = -650 + 62 * math.cos(a), -170 + 115 * math.sin(a)
        ms.append(house(rng.uniform(12, 22), rng.uniform(8, 11), rng.uniform(6, 13), q, "wall", PLASTER[q % 7], "tiles", "stepped").moved(rotation(rng.uniform(0, 180)), (x, y, r.at(x, y))))
    ms += [house(52, 20, 14, 705, "brick", BRICK, "copper", "stepped", 0, 0, 5.5).moved(None, (-640, -170, 4)), _square(5.2, 0, 40, 45, 25, BRICK).moved(None, (-672, -170, 4))]
    out["riddarholmen"] = Kit().add(*ms).mesh()
    shore = [(-1500, 420), (-900, 300), (-500, 330), (-200, 352), (-60, 380), (-30, 560), (60, 760), (330, 760), (420, 640), (560, 560), (800, 610), (1000, 690), (1500, 800), (2600, 1000)][::-1]
    h = lambda d, x, y: np.where(d < 0, 0.4 * d, 0) + 9 * (1 - np.exp(-np.maximum(d, 0) / 160)) + 26 * ease(200, 1500, d) * noise(x / 500, y / 500, 321, 2.0) + 0.5 * ease(0, 3, d)
    n = Land(shore, [(q[0], 2600) for q in shore], h, 14.0, None, (-6, 0, 2, 8, 20, 45, 90), 9, False, 14.0, 323, grass=lambda x, y, z, fl, d: 0.7 + 0 * x, bare=lambda x, y, z, d: 0.75 * (d < 260) * (x < 60))
    parts = _parts(n.mesh, lambda x, y: 0 if x < -300 else 1 if x < 450 else 2, [(0, -300), (0, 450)])
    cells = {k: [m] for k, m in parts.items()}
    for q in range(330):
        x = rng.uniform(-1200, 700)
        y = np.interp(x, [s[0] for s in shore[::-1]], [s[1] for s in shore[::-1]]) + rng.uniform(16, 60 if x > 450 else 430)
        if 0 < x < 420:
            continue
        m = house(rng.uniform(8, 15), rng.uniform(5.5, 8), rng.uniform(3, 6.5), q, *(("logs", np.array(LOGS) * rng.uniform(0.8, 1.4), "shingles") if rng.random() < 0.8 else ("wall", PLASTER[q % 7], "tiles")))
        cells[0 if x < -300 else 1 if x < 450 else 2].append(m.moved(rotation(rng.choice([0, 90]) + rng.uniform(-8, 8)), (x, y, n.at(x, y))))
    for q, (y, a, b) in enumerate(((1050, -1400, 1500), (700, 700, 2100), (1700, -1400, 2300))):
        line = np.array([(x, y + 130 * math.sin(x / 260 + q)) for x in np.linspace(a, b, 16)])
        for k, m in _parts(forest(line, 330, 12, lambda x, y: np.nan_to_num(n.z(x, y)), 700 + q, 17.0, 9), lambda x, y: 0 if x < -300 else 1 if x < 450 else 2).items():
            cells[k].append(m)
    x, y = -520, 640                                                                  # Saint Clare's
    cells[0] += [house(44, 18, 12, 706, "brick", BRICK, "copper", "stepped", 0, 0, 5.0).moved(None, (x, y, n.at(x, y))), _square(4.6, 0, 30, 34, 27, BRICK).moved(None, (x - 24, y, n.at(x, y)))]
    for k, v in cells.items():
        out[("norrmalm", k)] = Kit().add(*v).mesh()
    hills = [(5200, -2400), (5600, -1300), (5400, -500), (4600, 100), (4700, 900), (4300, 1700), (3300, 2300), (2000, 2800), (600, 3000), (-900, 3000), (-2300, 2600), (-3300, 1500), (-3600, 200), (-3200, -1000), (-2400, -2100)]
    ring = _curve(np.array(hills, float), 24.0)
    for q in range(6):                                                               # all round but the east, where the water runs out of sight
        i, j = len(ring) * q // 6, min(len(ring), len(ring) * (q + 1) // 6 + 1)
        out[("hills", q)] = _hill(ring, 340, i, j)
    out[("hills", 99)] = _hill(_curve(np.array([(4300, -1250), (4450, -700), (4250, -300)], float), 24.0), 361, high=16)
    return out


def _hill(p, seed, i=0, j=None, high=30.0) -> Mesh:
    """Wooded hills along the line ``p`` (its points ``i`` to ``j``), from the shore out to the horizon."""
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    nn = np.stack([t[:, 1], -t[:, 0]], 1)
    nn *= np.where((nn * (p - [600, 300])).sum(1) < 0, -1, 1)[:, None]
    out = p - [600, 300]
    out = out / np.linalg.norm(out, axis=1, keepdims=True)
    s = np.arange(len(p)) * 24.0
    prof = np.array([0, 6, 40, 110, 200, 320, 900, 2600, 60000])
    top = high * (0.45 + 1.1 * noise(s / 420, 0.5, seed, 3.0))
    rng = np.random.default_rng(seed)
    z = top[:, None] * np.array([0, 0.05, 0.4, 0.75, 1.0, 1.02, 1.0, 1.1, 1.2]) + np.array([0, 9, 11, 11, 12, 12, 12, 14, 14]) * rng.uniform(0.7, 1.15, (len(p), 9))
    z[:, 0] = -1.0
    k = ease(200, 1500, prof)[None, :, None]                                        # far out they spread like a fan, so that none cross
    g = np.dstack([p[:, None] + (nn[:, None] * (1 - k) + out[:, None] * k) * prof[None, :, None], z])[i:j]
    m = surface(g, (0.072, 0.092, 0.056), 0.0)
    m.n *= np.where(m.n[:, 2:] < 0, -1, 1)
    m.o, m.m[:] = m.v * 0.22, _NUM["leaves"]
    m.c = m.c * rng.uniform(0.8, 1.25, (len(m.c), 1))
    return m


# --------------------------------------------------------------------------------------------------------------- people, 1620s
WOOLS = [(0.070, 0.062, 0.058), (0.13, 0.098, 0.075), (0.20, 0.145, 0.095), (0.095, 0.105, 0.130), (0.26, 0.205, 0.135), (0.20, 0.085, 0.065), (0.125, 0.130, 0.092), (0.30, 0.255, 0.195), (0.165, 0.155, 0.145), (0.085, 0.100, 0.130), (0.235, 0.155, 0.090)]
LINEN, SKIN, FELT = (0.66, 0.63, 0.56), (0.56, 0.385, 0.295), [(0.05, 0.045, 0.042), (0.12, 0.092, 0.07), (0.20, 0.175, 0.15), (0.09, 0.075, 0.065)]


def _cloth(m: Mesh, seed, deep=0.4, around=1.0) -> Mesh:
    """Dress a mesh in wool: ``deep``, 0 to 1, how deep its folds are."""
    m.o = np.stack([np.arctan2(m.v[:, 1], m.v[:, 0] + 1e-6) * around + 9, np.full(len(m.v), int(seed) + min(0.95, deep)), m.v[:, 2]], 1)
    m.m[:], m.s[:] = _NUM["cloth"], 0.0
    return m


def loft(rings, color, k=12, part=None, wave=None) -> Mesh:
    """A body from level rings (x, y, z, half its depth, half its width); ``part``: only these angles, (from, to); ``wave(angle, share of the way
    down the rings)``: how much wider it is there."""
    th = np.linspace(*(part or (0, 2 * np.pi)), k + 1)
    q = np.asarray(rings, float)
    r = 1.0 if wave is None else wave(th[None], np.linspace(0, 1, len(q))[:, None])
    return surface(np.dstack([q[:, :1] + r * q[:, 3:4] * np.cos(th), q[:, 1:2] + r * q[:, 4:5] * np.sin(th), np.repeat(q[:, 2:3], k + 1, 1)]), color, 0.0)


def tube(pts, radii, color, k=8, flat=1.0) -> Mesh:
    """A limb or a sleeve through these points, closed at its far end."""
    p, r = np.asarray(pts, float), np.asarray(radii, float)
    d = np.gradient(p, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    s = np.cross(d, [1.0, 0.13, 0.07] if abs(d[0, 0]) < 0.8 else [0.1, 0, 1.0])
    s /= np.linalg.norm(s, axis=1, keepdims=True)
    u = np.cross(d, s)
    th = np.linspace(0, 2 * np.pi, k + 1)
    g = p[:, None] + r[:, None, None] * (np.cos(th)[None, :, None] * s[:, None] * flat + np.sin(th)[None, :, None] * u[:, None])
    m = surface(np.concatenate([g, np.repeat(p[-1:, None] + 0.35 * r[-1] * d[-1:, None], k + 1, 1)]), color, 0.0)
    out = m.v - np.repeat(np.concatenate([p, p[-1:]]), k + 1, 0)
    m.n = out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-9)
    return m


def _head(rng, who, woman, skin, fine) -> Mesh:
    """A head with its hair and what is worn on it; the chin at z = 0, facing +x."""
    n = 12 if fine else 7
    pick = lambda a: np.array(a[rng.integers(len(a))]) * rng.uniform(0.85, 1.2)
    rings = [(.040, 0, .000, .020, .020), (.034, 0, .010, .046, .040), (.022, 0, .045, .067, .057), (.012, 0, .090, .083, .067), (.007, 0, .130, .089, .072), (0, 0, .170, .087, .072), (-.005, 0, .205, .070, .059), (-.008, 0, .232, .022, .020)]
    m = loft(rings if fine else rings[1::2] + rings[-1:], skin, n)
    x, y, z = m.v.T
    red = np.exp(-(((z - 0.075) / 0.028) ** 2 + ((np.abs(y) - 0.042) / 0.025) ** 2)) * (x > 0.02)                    # cheeks
    eye = np.exp(-(((z - 0.127) / 0.015) ** 2 + ((np.abs(y) - 0.034) / 0.020) ** 2)) * (x > 0.03)                     # sockets
    m.c = m.c * (1 + red[:, None] * [0.10, -0.14, -0.16]) * (1 - 0.40 * eye[:, None]) * (1 - 0.18 * (z < 0.02))[:, None]
    ms = [m]
    if fine:
        v = np.array([[.094, 0, .138], [.092, .013, .092], [.092, -.013, .092], [.118, 0, .096]])                      # the nose
        ms.append(Mesh(v[[0, 1, 3, 0, 3, 2, 1, 2, 3]], np.arange(9).reshape(3, 3), np.repeat([[.6, .75, .2], [.6, -.75, .2], [.4, 0, -.9]], 3, 0), np.tile(skin * 1.02, (9, 1)), np.zeros(9)))
        for sy in (-1, 1):                                                             # eyes, and brows over them
            for z0, z1, w, dark in ((.120, .129, .012, 0.13), (.142, .147, .017, 0.45)):
                q = [(.0905 - .10 * abs(y0) + .003, y0, z_) for y0, z_ in ((sy * .034 - w, z0), (sy * .034 + w, z0), (sy * .034 + w, z1), (sy * .034 - w, z1))]
                ms.append(Mesh(np.array(q), np.array([[0, 1, 2], [0, 2, 3]]), np.tile([1.0, 0, 0], (4, 1)), np.tile(skin * dark, (4, 1)), np.zeros(4)))
        q = [(.0905, y0, z_) for y0, z_ in ((-.020, .057), (.020, .057), (.020, .062), (-.020, .062))]
        ms.append(Mesh(np.array(q), np.array([[0, 1, 2], [0, 2, 3]]), np.tile([1.0, 0, 0], (4, 1)), np.tile(skin * [.62, .45, .45], (4, 1)), np.zeros(4)))
    hair = pick([(0.13, 0.085, 0.052), (0.27, 0.19, 0.105), (0.33, 0.25, 0.15), (0.065, 0.05, 0.04), (0.36, 0.34, 0.31)])
    sd, shag = int(rng.integers(90)), rng.uniform(0, 6)
    rough = lambda a, u: 1 + 0.05 * u * np.sin(7 * a + shag) + 0.03 * u * np.sin(13 * a + 2 * shag)
    if not woman:
        long = rng.uniform(-0.035, 0.05) if who == "man" else rng.uniform(0.0, 0.07)
        ms.append(_cloth(loft([(-.008, 0, .238, .020, .018), (-.008, 0, .205, .083, .070), (-.010, 0, .150, .100, .084), (-.014, 0, .080, .100, .086), (-.020, 0, long, .094, .086)], hair, 10 if fine else 6, (0.95, 2 * np.pi - 0.95), rough), sd, 0.8, 2.0))
        ms.append(_cloth(loft([(-.008, 0, .243, .010, .010), (-.006, 0, .236, .045, .040), (-.004, 0, .212, .080, .068), (-.001, 0, .180, .0925, .076)], hair, n, None, rough), sd, 0.6, 2.0))
        if who == "man" and rng.random() < 0.7:                                        # a pointed beard, moustaches
            ms.append(_cloth(loft([(.022, 0, .070, .073, .060), (.028, 0, .035, .064, .052), (.040, 0, .000, .046, .038), (.056, 0, -.028, .020, .016)], hair * 0.9, 6, (-1.0, 1.0)), sd, 0.7, 2.0))
    wear = rng.random()
    if woman and wear < 0.80:                                                           # a coif of linen, tied or loose at the nape
        fall = -.05 if rng.random() < 0.4 else .02
        ms.append(_cloth(loft([(-.010, 0, .247, .020, .018), (-.010, 0, .222, .076, .066), (-.008, 0, .165, .108, .090), (-.012, 0, .095, .110, .092), (-.022, 0, fall, .092, .088 + (.03 if fall < 0 else 0))], np.array(LINEN) * rng.uniform(0.75, 1.0), 12 if fine else 7, (0.88, 2 * np.pi - 0.88)), sd, 0.5, 2.0))
        ms.append(_cloth(loft([(-.008, 0, .248, .010, .010), (-.006, 0, .240, .050, .044), (-.003, 0, .214, .086, .074), (0.0, 0, .178, .0965, .080)], np.array(LINEN) * 0.9, n), sd, 0.3, 2.0))
    elif woman:
        ms.append(_cloth(loft([(-.010, 0, .240, .020, .018), (-.008, 0, .205, .084, .072), (-.010, 0, .140, .102, .086), (-.020, 0, .060, .092, .080), (-.040, 0, .020, .050, .050)], hair, 10 if fine else 6, (0.92, 2 * np.pi - 0.92), rough), sd, 0.6, 2.0))
        ms.append(_cloth(loft([(-.008, 0, .245, .010, .010), (-.006, 0, .238, .045, .040), (-.004, 0, .212, .080, .068), (-.001, 0, .186, .0925, .076)], hair, n), sd, 0.6, 2.0))
    if wear < 0.90 if not woman else wear < 0.28 or wear > 0.88:
        b = {"man": rng.uniform(0.18, 0.225), "worker": rng.uniform(0.115, 0.17), "child": 0.15}.get(who, 0.185)      # brims were wide, crowns middling high
        h = rng.uniform(0.105, 0.155) if who == "man" else rng.uniform(0.075, 0.11)
        felt, ph = pick(FELT), rng.uniform(0, 6.28)
        k = 14 if fine else 8
        th = np.linspace(0, 2 * np.pi, k + 1)
        rows = [(b, -0.004), (b * 0.985, 0.006), (0.118, 0.012), (0.106, 0.045), (0.098, 0.75 * h), (0.080, h), (0.004, h + 0.004)]
        g = np.array([np.stack([r * 1.06 * np.cos(th), 0.94 * r * np.sin(th), z_ + (0.018 * np.sin(2 * th + ph) + 0.008 * np.sin(3 * th)) * max(0.0, (r - 0.10) / 0.1)], 1) for r, z_ in rows])
        hat = surface(g, felt, 0.0)
        hat.c[2 * (k + 1):3 * (k + 1)] *= 0.55                                          # the band
        parts = [_cloth(hat, sd, 0.15)]
        if who == "man" and rng.random() < 0.28:
            f = tube([(-0.02, 0.105, 0.03), (-0.10, 0.13, 0.085), (-0.20, 0.13, 0.075), (-0.27, 0.11, 0.03)], [0.012, 0.030, 0.026, 0.008], pick([(0.62, 0.58, 0.50), (0.33, 0.07, 0.055), (0.52, 0.42, 0.18)]), 5, 0.4)
            parts.append(f)
        ms.append(Mesh.join(*parts).moved(rotation(0, float(rng.normal(-3, 4)), float(rng.normal(0, 5))), (-0.006, 0, 0.176)))
    return Mesh.join(*ms)


def person(rng, who=None, pose="stand", tall=None, stride=0.0, fine=True) -> tuple:
    """Somebody in the clothes of the 1620s, facing +x: (the body, the arm that waves or None, that arm's shoulder).  ``who``: man, woman, child,
    worker, rower; ``pose``: stand, wave, point, sit, work, or armless (the arms are somebody else's business); ``fine``: for a camera within 40 m."""
    who = who or str(rng.choice(["man", "woman", "worker", "child"], p=[0.42, 0.33, 0.16, 0.09]))
    pick = lambda a: np.array(a[rng.integers(len(a))]) * rng.uniform(0.85, 1.2)
    coat, under, sd = pick(WOOLS), pick(WOOLS), int(rng.integers(90))
    parts, k = [], 12 if fine else 7
    sit = pose == "sit"
    hip = 0.42 if sit else 0.90
    z = hip - 0.90
    woman = who == "woman" or (who == "child" and rng.random() < 0.5)
    lean = 0.28 if pose == "work" else rng.normal(0.02, 0.025)
    side_, turn = float(rng.choice([-1, 1])), 0.0 if sit or pose == "work" else rng.uniform(-14, 14)
    sway = 0.0 if sit else 0.030 * side_ * rng.uniform(0.3, 1.2)                         # the weight on one leg, the shoulders the other way
    put = lambda m, deep=0.3, around=1.0: parts.append(_cloth(m, sd, deep, around))
    def limb(to, pts, r, c, deep=0.4):
        if fine:                                                                        # bent, not broken
            from scipy.interpolate import PchipInterpolator
            u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.asarray(pts, float), axis=0), axis=1))]
            w = np.sort(np.r_[u, 0.5 * (u[1:] + u[:-1])])
            bend = np.asarray(PchipInterpolator(u, np.asarray(pts, float))(w))
            bend[1:-1] = 0.25 * bend[:-2] + 0.5 * bend[1:-1] + 0.25 * bend[2:]
            pts, r = bend, PchipInterpolator(u, r)(w)
        to.append(_cloth(tube(pts, r, c, 8 if fine else 5), sd, deep, 1.0))
    if woman and not sit:
        w, ph, folds = rng.uniform(0.86, 1.10), rng.uniform(0, 6.28), int(rng.integers(6, 9))
        ruck = lambda a, u: 1 + u ** 0.8 * (0.060 * np.sin(folds * a + ph) + 0.030 * np.sin((folds + 4) * a + 2.1 * ph))
        rows = [(0, sway * 0.6, 1.06, .112, .142), (0, sway, 0.99, .150, .190), (0, sway, 0.90, .185 * w, .225 * w), (0.01, 0.8 * sway, 0.55, .235 * w, .275 * w), (0.01, 0.4 * sway, 0.25, .275 * w, .315 * w), (0.01, 0, 0.02, .300 * w, .340 * w)]
        put(loft(rows, under, 22 if fine else 11, None, ruck), 0.75, 1.0)
        if rng.random() < 0.65:                                                        # an apron, on the front of it
            low = int(rng.choice([4, 5]))
            put(loft([(a + 0.004, b, c, d + 0.012, e + 0.012) for a, b, c, d, e in rows[:low]], np.array(LINEN) * rng.uniform(0.55, 0.95) * (1 if rng.random() < 0.7 else np.array([0.5, 0.6, 0.8])), 9 if fine else 5, (-0.95, 0.95), lambda a, u: ruck(a, u * (low - 1) / 5)), 0.6)
    else:
        hose = pick([(0.27, 0.245, 0.205), (0.10, 0.095, 0.095), (0.20, 0.085, 0.065), (0.36, 0.325, 0.265), (0.16, 0.15, 0.13)])
        wide = rng.uniform(0.95, 1.15)
        ahead = 0.0 if stride else rng.uniform(0.0, 0.11) * rng.choice([-1, 1])
        for side in (-1, 1):
            y, s = 0.088 * side, 0.30 * stride * side + ahead * side
            if sit:
                limb(parts, [(-0.02, y, hip + 0.05), (0.22, 1.35 * y, hip + 0.09), (0.44, 1.6 * y, hip + 0.06)], [0.105, 0.105, 0.080], under, 0.6)
                limb(parts, [(0.44, 1.6 * y, hip + 0.06), (0.49, 1.6 * y, 0.26), (0.50, 1.6 * y, 0.08)], [0.062, 0.055, 0.038], hose, 0.15)
                foot = (0.50, 1.6 * y, 0.0)
            else:                                                                     # full breeches gathered at the knee, stockings, shoes
                yy, yk = y + sway, 1.15 * y + 0.5 * sway
                limb(parts, [(0, 0.7 * yy, 1.01), (0, yy, 0.94), (0.25 * s, 1.08 * yy, 0.82), (0.45 * s + 0.01, yk, 0.66), (0.55 * s + 0.015, yk, 0.54), (0.60 * s + 0.01, yk, 0.49)], [0.070, 0.100 * wide, 0.116 * wide, 0.122 * wide, 0.098 * wide, 0.062], under, 0.65)
                limb(parts, [(0.60 * s + 0.01, yk, 0.52), (0.72 * s - 0.012, 1.15 * y, 0.34), (0.95 * s - 0.01, 1.15 * y, 0.08)], [0.056, 0.060, 0.036], hose, 0.15)
                foot = (s, 1.18 * y, 0.0)
            t_ = math.radians(16 * side)
            d = np.array([math.cos(t_), math.sin(t_), 0])
            shoe = tube([np.array(foot) + d * q + [0, 0, h] for q, h in ((-0.06, 0.045), (0.02, 0.055), (0.11, 0.035), (0.17, 0.028))], [0.038, 0.044, 0.040, 0.026], np.array((0.055, 0.045, 0.037)), 7 if fine else 5)
            shoe.v[:, 2] = np.maximum(shoe.v[:, 2], foot[2] + 0.004)
            parts.append(shoe)
    # from here up everything is turned and leans together: ``upper``
    legs, parts = parts, []
    low = z + (0.86 if not woman else 0.97)
    body = [(0, 0.9 * sway, low, .172, .212), (0, 0.85 * sway, z + 0.97, .142, .176), (0, 0.8 * sway, z + 1.05, .114, .148), (0.004, 0.4 * sway, z + 1.17, .128, .166), (0.006, 0, z + 1.29, .132, .184), (0.0, 0, z + 1.375, .112, .176), (-0.006, 0, z + 1.435, .078, .122), (-0.008, 0, z + 1.475, .054, .066)]
    if woman:
        body[0] = (0, 0.8 * sway, low, .124, .158)
        del body[1]
        body[3] = (0.018, 0, z + 1.28, .140, .170)
    fat = rng.uniform(0.0, 0.22) if who in ("man", "woman") and rng.random() < 0.35 else 0.0
    body = [(a + 0.05 * fat, b, c, d * (1 + fat), e * (1 + 0.7 * fat)) for a, b, c, d, e in body[:4]] + body[4:]
    put(loft(body, coat, 14 if fine else 8), 0.22)
    cape = who in ("man", "woman") and rng.random() < (0.42 if who == "man" else 0.30) and pose not in ("work", "armless", "sit")
    skin = np.array(SKIN) * rng.uniform(0.82, 1.08)
    parts.append(tube([(-0.008, 0, z + 1.44), (0.0, 0, z + 1.54)], [0.052, 0.047], skin * 0.85, 8 if fine else 5))
    if who != "worker" or rng.random() < 0.3:                                             # a falling collar, or a kerchief over the shoulders
        ln = np.array(LINEN) * rng.uniform(0.75, 1.0)
        put(loft([(-0.004, 0, z + 1.505, .054, .056), (-0.004, 0, z + 1.475, .078, .090), (0.0, 0, z + (1.41 if not woman else 1.37), .128, .172 if not woman else .186)], ln, k), 0.35)
    if cape:
        ph, low = rng.uniform(0, 6.28), z + rng.uniform(0.40, 0.72)
        ruck = lambda a, u: 1 + 0.085 * u * np.sin(6 * a + ph) + 0.04 * u * np.sin(11 * a + 2 * ph)
        gap = rng.uniform(0.75, 1.25)
        put(loft([(-0.014, 0, z + 1.475, .075, .080), (-0.016, 0, z + 1.425, .115, .165), (-0.014, 0, z + 1.30, .175, .232), (-0.02, 0, z + 1.02, .215, .262), (-0.03, 0, low, .250, .290)], pick(WOOLS) * 0.85, 16 if fine else 9, (gap, 2 * np.pi - gap), ruck), 0.7)
        if who == "man":
            put(loft([(-0.014, 0, z + 1.495, .062, .068), (-0.016, 0, z + 1.44, .130, .178), (-0.018, 0, z + 1.38, .158, .212)], pick(WOOLS) * 0.7, k, (gap - 0.1, 2 * np.pi - gap + 0.1)), 0.3)
    look_ = float(np.clip(rng.normal(0, 17), -45, 45)) if pose != "work" else 0.0
    parts.append(_head(rng, who, woman, skin, fine).moved(rotation(look_, float(rng.normal(-2, 4)), float(rng.normal(0, 4))), (0.012, 0, z + 1.512)))
    arm = None
    sleeve = coat if rng.random() < 0.75 else np.array(LINEN) * 0.75
    both = str(rng.choice(["hang", "clasp", "fold", "hip", "hang"]))
    for side in (-1, 1):
        if pose == "armless":
            break
        a = np.array([0.0, 0.176 * side, z + 1.385])
        lift = side < 0 and pose in ("wave", "point")
        to = [] if lift else parts
        if sit:
            el, ha = a + [0.16, 0.07 * side, -0.22], a + [0.44, -0.01 * side, -0.22]
        elif pose == "work":
            el, ha = a + [0.18, 0.07 * side, -0.22], a + [0.42, -0.06 * side, -0.38]
        elif lift and pose == "point":
            el, ha = a + [0.25, -0.06, 0.00], a + [0.51, -0.02, 0.09]
        elif lift:
            up = rng.uniform(-0.05, 0.12)
            el, ha = a + [0.06, -0.16, 0.16 + up], a + [0.10, -0.15, 0.42 + up]
        else:
            how = both if rng.random() < 0.8 else "hang"
            j = rng.normal(0, 0.018, 3)
            if how == "clasp":                                                          # hands together before the belly
                el, ha = a + [0.04, 0.085 * side, -0.27] + j, np.array([0.20, 0.035 * side, z + 1.03])
            elif how == "fold":                                                         # arms crossed
                el, ha = a + [0.08, 0.075 * side, -0.25] + j, np.array([0.185, -0.075 * side, z + 1.165 + 0.02 * side])
            elif how == "hip" and side == side_:
                el, ha = a + [-0.08, 0.19 * side, -0.24] + j, np.array([0.05, 0.175 * side, z + 1.03])
            else:
                el = a + [-0.03 - 0.15 * stride * side, 0.060 * side, -0.27] + j
                ha = el + [0.09 - 0.15 * stride * side, 0.010 * side, -0.215] + 0.5 * j
        d = (ha - el) / np.linalg.norm(ha - el)
        limb(to, [a + [0, -0.075 * side, 0.030], a + [0, -0.025 * side, 0.016], a + 0.14 * (el - a), 0.5 * a + 0.5 * el, el, 0.5 * el + 0.5 * ha, ha], [0.030, 0.056, 0.067, 0.062, 0.055, 0.050, 0.037], sleeve, 0.5)
        to.append(tube([ha - 0.035 * d, ha + 0.012 * d], [0.046, 0.041], np.array(LINEN) * (0.9 if who != "worker" else 0.6), 7 if fine else 5))
        to.append(tube([ha, ha + 0.055 * d, ha + 0.115 * d, ha + 0.155 * d], [0.026, 0.040, 0.034, 0.016], skin * 0.95, 6 if fine else 4, 0.6))
        if lift:
            if pose == "wave" and rng.random() < 0.45:                                   # a hat or a kerchief in the hand
                if rng.random() < 0.4:
                    p, u, w = ha + 0.11 * d, np.linspace(0, 1, 5)[:, None], np.linspace(-1, 1, 4)[None]
                    g = np.dstack([p[0] + 0.05 * np.sin(5 * u + 2 * w), p[1] - 0.30 * u + 0.02 * w, p[2] + 0.10 * w * (0.25 + u) - 0.16 * u ** 2 + 0.03 * np.sin(6 * u)])
                    to.append(_cloth(surface(g, np.array(LINEN) * 0.9, 0.0), sd, 0.5))
                else:
                    to.append(turned([(0.19, 0.0), (0.185, 0.010), (0.112, 0.014), (0.100, 0.07), (0.080, 0.12), (0.005, 0.125)], pick(FELT), 11).moved(rotation(0, float(rng.uniform(35, 80)), 0), ha + 0.15 * d))
            arm = (Mesh.join(*to), a)
    s = tall or (rng.uniform(0.60, 0.78) if who == "child" else rng.uniform(0.94, 1.06) * (0.94 if woman else 1.0))
    up = Mesh.join(*parts)
    r, foot = rotation(turn), np.array([0, 0, z + 0.95])
    slope = rotation(0, 0, float(-side_ * rng.uniform(0, 3)))

    def pose_(m):
        q = (m.v - foot) @ (r @ slope).T
        q[:, 0] += lean * np.maximum(q[:, 2], 0)
        return Mesh(q + foot, m.f, m.n @ (r @ slope).T, m.c, m.s, m.o, m.m)
    up = pose_(up)
    body = Mesh.join(*legs, up) if legs else up
    body.v = body.v * s
    if arm:
        q = pose_(Mesh(np.tile(arm[1], (3, 1)), np.zeros((0, 3), int), np.zeros((3, 3)), np.zeros((3, 3)), np.zeros(3))).v[0]
        a = pose_(arm[0])
        a.v = a.v * s
        arm = (a, q * s)
    return body, arm


class People:
    """Many people as one mesh, whose raised arms are turned for each moment, and who shift a little on their feet."""

    def __init__(self, rng, places, waving=0.3, who=None):
        """``places``: (x, y, z, heading) of each, and, if one likes, whether it will be seen from near."""
        bodies, arms, piv, ax, ph, rate, foot, shift = [], [], [], [], [], [], [], []
        for x, y, z, turn, *fine in places:
            u = rng.random()
            body, arm = person(rng, who, "wave" if u < waving else "point" if u < waving + 0.08 else "stand", fine=fine[0] if fine else True)
            r = rotation(turn)
            bodies.append(body.moved(r, (x, y, z)))
            own = (rng.uniform(0, 6.28), rng.uniform(0.35, 0.8), rng.uniform(0.004, 0.016), turn)
            foot += [(z, *own)] * len(body.v)
            if arm:
                m = arm[0].moved(r, (x, y, z))
                arms.append(m)
                n = len(m.v)
                shift += [(z, *own)] * n
                piv.append(np.tile(r @ arm[1] + (x, y, z), (n, 1)))
                ax.append(np.tile(r @ [1.0, 0, 0], (n, 1)))
                ph.append(np.full(n, rng.uniform(0, 6.28)))
                rate.append(np.full(n, rng.uniform(4.0, 7.0) if u < waving else 0.6))
        self.still = sum(len(b.v) for b in bodies)
        self.mesh = Mesh.join(*bodies, *arms)
        q = np.array(foot + shift)
        self.high, self.a, self.b, self.much = np.maximum(self.mesh.v[:, 2] - q[:, 0], 0), q[:, 1], q[:, 2], q[:, 3]
        self.way = np.stack([-np.sin(np.radians(q[:, 4])), np.cos(np.radians(q[:, 4])), 0 * self.a], 1)
        if arms:
            self.piv, self.ax, self.ph, self.rate = np.concatenate(piv), np.concatenate(ax), np.concatenate(ph), np.concatenate(rate)
            self.rel, self.nor = self.mesh.v[self.still:] - self.piv, self.mesh.n[self.still:].copy()

    def at(self, t: float) -> Mesh:
        m = self.mesh
        v, n = m.v.copy(), m.n
        if self.still < len(m.v):
            a = np.where(self.rate > 1, 0.38, 0.05) * np.sin(self.rate * t + self.ph) + np.where(self.rate > 1, -0.10, 0)
            rest = np.clip(np.sin(0.23 * t + 3 * self.ph) * 4 + 3.2, 0, 1)                    # they tire, and start again
            a = a * rest
            c, s = np.cos(a)[:, None], np.sin(a)[:, None]

            def turn(q):
                return q * c + np.cross(self.ax, q) * s + self.ax * (self.ax * q).sum(1, keepdims=True) * (1 - c)
            n = m.n.copy()
            v[self.still:], n[self.still:] = self.piv + turn(self.rel), turn(self.nor)
        v += (self.much * self.high * (np.sin(self.b * t + self.a) + 0.5 * np.sin(2.3 * self.b * t + 2 * self.a)))[:, None] * self.way
        return Mesh(v, m.f, n, m.c, m.s, m.o, m.m)


@lru_cache(maxsize=8)
def _people(kind: str) -> dict:
    """The crowd of one shore, by the piece of land it stands on."""
    rng = np.random.default_rng({"quay": 10, "cliff": 11, "island": 12}[kind])
    by = {}

    def stand(group, cell, x, y, z, turn):
        by.setdefault((group, cell), []).append((x, y, z, turn + rng.normal(0, 22), group == "city" and -115 < y < 75))
    if kind == "quay":
        n = 0
        while n < 230:                                                               # in knots of a few, thickest near the ship
            y0 = rng.choice([rng.normal(0, 38), rng.uniform(-430, 120)], p=[0.55, 0.45])
            deep = 1.0 + rng.exponential(2.2)
            for _ in range(int(rng.integers(2, 7))):
                y, d = y0 + rng.normal(0, 1.1), deep + abs(rng.normal(0, 0.9))
                if -560 < y < 150 and d < 8.8:
                    stand("city", _city_key(-30.0, y), float(quay_x(y)) - d, y, QUAY_Z, 0)
                    n += 1
    elif kind == "cliff":
        land = soder_land()
        for _ in range(26):
            x0, d0 = rng.uniform(60, 830), rng.choice([rng.uniform(24, 31), rng.uniform(2.2, 4.5)], p=[0.72, 0.28])
            i = int(np.argmin(np.abs(land.p[:, 0] - x0)))
            for _ in range(int(rng.integers(2, 6))):
                x, y = land.p[i] + land.u[i] * (d0 + rng.uniform(-1, 1)) + [rng.normal(0, 1.4), 0]
                stand("soder", _soder_key(x, y), x, y, land.at(x, y) - 0.05, 80)
    else:
        for name, land, lo, hi, n in (("beckholmen", beckholmen(), 185, 330, 17), ("kastellholmen", kastellholmen(), 215, 325, 9)):
            c = land.grid[0, -1, :2]
            ang = np.degrees(np.arctan2(land.p[:, 1] - c[1], land.p[:, 0] - c[0])) % 360
            for _ in range(n):
                i = rng.choice(np.nonzero((ang > lo) & (ang < hi))[0])
                d0 = 4.5 + rng.exponential(4)
                for _ in range(int(rng.integers(2, 6))):
                    j = min(len(land.p) - 1, max(0, i + int(rng.integers(-1, 2))))
                    x, y = land.p[j] + land.u[j] * (d0 + rng.uniform(-1, 1)) + rng.normal(0, 0.4, 2)
                    z = land.at(x, y)
                    if z > 0.4:
                        stand(name, 0, x, y, z - 0.04, math.degrees(math.atan2(-land.u[j][1], -land.u[j][0])))
    return {k: People(rng, v) for k, v in by.items()}


def crowd(kind: str = "quay", t: float = 0.0) -> Mesh:
    """The people on the "quay", on the "cliff" (its brow and its foot) or on the "island" shores round the wreck, some of them waving.
    ``ordered(cam, t)`` has them standing among the houses already; use this only for a crowd drawn by itself."""
    return Mesh.join(*[p.at(t) for p in _people(kind).values()])


# ---------------------------------------------------------------------------------------------------------------- ships, boats
ANCHORED = [(150.0, -190.0, 205.0, 34.0), (118.0, -395.0, 188.0, 28.0), (560.0, -540.0, 215.0, 38.0), (-6.0, 262.0, 170.0, 24.0), (690.0, 90.0, 220.0, 30.0)]   # x, y, heading, length
MOORED = [(11.5, -262.0, 269.0, 26.0), (-4.5, -478.0, 262.0, 22.0)]
BOATS = [(75.0, -45.0, 240.0, "row"), (58.0, 40.0, 300.0, "row"), (105.0, -110.0, 200.0, "sail"), (300.0, -610.0, 10.0, "row"), (420.0, -760.0, 350.0, "sail"), (820.0, -640.0, 20.0, "row"),
         (1130.0, -700.0, 5.0, "sail"), (1240.0, -905.0, 40.0, "row"), (1435.0, -745.0, 200.0, "row"), (1480.0, -900.0, 170.0, "sail"), (180.0, -480.0, 120.0, "row"), (960.0, -880.0, 15.0, "row")]


@lru_cache(maxsize=16)
def ship(long: float = 34.0, seed: int = 0) -> Mesh:
    """A trading ship of the time at anchor, sails furled and topsail yards lowered: bow at +x, the water at z = 0."""
    rng = np.random.default_rng(300 + seed)
    k = Kit()
    L, B = long, long * 0.245
    e = 1e-3
    t = np.unique(np.r_[np.linspace(0, 0.70, 22), np.linspace(0.70, 0.94, 10), np.linspace(0.94, 1, 8), 0.17, 0.17 + e, 0.34, 0.34 + e, 0.80 - e, 0.80])
    n = len(t)
    half = B / 2 * (0.60 + 0.40 * ease(0, 0.36, t)) * np.maximum(0.004, 1 - np.clip((t - 0.62) / 0.38, 0, 1) ** 2.6) ** 0.62
    wale = L * (0.052 + 0.066 * np.abs(2 * (t - 0.52)) ** 2.3 * np.where(t < 0.52, 1.25, 0.95))          # the sheer
    rail = wale + L * 0.036 + L * 0.030 * (t < 0.34 + e / 2) + L * 0.026 * (t < 0.17 + e / 2) + L * 0.026 * (t > 0.80 - e / 2)
    rake = lambda z: 0.105 * L * np.clip((t - 0.66) / 0.34, 0, 1) ** 2.2 * np.clip(z / (0.15 * L), -0.2, 1.2) - 0.060 * L * np.clip((0.26 - t) / 0.26, 0, 1) ** 1.6 * np.clip(z / (0.2 * L), -0.1, 1.2)
    x0 = -L / 2 + 0.90 * L * t

    def at(f):
        """The side at the share ``f`` of its height: under 1 below the main wale, from 1 to 2 above it."""
        z = np.where(f <= 1, -1.0 + (wale + 1.0) * f, wale + (rail - wale) * (f - 1))
        round_ = 0.84 + 0.16 * np.sin(np.pi / 2 * np.clip((z + 1.0) / (wale + 1.0), 0, 1))
        lean = 1 - (0.10 + 0.10 * (t < 0.34)) * np.clip((z - wale) / (0.07 * L), 0, 1.5)
        tuck = 1 - 0.55 * ease(0.16, 0.0, t) * (1 - np.clip(z / np.maximum(wale, 0.1), 0, 1)) ** 1.3        # the run aft, narrow at the water
        return np.stack([x0 + rake(z), half * round_ * lean * tuck, z], 1)
    c = np.array((0.205, 0.148, 0.098)) * rng.uniform(0.85, 1.15)
    gay = [np.array(q) for q in ((0.245, 0.180, 0.085), (0.095, 0.145, 0.125), (0.235, 0.085, 0.062))][seed % 3]
    bands = ((np.linspace(-0.0, 0.42, 4), np.array((0.062, 0.052, 0.045)), 0.03), (np.linspace(0.42, 1.0, 6), c, 0.05), (np.linspace(1.0, 1.42, 3), c * 0.92, 0.05), (np.linspace(1.42, 1.66, 2), gay, 0.04), (np.linspace(1.66, 2.0, 3), c * 0.80, 0.04))
    for sg in (-1, 1):
        for fs, col, sh in bands:
            m = surface(np.stack([at(f) * [1, sg, 1] for f in fs], 1), col, sh)
            m.o = np.stack([m.v[:, 0], np.zeros(len(m.v)), np.tile(fs * 0.095 * L, n)], 1)       # planks that follow the sheer
            m.m[:] = _NUM["strakes"]
            k.add(m)
        for f, r, col in ((0.72, 0.085, c * 0.42), (1.0, 0.11, c * 0.40), (1.42, 0.07, c * 0.5), (2.0, 0.085, c * 0.62)):          # wales, and the rail
            q = at(f) * [1, sg, 1] + [0, 0.05 * sg, 0]
            for a, b in zip(q[::2], np.r_[q[2::2], q[-1:]]) if f < 2 else zip(q, q[1:]):
                k.add(beam(a, b, r, col, k=4, paint="plain"))
        for x in np.linspace(-0.10, 0.20, 4 if L > 27 else 0):                                 # a few ports, shut
            i = int(np.argmin(np.abs(t - (x + 0.5))))
            p = at(1.16)[i] * [1, sg, 1] + [0, 0.03 * sg, 0]
            k.add(block((0.72, 0.10, 0.66), p - [0, 0, 0.33], c * 0.70, "plain"))
    deck_z = rail - 0.95 - 0.2 * (t > 0.34) * (t < 0.80)                                    # decks, and the bulkheads where they step
    edge = at(1.6)[:, 1] * 0.97
    dk = np.stack([np.stack([x0 + rake(deck_z), sy * edge, deck_z], 1) for sy in (-1, -0.33, 0.33, 1)], 1)
    dm = surface(dk, (0.33, 0.275, 0.205), 0.02)
    dm.o, dm.m[:] = np.stack([dm.v[:, 0] + dm.v[:, 2], dm.v[:, 1], np.zeros(len(dm.v))], 1), _NUM["planks"]
    k.add(dm)
    # the flat stern: a counter, windows of the cabin, a painted board, a crowned taffrail, and the rudder
    tail = np.array([at(f)[0] for f in np.linspace(0, 2, 12)])
    m = surface(np.stack([tail * [1, -1, 1], tail * [1, 0, 1] - [0.12, 0, 0], tail], 1), c * 0.75, 0.04)
    m.o, m.m[:] = np.stack([m.v[:, 1], np.zeros(len(m.v)), m.v[:, 2]], 1), _NUM["strakes"]
    k.add(m)
    zt, bt = float(tail[-1, 2]), float(tail[-1, 1])
    back = lambda z: float(np.interp(z, tail[:, 2], tail[:, 0])) - 0.17
    for z, r, col in ((zt - 0.10 * L * 0.95, 0.10, c * 0.45), (zt - 0.052 * L, 0.09, c * 0.45), (zt, 0.10, gay)):
        w = float(np.interp(z, tail[:, 2], tail[:, 1]))
        k.add(beam((back(z), -w, z), (back(z), w, z), r, col, k=5, paint="plain"))
    crest = np.array([(back(zt), bt * math.cos(a), zt + 0.028 * L * math.sin(a)) for a in np.linspace(0, np.pi, 11)])
    k.add(surface(np.stack([crest, crest * [1, 1, 0] + [0, 0, zt - 0.03]], 1), gay * 0.9, 0.03))
    for a, b in zip(crest, crest[1:]):
        k.add(beam(a, b, 0.07, c * 0.55, k=4, paint="plain"))
    zw = zt - 0.040 * L
    for y in np.linspace(-0.62, 0.62, 4):
        w, h = 0.105 * bt, 0.32
        for gx, gw, gh, col, sh in ((-0.02, w + 0.07, h + 0.07, np.array((0.36, 0.30, 0.20)), 0.02), (-0.05, w, h, np.array((0.05, 0.055, 0.06)), 0.35)):
            k.quad([(back(zw + z_) + gx, y * bt + y_, zw + z_) for y_, z_ in ((-gw, -gh), (gw, -gh), (gw, gh), (-gw, gh))], tuple(col), None, "plain", sh)
    k.add(tube([(back(zt) - 0.05, 0.0, zt + 0.016 * L), (back(zt) - 0.16, 0.0, zt + 0.0159 * L)], [0.012 * L, 0.006 * L], np.array((0.42, 0.30, 0.10)), 9))
    zr = float(wale[0]) * 0.95
    k.add(beam((back(-0.5) - 0.30, 0, -0.9), (back(zr) - 0.22, 0, zr), 0.26, c * 0.6, 0.20, 4))
    wood, rope, sail = np.array((0.31, 0.225, 0.140)) * rng.uniform(0.9, 1.1), (0.085, 0.072, 0.058), np.array((0.50, 0.455, 0.365)) * rng.uniform(0.9, 1.1)
    line = lambda a, b, r=0.022, col=rope: k.add(beam(a, b, r, col, k=3, paint="plain"))
    stem = at(2.0)[-1] * [1, 0, 1]
    low = at(0.1)[-1] * [1, 0, 1]
    knee = [np.array([at(f)[-1][0] + 0.10, 0, at(f)[-1][2]]) for f in np.linspace(0, 1.7, 7)]
    k.add(tube(knee, [0.20] * 7, c * 0.5, 5))
    beak = stem + [0.050 * L, 0, -0.014 * L]                                                  # a small beakhead
    for sy in (-0.5, 0.5):
        lo_, hi_ = at(1.25)[-5] * [1, 2 * sy, 1], at(1.72)[-5] * [1, 2 * sy, 1]
        k.quad([lo_, beak + [0, 0.12 * sy, -0.32], beak + [0, 0.12 * sy, 0.05], hi_], tuple(c * 0.75), ((0, 0, 0), (4, 0, 0), (4, 0, 0.4), (0, 0, 1.0)), "strakes")
        k.add(beam(lo_, beak + [0, 0.12 * sy, -0.32], 0.09, c * 0.5, 0.06, 5), beam(hi_, beak + [0, 0.12 * sy, 0.05], 0.08, c * 0.55, 0.06, 5))
    k.add(beam(knee[3], beak, 0.16, c * 0.55, 0.10, 5))
    heel, tip = stem - [0.10 * L, -0.25, 0.2], stem + [0.185 * L, 0.25, 0.100 * L]
    on = lambda f: heel + (tip - heel) * f
    k.add(beam(heel, tip, 0.21, wood, 0.11, 8))
    sy_ = on(0.70)
    k.add(beam(sy_ + [0, 0, -0.35], sy_ + [0, 0.12 * L, -0.35], 0.10, wood, 0.05, 6), beam(sy_ + [0, 0, -0.35], sy_ + [0, -0.12 * L, -0.35], 0.10, wood, 0.05, 6))
    k.add(_roll(sy_ + [0.05, 0, -0.25], 0.105 * L, 0.16, sail, rng))
    masts = {}
    for name, mx, h, r in (("mizzen", -0.355 * L, 0.60 * L, 0.15), ("main", -0.045 * L, 0.98 * L, 0.25), ("fore", 0.285 * L, 0.88 * L, 0.22)):
        i = int(np.argmin(np.abs(x0 - mx)))
        z0, zt_ = float(deck_z[i]), h * (0.56 if name != "mizzen" else 0.66)
        back_ = -0.02 * zt_ if name != "fore" else 0.0                                     # they lean a little aft
        top = np.array([mx + back_, 0, zt_])
        k.add(beam((mx, 0, z0 - 0.5), top + [0, 0, 0.9], r, wood, r * 0.78, 9))
        k.add(turned([(0.30, -0.35), (0.72, 0.0), (0.86, 0.34), (0.92, 0.36), (0.92, 0.42), (0.72, 0.42), (0.70, 0.05)], np.array((0.17, 0.125, 0.085)), 14).moved(None, top))
        head = np.array([mx + 1.5 * back_ + 0.28, 0, h])
        k.add(beam(top + [0.28, 0, -0.5], head, r * 0.55, wood, r * 0.22, 7), turned([(0.02, 0), (0.09, 0.04), (0.09, 0.09), (0.0, 0.12)], (0.40, 0.30, 0.11), 7).moved(None, head))
        masts[name] = (mx, top, head, i)
        s_ = 5 if name == "main" else 4 if name == "fore" else 3                             # shrouds to the channels, with ratlines
        for sg in (-1, 1):
            foot_ = []
            for q in range(s_):
                dx = 0.25 - 0.62 * q
                j = int(np.argmin(np.abs(x0 - (mx + dx))))
                p = at(1.45)[j] * [1, sg, 1]
                foot_.append(np.array([mx + dx, p[1] + 0.32 * sg, p[2] + 0.35]))
                line(foot_[-1] - [0, 0.0, 0.05], top + [0, 0.10 * sg, -0.25], 0.028)
                line(foot_[-1] - [0, 0.0, 0.05], foot_[-1] - [0, 0.27 * sg, 1.0], 0.035, c * 0.35)
            a, b = foot_[0], foot_[-1]
            k.add(block((0.62 * s_ + 0.2, 0.45, 0.09), (a + b) / 2 * [1, 1, 0] + [0, -0.12 * sg, a[2] - 0.12], c * 0.6, "plain"))
            z = a[2] + 0.55
            while z < top[2] - 1.0:
                f = (z - a[2]) / (top[2] - 0.25 - a[2])
                w = [p + (top + [0, 0.10 * sg, -0.25] - p) * f for p in (a, b)]
                line(w[0], w[1], 0.012, (0.12, 0.10, 0.08))
                z += 0.44
            for q in range(2 if name != "mizzen" else 0):
                line(top + [0.05 - 0.45 * q, 0.82 * sg, 0.35], head * [1, 1, 0] + [0, 0.05 * sg, 0.90 * h], 0.018)
            line(np.array([mx - 2.6, 0, 0]) + foot_[-1] * [0, 1, 1] if name != "mizzen" else foot_[-1], head - [0, 0, 0.06 * h], 0.016)      # a backstay
        if name != "mizzen":
            w = 0.265 * h + 0.3
            zy = zt_ - 0.075 * h                                                            # the lower yard, hoisted; the topsail's, lowered to the top
            for z, ww, rr, bag in ((zy, w, r * 0.62, 0.30), (zt_ + 1.25, 0.60 * w, r * 0.45, 0.20)):
                brace = rng.uniform(-6, 6)
                y_ = np.array([math.sin(math.radians(brace)), math.cos(math.radians(brace)), rng.uniform(-0.02, 0.02)])
                o = np.array([mx + back_ * z / zt_ + 0.42 + (0.2 if z > zt_ else 0), 0, z])
                for sg in (-1, 1):
                    k.add(beam(o, o + sg * ww * y_, rr, wood, rr * 0.42, 7))
                    cap = top + [0.1, 0, 0.9] if z < zt_ else head - [0, 0, 0.22 * h]
                    line(cap, o + sg * 0.96 * ww * y_, 0.015)                                   # a lift
                    aft = masts["main"][1] + [0, 0, -0.5] if name == "fore" else masts["mizzen"][1] + [0, 0, -0.5]
                    line(o + sg * 0.98 * ww * y_, aft * [1, 1, 1] + [0, 0.1 * sg, -1.0 if z < zt_ else 0.5], 0.014)     # a brace
                k.add(_roll(o + [0.12, 0, -0.02], 0.90 * ww, bag, sail, rng, y_))
        else:                                                                          # the lateen, its yard along the ship
            a, b = np.array([mx + 0.18 * L, 0.35, 0.30 * h]), np.array([mx - 0.135 * L, 0.35, 0.93 * h])
            k.add(beam(a, b, 0.12, wood, 0.06, 7))
            k.add(_roll(a + (b - a) * 0.50 + [0, 0.12, -0.04], 0.43 * float(np.linalg.norm(b - a)), 0.17, sail, rng, (b - a) / np.linalg.norm(b - a)))
            line(top + [0, 0.1, 0.3], a + (b - a) * 0.42, 0.02)
    (_, mt, mh, _), (_, ft, fh, _), (_, zt2, zh, _) = masts["main"], masts["fore"], masts["mizzen"]
    fm = np.array([masts["fore"][0], 0, float(deck_z[masts["fore"][3]]) + 0.4])
    for a, b, r in ((mt, fm, 0.045), (ft, on(0.62), 0.045), (mh - [0, 0, 0.05 * L], ft + [0, 0, 0.6], 0.022), (fh - [0, 0, 0.05 * L], on(0.95), 0.022), (zt2, (masts["main"][0], 0, float(deck_z[masts["main"][3]]) + 1.8), 0.03), (zh, mt + [0, 0, 0.3], 0.016)):
        line(a, b, r)
    i = int(np.argmin(np.abs(x0 - 0.12 * L)))                                               # the hatch, the capstan, a boat on chocks, the anchor and its cable
    k.add(block((0.10 * L, 0.09 * L, 0.45), (0.12 * L, 0, float(deck_z[i])), c * 1.2), turned([(0.42, 0), (0.26, 0.2), (0.24, 0.8), (0.36, 0.9), (0.36, 1.1), (0.02, 1.1)], c, 9).moved(None, (-0.19 * L, 0, float(deck_z[int(np.argmin(np.abs(x0 + 0.19 * L)))]))))
    haw = at(1.05)[-5] * [1, 1, 1]
    cab = np.array([haw + (np.array([haw[0] + 0.42 * L, haw[1] + 0.6, -0.3]) - haw) * u - [0, 0, 1.6 * u * (1 - u) * haw[2] * 0.8] for u in np.linspace(0, 1, 9)])
    for a, b in zip(cab, cab[1:]):
        line(a, b, 0.075, (0.20, 0.165, 0.115))
    p = at(1.5)[-9] * [1, -1, 1] + [0, -0.28, -0.2]
    k.add(beam(p + [0, 0, 0.4], p - [0, 0, 2.3], 0.09, (0.05, 0.05, 0.052), k=5, paint="plain"), beam(p + [-0.9, 0, 0.1], p + [0.9, 0, 0.1], 0.10, c * 0.8, k=4))
    for sg in (-1, 1):
        k.add(beam(p - [0, 0, 2.3], p + [0.85 * sg, 0, -1.55], 0.09, (0.05, 0.05, 0.052), 0.05, 5, "plain"))
    for q in range(6 if L > 26 else 4):                                                     # an anchor watch
        x = rng.choice([rng.uniform(-0.42, -0.20), rng.uniform(-0.12, 0.05), rng.uniform(0.2, 0.32)]) * L
        j = int(np.argmin(np.abs(x0 - x)))
        body, _ = person(rng, "worker" if q % 3 else "man", "stand", fine=False)
        k.add(body.moved(rotation(rng.uniform(0, 360)), (x, rng.uniform(-0.5, 0.5) * edge[j], float(deck_z[j]))))
    # the flag at the stern, a pennant at the main truck
    stripes = [[(0.028, 0.075, 0.200), (0.55, 0.38, 0.065), (0.028, 0.075, 0.200)], [(0.36, 0.048, 0.040), (0.60, 0.57, 0.50), (0.035, 0.070, 0.190)], [(0.42, 0.30, 0.07), (0.40, 0.05, 0.04), (0.42, 0.30, 0.07)]][(0, 1, 1, 0, 2, 1, 1)[seed % 7]]
    p0 = np.array([back(zt) - 0.05, 0, zt + 0.02 * L])
    k.add(beam(p0 - [0, 0, 1.0], p0 + [-1.0, 0, 5.4], 0.07, wood, 0.045))
    u = np.linspace(0, 1, 15)[:, None]
    cuts = (0, 0.42, 0.58, 1) if len({*stripes}) == 2 and stripes[0][2] > 0.1 else (0, 1 / 3, 2 / 3, 1)

    def fly(o, long_, high_, u, w):
        """A flag's cloth at ``u`` along it and ``w`` up it, hanging in a light wind."""
        sag = 0.42 * long_ * u ** 1.6
        return np.dstack([o[0] - 0.86 * long_ * u + 0.15 * w * 0, o[1] + 0.30 * long_ * u + 0.10 * long_ * u ** 0.6 * np.sin(6.5 * u + 1.7 * w + seed), o[2] + high_ * w * (1 - 0.12 * u) - sag + 0.03 * long_ * np.sin(5 * u + seed)])
    for a, b, col in zip(cuts, cuts[1:], stripes):
        k.add(_flagcloth(fly(p0 + [-0.95, 0, 3.0], 3.7, 2.2, u, np.linspace(a, b, 3)[None]), col))
    if stripes[0] == (0.028, 0.075, 0.200):                                                  # the cross's upright
        uu = np.linspace(0.30, 0.42, 3)[:, None]
        for o in (0.02, -0.02):
            k.add(_flagcloth(fly(p0 + [-0.95, o, 3.0], 3.7, 2.2, uu, np.linspace(0, 1, 7)[None]), stripes[1]))
    k.add(_flagcloth(fly(mh + [0, 0, -0.4], 4.6, 0.30, u, np.linspace(0, 1, 2)[None] * (1 - 0.7 * u)), stripes[0]))
    return k.mesh()


def _flagcloth(g, color) -> Mesh:
    return _cloth(surface(g, color, 0.0), 1, 0.10)


def _roll(mid, half, bag, color, rng, along=(0, 1, 0)) -> Mesh:
    """A furled sail: canvas bunched on its yard, tied with gaskets; ``mid``: its middle, ``half`` its half length, ``bag`` its thickness there."""
    along = np.asarray(along, float)
    n = max(13, int(half * 5))
    u = np.linspace(-1, 1, n)
    tied = np.abs(np.sin(np.linspace(0, np.pi * max(4, round(half * 1.1)), n)))
    r = bag * (0.32 + 0.68 * np.cos(0.5 * np.pi * u) ** 0.8) * (0.62 + 0.42 * tied) * rng.uniform(0.92, 1.08, n)
    p = np.asarray(mid, float) + (u * half)[:, None] * along - np.array([0, 0, 1.0]) * (0.75 * r + 0.10 * tied * bag)[:, None]
    m = tube(p, r, color, 7)
    m.c = m.c * np.r_[np.repeat(0.62 + 0.40 * tied, 8), np.ones(8)][:, None]
    m.o, m.m[:] = np.stack([m.v @ along * 1.3, np.full(len(m.v), 5.25), m.v[:, 2] * 2], 1), _NUM["cloth"]
    return m


@lru_cache(maxsize=256)
def boat(kind: str = "row", seed: int = 0, stroke: float = 0.15) -> Mesh:
    """An open, clinker-built boat with people in it: "row", or "sail" with a spritsail set.  ``stroke``: how far through a stroke her rowers are, 0 to 1."""
    rng = np.random.default_rng(400 + seed)
    k = Kit()
    L, B = (6.4, 1.90) if kind == "row" else (8.6, 2.7)
    t = np.linspace(-1, 1, 23)
    plan = np.maximum(0.0, 1 - np.abs(t) ** 2.3) ** 0.75
    half, sheer = B / 2 * plan + 0.02, 0.46 + 0.40 * np.abs(t) ** 2.4
    keel = -0.26 + 0.24 * np.abs(t) ** 3
    c = np.array((0.215, 0.155, 0.100)) * rng.uniform(0.7, 1.25)
    a = np.linspace(0, 1, 8)

    def side(s, sink=0.0):
        """Points from keel to gunwale; each strake lies a finger over the one below."""
        w = np.sin(a * np.pi / 2)[None] ** (0.62 + 0.9 * np.abs(t[:, None]) ** 3)
        x = L / 2 * t[:, None] * (0.86 + 0.14 * a[None] ** 0.7)
        return np.dstack([x, (half[:, None] - sink) * w, keel[:, None] + sink + (sheer - keel)[:, None] * a[None] ** 1.25 * (1 - sink / 2)]) * [1, s, 1]
    for sg in (-1, 1):
        for sink, col in ((0.0, c), (0.05, c * 0.72)):
            m = surface(side(sg, sink), col, 0.03)
            m.o = np.stack([m.v[:, 0], np.zeros(len(m.v)), np.tile(a * 1.20, len(t))], 1)
            m.m[:] = _NUM["strakes"]
            k.add(m)
        q = side(sg)[:, -1]
        for u, w in zip(q, q[1:]):
            k.add(beam(u, w, 0.038, c * 1.15, k=4))
        for i in range(3, 20, 2):                                                       # ribs inside
            r = side(sg, 0.065)[i]
            for u, w in zip(r[1::2], r[3::2]):
                k.add(beam(u, w, 0.022, c * 0.6, k=3, paint="plain"))
    for e in (0, -1):                                                                  # stem and stern post
        q = side(1)[e] * [1, 0, 1]
        sg = 1 if e else -1
        k.add(tube(np.concatenate([q[::2] + [0.03 * sg, 0, 0], [q[-1] + [0.06 * sg, 0, 0.16]]]), [0.05] * (len(q[::2]) + 1), c * 0.7, 5))
    inside = side(1, 0.07)
    wide = lambda x, z: float(min(np.interp(z, inside[i, :, 2], inside[i, :, 1]) for i in range(1, len(t) - 1) if abs(inside[i, -1, 0] - x) < 0.35))
    for x in np.linspace(-0.34, 0.34, 4):                                                 # thwarts and bottom boards, cut to her sides
        k.add(block((0.24, 2 * wide(x * L, 0.3), 0.045), (x * L, 0, 0.27), c * 1.3))
    b_ = np.array([(x, max(0.05, wide(x, -0.05))) for x in np.linspace(-0.36 * L, 0.36 * L, 7)])
    k.add(surface(np.stack([np.stack([b_[:, 0], -b_[:, 1], 0 * b_[:, 0] - 0.05], 1), np.stack([b_[:, 0], b_[:, 1], 0 * b_[:, 0] - 0.05], 1)], 1), c * 0.8, 0.02))
    wood = np.array((0.36, 0.28, 0.185))

    def sits(x, y, who, turn, pose="sit", fine=False, base=-0.09):
        body, _ = person(rng, who, pose, fine=fine)
        k.add(body.moved(rotation(turn), (x, y, base)))
    if kind == "row":
        g = 2 * math.pi * stroke
        swing, lift = math.cos(g), max(0.0, math.sin(g))                                      # the blade goes aft in the water and comes back over it
        for x in (-0.113 * L, 0.113 * L):
            body, _ = person(np.random.default_rng(int(rng.integers(1 << 30))), "worker", "armless", fine=True)
            legs, _ = person(np.random.default_rng(int(rng.integers(1 << 30))), "worker", "sit", fine=False)
            keep = legs.v[legs.f].mean(1)[:, 2] < 0.62                                          # seated legs under a body that leans into the stroke
            legs = Mesh(legs.v, legs.f[keep], legs.n, legs.c, legs.s, legs.o, legs.m)
            keep = body.v[body.f].mean(1)[:, 2] > 0.86
            up = Mesh(body.v, body.f[keep], body.n, body.c, body.s, body.o, body.m).moved(None, (0, 0, -0.93))
            lean = 14 * swing
            at = np.array([x, 0, 0.35])
            r = rotation(180) @ rotation(0, -lean)
            coat = np.array(WOOLS[int(rng.integers(len(WOOLS)))])
            k.add(legs.moved(rotation(180), (x, 0, -0.09)), up.moved(r, at))
            for sg in (-1, 1):
                pin = np.array([x - 0.42, sg * (wide(x - 0.42, 0.3) + 0.06), 0.62])
                hand = np.array([x - 0.42 - 0.18 * swing - 0.05, 0.17 * sg, 0.66 - 0.10 * lift])
                sh = at + r @ np.array([0.02, -0.175 * sg, 0.50])
                out = np.array([pin[0] + 0.52 * swing, sg * (abs(pin[1]) + 1.95), 0.02 + 0.42 * lift])
                d = (out - pin) / np.linalg.norm(out - pin)
                hand = pin - d * (abs(pin[1]) - 0.16)
                el = 0.5 * (sh + hand) + [0.05, 0.10 * sg, -0.10]
                k.add(_cloth(tube([sh, 0.5 * (sh + el), el, 0.5 * (el + hand), hand], [0.066, 0.062, 0.054, 0.048, 0.036], coat, 7), 3, 0.5), tube([hand, hand - 0.07 * d], [0.040, 0.030], np.array(SKIN) * 0.9, 6))
                k.add(beam(hand + 0.10 * d * -1, out, 0.026, wood, 0.021, 6))
                tip, n_ = out + 0.72 * d, np.cross(d, [0, 0, 1.0])
                up_ = np.cross(n_, d) if lift < 0.02 else n_ * 0.9 + np.cross(n_, d) * 0.3                 # feathered on its way back
                for o in (0.010, -0.010):
                    k.quad([out - 0.03 * up_ + o * n_, tip - 0.075 * up_ + o * n_, tip + 0.075 * up_ + o * n_, out + 0.03 * up_ + o * n_], tuple(wood * 1.05), ((0, 0, 1), (0.7, 0, 1), (0.7, 0.15, 1), (0, 0.1, 1)), "planks")
        for x, y in ((-0.315, 0.27), (-0.315, -0.28)):
            sits(x * L, y, str(rng.choice(["man", "woman"])), rng.uniform(-30, 30))
    else:
        for x, y in ((-0.36, 0.1), (-0.15, 0.55), (0.10, -0.55)):
            sits(x * L, y, None, rng.uniform(-60, 60))
        up = np.array([1.25, 0, 6.6])
        k.add(beam((1.35, 0, -0.1), up, 0.08, wood, 0.045, 7), beam((1.25, 0.06, 1.2), (-2.55, 0.92, 7.05), 0.045, wood, 0.03, 6))
        u, w = np.linspace(0, 1, 13)[:, None], np.linspace(0, 1, 11)[None]
        q00, q10, q01, q11 = [np.array(q)[None, None] for q in ((1.20, 0, 1.05), (-2.9, 1.15, 0.95), (1.12, 0, 5.9), (-2.6, 0.9, 6.95))]
        g = (1 - u)[..., None] * ((1 - w)[..., None] * q00 + w[..., None] * q01) + u[..., None] * ((1 - w)[..., None] * q10 + w[..., None] * q11)
        g = g + (0.62 * np.sin(np.pi * u ** 0.8) * np.sin(np.pi * np.clip(0.08 + 0.84 * w, 0, 1)))[..., None] * np.array([0.25, 1.0, 0])
        g[..., 2] -= 0.16 * np.sin(np.pi * u) * w                                             # the head sags between mast and sprit
        k.add(_cloth(surface(g, np.array((0.36, 0.20, 0.12) if seed % 2 else (0.55, 0.50, 0.40)), 0.0), seed, 0.16))
        for a_, b_ in (((1.25, 0, 6.5), (3.9, 0, 0.8)), ((1.25, 0, 6.3), (0.6, 1.25, 0.55)), ((1.25, 0, 6.3), (0.6, -1.25, 0.55)), ((-2.9, 1.15, 0.95), (-3.0, 0.3, 0.6)), ((-2.55, 0.92, 7.0), (-3.6, 0.25, 0.7))):
            k.add(beam(a_, b_, 0.012, (0.10, 0.085, 0.07), k=3, paint="plain"))
        k.add(beam((-L / 2 * 0.99, 0, -0.3), (-L / 2 * 1.02, 0, 0.75), 0.10, c * 0.7, 0.06, 4), beam((-L / 2 * 1.0, 0, 0.78), (-L / 2 * 0.72, 0.1, 0.86), 0.03, wood, k=5))
    return k.mesh()


# ------------------------------------------------------------------------------------------------------------- the whole place
@lru_cache(maxsize=1)
def _groups() -> dict:
    """Name of a neighbourhood -> {piece: mesh}."""
    out = {"city": _city(), "soder": _soder(), **_isles()}
    out["shore"] = _far()
    out["ships"] = {q: ship(ln, q).moved(rotation(a), (x, y, 0)) for q, (x, y, a, ln) in enumerate(ANCHORED + MOORED)}
    out["boats"] = {q: boat(kind, q).moved(rotation(a), (x, y, 0)) for q, (x, y, a, kind) in enumerate(BOATS)}
    return out


def _afloat(q: int, t: float) -> Mesh:
    """A small boat at the moment ``t``: rowed or sailed along its heading."""
    x, y, a, kind = BOATS[q]
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    v = 0.9 if kind == "row" else 1.3
    u = t / 2.7 + 0.37 * q                                                              # a stroke takes 2.7 seconds, and she runs on after each
    way = v * (t - 2.7 / (2 * math.pi) * 0.25 * math.sin(2 * math.pi * u) * (kind == "row"))
    m = boat(kind, q, round((u % 1.0) * 32) / 32 % 1.0) if kind == "row" else boat(kind, q)
    return m.moved(rotation(a, 0.8 * math.sin(1.1 * t + q), 1.2 * math.sin(0.8 * t + 2 * q) - (5 if kind == "sail" else 0)), (x + way * c, y + way * s, 0.03 * math.sin(1.3 * t + q)))


_FINE = {"city": 4000, "soder": 4000, "beckholmen": 1400, "kastellholmen": 1200, "lustholmen": 2000, "blasieholmen": 1600, "djurgarden": 2200}


@lru_cache(maxsize=8)
def _shades(sun_: tuple) -> dict:
    """For each piece the shadows it lies in: those of its whole neighbourhood, people included."""
    out = {}
    for name, cells in _groups().items():
        if name in _FINE:
            ms = [m for k, m in cells.items() if not (isinstance(k, tuple) and k[0] == "wood") and not (name == "soder" and k > 9)]
            ms += [p.mesh for kind in ("quay", "cliff", "island") for (g, _), p in _people(kind).items() if g == name]
            whole = Shade(Mesh.join(*ms), sun_, _FINE[name])
            for k, m in cells.items():
                lone = (isinstance(k, tuple) and k[0] == "wood") or (name == "soder" and not isinstance(k, tuple) and k > 9)
                out[name, k] = Shade(m, sun_, 900) if lone else whole
        else:
            for k, m in cells.items():
                out[name, k] = Shade(m, sun_, 1100 if name in ("ships", "shore") else 500) if not (isinstance(k, tuple) and k[0] == "hills") else None
    return out


def _corners(m: Mesh):
    lo, hi = m.v.min(0), m.v.max(0)
    return lo, hi


@lru_cache(maxsize=1)
def _boxes() -> dict:
    return {(n, k): _corners(m) for n, c in _groups().items() for k, m in c.items()}


def things(near=None, far: bool = True, ships: bool = True) -> list:
    """The meshes of the place, without the people.  ``near``: (x, y, radius), only the pieces that reach into that circle; ``far=False``
    leaves out Norrmalm, Riddarholmen and the hills; ``ships=False`` the anchored ships and the small boats (put others at ANCHORED and BOATS)."""
    return [_groups()[n][k] for n, k in _names(near, far, ships)]


def _names(near, far, ships):
    for (n, k), (lo, hi) in _boxes().items():
        if (n == "shore" and not far) or (n in ("ships", "boats") and not ships):
            continue
        if near is not None and math.hypot(max(lo[0] - near[0], 0, near[0] - hi[0]), max(lo[1] - near[1], 0, near[1] - hi[1])) > near[2]:
            continue
        yield n, k


def _far_to_near(eye, boxes, dist) -> list:
    """The order in which to draw things standing in these boxes (seen from above).  Where a line east-west or north-south parts two of them, the one on
    the camera's side is drawn later; the rest goes by distance."""
    n, slack = len(boxes), 0.06
    later = [[False] * n for _ in range(n)]                                           # later[a][b]: a has to be drawn after b
    for a in range(n):
        for b in range(n):
            if a != b:
                mine = yours = False                                                    # a line that has the camera on a's side, or on b's
                for k in (0, 1):
                    (la, ha), (lb, hb) = ((q[0][k], q[1][k]) for q in (boxes[a], boxes[b]))
                    room = slack * min(ha - la, hb - lb)
                    if ha <= lb + room or hb <= la + room:
                        line, below = ((ha + lb) / 2, True) if ha <= lb + room else ((hb + la) / 2, False)        # below: a lies on the low side
                        if (eye[k] < line) == below:
                            mine = True
                        else:
                            yours = True
                later[a][b] = mine and not yours
    out, left = [], sorted(range(n), key=lambda q: -dist[q])
    while left:
        q = next((q for q in left if not any(later[q][r] for r in left if r != q)), left[0])
        out.append(q)
        left.remove(q)
    return out


def ordered(cam: Camera, t: float | None = 0.0, extra=(), near=None, far: bool = True, ships: bool = True, sky_: Sky | None = None, winter: bool = False) -> list:
    """(mesh, Shade) pairs for ``sea.scene``, far to near for this camera, without what it cannot see.  ``t``: the moment, for the people who stand
    on the shores and the boats that row about (None: nobody, and boats at rest); ``winter``: everything under snow; ``extra``: more meshes or pairs (the ship) to be sorted in among them; ``sky_``: whose sun throws the shadows."""
    s = _shades(tuple((sky_ or sky()).sun))
    eye, b = np.asarray(cam.eye, float), cam.basis()
    wide = math.tan(math.radians(cam.fov) / 2) * 1.06
    folk = {} if t is None else {q: p for kind in ("quay", "cliff", "island") for q, p in _people(kind).items()}
    found, boxes = [], []

    def look(lo, hi):
        """How near a box is, or None when all of it is out of the picture."""
        c = np.array([(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]) - eye
        q = c @ b.T
        if (q[:, 2] < 0.3).all() or (q[:, 0] > wide * q[:, 2]).all() or (q[:, 0] < -wide * q[:, 2]).all():
            return None
        near_ = np.maximum(np.maximum(lo[:2] - eye[:2], eye[:2] - hi[:2]), 0)
        boxes.append((lo[:2], hi[:2]))
        return float(np.hypot(*near_)) + 1e-3 * float(np.hypot(*((lo + hi)[:2] / 2 - eye[:2])))
    for q in _names(near, far, ships):
        if q[0] == "boats" and t is not None:
            m = _afloat(q[1], t)
            d = look(*_corners(m))
            if d is not None:
                found.append((d, m, Shade(m, (sky_ or sky()).sun, 500)))
            continue
        d = look(*_boxes()[q])
        if d is not None:
            m = _snow_on(q) if winter else _groups()[q[0]][q[1]]
            if q in folk:
                m = Mesh.join(m, folk[q].at(t))
            found.append((d, m, s[q]))
    for q in extra:
        m, sh = q if isinstance(q, tuple) else (q, None)
        d = look(*_corners(m))
        if d is not None:
            found.append((d, m, sh))
    return [(front_first(found[q][1], eye), found[q][2]) for q in _far_to_near(eye, boxes, [q[0] for q in found])]


@lru_cache(maxsize=256)
def _snow_on(key) -> Mesh:
    return snowed(_groups()[key[0]][key[1]])


def snowed(m: Mesh) -> Mesh:
    """The same mesh with snow on everything that lies flat enough to hold it."""
    n = np.cross(m.v[m.f[:, 1]] - m.v[m.f[:, 0]], m.v[m.f[:, 2]] - m.v[m.f[:, 0]])
    area = np.linalg.norm(n, axis=1)
    edge = np.max([np.linalg.norm(m.v[m.f[:, a]] - m.v[m.f[:, b]], axis=1) for a, b in ((0, 1), (1, 2), (2, 0))], axis=0)
    lie = (np.abs(n[:, 2]) > 0.50 * area) & (area > 0.12 * edge)                       # none on ropes and chips
    lie &= ~np.isin(m.m[m.f[:, 0]], (_NUM["cloth"], _NUM["leaves"], _NUM["strakes"], _NUM["spar"]))
    f = np.concatenate([m.f[~lie], m.f[lie] + len(m.v)])
    use = np.unique(f)
    back = np.zeros(2 * len(m.v), dtype=np.int64)
    back[use] = np.arange(len(use))
    two = lambda a, b=None: np.concatenate([a, a if b is None else b])[use]
    up = m.n * np.where(m.n[:, 2:] < 0, -1, 1)
    c = np.where((m.m == _NUM["leaves"])[:, None], np.array([0.17, 0.155, 0.14]), m.c)      # the leaves have gone brown
    return Mesh(two(m.v), back[f], two(m.n, up), two(c, np.tile([0.86, 0.88, 0.92], (len(c), 1))), two(m.s), two(m.o, m.v), two(m.m, np.full(len(m.m), _NUM["snow"])))


def front_first(m: Mesh, eye) -> Mesh:
    """The same mesh with its nearest triangles first, so that what they hide is never painted."""
    q = m.v - np.asarray(eye, float)
    d = np.einsum("ij,ij->i", q, q)
    return Mesh(m.v, m.f[np.argsort(d[m.f[:, 0]] + d[m.f[:, 1]] + d[m.f[:, 2]])], m.n, m.c, m.s, m.o, m.m)


def shadow(mesh: Mesh, sky_: Sky | None = None, reach: float = 140.0, n: int = 2200) -> Shade:
    """The shadows on a ship that lies near a shore: its own, and those of the houses or cliffs within ``reach`` metres towards the sun."""
    s = np.asarray((sky_ or sky()).sun, float)
    lo, hi = _corners(mesh)
    mid = (lo + hi)[:2] / 2 + s[:2] / np.hypot(*s[:2]) * reach / 2
    ms = [mesh]
    side = np.array([-s[1], s[0]]) / np.hypot(*s[:2])
    for g, k in _names((mid[0], mid[1], reach / 2), False, False):
        m = _groups()[g][k]
        c = m.v[m.f].mean(1)[:, :2] - (lo + hi)[:2] / 2
        keep = (np.abs(c @ side) < np.linalg.norm((hi - lo)[:2]) / 2 + 5) & (c @ (s[:2] / np.hypot(*s[:2])) < reach)
        if keep.any():
            ms.append(Mesh(m.v, m.f[keep], m.n, m.c, m.s, m.o, m.m))
    whole = Mesh.join(*ms)
    use = np.unique(whole.f)
    back = np.zeros(len(whole.v), dtype=np.int64)
    back[use] = np.arange(len(use))
    return Shade(Mesh(whole.v[use], back[whole.f], whole.n[use], whole.c[use], whole.s[use]), s, n)


# ---------------------------------------------------------------------------------------------------------------- the sea bed
DEPTH = 32.0


@njit(cache=True)
def _clay(x, y, foot):
    """The bed's height over its mean level."""
    o = max(0.6, min(5.0, np.log2(max(1.01, 9.0 / max(foot, 1e-3)))))
    n = fbm(x / 9.0, y / 9.0, 801, o)
    return 1.5 * (n - 0.5) + 0.9 * (fbm(x / 31, y / 31, 811, 2.0) - 0.5)


@njit(cache=True)
def _murk(dz, up, out):
    """The water's own colour along a ray that rises by ``dz``: green-brown, paler towards the surface."""
    k = 0.5 + 0.5 * dz
    k = up * (0.24 + 2.1 * k ** 2.8)
    out[0], out[1], out[2] = 0.285 * k, 0.312 * k, 0.222 * k


@njit(parallel=True, fastmath=True)
def _under(w, h, eye, basis, scale, floor, t, see, up, lp, ld, lit, solid, part, direct, lampcol):
    """Bed, water and lamp, over the solid things already drawn: ``solid`` is their depth along the view (0: none), ``part`` their colour in the
    light from above, ``direct`` in the lamp's."""
    img = np.zeros((h, w, 3), dtype=np.float32)
    for j in prange(h):
        far, own = np.zeros(3), np.zeros(3)
        v = (h / 2 - j - 0.5) / scale
        for i in range(w):
            u = (i + 0.5 - w / 2) / scale
            dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
            dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
            dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            ln = np.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx / ln, dy / ln, dz / ln
            _murk(dz, up, far)
            reach = 6.0 * see
            d, hit = reach, 0
            if solid[j, i] > 0:
                d, hit = solid[j, i] * ln, 2
            if dz < 0.12:                                                           # walk along the ray to the clay
                s, lip = 0.15, floor + 1.25                                          # (no lump is higher than that)
                if eye[2] > lip:
                    s = (eye[2] - lip) / max(1e-4, -dz) if dz < 0 else 1e9
                end = min(d, 5.0 * see)
                gap = eye[2] + s * dz - floor - _clay(eye[0] + s * dx, eye[1] + s * dy, 2.5) if s < end else 1.0
                while s < end:
                    s1 = s + max(0.12 + 0.03 * s, 0.6 * gap)
                    g1 = eye[2] + s1 * dz - floor - _clay(eye[0] + s1 * dx, eye[1] + s1 * dy, 2.5)
                    if g1 < 0.12:                                                     # near: now with all its lumps
                        g1 = eye[2] + s1 * dz - floor - _clay(eye[0] + s1 * dx, eye[1] + s1 * dy, 0.02 + s1 / scale)
                    if g1 < 0:
                        a, b = s, s1
                        for _ in range(7):
                            m = 0.5 * (a + b)
                            if eye[2] + m * dz - floor - _clay(eye[0] + m * dx, eye[1] + m * dy, 0.02 + m / scale) < 0:
                                b = m
                            else:
                                a = m
                        if b < d:
                            d, hit = b, 1
                        break
                    s, gap = s1, g1
            x, y, z = eye[0] + d * dx, eye[1] + d * dy, eye[2] + d * dz
            r = g = b_ = 0.0
            if hit:
                lamp = 0.0
                qx, qy, qz = x - lp[0], y - lp[1], z - lp[2]
                ql = np.sqrt(qx * qx + qy * qy + qz * qz) + 1e-6
                if lit > 0:
                    c = (qx * ld[0] + qy * ld[1] + qz * ld[2]) / ql
                    lamp = lit * (smooth(0.900, 0.975, c) + 0.05 * smooth(0.2, 0.9, c)) * 190.0 / (6.0 + ql * ql) * np.exp(-ql / (1.3 * see))
                if hit == 1:
                    foot = d / scale
                    e = max(0.05, 1.5 * foot)
                    z0 = _clay(x, y, foot)
                    nx, ny = (z0 - _clay(x + e, y, foot)) / e, (z0 - _clay(x, y + e, foot)) / e
                    m = 1 / np.sqrt(nx * nx + ny * ny + 1)
                    fine = fbm(x / 0.32, y / 0.32, 821, max(0.6, min(4.0, np.log2(max(1.01, 0.32 / max(foot, 1e-3))))))
                    tone = 0.75 + 0.5 * fbm(x / 2.7, y / 2.7, 822, 3.0)
                    k = tone * (0.72 + 0.56 * fine)
                    if foot < 0.03:                                                  # shells, small stones, twigs
                        cx, cy = int(np.floor(x / 0.17)), int(np.floor(y / 0.17))
                        if _hash(cx, cy, 823) > 0.955:
                            ax, ay = (cx + 0.2 + 0.6 * _hash(cx, cy, 824)) * 0.17, (cy + 0.2 + 0.6 * _hash(cx, cy, 825)) * 0.17
                            rad = 0.012 + 0.030 * _hash(cx, cy, 826)
                            k *= 1 + (0.8 * _hash(cx, cy, 827) - 0.35) * smooth(rad + foot, rad - foot, np.sqrt((x - ax) ** 2 + ((y - ay) * 1.5) ** 2))
                    own[0], own[1], own[2] = 0.335 * k, 0.300 * k, 0.225 * k
                    amb = up * 1.55 * (0.25 + 0.75 * m ** 3)
                    shine = max(0.0, -(nx * m * qx + ny * m * qy + m * qz) / ql) * lamp
                    r, g, b_ = own[0] * (1.22 * amb + shine * 1.15), own[1] * (1.06 * amb + shine * 1.08), own[2] * (0.88 * amb + shine * 0.95)
                else:
                    r = part[j, i, 0] + direct[j, i, 0] * lamp * 1.25
                    g = part[j, i, 1] + direct[j, i, 1] * lamp * 1.18
                    b_ = part[j, i, 2] + direct[j, i, 2] * lamp * 0.95
            # red goes first in water, then blue; what is left is the water's own green
            r, g, b_ = r * np.exp(-d / (0.90 * see)), g * np.exp(-d / (1.10 * see)), b_ * np.exp(-d / (0.90 * see))
            fog = 1 - np.exp(-d / (1.05 * see))
            r, g, b_ = r + far[0] * fog, g + far[1] * fog, b_ + far[2] * fog
            if lit > 0:                                                             # the beam itself, seen in what drifts through it
                n, tot = 16, 0.0
                ox, oy, oz = eye[0] - lp[0], eye[1] - lp[1], eye[2] - lp[2]
                close = -(ox * dx + oy * dy + oz * dz)                                    # where the ray passes the lamp, and how far from it
                miss = np.sqrt(max(1e-4, ox * ox + oy * oy + oz * oz - close * close))
                t0, t1 = np.arctan(-close / miss), np.arctan((min(d, 3.0 * see) - close) / miss)
                for q in range(n):                                                    # even steps of the angle seen from the lamp
                    s = close + miss * np.tan(t0 + (q + 0.5) / n * (t1 - t0))
                    ax, ay, az = ox + s * dx, oy + s * dy, oz + s * dz
                    al = np.sqrt(ax * ax + ay * ay + az * az) + 1e-6
                    c = (ax * ld[0] + ay * ld[1] + az * ld[2]) / al
                    if c > 0.80:
                        tot += (smooth(0.905, 0.985, c) + 0.10 * smooth(0.80, 0.93, c)) * np.exp(-(al + s) / (1.1 * see)) * smooth(0.0, 0.5, al)
                tot *= (t1 - t0) / n / miss
                tot = min(1.3, tot * 0.30) * lit * (0.85 + 0.3 * fbm(x / 2 + 0.1 * t, z / 2, 830, 2.0))
                r, g, b_ = r + 0.92 * tot, g + 1.00 * tot, b_ + 0.72 * tot
                if 0.05 < close < d:                                                  # the lamp's own glow, when it is in the picture
                    halo = lit * np.exp(-close / (1.2 * see)) * (0.6 * np.exp(-(miss / 0.06) ** 2) + 0.05 / (0.06 + miss * miss * 6)) * (0.35 + 0.65 * max(0.0, -(dx * ld[0] + dy * ld[1] + dz * ld[2])))
                    r, g, b_ = r + halo, g + 0.98 * halo, b_ + 0.78 * halo
            # small grains between the eye and what it sees, drifting; each layer is a sheet of cells before the eye
            for q in range(7):
                s = 0.35 + 0.36 * q * q * 0.55 + 0.45 * q
                if s > d:
                    break
                cell = 0.16 + 0.035 * q
                px = s * (dx * basis[0, 0] + dy * basis[0, 1] + dz * basis[0, 2]) + (eye[0] * basis[0, 0] + eye[1] * basis[0, 1]) + 0.045 * t * (1 + 0.2 * q) + 7.7 * q
                py = s * (dx * basis[1, 0] + dy * basis[1, 1] + dz * basis[1, 2]) + eye[2] * basis[1, 2] + 0.012 * t + 0.02 * np.sin(0.7 * t + q) + 3.1 * q
                cx, cy = int(np.floor(px / cell)), int(np.floor(py / cell))
                if _hash(cx, cy, 840 + q) > 0.58:
                    gx, gy = (cx + 0.15 + 0.7 * _hash(cx, cy, 850 + q)) * cell, (cy + 0.15 + 0.7 * _hash(cx, cy, 860 + q)) * cell
                    size = 0.0011 + 0.0021 * _hash(cx, cy, 870 + q) ** 3
                    e = np.sqrt((px - gx) ** 2 + (py - gy) ** 2)
                    blur = max(0.8 * s / scale, 0.0022 * abs(1 - 1.6 / s))                 # out of focus when close
                    wide = size + blur
                    if e < 1.6 * wide:
                        k = (size / wide) ** 1.4 * (1 - smooth(0.5 * wide, 1.6 * wide, e))
                        light = up * 0.34
                        if lit > 0:
                            ax, ay, az = ox + s * dx, oy + s * dy, oz + s * dz
                            al = np.sqrt(ax * ax + ay * ay + az * az) + 1e-6
                            c = (ax * ld[0] + ay * ld[1] + az * ld[2]) / al
                            light += lit * smooth(0.89, 0.97, c) * 2.6 / (0.6 + al * al)
                        light *= np.exp(-s / see) * k
                        r, g, b_ = r + 0.95 * light, g + light, b_ + 0.75 * light
            img[j, i, 0], img[j, i, 1], img[j, i, 2] = r, g, b_
    return img


def bed_sky(depth: float = DEPTH) -> Sky:
    """The light under water: from straight above, green and weak.  Good for ``draw_mesh`` on its own; :func:`bed` uses it for the wreck."""
    k = math.exp(-(depth - DEPTH) / 14)
    return Sky(sun=(0.12, -0.18, 0.97), zenith=(0.10 * k, 0.16 * k, 0.10 * k), horizon=(0.030 * k, 0.045 * k, 0.029 * k), haze=(0.026 * k, 0.038 * k, 0.025 * k), glow=(0.05 * k, 0.07 * k, 0.05 * k),
               light=(0.66 * k, 0.71 * k, 0.52 * k), shade=(0.66 * k, 0.70 * k, 0.53 * k), see=9.0)


def bed(cam: Camera, w: int, h: int, t: float = 0.0, meshes=(), depth: float = DEPTH, lamp=None, see: float = 10.0, light: float = 1.0) -> np.ndarray:
    """The harbour's floor, ``depth`` metres down (its mean level is z = -depth; ``bed_height`` gives the lumps), with ``meshes`` lying on it.
    ``lamp``: (position, direction) of a diver's lamp.  ``see``: metres in which the water takes two thirds of what one sees; a thing is lost at three
    times that.  ``light``: how much daylight is left (1: enough to see shapes by; the real place was darker still)."""
    sk = bed_sky(depth)
    scale = (w / 2) / np.tan(np.radians(cam.fov) / 2)
    eye, b = np.asarray(cam.eye, float), cam.basis()
    solid, part, direct = np.zeros((h, w), np.float32), np.zeros((h, w, 3), np.float32), np.zeros((h, w, 3), np.float32)
    lp, ld = (np.zeros(3), np.array([0, 0, -1.0])) if lamp is None else (np.asarray(lamp[0], float), np.asarray(lamp[1], float) / np.linalg.norm(lamp[1]))
    ms = [q[0] if isinstance(q, tuple) else q for q in meshes]
    if ms:
        m = front_first(Mesh.join(*ms), eye)
        near = np.linalg.norm(m.v[m.f].mean(1) - eye, axis=1) < 5.5 * see
        m = Mesh(m.v, m.f[near], m.n, m.c, m.s, m.o, m.m)
        solid, part = _solid(cam, w, h, m, sk.sun, sk.arrays()[5], sk.arrays()[6], None if len(m.f) < 3 else Shade(m, sk.sun, 900))
        part *= light
        if lamp is not None:
            way = lp - (lp + 5.0 * ld)
            _, direct = _solid(cam, w, h, m, way, np.ones(3) * 0.95, np.ones(3) * 0.03, Shade(m, way, 900))
    return _under(w, h, eye, b, scale, -depth, float(t), float(see), float(light) * math.exp(-(depth - DEPTH) / 14), lp, ld, 0.0 if lamp is None else 1.0, solid, part, direct, np.ones(3))


def _solid(cam, w, h, m, sun_, light, dark, shade):
    """Depth along the view and colour of a mesh, on black (twice as fine, then halved)."""
    if not len(m.f):
        return np.zeros((h, w), np.float32), np.zeros((h, w, 3), np.float32)
    ss = 2
    eye = np.asarray(cam.eye, float)
    q = (m.v - eye) @ cam.basis().T
    s = ss * (w / 2) / np.tan(np.radians(cam.fov) / 2)
    z = np.maximum(q[:, 2], 1e-3)
    rgb, depth = np.zeros((ss * h, ss * w, 3), np.float32), np.zeros((ss * h, ss * w), np.float32)
    none = np.zeros(3)
    sun_ = np.asarray(sun_, float) / np.linalg.norm(sun_)
    _raster(ss * w / 2 + s * q[:, 0] / z, ss * h / 2 - s * q[:, 1] / z, q[:, 2], m.f.astype(np.int64), *m.n.T.copy(), *m.v.T.copy(), *m.c.T.copy(), m.s * 0.0, eye, sun_, np.asarray(light, float),
            np.asarray(dark, float), none, none, none, 0, 0, ss * w, ss * h, rgb, depth, m.o, m.m, s, shade.map if shade else np.zeros((1, 1), np.float32), shade.basis if shade else np.eye(3),
            shade.lo if shade else none, shade.res if shade else 1.0, -1e9)
    d4, c4 = depth.reshape(h, ss, w, ss).transpose(0, 2, 1, 3).reshape(h, w, 4), rgb.reshape(h, ss, w, ss, 3).transpose(0, 2, 1, 3, 4).reshape(h, w, 4, 3)
    n = (d4 > 0).sum(2)
    hit = n >= 2
    inv = d4.sum(2) / np.maximum(n, 1)
    return np.where(hit, 1 / np.maximum(inv, 1e-6), 0).astype(np.float32), (c4.sum(2) / np.maximum(n, 1)[..., None]).astype(np.float32)


def bed_height(x: float, y: float, depth: float = DEPTH) -> float:
    return -depth + float(_clay(float(x), float(y), 0.02))


# --------------------------------------------------------------------------------------------------------------- the shipyard
YARD = (262.0, 372.0, 1.2)           # the middle of the slip on Blasieholmen's east shore; the bow points inland
YARD_TURN = 172.0


def _frame(x: float) -> np.ndarray:
    """Half the hull's section at ``x`` metres from the middle, as (breadth, height) points from the keel up."""
    u = x / 23.5
    full = np.clip(1 - abs(u) ** (3.2 if u < 0 else 2.6), 0.03, 1)
    b = 5.8 * full ** (0.55 if u < 0 else 0.62)
    rise = 0.35 + 3.4 * abs(u) ** 3.2                                                 # the floor lifts towards the ends
    top = 8.4 + 2.6 * abs(u) ** 2.1 + (1.6 if u < -0.55 else 0)
    p = [(0.0, 0.0), (0.42 * b * full ** 0.6, 0.10 + 0.55 * rise), (0.80 * b * full ** 0.25, 0.75 + rise), (0.97 * b, 2.2 + rise), (b, 3.7 + 0.8 * rise), (0.985 * b, 5.2 + 0.5 * rise), (0.90 * b, 0.86 * top), (0.84 * b, top)]
    return np.array(p)


@lru_cache(maxsize=2)
def _hull_in_frames(begun: bool = False) -> Mesh:
    """The ship on the stocks: keel, posts, frames, some planks up the sides, beams of the lower deck.  x along the keel, bow at +x.
    ``begun``: only the keel, the posts and the first three frames amidships."""
    k = Kit()
    rng = np.random.default_rng(1627)
    oak = np.array((0.46, 0.345, 0.225))
    k.add(block((42, 0.55, 0.75), (0, 0, 0.6), oak * 0.85, seed=1))
    stem = [(20.5, 0.9), (22.6, 2.0), (24.4, 4.2), (25.6, 7.0), (26.0, 10.6)]
    for (a, za), (b, zb) in zip(stem, stem[1:]):
        k.add(beam((a, 0, za), (b, 0, zb), 0.42, oak * 0.9, 0.38, 6, seed=a))
    k.add(beam((-20.6, 0, 0.8), (-23.3, 0, 9.6), 0.38, oak * 0.9, 0.34, 6))
    for z, b in ((6.1, 2.6), (7.6, 3.4), (9.2, 3.9)):                                      # the transom's beams
        k.add(beam((-22.6 - 0.12 * (z - 6), -b, z + 0.4), (-22.6 - 0.12 * (z - 6), b, z + 0.4), 0.24, oak, k=5))
    xs = np.arange(-21.6, 22.6, 0.66)
    for q, x in enumerate(xs):
        if begun and q not in (30, 33, 36):
            continue
        p = _frame(x)
        # frames are sawn from crooked oak in lengths that overlap; the last ones up are not all there yet
        stop = 8 if q % 9 and q % 11 else 6
        if x > 15:
            stop = 8 if q % 2 else 7
        c = oak * rng.uniform(0.78, 1.18)
        for sg in (-1, 1):
            for (y0, z0), (y1, z1) in zip(p[:stop], p[1:stop]):
                a, b = np.array([x, sg * y0, 0.95 + z0]), np.array([x, sg * y1, 0.95 + z1])
                d = (b - a) / max(np.linalg.norm(b - a), 1e-6)
                s, n = np.array([0.155, 0, 0]), 0.155 * np.array([0, -d[2], d[1]])
                a, b = a - 0.05 * d, b + 0.05 * d
                r = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
                for (i0, j0), (i1, j1) in zip(r, r[1:] + r[:1]):
                    ln = float(np.linalg.norm(b - a))
                    k.quad([tuple(a + i0 * s + j0 * n), tuple(a + i1 * s + j1 * n), tuple(b + i1 * s + j1 * n), tuple(b + i0 * s + j0 * n)], c, [(0, 0.13, q), (0, 0.25, q), (ln, 0.25, q), (ln, 0.13, q)], "planks")
                if (y1, z1) == tuple(p[stop - 1]):
                    k.quad([tuple(b + i * s + j * n) for i, j in r], (0.62, 0.48, 0.31))
    # planking: strakes from the keel up to the turn of the bilge, a few wales above; each run ends at its own frame
    grid = np.array([_frame(x) for x in np.r_[-22.2, xs, 22.7]])
    gx = np.r_[-22.2, xs, 22.7]
    lv = np.linspace(0.02, 1, 46)
    for sg in (-1, 1):
        for i in range(0 if begun else 27):
            f0, f1 = lv[i] * 7, lv[i + 1] * 7 - 0.006
            if 17 <= i < 27 and i not in (20, 21, 26):
                continue
            lo = 0 if i < 14 else int(rng.integers(6, 22))
            hi = len(gx) - 1 if i < 12 else len(gx) - int(rng.integers(8, 28))
            at = lambda f, j: (grid[j][int(f)] * (1 - f % 1) + grid[j][min(7, int(f) + 1)] * (f % 1))
            seam = lo + int(rng.integers(8, 16))
            c = oak * rng.uniform(0.85, 1.2)
            for j in range(lo, hi):
                if j == seam:
                    c, seam = oak * rng.uniform(0.85, 1.2), j + int(rng.integers(11, 18))
                a0, a1, b0, b1 = at(f0, j), at(f1, j), at(f0, j + 1), at(f1, j + 1)
                th = 0.17 if i not in (20, 21, 26) else 0.24
                pt = lambda q, x, o: (x, sg * (q[0] + o), 0.95 + q[1] - 0.10 * (q[1] < 1.4))
                k.quad([pt(a0, gx[j], th), pt(b0, gx[j + 1], th), pt(b1, gx[j + 1], th), pt(a1, gx[j], th)], c, [(gx[j], 0.02, i), (gx[j + 1], 0.02, i), (gx[j + 1], 0.24, i), (gx[j], 0.24, i)], "planks")
    for x in () if begun else np.arange(-17, 17, 2.64):                                                    # deck beams
        b = _frame(x)[4][0]
        k.add(beam((x, -b + 0.1, 5.35), (x, b - 0.1, 5.35), 0.19, oak * rng.uniform(0.85, 1.1), k=5))
    for x in np.arange(-19, 20, 2.0):                                                    # the blocks under the keel
        k.add(block((0.55, 1.5, 0.7), (x, 0, -0.1), OAK, seed=int(x) + 40))
    return k.mesh()


@lru_cache(maxsize=2)
def _yard_still(begun: bool = False) -> Mesh:
    """What stands round the hull: shores, stages, ladders, shear-legs, sheds, timber.  In the slip's own axes, the water beyond x = -30."""
    k = Kit()
    rng = np.random.default_rng(16270)
    pole = np.array((0.47, 0.38, 0.27))
    for sg in (-1, 1):
        for x in (-1.8, 0.18, 2.16) if begun else np.arange(-19, 20, 3.3):                                              # shores that hold it upright
            p = _frame(x)
            y, z = p[4]
            k.add(beam((x + rng.uniform(-.3, .3), sg * (y + 3.0), -0.4), (x, sg * (y + 0.18), z + 1.0), 0.13, pole * rng.uniform(0.75, 1.1), 0.11, 7, seed=x))
        ys = [_frame(x)[4][0] + 1.0 for x in np.arange(-20, 21, 4.0)]
        for q, x in enumerate(() if begun else np.arange(-20, 21, 4.0)):                                      # the stages: uprights, putlogs, boards
            y = ys[q]
            top = 9.5 + rng.uniform(0, 2.2)
            for o in (0.25, 1.85):
                k.add(beam((x, sg * (y + o), -0.4), (x + rng.uniform(-.1, .1), sg * (y + o), top), 0.085, pole * rng.uniform(0.7, 1.15), 0.06, 6, seed=q))
            for z in (3.4, 6.4):
                k.add(beam((x, sg * (y - 0.1), z), (x, sg * (y + 2.2), z), 0.07, pole, k=5))
            if q < 10:
                y1 = ys[q + 1]
                for z in (3.5, 6.5):
                    if rng.random() < 0.86:
                        k.quad([(x - 0.4, sg * (y + 0.3), z), (x + 4.4, sg * (y1 + 0.3), z), (x + 4.4, sg * (y1 + 1.75), z), (x - 0.4, sg * (y + 1.75), z)], (0.52, 0.42, 0.30), [(0, 0, q), (4.8, 0, q), (4.8, 1.5, q), (0, 1.5, q)], "planks")
                        k.quad([(x - 0.4, sg * (y + 1.75), z - 0.06), (x + 4.4, sg * (y1 + 1.75), z - 0.06), (x + 4.4, sg * (y1 + 1.75), z), (x - 0.4, sg * (y + 1.75), z)], (0.36, 0.29, 0.20))
                    k.add(beam((x, sg * (y + 1.88), z + 1.0), (x + 4, sg * (y1 + 1.88), z + 1.0), 0.045, pole, k=5))
        for x in () if begun else (-9.0, 8.5):                                                           # ladders
            y = _frame(x)[4][0] + 3.0
            for o in (-0.22, 0.22):
                k.add(beam((x + o, sg * (y + 1.5), -0.2), (x + o, sg * y, 6.9), 0.045, pole, k=5))
            for z in np.arange(0.3, 6.6, 0.42):
                f = (z + 0.2) / 7.1
                k.add(beam((x - 0.22, sg * (y + 1.5 * (1 - f)), z), (x + 0.22, sg * (y + 1.5 * (1 - f)), z), 0.03, pole, k=4))
    # shear-legs over the bow: two spars lashed at the head, a tackle, and a timber hanging from it
    head = np.array([17.5, 0, 21.0])
    for sg in (-1, 1):
        k.add(beam((18.5, sg * 9.5, -0.3), head + [0, sg * -0.5, 0.8], 0.27, pole, 0.17, 8, seed=sg))
    for q in (0.0, 0.12, 0.24):
        k.add(beam(head + [-0.3, -0.45, q - 0.2], head + [0.3, 0.45, 0.2 - q], 0.09, (0.40, 0.33, 0.22), k=5))
    for g in ((52.0, 12.0, 0.0), (52.0, -12.0, 0.0), (-29.0, 0.0, 0.5)):
        k.add(beam(head, g, 0.035, (0.25, 0.21, 0.15), k=4, paint="plain"))
    # sheds, a sawpit, timber
    for x, y, tn, ln, w, h in ((23, 27, 4, 24, 8.5, 3.6), (-16, 29, -6, 14, 7, 3.2), (34, -24, 80, 13, 7, 3.4), (45, 16, 95, 18, 8, 3.8)):
        k.add(house(ln, w, h, int(x + 40), "logs", np.array(LOGS) * rng.uniform(0.85, 1.25), "shingles", chimneys=int(x == 45), below=1.0).moved(rotation(tn), (x, y, 0)))
    for x, y, tn, lg in ((24, -15, 10, False), (31, -13, 4, True), (-13, -19.5, 3, True), (-3, -20, -4, True), (6, -19, 6, False), (-24, 15, 80, False), (27, 14, 60, True), (16, 18, 12, False), (36, 3, 93, True)):
        k.add(stack(rng.uniform(7, 11), rng.uniform(2.0, 3.0), rng.uniform(0.9, 1.9), int(rng.integers(99)), lg).moved(rotation(tn), (x, y, 0)))
    for _ in range(22):                                                               # crooked oak for frames, lying about
        x, y, a = rng.uniform(-26, 40), rng.choice([-1, 1]) * rng.uniform(11.5, 17), rng.uniform(0, 6.28)
        ln, r = rng.uniform(1.6, 3.4), rng.uniform(0.13, 0.2)
        p = np.array([x, y, r])
        q = p + ln * np.array([np.cos(a), np.sin(a), 0])
        b = a + rng.uniform(0.4, 1.1)
        c = np.array((0.44, 0.33, 0.215)) * rng.uniform(0.75, 1.2)
        k.add(beam(p, q, r, c, r * 0.95, 6, seed=a), beam(q, q + 0.7 * ln * np.array([np.cos(b), np.sin(b), 0]), r * 0.95, c, r * 0.8, 6, seed=a))
    for x in (19.2, 23.2):                                                            # trestles of the sawyers
        for sg in (-1, 1):
            k.add(beam((x - 0.5, -10.5 + sg * 0.9, 0), (x, -10.5 + sg * 0.25, 2.3), 0.10, pole, k=5), beam((x + 0.5, -10.5 + sg * 0.9, 0), (x, -10.5 + sg * 0.25, 2.3), 0.10, pole, k=5))
        k.add(beam((x, -11.6, 2.15), (x, -9.4, 2.15), 0.12, pole, k=6))
    k.add(block((6.4, 0.42, 0.36), (21.2, -10.5, 2.27), (0.56, 0.43, 0.28), seed=8))
    for x, y in ((-6, 12.6), (12, -12.6)):                                              # pots of pitch on their fires
        k.add(turned([(0.05, 0.35), (0.42, 0.42), (0.5, 0.75), (0.42, 1.0), (0.46, 1.05)], (0.055, 0.05, 0.048), 10).moved(None, (x, y, 0)))
        for a in np.linspace(0, 6.28, 6)[:-1]:
            k.add(beam((x + 0.6 * np.cos(a), y + 0.6 * np.sin(a), 0.05), (x, y, 0.35), 0.07, (0.10, 0.08, 0.07), k=5))
    cs = [person(np.random.default_rng(900 + q), "worker" if q % 5 else "man", "stand" if q % 3 else "point")[0].moved(rotation(tn), (x, y, z)) for q, (x, y, z, tn) in enumerate(_YARD_FOLK) if not begun or z == 0]
    n = 2600                                                                          # chips, thickest where the axes are at work
    spots = np.array([(-14.5, 12.4), (30.5, 11.2), (24.4, 12.0), (20.3, -10.5), (2.0, 9.5), (6.0, -9.5), (-8.0, -10.0)])
    chips = np.where(rng.random((n, 1)) < 0.45, rng.uniform(-1, 1, (n, 2)) * [34, 17] + [4, 0], spots[rng.integers(len(spots), size=n)] + rng.normal(0, 1.5, (n, 2)))
    a, r = rng.uniform(0, 6.28, n), rng.uniform(0.018, 0.050, n) * np.where(rng.random(n) < 0.12, 1.8, 1.0)
    v = np.stack([np.stack([chips[:, 0] + r * np.cos(a + q), chips[:, 1] + r * np.sin(a + q), np.full(n, 0.03) + 0.35 * r * q], 1) for q in (0, 2.4, 3.2)], 1).reshape(-1, 3)
    k.add(Mesh(v, np.arange(3 * n).reshape(n, 3), np.tile([0, 0, 1.0], (3 * n, 1)), np.repeat(np.array((0.50, 0.40, 0.265)) * rng.uniform(0.55, 1.1, (n, 1)), 3, 0), np.zeros(3 * n)))
    return k.add(*cs).mesh()


_YARD_FOLK = [(-11, 8.4, 3.55, -90), (2.0, 8.7, 3.55, -80), (9.5, -8.3, 3.55, 100), (-3.5, -8.7, 6.55, 90), (13.5, 7.4, 6.55, -95), (29, -9.5, 0, 160), (30.2, -8.8, 0, 190), (-7.2, 13.4, 0, -60), (27, 8, 0, -140), (-20, 12.5, 0, -30),
              (33, 9.5, 0, 200), (4, 14.4, 0, -100), (36.5, -6.5, 0, 170), (15, -14, 0, 80)]


@lru_cache(maxsize=1)
def _yard_ground() -> Mesh:
    """The yard's own ground in its axes: trodden earth and chips, sloping to the water."""
    n = 60
    x, y = np.meshgrid(np.linspace(-46, 62, n), np.linspace(-42, 42, n), indexing="ij")
    z = np.where(x < -20, 0.11 * (x + 20), 0) + 0.12 * (noise(x / 5, y / 5, 901, 3.0) - 0.5) + 1.3 * ease(28, 42, np.abs(y)) * (noise(x / 20, y / 20, 902, 2.0)) - 0.6 * ease(50, 62, x)
    m = surface(np.dstack([x, y, z]), (0, 0, 0), 0.02)
    m.n *= np.where(m.n[:, 2:] < 0, -1, 1)
    e = ease(20, 36, np.hypot(0.5 * m.v[:, 0], m.v[:, 1]))
    m.c = np.stack([0.75 * e, np.full(len(e), 0.55), 0.95 - 0.55 * e], 1)
    m.o, m.m[:] = m.v + [YARD[0], YARD[1], 2.0], _NUM["rock"]
    return m


def _to_yard(m: Mesh) -> Mesh:
    return m.moved(rotation(YARD_TURN), YARD)


@lru_cache(maxsize=4)
def _yard_whole(sun_: tuple, winter: bool = False):
    m = Mesh.join(*[_to_yard(q) for q in (_yard_ground(), _hull_in_frames(winter), _yard_still(winter))])
    if winter:
        m = snowed(m)
    return m, Shade(m, sun_, 3400)


@lru_cache(maxsize=1)
def _smiths():
    """The men who move: (body, arms with a tool, the shoulder, how they move, where)."""
    out = []
    steel = (0.45, 0.46, 0.48)
    for q, (x, y, z, tn, what) in enumerate([(19.9, -10.5, 2.63, 0, "saw"), (20.6, -10.5, 0.0, 0, "saw"), (-14.5, 12.4, 0, -20, "axe"), (30.5, 11.2, 0, 140, "axe"), (-2.0, 8.3, 3.55, -90, "mallet"), (6.0, -8.6, 6.55, 95, "mallet"), (24.4, 12.0, 0, 20, "axe")]):
        rng = np.random.default_rng(950 + q)
        body, _ = person(rng, "worker", "armless", 1.0, 0.5)
        arms = []
        coat, skin = np.array(WOOLS[q % 10]) * 1.2, np.array(SKIN)
        for sg in (-1, 1):
            a, e, h = np.array([0, 0.176 * sg, 0]), np.array([0.24, 0.14 * sg, -0.13]), np.array([0.47, 0.03 * sg, -0.05])
            arms += [_cloth(tube([a - [0, 0.03 * sg, 0], a, 0.5 * (a + e), e], [0.066, 0.070, 0.062, 0.054], coat, 8), q, 0.5), _cloth(tube([e, 0.5 * (e + h), h], [0.052, 0.048, 0.036], np.array(LINEN) * 0.75, 8), q, 0.5), tube([h, h + [0.05, 0, 0], h + [0.10, 0, 0]], [0.03, 0.042, 0.03], skin, 6)]
        if what == "axe":
            arms += [beam((0.50, -0.05, -0.25), (0.62, 0.05, 0.55), 0.02, (0.5, 0.38, 0.24), k=5), block((0.24, 0.035, 0.16), (0.72, 0.05, 0.44), steel, "plain")]
        elif what == "mallet":
            arms += [beam((0.50, 0, -0.10), (0.56, 0, 0.32), 0.02, (0.5, 0.38, 0.24), k=5), beam((0.46, 0, 0.32), (0.70, 0, 0.32), 0.07, (0.42, 0.31, 0.20), k=7)]
        out.append((body.moved(rotation(tn), (x, y, z)), Mesh.join(*arms), what, x, y, z, tn, rng.uniform(0, 6)))
    return out


def yard(t: float = 0.0, winter: bool = False) -> list:
    """The shipyard in 1627, in the harbour's own axes, as a list of one mesh: the ground, the hull, stages and stores, the men at work and the timber in the tackle.
    ``winter``: a year before that, in snow, with the keel, the posts and the first frames."""
    return [m for m, _ in _yard_pairs(t, winter_sky() if winter else sky(15.0), winter)]


def _yard_pairs(t: float, s: Sky, winter: bool = False):
    whole, sh = _yard_whole(tuple(s.sun), winter)
    ms = []
    saw = 0.36 * math.sin(2 * math.pi * t / 1.7)
    for body, arms, what, x, y, z, tn, ph in _smiths():
        if winter and what == "mallet":
            continue
        ms.append(body)
        if what == "saw":
            up = (0.55 + saw) if z > 1 else (0.20 + saw)
            a = math.asin(np.clip(up - (0.42 if z > 1 else 0.0), -0.9, 0.9)) - (0.75 if z > 1 else -0.65)
        else:
            c = (t / (1.5 if what == "axe" else 0.9) + ph) % 1.0
            swing = ease(0, 0.62, c) * (1 - ease(0.66, 0.80, c))
            a = -0.85 + (1.75 if what == "axe" else 1.1) * float(swing)
        ms.append(arms.moved(rotation(0, math.degrees(a)), (0, 0, 1.385)).moved(rotation(tn), (x, y, z)))
    b = saw
    ms.append(block((0.16, 0.012, 2.5), (20.35, -10.5, 1.15 + b), (0.42, 0.42, 0.43), "plain"))
    for z in (1.15, 3.65):
        ms.append(beam((20.35, -10.75, z + b), (20.35, -10.25, z + b), 0.03, (0.5, 0.38, 0.24), k=5))
    sway = 0.10 * math.sin(0.9 * t)                                                    # a frame of the bow, on its way up
    at = np.array([17.5 + sway, 0.25 * math.sin(0.6 * t), 13.4 + 0.25 * math.sin(0.13 * t)])
    head = np.array([17.5, 0, 20.9])
    oak = (0.50, 0.375, 0.24)
    ms += [beam(head + [d, 0, 0], at + [d, 0, 1.0], 0.022, (0.30, 0.25, 0.17), k=4, paint="plain") for d in (-0.08, 0.08)]
    ms += [beam(at + [0, 0, 1.0], at + [0, -1.2, 0.1], 0.03, (0.30, 0.25, 0.17), k=4, paint="plain"), beam(at + [0, 0, 1.0], at + [0, 1.2, 0.1], 0.03, (0.30, 0.25, 0.17), k=4, paint="plain"),
           beam(at + [0, -2.2, -0.35], at + [0, 0.1, 0.1], 0.18, oak, k=6), beam(at + [0, 0, 0.1], at + [0, 2.1, -0.75], 0.18, oak, k=6), beam(at + [0, 0, 1.0], at + [0, 0, 1.35], 0.12, OAK, k=6)]
    return [(Mesh.join(whole, _to_yard(Mesh.join(*ms))), sh)]                            # one mesh, so that posts stand before the men behind them


def yard_view(w: int = 1920, h: int = 1080, t: float = 0.0, cam: Camera | None = None, hour: float = 15.0, winter: bool = False) -> np.ndarray:
    """A picture of the yard with the harbour and the town behind it.  ``cam`` defaults to a boat's place off the stern, the castle beyond the bow;
    :func:`yard_point` turns the yard's own axes into the harbour's.  ``winter``: in snow, with only the keel, the posts and the first frames up."""
    s = winter_sky() if winter else sky(hour)
    cam = cam or Camera(yard_point(-47, -14, 3.4), yard_point(0, 1.5, 6.6), 62)
    ob = ordered(cam, None, sky_=s, ships=not winter, winter=winter)
    img = scene(cam, w, h, s, Water(t, rough=0.4), ob + [(front_first(m, cam.eye), q) for m, q in _yard_pairs(t, s, winter)])
    for x, y, q in ((-6, 12.6, 0), (12, -12.6, 1)):                                        # smoke of the pitch, leaning with the wind
        for i in range(16):
            u = ((t / 7.0 + i / 16 + 0.3 * q) % 1.0)
            p = yard_point(x, y, 1.1 + 9.5 * u)
            puff(img, cam, (p[0] + 5.5 * u ** 1.3 + 0.4 * math.sin(3 * i + t), p[1] + 3.5 * u ** 1.3, p[2]), 0.35 + 2.3 * u, (0.74, 0.75, 0.76), 0.20 * (1 - u) ** 1.2 * min(1.0, 9 * u))
    return img


def yard_point(x: float, y: float, z: float) -> tuple:
    """A point of the yard's own axes (x along the keel to the bow, y to port, z from the slip) in the harbour's."""
    return tuple(rotation(YARD_TURN) @ np.array([x, y, z], float) + YARD)


# ------------------------------------------------------------------------------------------------------------- a look at it all
def stand_in(s: float | tuple = 0.0) -> Mesh:
    """A plain box where Vasa will be."""
    from explainer.lastten.render3d import box
    x, y, a = route(s) if not isinstance(s, tuple) else s
    k = [box((47, 11, 8), (0, 0, 2.0), (0.32, 0.22, 0.14)), box((14, 10, 5), (-17, 0, 8.5), (0.36, 0.24, 0.14))]
    k += [box((0.7, 0.7, z), (d, 0, z / 2), (0.46, 0.34, 0.21)) for d, z in ((13, 42), (-2, 49), (-15, 30))]
    return Mesh.join(*k).moved(rotation(a), (x, y, 0))


LOOKS = {"the quay and the castle from the water": ((150, -95, 7), (-60, -5, 21), 48, 0.0), "from the ship towards the castle": ((4, -26, 8), (-140, 62, 30), 58, None),
         "the cliffs of Sodermalm": ((330, -640, 5), (440, -880, 17), 58, 0.62), "off Beckholmen, back to the town": ((1470, -885, 5), (300, -590, 20), 42, 1.0),
         "the whole harbour": ((1420, -960, 170), (120, -230, 0), 46, 0.8), "the crowd at 25 m": ((13, -30, 3.4), (-16, -16, 3.2), 40, None)}


def look(name: str, w: int = 1920, h: int = 1080, t: float = 0.7, hour: float = 17.0) -> np.ndarray:
    """One of the test pictures, as shown."""
    from explainer.lastten.render3d import develop
    if name.startswith("bed"):
        hull = ship(46.0, 1)                                                          # bare masts, no canvas or flag, dulled by the water
        bare = hull.m[hull.f[:, 0]] != _NUM["cloth"]
        hull = Mesh(hull.v, hull.f[bare], hull.n, hull.c * 0.5 + 0.5 * np.array([0.30, 0.25, 0.17]), hull.s, hull.o, hull.m).moved(rotation(0, 0, 8), (0, 0, -28.2))
        lamp = ((-9.5, -11.0, -29.2), (0.62, 1.0, 0.05)) if "lamp" in name else None
        return develop(bed(Camera((-19, -13.5, -28.6), (-2, -1, -26.8), 66), w, h, t, [hull], lamp=lamp, light=0.4 if lamp else 1.0), exposure=1.5)
    if name.startswith("shipyard"):
        return develop(yard_view(w, h, t, winter="winter" in name), bloom=0.3)
    eye, at, fov, s = LOOKS[name]
    cam, light = Camera(eye, at, fov), sky(hour)
    hull = [] if s is None else [stand_in(s)]
    return develop(scene(cam, w, h, light, Water(t, rough=0.45), ordered(cam, t, [(q, shadow(q, light) if s < 0.4 else Shade(q, light.sun)) for q in hull], sky_=light)), bloom=0.4)


def main(names=()) -> None:
    import time
    from pathlib import Path
    from PIL import Image, ImageDraw
    all_ = [*LOOKS, "bed", "bed with the lamp", "shipyard, 1627", "shipyard in winter"]
    names = [n for n in all_ if not names or any(q in n for q in names)]
    w, h, cols = 960, 540, 3
    sheet = Image.new("RGB", (w * cols, h * math.ceil(len(names) / cols)))
    for q, n in enumerate(names):
        t = time.time()
        im = Image.fromarray(look(n, 2 * w, 2 * h)[..., :3]).resize((w, h), Image.LANCZOS)
        ImageDraw.Draw(im).text((12, h - 22), n, fill=(255, 255, 255))
        sheet.paste(im, (w * (q % cols), h * (q // cols)))
        print(f"{n}: {time.time() - t:.1f} s", flush=True)
    out = Path("renders/vasa_world.jpg")
    out.parent.mkdir(exist_ok=True)
    sheet.save(out, quality=90)
    print(out)


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])

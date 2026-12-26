"""A suspension bridge that moves: towers, cables, suspenders and a roadway which can ripple, twist, and come apart, for ``render3d`` and ``sea``;
the storm it stands in; and the conifer shores.  Used by the film about the Tacoma Narrows Bridge.

Metres; x along the bridge, 0 at mid-span, y across it, z up, the water at z = 0.

    b = Build()                                   # the bridge of 1940
    mesh = span(b, motion, cam, w, gone=())       # motion(x) -> (lift, tilt in radians), arrays
    sea = StormSea(cam, w, h, sky, water, t)      # a Sea under low, driven cloud
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numba import njit, prange

from .brush import _hash, fbm, smooth
from .paint_road import ROAD_PAINT
from .render3d import rotation, Camera, Mesh, Sky, box, surface
from .sea import Sea, Water

FT = 0.3048


@dataclass
class Build:
    main: float = 2800 * FT
    side: float = 1100 * FT
    wide: float = 39 * FT               # between the cables, and between the girders
    road: float = 26 * FT
    deep: float = 8 * FT                # the stiffening girder or truss
    truss: bool = False
    deck: float = 195 * FT              # the roadway over the water at mid-span
    fall: float = 4.0                   # how much lower it is at the towers
    top: float = 132.5                  # the cables over the towers
    sag: float = 232 * FT
    base: float = 5.0                   # the foot of a tower's steel
    hang: float = 50 * FT
    color: tuple = (0.27, 0.30, 0.285)
    slab: tuple = (0.315, 0.31, 0.295)
    struts: tuple = (0.24, 0.47, 0.985)     # how far up the tower its cross-pieces are, but for the ones by the deck

    def level(self, x):
        """The roadway at rest."""
        return self.deck - self.fall * (np.asarray(x, float) / (self.main / 2)) ** 2 * np.where(np.abs(x) > self.main / 2, 0, 1) - np.where(np.abs(x) > self.main / 2, self.fall + 0.012 * (np.abs(x) - self.main / 2), 0)

    def cable(self, x):
        """The cable at rest: a parabola between the towers, a flatter one down to the anchorage."""
        a = np.abs(np.asarray(x, float))
        mid = self.top - self.sag + self.sag * (a / (self.main / 2)) ** 2
        u = np.clip((a - self.main / 2) / self.side, 0, 1)
        end = self.level(self.main / 2 + self.side) + 1.0
        side = self.top + (end - self.top) * u - 4 * 10.9 * u * (1 - u)
        return np.where(a <= self.main / 2, mid, side)


# ------------------------------------------------------------------------------------------------------------- pieces
def rods(a, b, r, color, shine: float = 0.03, k: int = 4) -> Mesh:
    """Many straight rods at once: ``a[n, 3]`` to ``b[n, 3]``, each of its own radius."""
    a, b = np.atleast_2d(a).astype(float), np.atleast_2d(b).astype(float)
    n = len(a)
    r = np.broadcast_to(np.asarray(r, float), (n,))
    d = b - a
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    ref = np.where(np.abs(d[:, 2:3]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]])
    s = np.cross(d, ref)
    s /= np.maximum(np.linalg.norm(s, axis=1, keepdims=True), 1e-9)
    u = np.cross(s, d)
    th = 2 * np.pi * (np.arange(k) + 0.5) / k
    nn = np.cos(th)[None, :, None] * s[:, None] + np.sin(th)[None, :, None] * u[:, None]
    v = np.concatenate([a[:, None] + r[:, None, None] * nn, b[:, None] + r[:, None, None] * nn], 1)
    i, j = np.arange(k), (np.arange(k) + 1) % k
    f = np.concatenate([np.stack([i, j, j + k], 1), np.stack([i, j + k, i + k], 1)])
    f = (f[None] + 2 * k * np.arange(n)[:, None, None]).reshape(-1, 3)
    c = np.asarray(color, float)
    c = np.repeat(c, 2 * k, 0) if c.ndim == 2 else np.tile(c, (2 * k * n, 1))
    return Mesh(v.reshape(-1, 3), f, np.concatenate([nn, nn], 1).reshape(-1, 3), c, np.full(2 * k * n, shine))


def _least(cam: Camera, w: int, p, r: float, px: float = 0.42):
    """A radius of at least ``px`` pixels where ``p`` is, so that thin ropes far off are drawn whole and not in dots."""
    z = np.maximum((np.asarray(p, float) - np.asarray(cam.eye, float)) @ cam.basis()[2], 1.0)
    return np.maximum(r, px * z * np.tan(np.radians(cam.fov) / 2) / (w / 2))


def _strip(P, Q, own, what: str | None, color, shine=0.05) -> Mesh:
    """A ribbon between two lines of points."""
    m = surface(np.stack([P, Q], 1), color, shine)
    if what:
        m.o, m.m = own.reshape(-1, 3), np.full(len(m.v), ROAD_PAINT[what], dtype=np.int64)
    return m


def still(x):
    return np.zeros_like(x), np.zeros_like(x)


def frame_at(b: Build, x, y, z, lift, tilt):
    """World points from places on the deck: ``y`` across, ``z`` over the roadway, turned about the middle of the road."""
    c, s = np.cos(tilt), np.sin(tilt)
    return np.stack([np.broadcast_to(x, np.shape(lift)).astype(float), y * c - z * s, b.level(x) + lift + y * s + z * c], -1)


def _ribbons(b: Build, x, lift, tilt, fine=True) -> list:
    """The roadway and its girders along the stations ``x``."""
    at = lambda y, z: frame_at(b, x, y, z, lift, tilt)
    own = lambda y0, z0, y1, z1: np.stack([np.stack([x, np.full_like(x, y0), np.full_like(x, z0)], -1), np.stack([x, np.full_like(x, y1), np.full_like(x, z1)], -1)], 1)
    h, r = b.wide / 2, b.road / 2
    hi = 0.95 if not b.truss else 0.35
    lo = hi - b.deep if not b.truss else -0.9
    out = []
    for y0, y1 in ((-r, -r / 2), (-r / 2, 0), (0, r / 2), (r / 2, r)):
        out.append(_strip(at(y0, 0), at(y1, 0), own(y0, 0, y1, 0), "concrete road", b.slab, 0.0))
    for s in (-1, 1):
        out.append(_strip(at(s * r, 0), at(s * r, 0.2), own(0, 0, 0, 0), None, np.array(b.slab) * 0.72))
        out.append(_strip(at(s * r, 0.2), at(s * (h - 0.35), 0.2), own(s * (r + 9), 0, s * (h + 9), 0), "concrete road", np.array(b.slab) * 1.05))
        if not b.truss:
            mid = (hi + lo) / 2
            for e in (-0.04, 0.04):
                out.append(_strip(at(s * h + e, lo), at(s * h + e, hi), own(0, lo - mid, 0, hi - mid), "girder", b.color))
            for z in (lo, hi):
                out.append(_strip(at(s * h - 0.24, z), at(s * h + 0.24, z), own(0, 0, 0, 0), None, np.array(b.color) * 1.12))
        else:
            out.append(_strip(at(s * h, -0.75), at(s * h, 0.15), own(0, 0, 0, 0), None, b.color))
    out.append(_strip(at(-h, -0.45), at(h, -0.45), own(0, 0, 0, 0), None, np.array(b.slab) * 0.55))
    return out


def _under(b: Build, x, lift, tilt, step=25 * FT) -> list:
    """Floor beams and bracing below the road, and the panels of a truss."""
    h = b.wide / 2
    k = np.arange(np.ceil(x[0] / step), np.floor(x[-1] / step) + 1) * step
    if len(k) < 2:
        return []
    f = lambda q, y, z: frame_at(b, q, y, z, np.interp(q, x, lift), np.interp(q, x, tilt))
    c = np.array(b.color) * 0.85
    out = [rods(f(k, -h, -0.85), f(k, h, -0.85), 0.34, c), rods(f(k[:-1], -h, -1.3), f(k[1:], h, -1.3), 0.13, c), rods(f(k[:-1], h, -1.3), f(k[1:], -h, -1.3), 0.13, c)]
    if b.truss:
        lo, hi = 0.35 - b.deep, 0.35
        for s in (-h, h):
            for z, r in ((lo, 0.36), (hi, 0.36)):
                out.append(rods(f(k[:-1], s, z), f(k[1:], s, z), r, b.color))
            out.append(rods(f(k, s, lo), f(k, s, hi), 0.17, b.color))
            up = np.arange(len(k) - 1) % 2 == 0
            out.append(rods(f(k[:-1], s, np.where(up, lo, hi)), f(k[1:], s, np.where(up, hi, lo)), 0.23, b.color))
        out += [rods(f(k, -h, lo), f(k, h, lo), 0.25, c), rods(f(k[:-1], -h, lo), f(k[1:], h, lo), 0.17, c), rods(f(k[:-1], h, lo), f(k[1:], -h, lo), 0.17, c)]
    return out


def _railing(b: Build, x, lift, tilt, cam, w) -> list:
    """A light rail along each footpath, over the girder's top."""
    near = np.abs(x - cam.eye[0]) < 260
    if near.sum() < 2 or b.truss and False:
        return []
    out, h = [], b.wide / 2
    q = x[near]
    for s in (-h, h):
        for z in (1.18, 1.42):
            p = frame_at(b, q, s, z, lift[near], tilt[near])
            out.append(rods(p[:-1], p[1:], _least(cam, w, p[:-1], 0.03, 0.3), np.array(b.color) * 1.1))
    return out


def tower(b: Build, sign: int, lean: float = 0.0) -> Mesh:
    """One tower: two tapering legs, cross-pieces, a pier.  ``lean``: metres its top has gone towards the shore."""
    X, out = sign * b.main / 2, []
    tall = b.top - b.base
    bend = lambda z: sign * lean * (np.clip(z - b.base, 0, None) / tall) ** 1.6
    zs = np.linspace(b.base, b.top + 1.4, 15)
    half = b.wide / 2
    leg = lambda z: half + (0.17 * half) * (1 - (z - b.base) / tall)                 # the legs lean in a little as they rise
    size = lambda z: 1.0 - 0.32 * (z - b.base) / tall
    for s in (-1, 1):
        ring = np.array([(-1, -1), (-1, 1), (1, 1), (1, -1), (-1, -1)], float)
        for q in range(4):
            p = np.empty((len(zs), 2, 3))
            own = np.empty_like(p)
            for e in range(2):
                dx, dy = ring[q + e]
                p[:, e] = np.stack([X + bend(zs) + 2.05 * dx * size(zs), s * leg(zs) + 1.35 * dy * size(zs), zs], 1)
                own[:, e] = np.stack([np.full(len(zs), 2.05 * dx + 1.35 * dy), np.full(len(zs), float(q)), zs], 1)
            m = surface(p, b.color, 0.06)
            m.o, m.m = own.reshape(-1, 3), np.full(len(m.v), ROAD_PAINT["tower steel"], dtype=np.int64)
            out.append(m)
        out.append(box((3.6, 2.6, 0.5), (X + bend(b.top + 1.6), s * leg(b.top), b.top + 1.6), np.array(b.color) * 0.9))
        out.append(box((5.2, 3.9, 1.6), (X, s * leg(b.base), b.base + 0.8), np.array(b.color) * 0.95))
    dk = (float(b.level(X)) - 5.2 - b.base) / tall
    for u, high in [(q, 3.2) for q in b.struts] + [(dk if not b.truss else dk - 0.055, 3.4), ((dk + 1) / 2 + 0.05, 3.0)]:
        z = b.base + u * tall
        m = box((2.4 * size(z), 2 * leg(z), high), (X + bend(z), 0, z), b.color)
        m.o, m.m = np.stack([m.v[:, 1], np.zeros(len(m.v)), m.v[:, 2]], 1), np.full(len(m.v), ROAD_PAINT["tower steel"], dtype=np.int64)
        out.append(m)
    for size_, at in (((20, 36, 7.5), (X, 0, 1.2)), ((22, 38, 2.6), (X, 0, -0.2))):
        m = box(size_, at, (0.40, 0.39, 0.365))
        m.o, m.m = np.stack([m.v[:, 0] - X, m.v[:, 1], m.v[:, 2]], 1), np.full(len(m.v), ROAD_PAINT["pier"], dtype=np.int64)
        out.append(m)
    return Mesh.join(*out)


def span(b: Build, motion=still, cam: Camera | None = None, w: int = 1920, gone=(), fallen=(), lean: float = 0.0, slack: float = 0.0, step: float = 50 * FT / 5, snapped=(), reach: float = 1e9, under: bool = True) -> Mesh:
    """The whole bridge.  ``motion(x)``: lift and tilt.  ``gone``: stretches (x0, x1) of roadway that are not there.  ``fallen``: pieces (x0, x1, drop, pitch, tilt) in the
    air, each rigid.  ``lean``: metres the towers' tops are pulled ashore.  ``slack``: metres the side spans hang below their line."""
    H, E = b.main / 2, b.main / 2 + b.side
    cam = cam or Camera((0, -600, 60), (0, 0, 60))
    out = []

    def moved(x):
        lift, tilt = motion(x)
        return lift - slack * np.where(np.abs(x) > H, np.sin(np.pi * np.clip((np.abs(x) - H) / b.side, 0, 1)), 0), tilt
    cuts = sorted([(-E - 1, -E), *[(min(a, c), max(a, c)) for a, c in gone], (E, E + 1)])
    for (_, a), (c, _) in zip(cuts, cuts[1:]):
        if c - a < 2:
            continue
        x = np.linspace(a, c, max(2, int((c - a) / step) + 1))
        lift, tilt = moved(x)
        out += _ribbons(b, x, lift, tilt)
        if under:
            out += _under(b, x, lift, tilt)
        out += _railing(b, x, lift, tilt, cam, w)
    for a, c, drop, pitch, turn in fallen:
        x = np.linspace(a, c, max(2, int((c - a) / step) + 1))
        lift = -drop + (x - (a + c) / 2) * np.sin(pitch)
        parts = _ribbons(b, x, lift, np.full_like(x, turn)) + _under(b, x, lift, np.full_like(x, turn))
        out += parts
    inside = lambda x: np.any([(x > a) & (x < c) for a, c in gone], axis=0) if len(gone) else np.zeros(len(x), bool)
    # the cables: what the roadway does at its edge, they do
    x = np.arange(-E, E + 0.1, b.hang / 2)
    rise = 1 - inside(x).astype(float)
    if len(gone):
        rise = np.convolve(np.pad(rise, 6, mode='edge'), np.hanning(13) / np.hanning(13).sum(), 'valid')
    for s in (-1, 1):
        lift, tilt = moved(x)
        y = s * b.wide / 2
        dz = (lift + y * np.sin(tilt)) * rise
        X = x + np.sign(x) * lean * np.exp(-((np.abs(x) - H) / 160) ** 2)
        z = b.cable(x) + dz
        p = np.stack([X, np.full_like(x, y), z], 1)
        out.append(rods(p[:-1], p[1:], _least(cam, w, p[:-1], 0.24, 0.5), (0.135, 0.14, 0.14), 0.1, 7))
        q = np.arange(-int(E / b.hang), int(E / b.hang) + 1) * b.hang + b.hang * 0.02
        q = q[(np.abs(np.abs(q) - H) > 6) & (np.abs(q) < E - 12)]
        lq, tq = moved(q)
        off = inside(q)
        top = np.stack([q, np.full_like(q, y), np.interp(q, x, z)], 1)
        foot = frame_at(b, q, y, 0.95, lq, tq)
        long = np.minimum(b.cable(q) - b.level(q) - 1.0, 60.0)
        foot[off] = top[off] - np.stack([np.zeros(off.sum()), np.zeros(off.sum()), long[off] * 0.97], 1)
        ok = top[:, 2] - foot[:, 2] > 0.4
        for bad in snapped:
            ok &= np.abs(q - bad) > 5
        for d in (-0.16, 0.16):
            if d > 0:
                ok = ok & (np.abs(q - cam.eye[0]) < 200)
            out.append(rods(top[ok] + [d, 0, 0], foot[ok] + [d, 0, 0], _least(cam, w, top[ok], 0.035, 0.30), (0.17, 0.175, 0.175)))
    out += [tower(b, -1, lean), tower(b, 1, lean)]
    m = Mesh.join(*out)
    return m


# ------------------------------------------------------------------------------------------------------ things on the road
def _loft(rows, color, shine, paint=None) -> Mesh:
    """Rounded boxes strung along x: ``(x, half width, low, high, squareness)``."""
    th = np.linspace(0, 2 * np.pi, 29)
    p = []
    for x, a, lo, hi, e in rows:
        c, s = np.cos(th), np.sin(th)
        p.append(np.stack([np.full(29, x), a * np.sign(c) * np.abs(c) ** e, (lo + hi) / 2 + (hi - lo) / 2 * np.sign(s) * np.abs(s) ** e], 1))
    m = surface(np.array(p), color, shine)
    if paint:
        m.o, m.m = m.v.copy(), np.full(len(m.v), ROAD_PAINT[paint], dtype=np.int64)
    return m


def _disc(c, r, y, color, k=16) -> Mesh:
    th = np.linspace(0, 2 * np.pi, k + 1)[:-1]
    v = np.concatenate([[c], np.asarray(c) + r * np.stack([np.cos(th), 0 * th, np.sin(th)], 1)])
    return Mesh(v, np.array([[0, 1 + i, 1 + (i + 1) % k] for i in range(k)]), np.tile([0, float(y), 0], (k + 1, 1)), np.tile(np.asarray(color, float), (k + 1, 1)), np.full(k + 1, 0.2))


def motor_car(color=(0.035, 0.05, 0.045), shine=0.30, door: bool = False) -> Mesh:
    """A saloon of the late thirties, 4.7 m long, heading +x, its wheels on z = 0."""
    k = [_loft([(-2.25, 0.05, 0.62, 0.70, .7), (-2.20, 0.45, 0.48, 0.95, .6), (-1.95, 0.70, 0.40, 1.10, .55), (-1.4, 0.80, 0.36, 1.14, .5), (0.7, 0.80, 0.36, 1.12, .5), (1.0, 0.60, 0.38, 1.10, .55), (1.9, 0.42, 0.42, 1.03, .55), (2.18, 0.30, 0.50, 0.95, .6), (2.24, 0.05, 0.7, 0.75, .7)], color, shine, "motor car"),
         _loft([(-2.02, 0.10, 0.95, 1.05, .8), (-1.80, 0.52, 0.95, 1.28, .7), (-1.45, 0.64, 0.95, 1.53, .6), (-0.9, 0.68, 0.95, 1.66, .55), (0.0, 0.68, 0.95, 1.68, .55), (0.55, 0.64, 0.95, 1.62, .6), (0.92, 0.58, 0.95, 1.30, .65), (1.12, 0.5, 0.95, 1.06, .7)], color, shine, "motor car")]
    for x in (-1.42, 1.45):
        for s in (-1, 1):
            k.append(_loft([(x - 0.62, 0.02, 0.34, 0.42, .8), (x - 0.52, 0.13, 0.36, 0.66, .7), (x - 0.2, 0.17, 0.42, 0.88, .7), (x + 0.2, 0.17, 0.42, 0.88, .7), (x + 0.55, 0.14, 0.40, 0.66, .7), (x + 0.72, 0.03, 0.44, 0.52, .8)], color, shine).moved(None, (0, 0.72 * s, 0)))
            k += [rods([[x, (0.64) * s, 0.34]], [[x, 0.82 * s, 0.34]], 0.34, (0.02, 0.02, 0.02), 0.05, 16), _disc((x, 0.835 * s, 0.34), 0.335, s, (0.022, 0.022, 0.022)), _disc((x, 0.845 * s, 0.34), 0.17, s, (0.30, 0.30, 0.28))]
    for s in (-1, 1):
        k += [_loft([(1.62, .02, .78, .80, 1), (1.72, .09, .70, .88, 1), (1.98, .11, .68, .90, 1), (2.0, .1, .69, .89, 1)], np.array(color) * 1.0, 0.4).moved(None, (0, 0.52 * s, 0)), _loft([(2.0, .1, .69, .89, 1), (2.03, .01, .78, .80, 1)], (0.75, 0.74, 0.68), 0.5).moved(None, (0, 0.52 * s, 0))]
        k.append(box((0.05, 1.5, 0.09), (2.36 if s > 0 else -2.36, 0, 0.48), (0.5, 0.5, 0.5), 0.6))
    if door:                                                                # the driver's door, left open
        k.append(box((0.95, 0.06, 0.92), (-0.47, 0, 0.0), color, shine).moved(rotation(-62, 0, 0), (0.80, 0.74, 1.0)))
    return Mesh.join(*k)


def van(color=(0.24, 0.05, 0.04)) -> Mesh:
    """A small delivery van of the time, heading +x."""
    k = [_loft([(-2.7, 1.0, 0.7, 2.45, .25), (0.55, 1.0, 0.7, 2.45, .25), (0.6, 0.98, 0.72, 2.4, .3)], color, 0.12), box((0.04, 1.9, 1.6), (-2.72, 0, 1.55), np.array(color) * 0.8),
         _loft([(0.6, .88, .5, 2.05, .4), (1.25, .86, .5, 2.0, .45), (1.55, .80, .5, 1.45, .5)], color, .2), _loft([(1.5, .55, .5, 1.30, .5), (2.45, .42, .5, 1.22, .5), (2.52, .3, .6, 1.1, .6)], color, .2),
         box((0.5, 1.80, 0.5), (0.95, 0, 1.62), (0.03, 0.035, 0.04), 0.3), box((0.04, 1.4, 0.46), (1.44, 0, 1.68), (0.03, 0.035, 0.04), 0.4)]
    for x in (-1.75, 1.85):
        for s in (-1, 1):
            k += [rods([[x, 0.72 * s, 0.4]], [[x, 0.95 * s, 0.4]], 0.4, (0.02, 0.02, 0.02), 0.05, 16), _disc((x, 0.965 * s, 0.4), 0.39, s, (0.022, 0.022, 0.022)), _disc((x, 0.975 * s, 0.4), 0.2, s, (0.3, 0.29, 0.25))]
    return Mesh.join(*k)


# ------------------------------------------------------------------------------------------------------------- the shores
@njit(cache=True)
def _fir(n, seed, px, py, pz, high, v, f, nn, cc):
    for q in range(n):
        g = 0.55 + 0.65 * _hash(q, 1, seed)
        warm = _hash(q, 2, seed)
        turn = 6.28 * _hash(q, 3, seed)
        for tier in range(3):
            lo, hi = pz[q] + high[q] * (0.10 + 0.27 * tier), pz[q] + high[q] * (0.52 + 0.24 * tier)
            r = high[q] * (0.20 - 0.050 * tier) * (0.8 + 0.4 * _hash(q, 4, seed))
            b = (q * 3 + tier) * 7
            v[b, 0], v[b, 1], v[b, 2] = px[q], py[q], hi
            nn[b, 0], nn[b, 1], nn[b, 2] = 0.0, 0.0, 1.0
            for e in range(6):
                a = turn + e * 1.0472 + 0.5 * tier
                k = r * (0.75 + 0.5 * _hash(q * 7 + e, tier, seed))
                v[b + 1 + e, 0], v[b + 1 + e, 1], v[b + 1 + e, 2] = px[q] + k * np.cos(a), py[q] + k * np.sin(a), lo - 0.05 * high[q] * _hash(q + e, 9, seed)
                nn[b + 1 + e, 0], nn[b + 1 + e, 1], nn[b + 1 + e, 2] = 0.9 * np.cos(a), 0.9 * np.sin(a), 0.42
                m = (q * 3 + tier) * 6 + e
                f[m, 0], f[m, 1], f[m, 2] = b, b + 1 + e, b + 1 + (e + 1) % 6
            for e in range(7):
                k = g * (1.25 if e == 0 else 0.62)
                cc[b + e, 0], cc[b + e, 1], cc[b + e, 2] = (0.030 + 0.024 * warm) * k, (0.052 + 0.012 * warm) * k, (0.030 + 0.004 * warm) * k


def firs(xy, z, high, seed: int = 0) -> Mesh:
    """Conifers, ``n`` of them, each three ragged cones."""
    n = len(xy)
    v, nn, cc = np.zeros((n * 21, 3)), np.zeros((n * 21, 3)), np.zeros((n * 21, 3))
    f = np.zeros((n * 18, 3), np.int64)
    _fir(n, seed, xy[:, 0].astype(float), xy[:, 1].astype(float), np.asarray(z, float), np.asarray(high, float), v, f, nn, cc)
    return Mesh(v, f, nn, cc, np.full(len(v), 0.02))


# --------------------------------------------------------------------------------------------------------------- the storm
@njit(parallel=True, fastmath=True)
def _storm(img, w, h, basis, scale, t, sun, dark, pale, gap, flip, seed):
    """Low cloud, torn and driven, over the whole sky: a sheet overhead with rolls under it, paler towards the horizon and where the sun is."""
    for j in prange(h):
        v = (h / 2 - j - 0.5) / scale
        for i in range(w):
            u = (i + 0.5 - w / 2) / scale
            dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
            dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
            dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            n = 1 / np.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx * n, dy * n, dz * n
            if flip:
                dz = abs(dz)
            elif dz < -2e-5:
                continue
            r = 1.0 / (dz + 0.055)                                          # the sheet curves down to the horizon
            x, y = 700 * r * dx, 700 * r * dy - 17.0 * t                          # carried north
            octs = max(1.5, min(5.5, np.log2(max(1.01, 900 * scale / (700 * r * r) / 1.5))))
            wx = fbm(x / 900, y / 900, seed + 3, 3.0) - 0.5
            a = fbm(x / 640 + 1.3 * wx, y / 1100 + 0.9 * wx, seed, octs)
            q = fbm(x / 210 + 2.0 * wx, y / 330, seed + 9, max(1.0, octs - 1))
            low = smooth(0.34, 0.68, 0.72 * a + 0.28 * q)                        # 0: a gap where the sheet is thin; 1: the belly of a roll
            c = max(0.0, dx * sun[0] + dy * sun[1] + dz * sun[2])
            near = np.exp(-dz * 5.0)
            bright = (1 - low) * (0.40 + 0.75 * c ** 3) + 0.10 * (q - 0.5)
            for k in range(3):
                s = dark[k] + (pale[k] - dark[k]) * min(1.0, max(0.0, bright))
                s += (gap[k] - s) * 0.80 * c ** 6 * (1 - low)
                img[j, i, k] = s * (1 - near) + (0.62 * pale[k] + 0.38 * gap[k] * (0.55 + 0.45 * c)) * near


@njit(parallel=True, fastmath=True)
def _caps(img, eye, basis, scale, t, much, wind, white, see):
    """Crests breaking in the wind, and the lines of foam they leave along it."""
    h, w = img.shape[:2]
    cw, sw = np.cos(wind), np.sin(wind)
    for j in prange(h):
        v = (h / 2 - j - 0.5) / scale
        for i in range(w):
            u = (i + 0.5 - w / 2) / scale
            dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
            dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
            dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            n = 1 / np.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx * n, dy * n, dz * n
            if dz >= -1e-4:
                continue
            d = -eye[2] / dz
            if d > 3 * see:
                continue
            x, y = eye[0] + d * dx, eye[1] + d * dy
            a, b = cw * x + sw * y, -sw * x + cw * y                             # along the wind, and across it
            foot = d / scale / max(0.03, -dz) ** 0.6
            field = fbm(a / 160 - 0.02 * t, b / 110, 301, 2.0)
            q = fbm((a - 3.4 * t) / 3.4, b / 7.5, 303, 3.0) + 0.30 * (field - 0.5)
            cap = smooth(0.655, 0.76, q) * smooth(0.40, 0.72, fbm(a / 0.9 - 1.1 * t, b / 0.9, 304, max(0.6, min(4.0, np.log2(max(1.01, 2.0 / max(foot, 0.02)))))))
            lane = smooth(0.62, 0.80, fbm(a / 38 - 0.03 * t, b / 2.2, 305, max(0.6, min(3.0, np.log2(max(1.01, 5.0 / max(foot, 0.02)))))))
            fine = smooth(4.0, 1.0, foot)
            k = much * (fine * (1.0 * cap + 0.13 * lane) + (1 - fine) * 0.045 * (0.5 + field)) * np.exp(-(d / see) ** 1.2)
            for c in range(3):
                img[j, i, c] += (white[c] - img[j, i, c]) * min(0.9, k)


class StormSea(Sea):
    """A sea under a storm's cloud.  ``dark``, ``pale``, ``gap``: the cloud's belly, its thin places, and those with the sun behind them."""

    def __init__(self, cam, w, h, sky: Sky, water: Water, t: float, dark=(0.30, 0.335, 0.385), pale=(0.92, 0.965, 1.0), gap=(1.45, 1.40, 1.26), seed=7, half=2):
        super().__init__(cam, w, h, sky, water, half)
        self.t = float(t)
        s = self.a[0]
        d, p, g = (np.asarray(q, float) for q in (dark, pale, gap))
        b = cam.basis()
        _storm(self.img, w, h, b, self.scale, float(t), s, d, p, g, False, seed)
        _storm(self.mir, w // half, h // half, b, self.scale / half, float(t), s, d, p, g, True, seed)

    def surface(self) -> np.ndarray:
        img = super().surface()
        _caps(img, np.asarray(self.cam.eye, float), self.cam.basis(), self.scale, self.t, 1.0, np.radians(self.water.wind), 0.92 * self.a[3], float(self.sky.see))
        return img

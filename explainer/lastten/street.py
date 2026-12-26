"""A city street under a grey sky: a renderer for *The Last Ten Minutes* that draws many boxes, paints brick, timber, steel and molasses on them
pixel by pixel, and lights them by how much sky each place can see.

    light = sky_light(solid, x0, y0, step, slab)            # once: how much of the sky is seen from everywhere in the streets
    img = render(cam, w, h, sky, [mesh, ...], light, look)  # one frame, linear RGB

Meshes are ``render3d.Mesh``; their paint numbers are this module's ``WALL`` … (100 and up).  ``own`` means, for walls: metres along the wall, a seed,
metres up; for steel plates: metres round the tank, 0, metres up; for molasses: how deep it is there, how fast it moves, 0.
Everything is in metres, z up.  Triangles may reach behind the camera (they are drawn in homogeneous coordinates), so ground can be coarse.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numba import njit, prange

from .brush import _hash, _line, _mix, fbm, smooth, value_noise
from .render3d import Camera, Mesh, Shade, Sky, _high, _sky

SETTS, PAVEMENT, YARD, WHARF, GRASS, SEA = 100, 101, 102, 103, 104, 105
BRICKS, BOARDS, SHED, ROOF, PLAINBRICK = 110, 111, 112, 114, 115
MOLASSES, PLATES, CONCRETE = 120, 121, 122
IRON, TIES, CAR, TIMBER, STAINED = 130, 131, 132, 133, 134


@dataclass
class Look:
    """What changes from shot to shot.  ``brown``: how much of the tank has been painted (0..1); ``leak``: how much runs down its seams; ``lamps``: how
    many windows are lit (0..1); ``wind``: ripples on the harbour."""
    t: float = 0.0
    brown: float = 1.0
    leak: float = 0.5
    lamps: float = 0.15
    wind: float = 0.5
    harbour: float = 0.0           # how brown the harbour is
    snow: float = 0.0
    stiff: float = 0.0             # 0: the molasses runs; 1: it has set, with every ripple still in it

    def array(self):
        return np.array([self.t, self.brown, self.leak, self.lamps, 0.0, 0.0, self.wind, self.harbour, self.snow, self.stiff], float)


# ------------------------------------------------------------------------------------------------------------------ paint
@njit(cache=True, inline="always")
def _oct(size, foot):
    return max(0.0, min(4.0, np.log2(max(1.0, size / max(foot, 1e-3)))))


@njit(cache=True, inline="always")
def _rows(x, n, half, foot):
    """A line across at every whole step of ``n``."""
    return _line(np.mod(x + 0.5 * n, n) - 0.5 * n, half, foot)


@njit(cache=True)
def _window(c, g, u, z, w, h, z0, seed, cell, foot, lamps, frame):
    """A sash window ``w`` by ``h``, its middle at u = 0, its sill at ``z0``.  Returns how much of the pixel is glass."""
    f = 0.5 * foot
    e = min(w / 2 - abs(u), z - z0, z0 + h - z)
    if e < -0.35 - foot:
        return 0.0
    sill = _line(z - (z0 - 0.09), 0.09, foot) * smooth(-f, f, w / 2 + 0.14 - abs(u))
    lint = _line(z - (z0 + h + 0.13), 0.13, foot) * smooth(-f, f, w / 2 + 0.12 - abs(u))
    _mix(c, 0.85 * max(sill, lint), frame[0], frame[1], frame[2])
    k = smooth(-f - 1e-4, f + 1e-4, e)
    if k <= 0:
        return 0.0
    bar = max(_line(u, 0.022, foot), _line(z - (z0 + 0.5 * h), 0.035, foot), smooth(0.07 + f, 0.07 - f, e))
    r = _hash(cell, seed, 5)
    lit = 1.0 if r < lamps else 0.0
    blind = z0 + h * (0.45 + 0.6 * _hash(cell, seed, 6))
    d0, d1, d2 = 0.030, 0.032, 0.036
    if z > blind:
        v = 0.20 + 0.16 * _hash(cell, seed, 7)
        d0, d1, d2 = v, 0.93 * v, 0.78 * v
    if lit > 0:
        v = 0.8 + 0.5 * _hash(cell, seed, 8)
        d0, d1, d2 = 1 + 0.55 * v, 1 + 0.27 * v, 1 + 0.06 * v
    _mix(c, k, d0, d1, d2)
    _mix(c, k * bar, 0.8 * frame[0], 0.8 * frame[1], 0.8 * frame[2])
    if g[0] < 1:
        g[0] = max(g[0], 0.55 * k * (1 - bar) * (1 - 0.7 * lit))
    return k


@njit(cache=True)
def paint(m, a, b, z, x, y, nz, foot, L, c, g):
    """The colour ``c`` of a point: its own (a, b, z), its place (x, y); ``g[0]`` becomes how much it mirrors, ``g[1]`` how high it is for the sticky tide."""
    seed = int(np.floor(b + 0.5))
    if m == SETTS:                                                                     # granite setts, laid in rows across the street
        o = _oct(9.0, foot)
        n = fbm(x / 9, y / 9, 11, o)
        for k in range(3):
            c[k] *= 0.74 + 0.52 * n
        p, q = 0.92 * x - 0.39 * y, 0.39 * x + 0.92 * y
        i = np.floor(p / 0.13)
        qq = q + 0.12 * np.mod(i, 2)
        near = smooth(0.12, 0.02, foot)
        if near > 0:
            v = _hash(int(i), int(np.floor(qq / 0.24)), 3)
            gap = max(_rows(p, 0.13, 0.010, foot), _rows(qq, 0.24, 0.010, foot))
            for k in range(3):
                c[k] *= 1 + near * (0.34 * (v - 0.5))
            _mix(c, near * 0.65 * gap, 0.05, 0.045, 0.04)
        g[0] = 0.10 * smooth(0.45, 0.7, n)
    elif m == PAVEMENT:
        o = _oct(3.0, foot)
        n = fbm(x / 3, y / 3, 13, o)
        for k in range(3):
            c[k] *= 0.8 + 0.4 * n
        _mix(c, 0.4 * max(_rows(0.92 * x - 0.39 * y, 1.2, 0.012, foot), _rows(0.39 * x + 0.92 * y, 1.2, 0.012, foot)), 0.1, 0.1, 0.1)
    elif m == YARD:                                                                    # cinders, mud and wheel ruts
        n = fbm(x / 14, y / 14, 21, _oct(14, foot))
        r = fbm(x / 2.2, y / 2.2, 22, _oct(2.2, foot))
        for k in range(3):
            c[k] *= 0.55 + 0.6 * n + 0.32 * r
        _mix(c, 0.35 * smooth(0.56, 0.72, n), 0.10, 0.085, 0.07)
        g[0] = 0.35 * smooth(0.60, 0.68, 0.7 * n + 0.3 * r)
    elif m == WHARF:
        i = np.floor(y / 0.26)
        v = _hash(int(i), int(np.floor(x / 5.0 + 0.37 * np.mod(i, 3))), 4)
        n = fbm(x / 6, y / 6, 23, _oct(6, foot))
        for k in range(3):
            c[k] *= (0.7 + 0.5 * n) * (0.80 + 0.4 * v)
        _mix(c, 0.7 * _rows(y, 0.26, 0.012, foot), 0.03, 0.03, 0.03)
    elif m == GRASS:
        n = fbm(x / 11, y / 11, 24, _oct(11, foot))
        r = fbm(x / 0.4, y / 0.4, 25, _oct(0.4, foot))
        for k in range(3):
            c[k] *= 0.72 + 0.36 * n + 0.20 * r
        _mix(c, 0.10 * smooth(-0.2, 0.2, np.sin(0.7 * (0.92 * x - 0.39 * y))), 0.20, 0.30, 0.08)
    elif m == BRICKS or m == PLAINBRICK or m == BOARDS or m == SHED:
        n = fbm(a / 5 + 7 * seed, z / 5, 31, _oct(5, foot))
        tone = 0.84 + 0.32 * n
        if m == SHED:
            i = np.floor(a / 0.22)
            tone *= 0.86 + 0.28 * _hash(int(i), seed, 9)
            for k in range(3):
                c[k] *= tone
            _mix(c, 0.55 * _rows(a, 0.22, 0.010, foot), 0.03, 0.03, 0.03)
            u = np.mod(a, 8.0) - 4.0                                                      # a sliding door in each bay
            e = min(1.7 - abs(u), 3.3 - z)
            if e > -0.2:
                k0 = smooth(-foot, foot, e)
                for k in range(3):
                    c[k] *= 1 - 0.38 * k0
                _mix(c, 0.6 * _line(e, 0.05, foot), 0.05, 0.05, 0.05)
                _mix(c, 0.5 * k0 * _line(abs(u) - 0.52 * z, 0.05, foot), 0.05, 0.05, 0.05)
        elif m == BOARDS:
            for k in range(3):
                c[k] *= tone
            _mix(c, 0.32 * _rows(z, 0.14, 0.013, foot), 0.05, 0.05, 0.05)
        else:
            near = smooth(0.08, 0.012, foot)
            if near > 0:
                j = np.floor(z / 0.072)
                i = np.floor((a + 0.105 * np.mod(j, 2)) / 0.21)
                v = _hash(int(i), int(j), seed + 40)
                for k in range(3):
                    c[k] *= 1 + near * 0.5 * (v - 0.5)
                _mix(c, near * 0.45 * max(_rows(z, 0.072, 0.006, foot), _rows(a + 0.105 * np.mod(j, 2), 0.21, 0.006, foot)), 0.36, 0.33, 0.30)
            for k in range(3):
                c[k] *= tone
            soot = smooth(0.35, 0.75, fbm(a / 1.1, z / 9, 33 + seed, _oct(1.1, foot)))
            for k in range(3):
                c[k] *= 1 - 0.30 * soot
        if m == BRICKS or m == BOARDS:                                                   # windows: storeys of 3.2 m, a window every 2.4 m
            bay, st = 2.4 if m == BRICKS else 2.7, 3.2 if m == BRICKS else 2.9
            i, j = np.floor(a / bay), np.floor(z / st)
            u, zz = a - (i + 0.5) * bay, z - j * st
            fr = (0.44, 0.42, 0.38) if m == BRICKS else (0.60, 0.58, 0.53)
            cell = int(i) * 31 + int(j) * 7
            if j >= 1 or m == BOARDS or seed % 3 == 0:
                _window(c, g, u, zz, 0.98, 1.65, 0.85, seed, cell, foot, L[3], fr)
            else:                                                                        # shop fronts and doors
                w4 = np.floor(a / (2 * bay))
                u4 = a - (w4 + 0.5) * 2 * bay
                p = _hash(int(w4), seed, 12)
                s0, s1, s2 = 0.10 + 0.16 * p, 0.12 + 0.10 * _hash(int(w4), seed, 13), 0.10 + 0.08 * p
                k0 = smooth(-foot, foot, 3.05 - z)
                _mix(c, k0, s0, s1, s2)
                _window(c, g, u4 + 0.7, z, 2.4, 1.85, 0.7, seed + 77, cell, foot, 1.8 * L[3], (s0 * 1.3, s1 * 1.3, s2 * 1.3))
                _window(c, g, u4 - 1.55, z, 0.95, 2.15, 0.12, seed + 78, cell, foot, 0.3 * L[3], (s0 * 0.8, s1 * 0.8, s2 * 0.8))
    elif m == ROOF:
        n = fbm(x / 3.5, y / 3.5, 41, _oct(3.5, foot))
        for k in range(3):
            c[k] *= 0.72 + 0.5 * n
        g[0] = 0.10 * smooth(0.5, 0.7, n)
    elif m == PLATES:                                                                    # steel plates, their laps and rivets
        course, wide = 2.18, 5.65
        j = np.floor(z / course)
        aa = a + 0.5 * wide * np.mod(j, 2)
        i = np.floor(aa / wide)
        zz, u = z - j * course, aa - i * wide
        n = fbm(a / 4, z / 4, 51, _oct(4, foot))
        v = _hash(int(i), int(j), 52)
        new0, new1, new2 = 0.30, 0.315, 0.335                                              # blue-grey steel, or brown paint over it
        wash = smooth(0.0, 1.0, (L[1] * 1.3 - 0.3 * fbm(a / 3, z / 9, 53, 3.0)) * 1.4 - 0.15)
        p0, p1, p2 = new0 + (0.175 - new0) * wash, new1 + (0.105 - new1) * wash, new2 + (0.070 - new2) * wash
        t0 = (0.80 + 0.30 * n) * (0.90 + 0.2 * v)
        c[0], c[1], c[2] = p0 * t0, p1 * t0, p2 * t0
        lap = max(_line(zz - 0.02, 0.018, foot), _line(u - 0.02, 0.018, foot))
        _mix(c, 0.65 * lap, 0.03, 0.025, 0.02)
        _mix(c, 0.35 * max(_line(zz - 0.055, 0.014, foot), _line(u - 0.055, 0.014, foot)), 0.55, 0.52, 0.48)
        if foot < 0.12:                                                                    # rivets: heads that catch the light above and throw a shadow below
            near = smooth(0.12, 0.03, foot)
            for q in range(4):
                if q == 0:
                    da, dz, r = np.mod(a, 0.065 if foot < 0.012 else 0.13) - (0.0325 if foot < 0.012 else 0.065), zz - 0.10, 0.021
                else:
                    pitch = 0.0826
                    dz = np.mod(z + 0.5 * pitch * (q % 2), pitch) - 0.5 * pitch
                    da, r = u - 0.05 - 0.054 * q, 0.021
                d2 = da * da + dz * dz
                rr = max(r, 0.6 * foot)
                if d2 < 4 * rr * rr:
                    k0 = near * smooth(1.25, 0.85, np.sqrt(d2) / rr) * min(1.0, r / rr)
                    hi = 0.5 + 0.5 * (dz / rr)
                    _mix(c, 0.8 * k0, p0 * (0.45 + 1.3 * hi), p1 * (0.45 + 1.3 * hi), p2 * (0.45 + 1.3 * hi))
                    sh = near * smooth(1.6, 0.9, np.sqrt(da * da + (dz + 0.8 * r) ** 2) / rr) * (1 - k0)
                    _mix(c, 0.35 * sh, 0.02, 0.02, 0.02)
        if L[2] > 0:                                                                      # what runs out of the seams
            best = 0.0
            for q in range(3):
                jj = j + 1 - q if q else j + 1
                if q == 2:
                    jj = j + 2
                top = jj * course if jj * course < 14.0 else -9.0
                drop = top - z
                if drop < 0 or top < 0:
                    continue
                col = np.floor(a / 0.34)
                for w in range(-1, 2):
                    h0 = _hash(int(col) + w, int(jj), 61)
                    if h0 < 0.28 * L[2]:
                        long = 0.4 + 4.6 * _hash(int(col) + w, int(jj), 62) * L[2]
                        at = (col + w + 0.2 + 0.6 * _hash(int(col) + w, int(jj), 63)) * 0.34 + 0.02 * np.sin(3.1 * z + 9 * h0)
                        half = 0.030 + 0.05 * _hash(int(col) + w, int(jj), 64) * (1 - 0.6 * drop / long)
                        best = max(best, _line(a - at, half, foot) * smooth(long, 0.8 * long, drop))
            _mix(c, 0.90 * best, 0.050, 0.020, 0.008)
            g[0] = max(g[0], 0.6 * best)
        g[0] = max(g[0], 0.10)
    elif m == CONCRETE:
        n = fbm(x / 3, y / 3, 55, _oct(3, foot))
        for k in range(3):
            c[k] *= 0.8 + 0.4 * n
    elif m == IRON:
        n = fbm(a / 1.7 + seed, z / 1.7, 71, _oct(1.7, foot))
        for k in range(3):
            c[k] *= 0.70 + 0.6 * n
        _mix(c, 0.5 * smooth(0.56, 0.75, n), 0.16, 0.075, 0.035)
        if foot < 0.03:
            _mix(c, 0.4 * _rows(a, 0.14, 0.018, foot) * _rows(z, 0.35, 0.018, foot), 0.3, 0.3, 0.3)
    elif m == TIES:
        n = fbm(a / 2, z / 2, 73, _oct(2, foot))
        for k in range(3):
            c[k] *= 0.6 + 0.8 * n
        _mix(c, 0.85 * _line(np.mod(a, 0.62) - 0.31, 0.10, foot), 0.012, 0.012, 0.012)
    elif m == CAR:                                                                       # an elevated car: a along it, z up from its floor
        n = fbm(a / 3, z / 3, 74, _oct(3, foot))
        for k in range(3):
            c[k] *= 0.88 + 0.24 * n
        u = np.mod(a, 1.18) - 0.59
        e = min(0.43 - abs(u), z - 0.95, 2.02 - z)
        k0 = smooth(-foot, foot, e)
        if k0 > 0:
            _mix(c, k0, 1.35, 1.17, 0.86)
            _mix(c, 0.55 * k0 * smooth(0.25, 0.55, z - 0.95 + 0.25 * np.sin(5 * a)) * 0.0, 0.1, 0.1, 0.1)
            head = _hash(int(np.floor(a / 1.18)), seed, 75)
            if head < 0.7:
                d2 = (u - 0.18 * (head - 0.35)) ** 2 + (z - 1.22) ** 2
                _mix(c, k0 * max(smooth(0.13, 0.10, np.sqrt(d2)), smooth(0.02, -0.02, max(abs(u - 0.18 * (head - 0.35)) - 0.20, z - 1.10))), 0.09, 0.07, 0.06)
        _mix(c, 0.7 * _line(z - 0.86, 0.02, foot), 0.55, 0.42, 0.16)
        _mix(c, 0.7 * _line(z - 2.12, 0.02, foot), 0.55, 0.42, 0.16)
        g[0] = max(g[0], 0.20)
    elif m == TIMBER or m == STAINED:
        n = fbm(a / 0.9, z / 0.10, 76 + seed, _oct(0.10, foot))
        for k in range(3):
            c[k] *= 0.72 + 0.56 * n
        if m == STAINED:
            k0 = smooth(0.30, 0.60, fbm(x / 1.3, y / 1.3, 77, _oct(1.3, foot)))
            _mix(c, 0.8 * k0, 0.055, 0.024, 0.010)
            g[0] = max(g[0], 0.4 * k0)


# --------------------------------------------------------------------------------------------------------------- the sky's light
@njit(cache=True, parallel=True, fastmath=True)
def _openness(solid, slab, lo, hi, step, cell, zs, out):
    ny, nx = solid.shape
    A, E = 16, 4
    for q in prange(out.shape[1]):
        for p in range(out.shape[2]):
            for l in range(out.shape[0]):
                x, y, z = (p + 0.5) * cell / step, (q + 0.5) * cell / step, zs[l]
                i0, j0 = int(x), int(y)
                inside = 0 <= i0 < nx and 0 <= j0 < ny and solid[j0, i0] > z
                acc = np.zeros(5)
                full = np.zeros(5)
                for a in range(A):
                    th = 2 * np.pi * (a + 0.5) / A
                    ca, sa = np.cos(th), np.sin(th)
                    for e in range(E):
                        el = np.arcsin(np.sqrt((e + 0.5) / E))                              # equal shares of the light on level ground
                        ce, se, te = np.cos(el), np.sin(el), np.tan(el)
                        free = 0.0 if inside else 1.0
                        s = 1.0
                        while free > 0 and s < 70 and z + s * step * te < 26:
                            i, j = int(x + s * ca), int(y + s * sa)
                            if not (0 <= i < nx and 0 <= j < ny):
                                break
                            zz = z + s * step * te
                            if solid[j, i] > zz:
                                free = 0.0
                            elif slab[j, i] and zz < lo <= zz + (1 + 0.06 * s) * step * te:
                                free = 0.35                                                  # between the ties of an elevated track there is some light
                                break
                            s += 1 + 0.06 * s
                        # the light per unit of solid angle, so that walls get their due: weight 1 / sin(el)
                        w = 1 / se
                        acc[0] += free
                        full[0] += 1
                        acc[1] += free * w * ce * max(0.0, ca)
                        acc[2] += free * w * ce * max(0.0, -ca)
                        acc[3] += free * w * ce * max(0.0, sa)
                        acc[4] += free * w * ce * max(0.0, -sa)
                        for k, d in ((1, ca), (2, -ca), (3, sa), (4, -sa)):
                            full[k] += w * ce * max(0.0, d)
                for k in range(5):
                    out[l, q, p, k] = -1.0 if inside else acc[k] / full[k]


@dataclass
class Light:
    v: np.ndarray                  # [level, y, x, (up, +x, -x, +y, -y)], each the share of its half of the sky that is seen
    x0: float
    y0: float
    cell: float
    zs: np.ndarray


ZS = np.array([0.4, 1.8, 3.6, 6.0, 8.5, 12.0, 17.0, 24.0])


def sky_light(solid: np.ndarray, x0: float, y0: float, step: float, slab: np.ndarray | None = None, under: float = 6.0, cell: float = 2.0) -> Light:
    """``solid``: the height of what stands on each cell of ``step`` metres; ``slab``: where there is a deck ``under`` metres up."""
    ny, nx = solid.shape
    slab = np.zeros(solid.shape, np.bool_) if slab is None else slab.astype(np.bool_)
    out = np.empty((len(ZS), int(ny * step / cell), int(nx * step / cell), 5))
    _openness(solid.astype(float), slab, under, under + 1, step, cell, ZS, out)
    bad = out < 0                                                                           # inside a wall: take what is next to it
    for _ in range(3):
        a, w = np.where(bad, 0, out), (~bad).astype(float)
        s, n = np.zeros_like(a), np.zeros_like(a)
        for ax, d in ((1, 1), (1, -1), (2, 1), (2, -1)):
            s += np.roll(a, d, ax)
            n += np.roll(w, d, ax)
        fill = bad & (n > 0)
        out[fill] = (s / np.maximum(n, 1))[fill]
        bad &= ~fill
    out[bad] = 0.6
    return Light(out.astype(np.float32), x0, y0, cell, ZS)


@njit(cache=True, inline="always", fastmath=True)
def _glow(V, g, zs, x, y, z, n0, n1, n2):
    """How much of the sky's light falls on a face, 0..1."""
    i, j = (x - g[0]) / g[2] - 0.5, (y - g[1]) / g[2] - 0.5
    if i < 0 or j < 0 or i > V.shape[2] - 1 or j > V.shape[1] - 1:
        return 0.55 + 0.45 * n2 if n2 > 0 else 0.55 + 0.25 * n2
    i, j = min(i, V.shape[2] - 1.001), min(j, V.shape[1] - 1.001)
    l = 0
    while l < len(zs) - 2 and z > zs[l + 1]:
        l += 1
    fz = min(1.0, max(0.0, (z - zs[l]) / (zs[l + 1] - zs[l])))
    a, b = int(i), int(j)
    fx, fy = i - a, j - b
    kx, ky = (1 if n0 > 0 else 2), (3 if n1 > 0 else 4)
    up, wx, wy = max(0.0, n2), n0 * n0, n1 * n1
    tot = 0.0
    for q in range(8):
        w = (fz if q & 4 else 1 - fz) * (fy if q & 2 else 1 - fy) * (fx if q & 1 else 1 - fx)
        r = V[l + (q >> 2 & 1), b + (q >> 1 & 1), a + (q & 1)]
        side = 0.50 * (wx * r[kx] + wy * r[ky]) + 0.10 * r[0]                               # half a sky, and what the ground sends back
        tot += w * (up * up * r[0] + side + (0.10 * r[0] if n2 < 0 else 0.0))
    return tot


# --------------------------------------------------------------------------------------------------------------------- drawing
@njit(cache=True, fastmath=True)
def _raster(p, f, W, H, sx, inv, tid, first):
    """Nearest triangle at every sample.  ``p``: vertices in camera coordinates (right, up, forward)."""
    near = 0.05
    for t in range(f.shape[0]):
        a, b, c = f[t, 0], f[t, 1], f[t, 2]
        za, zb, zc = p[a, 2], p[b, 2], p[c, 2]
        if za < near and zb < near and zc < near:
            continue
        if za > near and zb > near and zc > near:
            xa, xb, xc = W / 2 + sx * p[a, 0] / za, W / 2 + sx * p[b, 0] / zb, W / 2 + sx * p[c, 0] / zc
            ya, yb, yc = H / 2 - sx * p[a, 1] / za, H / 2 - sx * p[b, 1] / zb, H / 2 - sx * p[c, 1] / zc
            x0, x1, y0, y1 = min(xa, xb, xc), max(xa, xb, xc), min(ya, yb, yc), max(ya, yb, yc)
            if x1 < 0 or y1 < 0 or x0 > W or y0 > H:
                continue
            i0, i1, j0, j1 = max(0, int(x0)), min(W - 1, int(x1)), max(0, int(y0)), min(H - 1, int(y1))
        else:                                                                            # it reaches behind the camera: is any of it in the picture?
            hx, hy = W / 2 / sx, H / 2 / sx
            if ((p[a, 0] > hx * za and p[b, 0] > hx * zb and p[c, 0] > hx * zc) or (p[a, 0] < -hx * za and p[b, 0] < -hx * zb and p[c, 0] < -hx * zc)
                    or (p[a, 1] > hy * za and p[b, 1] > hy * zb and p[c, 1] > hy * zc) or (p[a, 1] < -hy * za and p[b, 1] < -hy * zb and p[c, 1] < -hy * zc)):
                continue
            i0, i1, j0, j1 = 0, W - 1, 0, H - 1
        e00, e01, e02 = p[b, 1] * zc - zb * p[c, 1], zb * p[c, 0] - p[b, 0] * zc, p[b, 0] * p[c, 1] - p[b, 1] * p[c, 0]
        det = p[a, 0] * e00 + p[a, 1] * e01 + za * e02
        if abs(det) < 1e-12:
            continue
        e10, e11, e12 = p[c, 1] * za - zc * p[a, 1], zc * p[a, 0] - p[c, 0] * za, p[c, 0] * p[a, 1] - p[c, 1] * p[a, 0]
        e20, e21, e22 = p[a, 1] * zb - za * p[b, 1], za * p[b, 0] - p[a, 0] * zb, p[a, 0] * p[b, 1] - p[a, 1] * p[b, 0]
        d = 1 / det
        du0, du1, du2 = e00 * d / sx, e10 * d / sx, e20 * d / sx
        for j in range(j0, j1 + 1):
            v = (H / 2 - j - 0.5) / sx
            u = (i0 + 0.5 - W / 2) / sx
            q0, q1, q2 = (e00 * u + e01 * v + e02) * d, (e10 * u + e11 * v + e12) * d, (e20 * u + e21 * v + e22) * d
            for i in range(i0, i1 + 1):
                if q0 >= 0 and q1 >= 0 and q2 >= 0:
                    z = q0 + q1 + q2
                    if z > inv[j, i] and z < 1 / near:
                        inv[j, i] = z
                        tid[j, i] = first + t
                q0 += du0
                q1 += du1
                q2 += du2


@njit(cache=True, fastmath=True)
def _sun(x, y, z, smap, sb, slo, sres):
    n = smap.shape[0]
    if n < 2:
        return 1.0
    sx = (sb[0, 0] * x + sb[0, 1] * y + sb[0, 2] * z - slo[0]) * sres - 0.5
    sy = (sb[1, 0] * x + sb[1, 1] * y + sb[1, 2] * z - slo[1]) * sres - 0.5
    sz = sb[2, 0] * x + sb[2, 1] * y + sb[2, 2] * z + 0.12 + 1.5 / sres
    ix, iy, o = int(np.floor(sx)), int(np.floor(sy)), 0.0
    if ix < 1 or iy < 1 or ix >= n - 2 or iy >= n - 2:
        return 1.0
    fx, fy = sx - ix, sy - iy
    for jj in range(-1, 3):
        for ii in range(-1, 3):
            w = (1 - fx if ii == -1 else fx if ii == 2 else 1.0) * (1 - fy if jj == -1 else fy if jj == 2 else 1.0)
            if smap[iy + jj, ix + ii] <= sz:
                o += w
    return o / 9


@njit(cache=True, fastmath=True)
def _nook(inv, ss, i, j, sx, z, W, H):
    """How shut in a point is by what the picture shows near it: the dark where things meet."""
    r = min(60.0 * ss, 0.7 * sx / z)
    if r < 2.0 * ss:
        return 0.0
    dark, x, y = 0.0, i * ss, j * ss
    for k in range(10):
        a, q = 2.4 * k + 0.7, r * np.sqrt((k + 0.7) / 10)
        ii, jj = int(x + q * np.cos(a)), int(y + q * np.sin(a))
        if 0 <= ii < W and 0 <= jj < H and inv[jj, ii] > 0:
            d = z - 1 / inv[jj, ii]
            want = 0.7 * np.sqrt(max(0.0, 1 - (q / r) ** 2))
            # flat ground seen at a slant is nearer below and farther above: pairs cancel
            ii2, jj2 = int(x - q * np.cos(a)), int(y - q * np.sin(a))
            if 0 <= ii2 < W and 0 <= jj2 < H and inv[jj2, ii2] > 0:
                d = 0.5 * (d + z - 1 / inv[jj2, ii2])
            if d > 0.03:
                dark += min(1.0, d / 0.35) * smooth(0.42, 0.16, d) * (0.4 + want)
    return min(0.75, dark / 7.0)


@njit(cache=True, parallel=True, fastmath=True)
def _shade(img, W, H, ss, sx, inv, tid, eye, basis, P, f, V, N, C, S, O, M, sun, zen, hor, haze, glow, light, dark, high, high_z, see,
           GV, GG, zs, smap, sb, slo, sres, L, RV, RG, LP, syrup):
    """One pass: ``syrup`` False paints everything but molasses and the harbour; True paints those, which mirror what the first pass drew."""
    h, w = H // ss, W // ss
    src = img.copy() if syrup else img
    for j in prange(h):
        sk, c, g = np.zeros(3), np.zeros(3), np.zeros(2)
        seen, many = np.zeros(ss * ss, np.int64), np.zeros(ss * ss)
        for i in range(w):
            k = 0
            for b in range(ss):
                for a in range(ss):
                    t = tid[j * ss + b, i * ss + a]
                    for q in range(k):
                        if seen[q] == t:
                            many[q] += 1
                            break
                    else:
                        seen[k], many[k] = t, 1
                        k += 1
            wet = 0.0
            for q in range(k):
                if seen[q] >= 0 and (M[f[seen[q], 0]] == MOLASSES or M[f[seen[q], 0]] == SEA):
                    wet += many[q]
            if syrup and wet == 0:
                continue
            u, v = ((i + 0.5) * ss - W / 2) / sx, (H / 2 - (j + 0.5) * ss) / sx
            d0 = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
            d1 = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
            d2 = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            ln = np.sqrt(d0 * d0 + d1 * d1 + d2 * d2)
            r0, r1, r2 = 0.0, 0.0, 0.0
            if syrup:
                r0, r1, r2 = src[j, i, 0], src[j, i, 1], src[j, i, 2]
                if wet == ss * ss:
                    r0 = r1 = r2 = 0.0
            for q in range(k):
                t, share = seen[q], many[q] / (ss * ss)
                if t < 0:
                    if not syrup:
                        _sky(d0 / ln, d1 / ln, max(0.0, d2 / ln), sun, zen, hor, glow, sk)
                        if high > 0 and d2 > 0:
                            _high(d0 / ln, d1 / ln, d2 / ln, sun, glow, light, zen, high, high_z, eye[0], eye[1], sx / ss, sk)
                        r0, r1, r2 = r0 + share * sk[0], r1 + share * sk[1], r2 + share * sk[2]
                    continue
                a, b, e = f[t, 0], f[t, 1], f[t, 2]
                m = M[a]
                if (m == MOLASSES or m == SEA) != syrup:
                    continue
                # where the ray meets the triangle
                ax, ay, az, bx, by, bz, cx, cy, cz = P[a, 0], P[a, 1], P[a, 2], P[b, 0], P[b, 1], P[b, 2], P[e, 0], P[e, 1], P[e, 2]
                q0 = (by * cz - bz * cy) * u + (bz * cx - bx * cz) * v + (bx * cy - by * cx)
                q1 = (cy * az - cz * ay) * u + (cz * ax - cx * az) * v + (cx * ay - cy * ax)
                q2 = (ay * bz - az * by) * u + (az * bx - ax * bz) * v + (ax * by - ay * bx)
                det = ax * (by * cz - bz * cy) + ay * (bz * cx - bx * cz) + az * (bx * cy - by * cx)
                if det < 0:
                    q0, q1, q2, det = -q0, -q1, -q2, -det
                q0, q1, q2 = max(0.0, q0), max(0.0, q1), max(0.0, q2)
                s = q0 + q1 + q2 + 1e-30
                z = det / s
                q0, q1, q2 = q0 / s, q1 / s, q2 / s
                z = q0 * az + q1 * bz + q2 * cz
                x_, y_, z_ = q0 * V[a, 0] + q1 * V[b, 0] + q2 * V[e, 0], q0 * V[a, 1] + q1 * V[b, 1] + q2 * V[e, 1], q0 * V[a, 2] + q1 * V[b, 2] + q2 * V[e, 2]
                n0, n1, n2 = q0 * N[a, 0] + q1 * N[b, 0] + q2 * N[e, 0], q0 * N[a, 1] + q1 * N[b, 1] + q2 * N[e, 1], q0 * N[a, 2] + q1 * N[b, 2] + q2 * N[e, 2]
                ln_ = 1 / (np.sqrt(n0 * n0 + n1 * n1 + n2 * n2) + 1e-9)
                n0, n1, n2 = n0 * ln_, n1 * ln_, n2 * ln_
                e0, e1, e2 = -d0 / ln, -d1 / ln, -d2 / ln
                face = n0 * e0 + n1 * e1 + n2 * e2
                if face < 0:
                    n0, n1, n2, face = -n0, -n1, -n2, -face
                o0, o1, o2 = q0 * O[a, 0] + q1 * O[b, 0] + q2 * O[e, 0], q0 * O[a, 1] + q1 * O[b, 1] + q2 * O[e, 1], q0 * O[a, 2] + q1 * O[b, 2] + q2 * O[e, 2]
                foot = z * ln * ss / sx / max(0.10, face) ** 0.75
                for w_ in range(3):
                    c[w_] = q0 * C[a, w_] + q1 * C[b, w_] + q2 * C[e, w_]
                g[0], g[1] = S[a], 0.0
                if m == MOLASSES or m == SEA:
                    _wet(img, src, inv, W, H, ss, sx, i, j, x_, y_, z_, n0, n1, n2, e0, e1, e2, o0, o1, foot, m, eye, basis, sun, zen, hor, glow, light, dark, L, c, sk, GV, GG, zs, LP)
                    shut = 0.35 * _nook(inv, ss, i, j, sx, z, W, H)
                    for w_ in range(3):
                        c[w_] *= 1 - shut
                else:
                    if m >= 100:
                        paint(m, o0, o1, o2, x_, y_, n2, foot, L, c, g)
                    been = 0.0
                    if RV.shape[0] > 1:                                                        # how high the molasses has stood here
                        gi, gj = (x_ + 0.6 * n0 - RG[0]) / RG[2] - 0.5, (y_ + 0.6 * n1 - RG[1]) / RG[2] - 0.5
                        if 0 <= gi < RV.shape[1] - 1 and 0 <= gj < RV.shape[0] - 1:
                            ga, gb = int(gi), int(gj)
                            ta, tb = gi - ga, gj - gb
                            been = (RV[gb, ga] * (1 - ta) + RV[gb, ga + 1] * ta) * (1 - tb) + (RV[gb + 1, ga] * (1 - ta) + RV[gb + 1, ga + 1] * ta) * tb
                    if been > 0.02 and z_ < 12:                                                # the tide line it left, and what still runs down
                        top = min(been, 1.0 + 0.45 * been) * (0.8 + 0.4 * fbm((x_ + y_) / 6.3, (x_ - y_) / 6.3, 91, 2.0)) + 0.45 * smooth(0.45, 0.85, fbm((x_ + y_) * 3.5, 0.0, 92, 2.0)) * min(1.0, been)
                        k0 = smooth(top + 0.12, top - 0.12, z_) * smooth(0.02, 0.15, been)
                        if k0 > 0:
                            _mix(c, 0.88 * k0, 0.060, 0.027, 0.011)
                            g[0] = max(g[0], 0.45 * k0)
                    if L[8] > 0 and n2 > 0.5 and m != CAR:
                        k0 = L[8] * smooth(0.40, 0.62, fbm(x_ / 4, y_ / 4, 95, _oct(4, foot))) * smooth(0.5, 0.9, n2)
                        _mix(c, 0.9 * k0, 0.75, 0.78, 0.84)
                    amb = _glow(GV, GG, zs, x_ + 0.9 * n0, y_ + 0.9 * n1, z_ + 0.3 * n2, n0, n1, n2) if GV.shape[0] > 1 else 0.62 + 0.38 * n2
                    amb *= 1 - _nook(inv, ss, i, j, sx, z, W, H)
                    lam = max(0.0, n0 * sun[0] + n1 * sun[1] + n2 * sun[2])
                    if lam > 0:
                        lam *= _sun(x_ + 0.05 * n0, y_ + 0.05 * n1, z_ + 0.05 * n2, smap, sb, slo, sres)
                    gl = g[0] * (0.12 + 0.88 * (1 - face) ** 4)
                    if gl > 0.004:
                        rr = 2 * face
                        _sky(rr * n0 - e0, rr * n1 - e1, abs(rr * n2 - e2), sun, zen, hor, glow, sk)
                    p0, p1, p2 = _lamps(LP, x_, y_, z_, n0, n1, n2)
                    lamp = min(1.0, max(0.0, 1.8 * (c[0] - 0.85)))                             # what is brighter than any paint shines by itself
                    for w_ in range(3):
                        c[w_] = min(c[w_], 1.0) * (dark[w_] * amb + 1.05 * lam * light[w_] + (p0 if w_ == 0 else p1 if w_ == 1 else p2)) * (1 - gl) * (1 - lamp) + gl * sk[w_] * min(1.0, 1.4 * amb) + 0.95 * lamp * c[w_]
                far = z * ln
                keep = np.exp(-(far / see) ** 1.2) if far > 0.004 * see else 1.0
                r0 += share * (c[0] * keep + haze[0] * (1 - keep))
                r1 += share * (c[1] * keep + haze[1] * (1 - keep))
                r2 += share * (c[2] * keep + haze[2] * (1 - keep))
            img[j, i, 0], img[j, i, 1], img[j, i, 2] = r0, r1, r2


@njit(cache=True, inline="always", fastmath=True)
def _lamps(LP, x, y, z, n0, n1, n2):
    """The light of lanterns and torches: (x, y, z, red, green, blue, strength) each, fading with the square of the way."""
    p0, p1, p2 = 0.0, 0.0, 0.0
    for q in range(LP.shape[0]):
        a0, a1, a2 = LP[q, 0] - x, LP[q, 1] - y, LP[q, 2] - z
        dd = a0 * a0 + a1 * a1 + a2 * a2
        if dd > 900:
            continue
        k = LP[q, 6] * (0.25 + 0.75 * max(0.0, (a0 * n0 + a1 * n1 + a2 * n2) / np.sqrt(dd + 1e-6))) / (dd + 0.8) * (1 - dd / 900)
        p0, p1, p2 = p0 + k * LP[q, 3], p1 + k * LP[q, 4], p2 + k * LP[q, 5]
    return p0, p1, p2


@njit(cache=True, fastmath=True)
def _wet(img, src, inv, W, H, ss, sx, i, j, x, y, z, n0, n1, n2, e0, e1, e2, deep, fast, foot, m, eye, basis, sun, zen, hor, glow, light, dark, L, c, sk, GV, GG, zs, LP):
    """Molasses, or the harbour: folds or ripples in its face, its own colour, and a mirror of what stands round it."""
    t = L[0]
    if m == MOLASSES:
        run = t * (1 - L[9])
        o = _oct(2.6, foot)
        gx, gy = 0.0, 0.0
        if o > 0:                                                                           # slow folds, drawn out the way it goes; livelier where it is fast
            amp = 0.045 + 0.30 * smooth(0.5, 7.0, fast)
            d = 0.12
            px, py = x / 2.6 + 0.10 * run, y / 2.6 - 0.07 * run
            f0 = fbm(px, py, 201, o)
            o = min(o, 1.6)
            f0 = fbm(px, py, 201, o)
            gx += amp * (fbm(px + d, py, 201, o) - f0) / d
            gy += amp * (fbm(px, py + d, 201, o) - f0) / d
        o = _oct(0.7, foot)
        if o > 0:
            amp = 0.012 + 0.10 * smooth(1.0, 9.0, fast)
            d, px, py = 0.1, x / 0.7 + 0.5 * run, y / 0.7 + 0.35 * run
            f0 = fbm(px, py, 205, o)
            gx += amp * (fbm(px + d, py, 205, o) - f0) / d
            gy += amp * (fbm(px, py + d, 205, o) - f0) / d
    else:
        gx, gy = 0.0, 0.0
        for k in range(3):
            size = (5.0, 1.7, 0.6)[k]
            o = _oct(size, foot)
            if o > 0:
                d, px, py = 0.1, x / size + 0.35 * t / size + k, y / size * 0.6 - 0.25 * t / size
                f0 = fbm(px, py, 211 + k, min(2.0, o))
                gx += L[6] * 0.16 * (fbm(px + d, py, 211 + k, min(2.0, o)) - f0) / d
                gy += L[6] * 0.16 * (fbm(px, py + d, 211 + k, min(2.0, o)) - f0) / d
    n0, n1 = n0 - gx * n2, n1 - gy * n2
    ln = 1 / np.sqrt(n0 * n0 + n1 * n1 + n2 * n2)
    n0, n1, n2 = n0 * ln, n1 * ln, n2 * ln
    face = max(0.02, n0 * e0 + n1 * e1 + n2 * e2)
    r0, r1, r2 = 2 * face * n0 - e0, 2 * face * n1 - e1, 2 * face * n2 - e2
    if r2 < 0.02:
        r2 = 0.02
    _sky(r0, r1, r2, sun, zen, hor, glow, sk)
    amb = _glow(GV, GG, zs, x, y, z + 0.3, 0.0, 0.0, 1.0) if GV.shape[0] > 1 else 1.0
    # what stands in the way of the mirrored ray, looked up in the picture itself
    dist, hit = 0.35 + 0.4 * foot, False
    for k in range(26):
        qx, qy, qz = x + dist * r0 - eye[0], y + dist * r1 - eye[1], z + dist * r2 - eye[2]
        zc = qx * basis[2, 0] + qy * basis[2, 1] + qz * basis[2, 2]
        if zc < 0.2:
            break
        ii = int(W / 2 + sx * (qx * basis[0, 0] + qy * basis[0, 1] + qz * basis[0, 2]) / zc)
        jj = int(H / 2 - sx * (qx * basis[1, 0] + qy * basis[1, 1] + qz * basis[1, 2]) / zc)
        if ii < 0 or jj < 0 or ii >= W or jj >= H:
            break
        if inv[jj, ii] > 0:
            gap = zc - 1 / inv[jj, ii]
            if gap > 0.02 and gap < 0.6 + 0.45 * dist:
                p, q = ii // ss, jj // ss
                if src[q, p, 0] + src[q, p, 1] > 0:
                    sk[0], sk[1], sk[2] = src[q, p, 0], src[q, p, 1], src[q, p, 2]
                    hit = True
                break
        dist *= 1.30
    if not hit:
        for k in range(3):
            sk[k] *= 0.35 + 0.65 * min(1.0, amb)
    fres = 0.045 + 0.955 * (1 - face) ** 5
    if m == MOLASSES:
        thin = np.exp(-max(0.0, deep) / 0.05)
        air = smooth(3.0, 12.0, fast) * smooth(0.45, 0.8, fbm(x / 1.9 + 0.3 * t, y / 1.9, 221, _oct(1.9, foot)))
        body0, body1, body2 = 0.052 + 0.10 * thin + 0.10 * air, 0.020 + 0.045 * thin + 0.056 * air, 0.0075 + 0.018 * thin + 0.026 * air
        steep = 1 - n2                                                                      # light comes a little way through the crest of a fold
        body0, body1 = body0 + 0.05 * steep, body1 + 0.017 * steep
    else:
        b = L[7]
        body0, body1, body2 = 0.045 + 0.035 * b, 0.060 - 0.018 * b, 0.066 - 0.048 * b
    hx, hy, hz = sun[0] + e0, sun[1] + e1, sun[2] + e2
    hn = 1 / np.sqrt(hx * hx + hy * hy + hz * hz)
    spec = max(0.0, (hx * n0 + hy * n1 + hz * n2) * hn) ** 220 * 2.0
    c[0] = body0 * dark[0] * amb * (1 - fres) + fres * sk[0] + spec * light[0]
    c[1] = body1 * dark[1] * amb * (1 - fres) + fres * sk[1] + spec * light[1]
    c[2] = body2 * dark[2] * amb * (1 - fres) + fres * sk[2] + spec * light[2]
    if LP.shape[0]:
        p0, p1, p2 = _lamps(LP, x, y, z, n0, n1, n2)
        c[0], c[1], c[2] = c[0] + body0 * p0, c[1] + body1 * p1, c[2] + body2 * p2
        for q in range(LP.shape[0]):                                                        # each lamp's own streak on it
            a0, a1, a2 = LP[q, 0] - x, LP[q, 1] - y, LP[q, 2] - z
            d = np.sqrt(a0 * a0 + a1 * a1 + a2 * a2) + 1e-6
            k = max(0.0, (a0 * r0 + a1 * r1 + a2 * r2) / d) ** 500 * 0.9 * min(1.0, LP[q, 6]) * (0.15 + fres)
            for w in range(3):
                c[w] += k * LP[q, 3 + w]


def render(cam: Camera, w: int, h: int, sky: Sky, meshes, light: Light | None = None, look: Look | None = None, shade: Shade | None = None, ss: int = 2, been=None, lamps=()):
    """One frame of linear RGB.  ``meshes`` in any order; one whose box is outside the picture costs next to nothing.  ``been``: (how
    high molasses has stood over each cell of a grid, x0, y0, step): it leaves everything below that brown.
    ``lamps``: (x, y, z, red, green, blue, strength) of lanterns; they throw no shadows."""
    look = look or Look()
    basis, eye = cam.basis(), np.asarray(cam.eye, float)
    W, H = w * ss, h * ss
    sx = (W / 2) / np.tan(np.radians(cam.fov) / 2)
    keep, ps = [], []
    for m in meshes:
        if m is None or not len(m.v):
            continue
        lo, hi = m.v.min(0), m.v.max(0)
        box = np.array([[(lo, hi)[a][0], (lo, hi)[b][1], (lo, hi)[c][2]] for a in (0, 1) for b in (0, 1) for c in (0, 1)])
        q = (box - eye) @ basis.T
        if (q[:, 2] < 0.05).all() or (q[:, 0] > W / 2 / sx * q[:, 2]).all() or (q[:, 0] < -W / 2 / sx * q[:, 2]).all() or (q[:, 1] > H / 2 / sx * q[:, 2]).all() or (q[:, 1] < -H / 2 / sx * q[:, 2]).all():
            continue
        keep.append(m)
        ps.append((m.v - eye) @ basis.T)
    img = np.zeros((h, w, 3), np.float32)
    inv, tid = np.zeros((H, W), np.float32), np.full((H, W), -1, np.int64)
    if keep:
        m, p = (Mesh.join(*keep), np.concatenate(ps)) if len(keep) > 1 else (keep[0], ps[0])
        _raster(p, m.f.astype(np.int64), W, H, sx, inv, tid, 0)
    else:
        m = Mesh(np.zeros((1, 3)), np.zeros((1, 3), int), np.zeros((1, 3)), np.zeros((1, 3)), np.zeros(1))
        p = m.v
    su, zen, hor, haze, glow, li, dark = sky.arrays()
    sm = (shade.map, shade.basis, shade.lo, shade.res) if shade else (np.zeros((1, 1), np.float32), np.eye(3), np.zeros(3), 1.0)
    gv = (light.v, np.array([light.x0, light.y0, light.cell], float), light.zs) if light else (np.zeros((1, 1, 1, 5), np.float32), np.array([1e9, 1e9, 1.0]), ZS)
    args = (W, H, ss, sx, inv, tid, eye, basis, p, m.f.astype(np.int64), m.v, m.n, m.c, m.s, m.o, m.m, su, zen, hor, haze, glow, li, dark, float(sky.high), float(sky.high_z), float(sky.see), *gv, *sm, look.array(),
            *((np.asarray(been[0], np.float32), np.array(been[1:], float)) if been else (np.zeros((1, 1), np.float32), np.zeros(3))), np.array(lamps, float).reshape(-1, 7))
    _shade(img, *args, False)
    if np.isin(m.m, (MOLASSES, SEA)).any():
        _shade(img, *args, True)
    return img


# --------------------------------------------------------------------------------------------------------------------- pieces
def facade(a, b, z0, z1, color, kind=BRICKS, seed=0, start=0.0) -> Mesh:
    """An upright wall from ``a`` to ``b`` (x, y), its windows counted from ``a``, so that they come out whole."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a
    n = np.linalg.norm(d)
    v = np.array([[*a, z0], [*b, z0], [*b, z1], [*a, z1]])
    nn = np.array([d[1], -d[0], 0]) / n
    bay = {BRICKS: 2.4, BOARDS: 2.7}.get(kind)
    k = max(1, round(n / bay)) * bay / n if bay else 1.0
    own = np.array([[start, seed, 0], [start + n * k, seed, 0], [start + n * k, seed, z1 - z0], [start, seed, z1 - z0]], float)
    return Mesh(v, np.array([[0, 1, 2], [0, 2, 3]]), np.tile(nn, (4, 1)), np.tile(np.asarray(color, float), (4, 1)), np.full(4, 0.02), own, np.full(4, kind))


def flat(poly, z, color, kind, shine=0.02) -> Mesh:
    """A level convex polygon."""
    p = np.asarray(poly, float)
    z = np.broadcast_to(np.asarray(z, float), (len(p),))
    v = np.column_stack([p, z])
    k = len(p)
    f = np.array([[0, i, i + 1] for i in range(1, k - 1)])
    return Mesh(v, f, np.tile([0.0, 0, 1], (k, 1)), np.tile(np.asarray(color, float), (k, 1)), np.full(k, shine), v.copy(), np.full(k, kind))


def prism(poly, z0, z1, wall, roof=(0.16, 0.155, 0.15), kind=BRICKS, seed=0, edge=0.5) -> Mesh:
    """A flat-roofed building on a convex plan (counter-clockwise), with a cornice when ``edge`` is above zero."""
    p = np.asarray(poly, float)
    a, b = p[1] - p[0], p[2] - p[1]
    if a[0] * b[1] - a[1] * b[0] < 0:
        p = p[::-1]
    k = len(p)
    parts = [facade(p[i], p[(i + 1) % k], z0, z1, wall, kind, seed + i) for i in range(k)]
    parts.append(flat(p, z1 - (0.35 if edge else 0), roof, ROOF))
    if edge:
        mid = p.mean(0)
        out = mid + (p - mid) * (1 + 0.32 / np.maximum(np.linalg.norm(p - mid, axis=1, keepdims=True), 1))
        trim = np.asarray(wall) * 0.62 + 0.05
        for i in range(k):
            j = (i + 1) % k
            parts.append(facade(out[i], out[j], z1 - edge, z1 + 0.12, trim, PLAINBRICK, seed))
            q = np.array([out[i], out[j], p[j], p[i]])
            parts += [flat(q, z1 + 0.12, trim, ROOF), flat(q, z1 - edge, trim * 0.6, ROOF)]
            parts.append(facade(p[j], p[i], z1 - 0.4, z1 + 0.12, trim * 0.8, PLAINBRICK, seed))
    return Mesh.join(*parts)


def gabled(a, b, wide, z0, z1, rise, wall, roof, kind=BOARDS, seed=0, over=0.4) -> Mesh:
    """A house or a shed with a ridge from ``a`` to ``b`` (the middles of its ends)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    s = np.array([-d[1], d[0]]) * wide / 2
    p = [a - s, b - s, b + s, a + s]
    parts = [facade(p[i], p[(i + 1) % 4], z0, z1, wall, kind, seed + i) for i in range(4)]
    for end, out, l, r in ((a, -d, a + s, a - s), (b, d, b - s, b + s)):
        v = np.array([[*l, z1], [*r, z1], [*end, z1 + rise]])
        own = np.array([[0, seed + 9, 20.0], [wide, seed + 9, 20.0], [wide / 2, seed + 9, 20.0 + rise]])
        parts.append(Mesh(v, np.array([[0, 1, 2]]), np.tile([*out, 0], (3, 1)), np.tile(np.asarray(wall, float), (3, 1)), np.full(3, 0.02), own, np.full(3, PLAINBRICK if kind == BRICKS else SHED if kind == SHED else TIMBER)))
    e, slope = d * over, rise / (wide / 2)
    for sg in (-1, 1):
        low, top = sg * s * (1 + 2 * over / wide), z1 - over * slope
        v = np.array([[*(a - e + low), top], [*(b + e + low), top], [*(b + e), z1 + rise], [*(a - e), z1 + rise]])
        n = np.array([*(sg * s / (wide / 2) * rise), wide / 2])
        n /= np.linalg.norm(n)
        parts.append(Mesh(v, np.array([[0, 1, 2], [0, 2, 3]]), np.tile(n, (4, 1)), np.tile(np.asarray(roof, float), (4, 1)), np.full(4, 0.03), v.copy(), np.full(4, ROOF)))
    return Mesh.join(*parts)


def slabbed(a, b, wide, z0, z1, color, kind=IRON, seed=0) -> Mesh:
    """A straight beam of rectangular section from ``a`` to ``b`` (x, y), its ends plumb."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / max(np.linalg.norm(b - a), 1e-9)
    s = np.array([-d[1], d[0]]) * wide / 2
    p = [a - s, b - s, b + s, a + s]
    parts = [facade(p[i], p[(i + 1) % 4], z0, z1, color, kind, seed) for i in range(4)]
    parts += [flat(p, z1, color, kind), flat(p, z0, np.asarray(color) * 0.8, kind)]
    return Mesh.join(*parts)


def of(mesh: Mesh, kind: int, own=None, shine=None) -> Mesh:
    """The same shape in another paint."""
    return Mesh(mesh.v, mesh.f, mesh.n, mesh.c, mesh.s if shine is None else np.full(len(mesh.v), float(shine)), mesh.v.copy() if own is None else own, np.full(len(mesh.v), kind))


def heights(meshes, x0, y0, step, nx, ny, top=99.0) -> np.ndarray:
    """The highest thing over each cell, looking straight down: what ``sky_light`` and the flow need to know."""
    out = np.zeros((ny, nx), np.float32) - 9.0
    for m in meshes:
        _down(m.v, m.f.astype(np.int64), x0, y0, step, out)
    return out


@njit(cache=True)
def _down(v, f, x0, y0, step, out):
    ny, nx = out.shape
    for t in range(f.shape[0]):
        a, b, c = v[f[t, 0]], v[f[t, 1]], v[f[t, 2]]
        area = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        if abs(area) < 1e-9:
            continue
        i0, i1 = int((min(a[0], b[0], c[0]) - x0) / step), int((max(a[0], b[0], c[0]) - x0) / step) + 1
        j0, j1 = int((min(a[1], b[1], c[1]) - y0) / step), int((max(a[1], b[1], c[1]) - y0) / step) + 1
        for j in range(max(0, j0), min(ny - 1, j1) + 1):
            for i in range(max(0, i0), min(nx - 1, i1) + 1):
                x, y = x0 + (i + 0.5) * step, y0 + (j + 0.5) * step
                u = ((b[0] - x) * (c[1] - y) - (b[1] - y) * (c[0] - x)) / area
                w = ((c[0] - x) * (a[1] - y) - (c[1] - y) * (a[0] - x)) / area
                if u >= -1e-6 and w >= -1e-6 and u + w <= 1 + 1e-6:
                    z = u * a[2] + w * b[2] + (1 - u - w) * c[2]
                    if z > out[j, i]:
                        out[j, i] = z

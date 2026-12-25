"""Land that can give way and water that can drain: height maps marched ray by ray, for the films of *The Last Ten Minutes*.

    land = Land(coarse, fine)                         # height of the ground, and of the water's surface, on two square grids
    img = view(cam, w, h, sky, land, paint, mesh, t)  # ground, water, and solid things hidden by either

``Grid(z, w, x0, y0, step)``: ``z`` ground and ``w`` water in metres; where the water lies lower than the ground there is none.  The coarse grid
covers everything (its edge goes on for ever), the fine one the place that changes.  ``Swirl`` turns the water's streaks round a point, faster
near the middle, without ever winding them up; white water comes by itself where the surface is steep.  Everything is in metres, z up.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from numba import njit, prange

from .brush import fbm, smooth, value_noise
from .render3d import Camera, Mesh, Shade, Sky, _high, _lay, _raster, _sky, draw_mesh
from .sea import Mirrored, _air, _waves


@dataclass
class Grid:
    z: np.ndarray
    w: np.ndarray
    x0: float
    y0: float
    step: float

    def at(self, x, y, what="z"):
        a = getattr(self, what)
        i, j = (np.asarray(x) - self.x0) / self.step, (np.asarray(y) - self.y0) / self.step
        i, j = np.clip(i, 0, a.shape[1] - 1.001), np.clip(j, 0, a.shape[0] - 1.001)
        a0, b0 = i.astype(int), j.astype(int)
        fx, fy = i - a0, j - b0
        return (a[b0, a0] * (1 - fx) + a[b0, a0 + 1] * fx) * (1 - fy) + (a[b0 + 1, a0] * (1 - fx) + a[b0 + 1, a0 + 1] * fx) * fy


@dataclass
class Land:
    coarse: Grid
    fine: Grid
    top: float = 30.0            # no ground is higher


@dataclass
class Swirl:
    """Water turning about (x, y) within ``r`` metres; ``strength`` 0..1; ``rate`` radians a second near the middle; ``pull`` m/s inwards."""
    x: float = 0.0
    y: float = 0.0
    r: float = 200.0
    strength: float = 0.0
    rate: float = 0.25
    pull: float = 3.0


@dataclass
class Flow:
    """How the water looks: its colour, its waves, how muddy it is (0..1) and streams (x0, y0, x1, y1, half-width, speed)."""
    deep: tuple = (0.060, 0.062, 0.040)
    mud: tuple = (0.27, 0.185, 0.105)
    muddy: float = 0.0
    wind: float = 150.0
    rough: float = 0.35
    swirl: Swirl = field(default_factory=Swirl)
    streams: list = field(default_factory=list)
    white: float = 1.0


@njit(cache=True, inline="always", fastmath=True)
def _look(a, x0, y0, step, x, y):
    n, m = a.shape[0], a.shape[1]
    i, j = (x - x0) / step, (y - y0) / step
    i, j = min(max(i, 0.0), m - 1.001), min(max(j, 0.0), n - 1.001)
    p, q = int(i), int(j)
    fx, fy = i - p, j - q
    return (a[q, p] * (1 - fx) + a[q, p + 1] * fx) * (1 - fy) + (a[q + 1, p] * (1 - fx) + a[q + 1, p + 1] * fx) * fy


@njit(cache=True, inline="always", fastmath=True)
def _two(c, f, g, x, y):
    """A height from the fine grid where there is one, melting into the coarse one at its edge."""
    fw = g[5] * (f.shape[1] - 1)
    e = min(x - g[3], g[3] + fw - x, y - g[4], g[4] + fw - y)
    if e <= 0:
        return _look(c, g[0], g[1], g[2], x, y)
    b = _look(f, g[3], g[4], g[5], x, y)
    if e >= 30:
        return b
    return b * e / 30 + _look(c, g[0], g[1], g[2], x, y) * (1 - e / 30)


@njit(cache=True, inline="always", fastmath=True)
def _wet(cz, fz, cw, fw, g, x, y, here):
    """The water's level at a point, or ``here`` where the point is dry: a bank is not a slope of the water."""
    w = _two(cw, fw, g, x, y)
    return w if w > _two(cz, fz, g, x, y) else here


@njit(cache=True, fastmath=True)
def _streaks(x, y, t, sw, foot, seed):
    """Foam drawn out along the way the water turns: two copies half a period apart, each let go before it winds up."""
    dx, dy = x - sw[0], y - sw[1]
    r = np.sqrt(dx * dx + dy * dy) + 1e-3
    edge = 1 - smooth(0.55, 1.15, r / sw[2])
    if edge <= 0 or sw[3] <= 0:
        return 0.0, 0.0
    om = sw[4] / (0.35 + r / (0.30 * sw[2]))
    period, out = 16.0, 0.0
    for k in range(2):
        u = t / period + 0.5 * k
        n = np.floor(u)
        s = (u - n - 0.5) * period
        a = -om * s + 1.7 * np.log(r / sw[2] + 0.05)                # the arms of a spiral, turned back by the time since
        rr = r + sw[5] * s
        th = np.arctan2(dy, dx) + a
        px, py = rr * np.cos(th), rr * np.sin(th)
        octs = max(1.0, min(5.0, np.log2(max(1.01, 26.0 / max(foot, 0.05)))))
        ra = np.log(max(rr, 1.0)) * 7.0
        f = 0.55 * fbm(px / 26, py / 26, seed + int(n) * 7 + 3 * k, octs) + 0.45 * fbm(ra + 0.02 * px, 0.045 * py + 3 * np.sin(th), seed + 50 + int(n) * 5 + k, min(3.0, octs))
        out += f * (1 - abs(2 * (u - n) - 1))
    return out, edge * sw[3]


@njit(cache=True, fastmath=True)
def _shadow(x, y, z, smap, sb, slo, sres):
    n = smap.shape[0]
    if n < 2:
        return 1.0
    sx = (sb[0, 0] * x + sb[0, 1] * y + sb[0, 2] * z - slo[0]) * sres - 0.5
    sy = (sb[1, 0] * x + sb[1, 1] * y + sb[1, 2] * z - slo[1]) * sres - 0.5
    sz = sb[2, 0] * x + sb[2, 1] * y + sb[2, 2] * z + 0.25
    ix, iy = int(np.floor(sx)), int(np.floor(sy))
    if ix < 0 or iy < 0 or ix >= n - 1 or iy >= n - 1:
        return 1.0
    fx, fy, o = sx - ix, sy - iy, 0.0
    for jj in range(2):
        for ii in range(2):
            if smap[iy + jj, ix + ii] <= sz:
                o += (fx if ii else 1 - fx) * (fy if jj else 1 - fy)
    return o


@njit(cache=True)
def _tops(z, w, n, rim):
    """The highest thing in each block of ``n`` by ``n`` cells; ``rim``: say nothing of the outermost blocks, where two grids melt together."""
    h, k = z.shape
    a, b = (h - 2) // n + 1, (k - 2) // n + 1
    out = np.empty((a, b))
    for q in range(a):
        for p in range(b):
            m = 1e9 if rim > 0 and (q * n < rim or p * n < rim or (q + 1) * n > h - 1 - rim or (p + 1) * n > k - 1 - rim) else -1e9
            for j in range(q * n, min(h, (q + 1) * n + 1)):
                for i in range(p * n, min(k, (p + 1) * n + 1)):
                    m = max(m, z[j, i], w[j, i])
            out[q, p] = m
    return out


@njit(cache=True)
def _cover(tops, n, g, f, m):
    """Raise the coarse blocks to whatever the fine grid has in them, so that a block is never lower than what is drawn there."""
    for q in range(f.shape[0]):
        for p in range(f.shape[1]):
            i, j = int((g[3] + (p + 0.5) * m * g[5] - g[0]) / (g[2] * n)), int((g[4] + (q + 0.5) * m * g[5] - g[1]) / (g[2] * n))
            for jj in range(j - 1, j + 2):
                for ii in range(i - 1, i + 2):
                    if 0 <= jj < tops.shape[0] and 0 <= ii < tops.shape[1]:
                        tops[jj, ii] = max(tops[jj, ii], f[q, p])


@njit(cache=True, inline="always", fastmath=True)
def _leap(tops, size, x0, y0, x, y, z, dx, dy, dz):
    """How far a ray can go and be sure of touching nothing: to the block's far side, or down to the top of the highest thing in it."""
    p, q = min(max(int(np.floor((x - x0) / size)), 0), tops.shape[1] - 1), min(max(int(np.floor((y - y0) / size)), 0), tops.shape[0] - 1)
    over = z - tops[q, p]
    if over <= 0:
        return 0.0
    d = 14000.0
    if dx > 1e-9 and p < tops.shape[1] - 1:
        d = min(d, (x0 + (p + 1) * size - x) / dx)
    elif dx < -1e-9 and p > 0:
        d = min(d, (x0 + p * size - x) / dx)
    if dy > 1e-9 and q < tops.shape[0] - 1:
        d = min(d, (y0 + (q + 1) * size - y) / dy)
    elif dy < -1e-9 and q > 0:
        d = min(d, (y0 + q * size - y) / dy)
    if dz < 0:
        d = min(d, over / -dz)
    return max(0.0, d)


def make_land(paint):
    """Compile the marcher for a film's ``paint(x, y, z, z0, up, foot, out)`` (``njit``): the colour of the ground at a point that stood at ``z0``
    before anything moved, with ``up`` the steepness (1 level, 0 a wall).  Returns ``view``."""

    @njit(parallel=True, fastmath=True)
    def march(img, dep, mir, eye, basis, scale, sun, zen, hor, haze, glow, light, shade, high, high_z, see, cz, cw, fz, fw, c1, c2, f1, f2, c0, f0, g, top, waves, t,
              deep, mud, muddy, sw, streams, white, smap, sb, slo, sres, wet, seed):
        h, w = img.shape[0], img.shape[1]
        mh, mw = mir.shape[0], mir.shape[1]
        q0 = mw / w
        fx1, fy1 = g[3] + g[5] * (fz.shape[1] - 1), g[4] + g[5] * (fz.shape[0] - 1)
        for j in prange(h):
            sk, col = np.zeros(3), np.zeros(3)
            v = (h / 2 - j - 0.5) / scale
            for i in range(w):
                u = (i + 0.5 - w / 2) / scale
                dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
                dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
                dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
                ln = np.sqrt(dx * dx + dy * dy + dz * dz)
                dx, dy, dz = dx / ln, dy / ln, dz / ln
                s = 0.0
                if eye[2] > top and dz < 0:
                    s = (eye[2] - top) / -dz
                hit, last, far = False, s, 14000.0
                if eye[2] <= top or dz < 0:
                    for _ in range(420):
                        x, y, z = eye[0] + s * dx, eye[1] + s * dy, eye[2] + s * dz
                        if z > top and dz >= 0:
                            break
                        gap = z - max(_two(cz, fz, g, x, y), _two(cw, fw, g, x, y))
                        if gap < 0.0006 * s + 0.004:
                            hit = True
                            break
                        last, step = s, max(0.55 * gap, 0.0014 * s + 0.04)
                        if g[3] < x < fx1 and g[4] < y < fy1:
                            jump = _leap(f2, 32 * g[5], g[3], g[4], x, y, z, dx, dy, dz)
                            if jump <= step:
                                jump = _leap(f1, 8 * g[5], g[3], g[4], x, y, z, dx, dy, dz)
                        else:
                            jump = _leap(c2, 32 * g[2], g[0], g[1], x, y, z, dx, dy, dz)
                            if jump <= step:
                                jump = _leap(c1, 8 * g[2], g[0], g[1], x, y, z, dx, dy, dz)
                        if jump > step:
                            s += jump
                            last = s                                                      # still clear of everything here
                            s += 1e-3
                        else:
                            s += step
                        if s > far:
                            break
                if not hit and dz < -1e-4 and s > far:
                    hit, last = True, s                                           # the plain goes on to the horizon
                if not hit:
                    if dz < 0:
                        dz = 0.0
                    _sky(dx, dy, dz, sun, zen, hor, glow, sk)
                    if high > 0 and dz > 0:
                        _high(dx, dy, dz, sun, glow, light, zen, high, high_z, eye[0], eye[1], scale, sk)
                    img[j, i, 0], img[j, i, 1], img[j, i, 2] = sk[0], sk[1], sk[2]
                    dep[j, i] = 0.0
                    continue
                a, b = last, s
                for _ in range(9):
                    m = 0.5 * (a + b)
                    x, y, z = eye[0] + m * dx, eye[1] + m * dy, eye[2] + m * dz
                    if z < max(_two(cz, fz, g, x, y), _two(cw, fw, g, x, y)):
                        b = m
                    else:
                        a = m
                s = b
                x, y = eye[0] + s * dx, eye[1] + s * dy
                dep[j, i] = ln / s
                zg, zw = _two(cz, fz, g, x, y), _two(cw, fw, g, x, y)
                foot = s / scale / max(0.03, abs(dz)) ** 0.6
                e = max(0.8, 1.2 * foot)
                if zw > zg:
                    h0, h1 = _wet(cz, fz, cw, fw, g, x - e, y, zw), _wet(cz, fz, cw, fw, g, x + e, y, zw)
                    h2, h3 = _wet(cz, fz, cw, fw, g, x, y - e, zw), _wet(cz, fz, cw, fw, g, x, y + e, zw)
                    gx, gy = (h1 - h0) / (2 * e), (h3 - h2) / (2 * e)
                    steep = np.sqrt(gx * gx + gy * gy)
                    streak, turn = _streaks(x, y, t, sw, foot, seed)
                    blow = 0.55 + 0.9 * fbm(x / 60 + 0.02 * t, y / 60, seed + 31, 2.0) + 2.2 * turn + 1.5 * min(1.0, steep)
                    sx, sy, lost = gx, gy, 0.0
                    wx, wy = x + 1.3 * value_noise(x / 7, y / 7, seed + 1), y + 1.3 * value_noise(x / 7 + 40, y / 7, seed + 2)
                    for q in range(waves.shape[0]):
                        sl = waves[q, 3] * blow
                        keep = smooth(1.6, 5.0, waves[q, 5] / max(foot, 1e-3))
                        if keep > 0:
                            c = np.cos(waves[q, 0] * wx + waves[q, 1] * wy - waves[q, 2] * t + waves[q, 4])
                            c = c - 0.35 * (2 * c * c - 1)
                            sx += keep * sl * c * waves[q, 6]
                            sy += keep * sl * c * waves[q, 7]
                        lost += (1 - keep * keep) * sl * sl * 0.5
                    m = 1 / np.sqrt(sx * sx + sy * sy + 1)
                    nx, ny, nz = -sx * m, -sy * m, m
                    dn = min(-0.02, dx * nx + dy * ny + dz * nz)
                    rx, ry, rz = dx - 2 * dn * nx, dy - 2 * dn * ny, abs(dz - 2 * dn * nz) + 0.01
                    fres = 0.02 + 0.98 * (1 - min(1.0, -dn + 0.9 * np.sqrt(lost))) ** 5
                    f = rx * basis[2, 0] + ry * basis[2, 1] - rz * basis[2, 2]
                    got = False
                    if mw > 2 and f > 0.05:
                        mi = i * q0 + 0.55 * ((w / 2 + scale * (rx * basis[0, 0] + ry * basis[0, 1] - rz * basis[0, 2]) / f) * q0 - i * q0)
                        mj = j * q0 + 0.55 * ((h / 2 - scale * (rx * basis[1, 0] + ry * basis[1, 1] - rz * basis[1, 2]) / f) * q0 - j * q0)
                        mi = min(max(mi, 0.0), mw - 1.002)
                        if 0 <= mj < mh - 1.001:
                            a0, b0 = int(mi), int(mj)
                            fa, fb = mi - a0, mj - b0
                            for k in range(3):
                                sk[k] = ((mir[b0, a0, k] * (1 - fa) + mir[b0, a0 + 1, k] * fa) * (1 - fb)
                                         + (mir[b0 + 1, a0, k] * (1 - fa) + mir[b0 + 1, a0 + 1, k] * fa) * fb)
                            got = True
                    if not got:
                        _sky(rx, ry, rz, sun, zen, hor, glow, sk)
                    lit = _shadow(x, y, zw, smap, sb, slo, sres)
                    hx, hy, hz = sun[0] - dx, sun[1] - dy, sun[2] - dz
                    hn = 1 / np.sqrt(hx * hx + hy * hy + hz * hz)
                    hx, hy, hz = hx * hn, hy * hn, max(hz * hn, 0.05)
                    var = lost + 0.0016
                    ex, ey = -hx / hz - sx, -hy / hz - sy
                    glint = min(2.0, np.exp(-(ex * ex + ey * ey) / (2 * var)) / (var * 60) * 0.10) * lit * smooth(0.0, 0.05, sun[2])
                    day = 0.30 + 0.70 * max(0.0, nx * sun[0] + ny * sun[1] + nz * sun[2]) * (0.45 + 0.55 * lit)
                    shoal = 1 - smooth(0.2, 2.6, zw - zg)
                    brown = min(1.0, max(muddy, 0.45 * shoal, 0.95 * turn, min(1.0, 1.6 * steep)))
                    tone = 0.80 + 0.45 * fbm(x / 45, y / 45, seed + 61, 3.0)
                    for k in range(3):
                        body = (deep[k] * 1.6 * (1 - brown) + mud[k] * tone * brown) * day
                        col[k] = body * (1 - fres * (1 - 0.45 * brown)) + sk[k] * fres * (1 - 0.45 * brown) + glint * light[k] * (1 - 0.5 * brown)
                    fo = 0.0
                    if turn > 0:
                        fo = turn * (0.75 * smooth(0.50, 0.70, streak) + 0.22 * smooth(0.40, 0.55, streak))
                    if steep > 0.10 or streams.shape[0]:
                        run = smooth(0.12, 0.75, steep)
                        along = 0.0
                        for q in range(streams.shape[0]):
                            ax, ay = streams[q, 2] - streams[q, 0], streams[q, 3] - streams[q, 1]
                            al = np.sqrt(ax * ax + ay * ay)
                            ax, ay = ax / al, ay / al
                            px, py = x - streams[q, 0], y - streams[q, 1]
                            d, o = px * ax + py * ay, -px * ay + py * ax
                            in_ = smooth(-6, 6, d) * (1 - smooth(al - 6, al + 6, d)) * (1 - smooth(0.7, 1.15, abs(o) / streams[q, 4]))
                            if in_ > 0:
                                oc = max(1.0, min(4.0, np.log2(max(1.01, 9 / max(foot, 0.05)))))
                                n1 = fbm((d - streams[q, 5] * t) / 9, o / 2.2, seed + 300 + q, oc)
                                along = max(along, in_ * smooth(0.52, 0.74, n1) * 0.7)
                        if run > 0:
                            down = -(x * gx + y * gy) / max(steep, 1e-3)
                            oc = max(1.0, min(4.0, np.log2(max(1.01, 6 / max(foot, 0.05)))))
                            n2 = 0.65 * fbm((zw + 7.5 * t) / 5.5, 160.0 * np.arctan2(y, x) / 1.1, seed + 401, oc) + 0.35 * fbm((zw + 7.5 * t) / 2.0, 160.0 * np.arctan2(y, x) / 0.6, seed + 402, oc)
                            run *= 0.35 + 0.65 * smooth(0.34, 0.62, n2)
                        fo = max(fo, run, along)
                    fo = min(1.0, fo * white)
                    for k in range(3):
                        col[k] += ((0.30 + 0.55 * day) * (0.35 * light[k] + 0.55 * (0.88 - 0.10 * k)) - col[k]) * fo * 0.85
                else:
                    gx = (_two(cz, fz, g, x + e, y) - _two(cz, fz, g, x - e, y)) / (2 * e)
                    gy = (_two(cz, fz, g, x, y + e) - _two(cz, fz, g, x, y - e)) / (2 * e)
                    oc = max(0.0, min(4.0, np.log2(max(1.0, 3.0 / max(foot, 0.02)))))
                    if oc > 0:                                                            # clods and ruts too small for the grid
                        b0 = fbm(x / 2.6, y / 2.6, seed + 7, oc)
                        gx += (fbm((x + 0.25) / 2.6, y / 2.6, seed + 7, oc) - b0) * 1.3
                        gy += (fbm(x / 2.6, (y + 0.25) / 2.6, seed + 7, oc) - b0) * 1.3
                    m = 1 / np.sqrt(gx * gx + gy * gy + 1)
                    nx, ny, nz = -gx * m, -gy * m, m
                    z0 = _two(c0, f0, g, x, y)
                    paint(x, y, zg, z0, m, foot, col)
                    damp = 0.0
                    if wet > 0 and z0 < 0.3:
                        damp = wet
                    lam = max(0.0, nx * sun[0] + ny * sun[1] + nz * sun[2])
                    if lam > 0:
                        lam *= _shadow(x, y, zg + 0.1, smap, sb, slo, sres)
                    if lam > 0:                                                            # a hill or the crater's own wall in the way of the sun
                        p = 3.0
                        for _ in range(16):
                            over = _two(cz, fz, g, x + p * sun[0], y + p * sun[1]) - (zg + 0.3 + p * sun[2])
                            if over > 0:
                                lam *= max(0.0, 1 - 1.6 * over)
                                break
                            p *= 1.38
                    deepc = smooth(2.0, 40.0, z0 - zg)                                     # far down in the hole there is less sky
                    for k in range(3):
                        am = shade[k] * (0.62 + 0.38 * nz) * (1 - 0.55 * deepc)
                        col[k] *= (1 - 0.35 * damp) * (am + 1.05 * lam * light[k])
                    if damp > 0:
                        dn = dx * nx + dy * ny + dz * nz
                        _sky(dx - 2 * dn * nx, dy - 2 * dn * ny, abs(dz - 2 * dn * nz), sun, zen, hor, glow, sk)
                        pool = smooth(0.56, 0.72, 0.6 * fbm(x / 55, y / 21, seed + 90, 4.0) + 0.4 * fbm(x / 9, y / 9, seed + 91, 3.0))
                        k0 = damp * (0.08 + 0.45 * pool) * (0.10 + 0.9 * (1 - min(1.0, -dn)) ** 4)
                        for k in range(3):
                            col[k] += (sk[k] - col[k]) * k0
                fade = np.exp(-(s / see) ** 1.2)
                _sky(dx, dy, max(0.0, dz), sun, zen, hor, glow, sk)
                for k in range(3):
                    img[j, i, k] = col[k] * fade + (0.55 * haze[k] + 0.45 * sk[k]) * (1 - fade)

    def view(cam: Camera, w: int, h: int, sky: Sky, land: Land, first: Land, mesh: Mesh | None, t: float, flow: Flow, shade: Shade | None = None,
             mirror: bool = True, wet: float = 0.0, seed: int = 5, ss: int = 2) -> np.ndarray:
        """One frame.  ``first``: the land as it was before anything moved (for its paint).  ``mirror``: still water shows what stands on it."""
        sun, zen, hor, haze, glow, light, dark = sky.arrays()
        eye, b = np.asarray(cam.eye, float), cam.basis()
        scale = (w / 2) / np.tan(np.radians(cam.fov) / 2)
        if mirror:
            mir = _air(w // 2, h // 2, eye, b, scale / 2, sun, zen, hor, glow, light, float(sky.high), float(sky.high_z), True)
            if mesh is not None:
                draw_mesh(mir, Mirrored(cam), mesh, sky, ss=1, shade=shade, floor=0.0)
        else:
            mir = np.zeros((1, 1, 3), np.float32)
        img, dep = np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32)
        c, f, s = land.coarse, land.fine, flow.swirl
        g = np.array([c.x0, c.y0, c.step, f.x0, f.y0, f.step])
        rim = int(30 / f.step) + 1
        c1, c2, f1, f2 = _tops(c.z, c.w, 8, 0), _tops(c.z, c.w, 32, 0), _tops(f.z, f.w, 8, rim), _tops(f.z, f.w, 32, rim)
        plain = _tops(f.z, f.w, 8, 0)
        _cover(c1, 8, g, plain, 8)
        _cover(c2, 32, g, plain, 8)
        sm = (shade.map, shade.basis, shade.lo, shade.res) if shade else (np.zeros((1, 1), np.float32), np.eye(3), np.zeros(3), 1.0)
        march(img, dep, mir, eye, b, scale, sun, zen, hor, haze, glow, light, dark, float(sky.high), float(sky.high_z), float(sky.see), c.z, c.w, f.z, f.w, c1, c2, f1, f2, first.coarse.z,
              first.fine.z, g, float(land.top), _waves(flow.wind, flow.rough, seed, 14), float(t), np.asarray(flow.deep, float), np.asarray(flow.mud, float), float(flow.muddy),
              np.array([s.x, s.y, s.r, s.strength, s.rate, s.pull], float), np.array(flow.streams, float).reshape(-1, 6), float(flow.white), *sm, float(wet), seed)
        if mesh is not None:
            lay(img, dep, cam, mesh, sky, shade, ss)
        return img

    return view


def lay(img, dep, cam: Camera, mesh: Mesh, sky: Sky, shade: Shade | None = None, ss: int = 2, sun=None) -> None:
    """Draw ``mesh`` over ``img`` where it is nearer than what is there already (``dep``: one over the distance along the view)."""
    h, w = img.shape[:2]
    basis, eye = cam.basis(), np.asarray(cam.eye, float)
    q = (mesh.v - eye) @ basis.T
    s = ss * (w / 2) / np.tan(np.radians(cam.fov) / 2)
    z = np.maximum(q[:, 2], 1e-3)
    px, py = ss * w / 2 + s * q[:, 0] / z, ss * h / 2 - s * q[:, 1] / z
    ok = q[:, 2] > 0.3
    if not ok.any():
        return
    x0, y0 = int(np.clip(np.floor(px[ok].min() / ss), 0, w)), int(np.clip(np.floor(py[ok].min() / ss), 0, h))
    x1, y1 = int(np.clip(np.ceil(px[ok].max() / ss) + 1, 0, w)), int(np.clip(np.ceil(py[ok].max() / ss) + 1, 0, h))
    if x1 <= x0 or y1 <= y0:
        return
    back = np.repeat(np.repeat(dep[y0:y1, x0:x1], ss, 0), ss, 1).astype(np.float32)
    depth, rgb = back.copy(), np.zeros((*back.shape, 3), np.float32)
    su, zen, hor, haze, glow, light, dark = sky.arrays()
    dead = np.zeros((1, 1), np.float32)
    _raster(px, py, q[:, 2], mesh.f.astype(np.int64), *mesh.n.T.copy(), *mesh.v.T.copy(), *mesh.c.T.copy(), mesh.s, eye, su, light, dark, zen, hor, glow,
            x0 * ss, y0 * ss, back.shape[1], back.shape[0], rgb, depth, mesh.o, mesh.m, s, shade.map if shade else dead, shade.basis if shade else np.eye(3),
            shade.lo if shade else np.zeros(3), shade.res if shade else 1.0, -1e9)
    depth[depth == back] = 0
    _lay(img, rgb, depth, x0, y0, ss, float(sky.see), haze, 1.0)

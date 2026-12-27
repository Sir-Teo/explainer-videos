"""The sky away from the ground, for the films of *The Last Ten Minutes*: stars, the Earth and the Moon, seen from anywhere, lit by the Sun.

    sky = heavens(cam, w, h, sun=(1, 0, 0), bodies=[Body("moon", at=(…), radius=MOON, turn=facing(-20, 130, toward))], stars=1.0)

Everything is in metres and in one frame of reference, whatever the film chooses.  A body is a sphere at ``at``; ``turn`` takes a direction in that frame to
the body's own axes (x through longitude 0, y through 90 degrees east, z north).  The Moon's hills are real (see heavens_data.py): each pixel is lit by the
slope of the ground there, and near the edge of night the hills throw their shadows.  Finer ground than the map knows is invented, in craters.
Air: ``glow`` draws the hot gas round a capsule coming home; ``gas`` a cloud of gas that thins as it spreads.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache

import numpy as np
from numba import njit, prange

from .brush import _hash, smooth
from .render3d import Camera

EARTH, MOON = 6_371_000.0, 1_737_400.0


@dataclass
class Body:
    kind: str                   # "earth" or "moon"
    at: tuple
    radius: float
    turn: np.ndarray = field(default_factory=lambda: np.eye(3))
    bright: float = 1.0


def unit(v) -> np.ndarray:
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def facing(lat: float, lon: float, toward, north=(0, 0, 1)) -> np.ndarray:
    """The turn that puts the point at ``lat``, ``lon`` in the middle of what is seen from the direction ``toward`` (from the body to the viewer), with the body's
    north as near to ``north`` as it can be."""
    a, b = np.radians([lat, lon])
    up = np.array([np.cos(a) * np.cos(b), np.cos(a) * np.sin(b), np.sin(a)])
    n = np.array([-np.sin(a) * np.cos(b), -np.sin(a) * np.sin(b), np.cos(a)])
    own = np.array([up, n, np.cross(up, n)])
    d = unit(toward)
    q = np.asarray(north, float) - d * (np.asarray(north, float) @ d)
    q = unit(q) if np.linalg.norm(q) > 1e-6 else unit(np.cross(d, [1, 0, 0]))
    return own.T @ np.array([d, q, np.cross(d, q)])


# ------------------------------------------------------------------------------------------------------------- noise in space
@njit(cache=True)
def _hash3(i: int, j: int, k: int, s: int) -> float:
    return _hash(i + 7919 * k, j - 104729 * k, s + 31 * k)


@njit(cache=True)
def _noise3(x, y, z, s):
    i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z))
    fx, fy, fz = x - i, y - j, z - k
    fx, fy, fz = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy), fz * fz * (3 - 2 * fz)
    r = 0.0
    for c in range(2):
        for b in range(2):
            for a in range(2):
                r += _hash3(i + a, j + b, k + c, s) * (fx if a else 1 - fx) * (fy if b else 1 - fy) * (fz if c else 1 - fz)
    return r


@njit(cache=True)
def fbm3(x, y, z, s, octaves):
    total, amp, norm, k = 0.0, 0.5, 0.0, 0
    while octaves > 0 and k < 9:
        w = min(1.0, octaves)
        total += amp * (w * _noise3(x, y, z, s + k) + (1 - w) * 0.5)
        norm += amp
        x, y, z = 1.7 * x + 0.9 * y + 3.1, 1.7 * y - 0.9 * x + 5.3, 1.93 * z + 1.7
        amp *= 0.5
        octaves -= 1
        k += 1
    return total / norm if norm else 0.5


@njit(cache=True, parallel=True)
def weather(w, h):
    """Clouds round the whole Earth: belts at the equator and in the westerlies, wound up by a few dozen whirls."""
    rng_n = 46
    cx, cy, cz, cs, cr = np.empty(rng_n), np.empty(rng_n), np.empty(rng_n), np.empty(rng_n), np.empty(rng_n)
    for q in range(rng_n):
        south = -1.0 if q % 2 else 1.0
        la = south * np.radians(30 + 34 * _hash(q, 1, 5)) if q % 7 else south * np.radians(8 + 12 * _hash(q, 1, 5))
        lo = 2 * np.pi * _hash(q, 2, 5)
        cx[q], cy[q], cz[q] = np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)
        cs[q], cr[q] = -south * (1.3 + 1.5 * _hash(q, 3, 5)), 0.06 + 0.12 * _hash(q, 4, 5)
    out = np.empty((h, w), np.uint8)
    for j in prange(h):
        la0 = np.pi / 2 - (j + 0.5) * np.pi / h
        for i in range(w):
            lo0 = (i + 0.5) * 2 * np.pi / w
            x, y, z = np.cos(la0) * np.cos(lo0), np.cos(la0) * np.sin(lo0), np.sin(la0)
            x0, y0, z0 = x, y, z
            lift = 0.0
            for q in range(rng_n):                      # turn the point round each whirl's middle, more the nearer it is
                d2 = (x - cx[q]) ** 2 + (y - cy[q]) ** 2 + (z - cz[q]) ** 2
                if d2 < 9 * cr[q] ** 2:
                    g = np.exp(-d2 / cr[q] ** 2)
                    a = cs[q] * g
                    c, s = np.cos(a), np.sin(a)
                    dot = (x * cx[q] + y * cy[q] + z * cz[q]) * (1 - c)
                    x, y, z = (x * c + (cy[q] * z - cz[q] * y) * s + cx[q] * dot, y * c + (cz[q] * x - cx[q] * z) * s + cy[q] * dot, z * c + (cx[q] * y - cy[q] * x) * s + cz[q] * dot)
                    lift += 0.055 * g
            ax, ay, az = fbm3(2.1 * x + 9, 2.1 * y, 2.1 * z, 70, 4) - 0.5, fbm3(2.1 * x, 2.1 * y + 9, 2.1 * z, 80, 4) - 0.5, fbm3(2.1 * x, 2.1 * y, 2.1 * z + 9, 90, 4) - 0.5
            k = 0.36 * fbm3(3.0 * x + 1.5 * ax, 3.0 * y + 1.5 * ay, 6.0 * z + 1.5 * az, 11, 8) + 0.30 * fbm3(11 * x + 3 * ax, 11 * y + 3 * ay, 19 * z + 3 * az, 23, 8)
            k += 0.34 * fbm3(22 * x0 + 2.5 * ax, 22 * y0 + 2.5 * ay, 30 * z0 + 2.5 * az, 37, 8)          # broken up, so that no streak runs on for ever
            la = np.degrees(la0)
            belt = 0.075 * np.exp(-((la - 5) / 8) ** 2) + 0.075 * np.exp(-((la - 50) / 15) ** 2) + 0.095 * np.exp(-((la + 53) / 15) ** 2) - 0.055 * np.exp(-((la - 23) / 9) ** 2) - 0.055 * np.exp(-((la + 21) / 9) ** 2)
            c = smooth(0.485, 0.665, k + belt + lift)
            out[j, i] = int(255 * c ** 0.9)
    return out


# ---------------------------------------------------------------------------------------------------------------- the maps, small and large
def _levels(a: np.ndarray, n: int):
    """A picture and its halves, laid end to end; where each begins, and its size."""
    out, at, size = [], [], []
    k = 0
    a = a.astype(np.float32)
    for _ in range(n):
        out.append(a.reshape(-1, a.shape[-1]))
        at.append(k)
        size.append(a.shape[:2])
        k += a.shape[0] * a.shape[1]
        h, w = a.shape[0] // 2, a.shape[1] // 2
        if h < 8:
            break
        a = 0.25 * (a[: 2 * h: 2, : 2 * w: 2] + a[1: 2 * h: 2, : 2 * w: 2] + a[: 2 * h: 2, 1: 2 * w: 2] + a[1: 2 * h: 2, 1: 2 * w: 2])
    return np.concatenate(out), np.array(at, np.int64), np.array(size, np.int64)


@lru_cache(maxsize=1)
def _moon():
    from .heavens_data import PART, maps
    m = maps()
    c = (m["moon_c"].astype(np.float32) / 255) ** 2.2
    c = np.roll(c, 0, 1)
    s = m["moon_s"].astype(np.float32) / 1000
    n, so, w, e = PART
    return (*_levels(c, 7), *_levels(s, 7), m["near_s"], m["near_h"], np.array([n, so, w, e]), m["moon_h"])


@lru_cache(maxsize=1)
def _earth():
    from .heavens_data import maps
    m = maps()
    c = (m["earth"].astype(np.float32) / 255) ** 2.2
    k = m["clouds"].astype(np.float32) / 255
    k = np.roll(k, k.shape[1] // 2, 1)                                     # like the ground's map: 180 degrees west at its left edge
    return _levels(np.concatenate([c, k[..., None]], -1), 8)


@njit(cache=True, fastmath=True)
def _look(a, at, size, lev, u, v, out):
    """A map at ``u`` (0..1 to the east), ``v`` (0..1 from the north), between two of its sizes."""
    n = len(at)
    lev = min(max(lev, 0.0), n - 1.001)
    l0 = int(lev)
    fl = lev - l0
    for c in range(a.shape[1]):
        out[c] = 0.0
    for q in range(2):
        k = fl if q else 1 - fl
        if k <= 0:
            continue
        h, w = size[l0 + q, 0], size[l0 + q, 1]
        x, y = u * w - 0.5, min(max(v * h - 0.5, 0.0), h - 1.001)
        i, j = int(np.floor(x)), int(y)
        fx, fy = x - i, y - j
        i0, i1 = i % w, (i + 1) % w
        base = at[l0 + q]
        for c in range(a.shape[1]):
            out[c] += k * ((a[base + j * w + i0, c] * (1 - fx) + a[base + j * w + i1, c] * fx) * (1 - fy) + (a[base + (j + 1) * w + i0, c] * (1 - fx) + a[base + (j + 1) * w + i1, c] * fx) * fy)


@njit(cache=True, fastmath=True)
def _bowls(x, y, z, freq, seed):
    """Small craters: how high the ground stands at a point of the unit sphere, from bowls in the cells of a grid through it."""
    x, y, z = x * freq, y * freq, z * freq
    i, j, k = int(np.floor(x)), int(np.floor(y)), int(np.floor(z))
    r = 0.0
    for c in range(-1, 2):
        for b in range(-1, 2):
            for a in range(-1, 2):
                q = _hash3(i + a, j + b, k + c, seed)
                if q < 0.45:
                    continue
                big = 0.16 + 0.42 * ((q - 0.45) / 0.55) ** 3
                dx = i + a + 0.5 + 0.6 * (_hash3(i + a, j + b, k + c, seed + 1) - 0.5) - x
                dy = j + b + 0.5 + 0.6 * (_hash3(i + a, j + b, k + c, seed + 2) - 0.5) - y
                dz = k + c + 0.5 + 0.6 * (_hash3(i + a, j + b, k + c, seed + 3) - 0.5) - z
                d = np.sqrt(dx * dx + dy * dy + dz * dz) / big
                if d < 1.7:
                    r += big * (min(0.0, d * d - 1.0) * 0.30 + 0.09 * np.exp(-((d - 1.0) / 0.24) ** 2))
    return r / freq


@njit(cache=True, fastmath=True)
def _height(near, part, whole, la, lo):
    """Metres above the sphere at a place in degrees (longitude 0..360)."""
    if part[1] + 0.05 < la < part[0] - 0.05 and part[2] + 0.05 < lo < part[3] - 0.05:
        a, per, y, x = near, 64.0, (part[0] - la) * 64.0 - 0.5, (lo - part[2]) * 64.0 - 0.5
    else:
        a, per, y, x = whole, 16.0, (90 - la) * 16.0 - 0.5, lo * 16.0 - 0.5
    j, i = int(min(max(y, 0), a.shape[0] - 2)), int(np.floor(x))
    fy, fx = y - j, x - i
    w = a.shape[1]
    i0, i1 = i % w, (i + 1) % w
    return 0.5 * ((a[j, i0] * (1 - fx) + a[j, i1] * fx) * (1 - fy) + (a[j + 1, i0] * (1 - fx) + a[j + 1, i1] * fx) * fy)


@njit(cache=True, fastmath=True)
def _moon_at(px, py, pz, sx, sy, sz, vx, vy, vz, foot, col, cat, csz, slo, sat, ssz, near, nearh, part, whole, out):
    """The light that a place on the Moon sends to the eye.  ``p``: the place, ``s``: the Sun, ``v``: the eye, unit vectors in the Moon's own axes."""
    la, lo = np.arcsin(min(1.0, max(-1.0, pz))), np.arctan2(py, px)
    u0 = lo / (2 * np.pi) % 1.0                                           # the heights begin at longitude 0, the colours at 180 west
    v0 = 0.5 - la / np.pi
    c3, s2 = np.zeros(3), np.zeros(2)
    _look(col, cat, csz, np.log2(max(foot / 2665.0, 1e-3)), (u0 + 0.5) % 1.0, v0, c3)
    _look(slo, sat, ssz, np.log2(max(foot / 1895.0, 1e-3)), u0, v0, s2)
    dla, dlo = np.degrees(la), u0 * 360
    fine = 0.0
    if foot < 1500:
        k = min(1.0, min(min(part[0] - dla, dla - part[1]), min(dlo - part[2], part[3] - dlo)) / 0.8) * (1 - smooth(900.0, 1500.0, foot))
        if k > 0:
            y, x = (part[0] - dla) * 64.0 - 0.5, (dlo - part[2]) * 64.0 - 0.5
            j, i = int(y), int(x)
            j, i = min(max(j, 0), near.shape[0] - 2), min(max(i, 0), near.shape[1] - 2)
            fy, fx = y - j, x - i
            for c in range(2):
                q = (near[j, i, c] * (1 - fx) + near[j, i + 1, c] * fx) * (1 - fy) + (near[j + 1, i, c] * (1 - fx) + near[j + 1, i + 1, c] * fx) * fy
                s2[c] += (q / 1000.0 - s2[c]) * k
            fine = k
    ex, ey = -py, px
    q = np.sqrt(ex * ex + ey * ey) + 1e-9
    ex, ey = ex / q, ey / q
    nx, ny, nz = -pz * ey, pz * ex, px * ey - py * ex                      # north = up x east
    if foot < 700:                                                        # craters the map is too coarse for
        e, amp = 0.35 * max(foot, 40.0) / 1737400.0, 1.0
        for o in range(5):
            wave = 9000.0 / 2.1 ** o                                      # metres from cell to cell
            w = 1 - smooth(wave / 9, wave / 4, foot)
            if w <= 0:
                break
            f = 1737400.0 / wave
            h0 = _bowls(px, py, pz, f, 900 + 10 * o)
            he = _bowls(px + e * ex, py + e * ey, pz, f, 900 + 10 * o)
            hn = _bowls(px + e * nx, py + e * ny, pz + e * nz, f, 900 + 10 * o)
            s2[0] += 0.8 * w * (he - h0) / e
            s2[1] += 0.8 * w * (hn - h0) / e
    m0, m1, m2 = px - s2[0] * ex - s2[1] * nx, py - s2[0] * ey - s2[1] * ny, pz - s2[1] * nz
    q = 1 / np.sqrt(m0 * m0 + m1 * m1 + m2 * m2)
    mu0 = (m0 * sx + m1 * sy + m2 * sz) * q
    flat = px * sx + py * sy + pz * sz
    if flat < -0.09 or mu0 <= 0:
        out[0] = out[1] = out[2] = 0.0
        return
    if flat < 0.42 and foot < 6000:                                       # walk towards the Sun, and see whether a hill stands in the way
        r0 = 1737400.0 + _height(nearh, part, whole, dla, dlo) + 20.0
        rx, ry, rz, d, open_ = px * r0, py * r0, pz * r0, max(500.0, 0.8 * foot), 1.0
        t = d
        for _ in range(34):
            ax, ay, az = rx + sx * t, ry + sy * t, rz + sz * t
            r = np.sqrt(ax * ax + ay * ay + az * az)
            up = r - 1737400.0
            if up > 9000:
                break
            g = _height(nearh, part, whole, np.degrees(np.arcsin(az / r)), np.degrees(np.arctan2(ay, ax)) % 360.0)
            open_ = min(open_, 0.5 + (up - g) / (0.010 * t + 40.0))
            if open_ <= 0:
                break
            t *= 1.16
        mu0 *= min(1.0, max(0.0, open_))
    mu = max(0.05, (m0 * vx + m1 * vy + m2 * vz) * q)
    grey = (c3[0] + c3[1] + c3[2]) / 3
    for m in range(3):                                                    # the camera's colours are stronger than the eye's
        c3[m] = grey * (1.03, 1.0, 0.95)[m] + 0.45 * (c3[m] - grey)
    k = 1.55 * mu0 * (0.55 * 2 / (mu0 + mu) * 0.75 + 0.45)
    grain = 1.0 if foot > 900 else 0.90 + 0.20 * fbm3(px * 900, py * 900, pz * 900, 55, 4)
    out[0], out[1], out[2] = k * c3[0] * grain, k * c3[1] * grain, k * c3[2] * grain


@njit(cache=True, fastmath=True)
def _earth_at(px, py, pz, sx, sy, sz, vx, vy, vz, foot, col, cat, csz, out):
    la, lo = np.arcsin(min(1.0, max(-1.0, pz))), np.arctan2(py, px)
    u, v = (lo / (2 * np.pi) + 0.5) % 1.0, 0.5 - la / np.pi
    c = np.zeros(4)
    _look(col, cat, csz, np.log2(max(foot / 9780.0, 1e-3)), u, v, c)
    day = px * sx + py * sy + pz * sz
    mu0, mu = max(0.0, day), max(0.02, px * vx + py * vy + pz * vz)
    k = c[3]
    if foot < 9000:                                                       # break the clouds up as the ground comes near
        oct_ = min(8.0, np.log2(9000.0 / max(foot, 20.0)) + 2.0)
        q = fbm3(px * 330, py * 330, pz * 330, 31, oct_)
        k = smooth(0.18, 0.75, k + 1.25 * (q - 0.5) * (0.25 + min(1.0, 2.2 * k)))
    water = smooth(0.006, 0.0, max(c[0] * 1.2, c[1] * 0.9) - 0.75 * c[2])
    hx, hy, hz = sx + vx, sy + vy, sz + vz
    q = 1 / np.sqrt(hx * hx + hy * hy + hz * hz)
    glint = max(0.0, (hx * px + hy * py + hz * pz) * q)
    glint = water * (0.55 * glint ** 220 + 0.16 * glint ** 40) * smooth(0.0, 0.2, day)
    low = smooth(-0.03, 0.22, day)                                        # the light goes red where the Sun is low
    r_, g_, b_ = mu0 * (0.55 + 0.45 * low) * 1.0 + 0.06 * smooth(-0.12, 0.10, day), mu0 * (0.32 + 0.68 * low) + 0.045 * smooth(-0.12, 0.10, day), mu0 * (0.18 + 0.82 * low) + 0.05 * smooth(-0.14, 0.08, day)
    air = 1 - np.exp(-0.13 / mu)
    lit = smooth(-0.10, 0.25, day)
    for m in range(3):
        L = (r_, g_, b_)[m]
        ground = c[m] * (1.15 if m < 2 else 0.95) * L * 1.7 + glint * (1.0, 0.88, 0.70)[m]
        x = ground * (1 - 0.94 * k) + 0.94 * k * 1.15 * L * (0.72 + 0.28 * k)
        haze = (0.16, 0.36, 0.82)[m] * lit * (0.25 + 0.75 * mu0)
        out[m] = x * (1 - air * 0.75) + haze * air


@njit(cache=True, parallel=True, fastmath=True)
def _ball(img, basis, scale, cx, cy, cz, R, sun, turn, bright, kind, a1, b1, c1, a2, b2, c2, near, nearh, part, whole):
    h, w = img.shape[:2]
    d2 = cx * cx + cy * cy + cz * cz
    sb = turn @ sun
    # the horizon's own angle, to leave out the rows and pixels that cannot see the ball
    for j in prange(h):
        out = np.zeros(3)
        v = (h / 2 - j - 0.5) / scale
        for i in range(w):
            u = (i + 0.5 - w / 2) / scale
            dx, dy, dz = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0], u * basis[0, 1] + v * basis[1, 1] + basis[2, 1], u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            q = 1 / np.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx * q, dy * q, dz * q
            t = dx * cx + dy * cy + dz * cz
            if t <= 0:
                continue
            miss = np.sqrt(max(0.0, (cx - t * dx) ** 2 + (cy - t * dy) ** 2 + (cz - t * dz) ** 2))         # how far the ray passes from the middle
            px = t * q / scale                                                                            # metres to a pixel there
            if kind == 1 and miss > R - px:                                                               # the air beyond the edge
                x0, x1, x2 = t * dx - cx, t * dy - cy, t * dz - cz
                day = (x0 * sun[0] + x1 * sun[1] + x2 * sun[2]) / max(miss, 1.0)
                hi = max(0.0, miss - R)
                thick = max(px * 0.8, 15000.0)
                g = np.exp(-hi / thick) * min(1.0, 15000.0 / (0.8 * px) + 0.35) * smooth(-0.16, 0.22, day) * bright
                red = smooth(0.25, -0.08, day)
                edge = min(1.0, max(0.0, (miss - R) / px + 0.5))
                img[j, i, 0] += edge * g * (0.20 + 0.55 * red) * 0.9
                img[j, i, 1] += edge * g * (0.45 + 0.02 * red) * 0.9
                img[j, i, 2] += edge * g * (1.00 - 0.65 * red) * 0.9
            if miss >= R + 0.5 * px:
                continue
            cover = min(1.0, (R - miss) / px + 0.5)
            half = np.sqrt(max(0.0, R * R - miss * miss))
            s = t - half
            if s <= 0:
                continue
            n0, n1, n2 = (s * dx - cx) / R, (s * dy - cy) / R, (s * dz - cz) / R
            b0, b1_, b2_ = turn[0, 0] * n0 + turn[0, 1] * n1 + turn[0, 2] * n2, turn[1, 0] * n0 + turn[1, 1] * n1 + turn[1, 2] * n2, turn[2, 0] * n0 + turn[2, 1] * n1 + turn[2, 2] * n2
            e0, e1, e2 = -(turn[0, 0] * dx + turn[0, 1] * dy + turn[0, 2] * dz), -(turn[1, 0] * dx + turn[1, 1] * dy + turn[1, 2] * dz), -(turn[2, 0] * dx + turn[2, 1] * dy + turn[2, 2] * dz)
            tilt = max(0.06, half / R)
            foot = s * q / scale / np.sqrt(tilt)
            if kind == 1:
                _earth_at(b0, b1_, b2_, sb[0], sb[1], sb[2], e0, e1, e2, foot, a1, b1, c1, out)
            else:
                _moon_at(b0, b1_, b2_, sb[0], sb[1], sb[2], e0, e1, e2, foot, a1, b1, c1, a2, b2, c2, near, nearh, part, whole, out)
            for m in range(3):
                img[j, i, m] = img[j, i, m] * (1 - cover) + cover * out[m] * bright


# ------------------------------------------------------------------------------------------------------------------- stars
@lru_cache(maxsize=1)
def _stars():
    rng = np.random.default_rng(1970)
    n = 9000
    d = rng.standard_normal((n, 3))
    band = rng.standard_normal((5200, 3)) * [1, 1, 0.13]                   # more of them along the Milky Way
    a = np.radians(58)
    band = band @ np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
    d = np.concatenate([d, band])
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    m = 0.09 * rng.pareto(1.35, len(d)) + 0.05
    warm = rng.uniform(-1, 1, len(d))
    c = np.clip(np.stack([1 + 0.18 * warm, np.ones_like(warm), 1 - 0.22 * warm], 1), 0, 1.3)
    return d, np.minimum(m, 2.2)[:, None] * c


@njit(cache=True, fastmath=True)
def _spots(img, x, y, c, r):
    h, w = img.shape[:2]
    n = int(np.ceil(3 * r))
    for k in range(len(x)):
        i0, j0 = int(np.floor(x[k])), int(np.floor(y[k]))
        for j in range(max(0, j0 - n), min(h, j0 + n + 1)):
            for i in range(max(0, i0 - n), min(w, i0 + n + 1)):
                g = np.exp(-((i + 0.5 - x[k]) ** 2 + (j + 0.5 - y[k]) ** 2) / (2 * r * r))
                img[j, i, 0] += c[k, 0] * g
                img[j, i, 1] += c[k, 1] * g
                img[j, i, 2] += c[k, 2] * g


def far(cam: Camera, d, w, h):
    """Where in the picture directions ``d`` are seen; the third number is below zero behind the eye."""
    q = np.asarray(d, float) @ cam.basis().T
    s = (w / 2) / np.tan(np.radians(cam.fov) / 2)
    z = np.where(q[:, 2] > 1e-4, q[:, 2], np.nan)
    return w / 2 + s * q[:, 0] / z, h / 2 - s * q[:, 1] / z, q[:, 2]


def heavens(cam: Camera, w: int, h: int, sun=(1, 0, 0), bodies=(), stars: float = 1.0, base=(0.0010, 0.0013, 0.0022)) -> np.ndarray:
    img = np.empty((h, w, 3), np.float32)
    img[:] = base
    if stars > 0:
        d, c = _stars()
        x, y, z = far(cam, d, w, h)
        ok = (z > 0) & (x > -4) & (x < w + 4) & (y > -4) & (y < h + 4)
        _spots(img, x[ok], y[ok], c[ok] * stars * min(1.0, w / 1920 + 0.25), max(0.45, 0.72 * w / 1920))
    s = unit(sun)
    scale = (w / 2) / np.tan(np.radians(cam.fov) / 2)
    dead = np.zeros((1, 1), np.float32), np.zeros(1, np.int64), np.ones((1, 2), np.int64)
    for b in sorted(bodies, key=lambda q: -np.linalg.norm(np.asarray(q.at, float) - np.asarray(cam.eye, float))):
        c = np.asarray(b.at, float) - np.asarray(cam.eye, float)
        if b.kind == "earth":
            _ball(img, cam.basis(), scale, *c, float(b.radius), s, b.turn, float(b.bright), 1, *_earth(), *dead, np.zeros((1, 1, 2), np.int16), np.zeros((1, 1), np.int16), np.zeros(4), np.zeros((1, 1), np.int16))
        else:
            a1, b1, c1, a2, b2, c2, near, nearh, part, whole = _moon()
            _ball(img, cam.basis(), scale, *c, float(b.radius), s, b.turn, float(b.bright), 0, a1, b1, c1, a2, b2, c2, near, nearh, part, whole)
    return img


# ------------------------------------------------------------------------------------------------------------------ hot and thin things
@njit(cache=True, parallel=True, fastmath=True)
def _motes(img, x, y, r, c, a):
    """Soft round patches added to the picture (light, not paint)."""
    h, w = img.shape[:2]
    for j in prange(h):
        for k in range(len(x)):
            R = 2.6 * r[k]
            dy = j + 0.5 - y[k]
            if dy > R or dy < -R:
                continue
            i0, i1 = max(0, int(x[k] - R)), min(w - 1, int(x[k] + R) + 1)
            for i in range(i0, i1 + 1):
                dx = i + 0.5 - x[k]
                g = a[k] * np.exp(-(dx * dx + dy * dy) / (r[k] * r[k]))
                if g < 1e-5:
                    continue
                img[j, i, 0] += g * c[k, 0]
                img[j, i, 1] += g * c[k, 1]
                img[j, i, 2] += g * c[k, 2]


def motes(img, cam: Camera, p, radius, color, alpha, least: float = 0.55) -> None:
    """Specks and wisps that shine in the sunlight: ``p`` (n, 3) in metres, ``radius`` in metres, ``alpha`` their brightness."""
    h, w = img.shape[:2]
    p = np.asarray(p, float)
    q = (p - np.asarray(cam.eye, float)) @ cam.basis().T
    s = (w / 2) / np.tan(np.radians(cam.fov) / 2)
    ok = q[:, 2] > 0.4
    if not ok.any():
        return
    n = len(p)
    r = np.broadcast_to(np.asarray(radius, float), n)[ok] * s / q[ok, 2]
    a = np.broadcast_to(np.asarray(alpha, float), n)[ok]
    c = np.broadcast_to(np.asarray(color, float), (n, 3))[ok]
    small = max(least * w / 1920, 0.4)
    a = a * np.minimum(1.0, (r / small) ** 2)                               # too small to see: fainter, not smaller
    r = np.maximum(r, small)
    x, y = w / 2 + s * q[ok, 0] / q[ok, 2], h / 2 - s * q[ok, 1] / q[ok, 2]
    near = (x > -3 * r) & (x < w + 3 * r) & (y > -3 * r) & (y < h + 3 * r)
    _motes(img, x[near], y[near], r[near], c[near], a[near])


@lru_cache(maxsize=4)
def _wisps(n: int, seed: int):
    rng = np.random.default_rng(seed)
    return rng.standard_normal((n, 3)), rng.uniform(0, 1, n), rng.uniform(0.5, 1.5, n), rng.uniform(0, 1, n)


def gas(img, cam: Camera, t: float, at, way, speed: float = 9.0, wide: float = 0.55, life: float = 14.0, thick: float = 1.0, n: int = 900, seed: int = 3, color=(0.78, 0.88, 1.0), start: float = -1e9, back: float = 0.0) -> None:
    """Gas streaming from a hole at ``at`` in the direction ``way``: puffs born one after another that widen and thin, and specks of ice among them."""
    g, birth, pace, size = _wisps(n, seed)
    age = np.mod(t + birth * life, life)
    ok = (t - age) > start
    age = np.where(ok, age, 0.0)
    v = unit(way) + wide * g * np.array([1, 1, 1]) * 0.5
    p = np.asarray(at, float) + v * (speed * pace * age)[:, None] - back * unit(way) * age[:, None]
    r = 0.10 + 0.55 * speed * 0.16 * age ** 0.9 * (0.6 + 0.8 * size)
    a = thick * ok * 0.10 * np.clip(age / 0.15, 0, 1) * np.clip((life - age) / (0.4 * life), 0, 1) / (1 + 0.55 * age) ** 1.15
    motes(img, cam, p, r, color, a)
    ice = size > 0.45
    twinkle = 0.55 + 0.45 * np.sin(6.0 * pace * t + 40 * birth)
    motes(img, cam, (np.asarray(at, float) + v * (1.5 * speed * pace * age)[:, None])[ice], 0.018, (1.0, 0.98, 0.92), (thick * ok * 1.5 * twinkle * np.clip(age / 0.2, 0, 1) * np.clip((life - age) / 3, 0, 1))[ice], 0.75)

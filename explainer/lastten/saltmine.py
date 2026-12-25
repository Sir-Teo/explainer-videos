"""The inside of a salt mine for the films of *The Last Ten Minutes*: rooms and square pillars that go on into the dark, lamps, headlamps,
and muddy water on the floor.  Rays are traced against the pillars directly; solid things are drawn over them with a depth buffer.

    img = view(cam, w, h, t, lamps, rooms=(room, pillar, high), water=0.6, things=[mesh, ...], beams=[...])

Metres, z up, the floor at z = 0.  Pillars stand on a square lattice, the middle of one at the origin.  ``lamps``: (x, y, z, power, warm) with
``warm`` 0 (white) to 1 (tungsten).  ``beams``: (x, y, z, dx, dy, dz, half-angle in degrees, power)."""

from __future__ import annotations

import numpy as np
from numba import njit, prange

from .basin import lay
from .brush import _hash, _line, fbm, smooth, value_noise
from .render3d import Camera, Mesh, Sky, puff


@njit(cache=True, fastmath=True)
def _trace(ox, oy, oz, dx, dy, dz, pitch, half, high, far):
    """Nearest of floor, roof and pillars: (distance, which: 0 nothing, 1 floor, 2 roof, 3 a wall facing x, 4 one facing y)."""
    best, what = far, 0
    if dz < -1e-6 and -oz / dz < best:
        best, what = -oz / dz, 1
    elif dz > 1e-6 and (high - oz) / dz < best:
        best, what = (high - oz) / dz, 2
    ix, iy = np.floor(ox / pitch + 0.5), np.floor(oy / pitch + 0.5)
    ex, ey = dx if abs(dx) > 1e-9 else 1e-9, dy if abs(dy) > 1e-9 else 1e-9
    sx, sy = (1.0 if ex > 0 else -1.0), (1.0 if ey > 0 else -1.0)
    tx, ty = ((ix + 0.5 * sx) * pitch - ox) / ex, ((iy + 0.5 * sy) * pitch - oy) / ey
    enter = 0.0
    for _ in range(60):
        a, b = ((ix * pitch - sx * half) - ox) / ex, ((ix * pitch + sx * half) - ox) / ex
        c, d = ((iy * pitch - sy * half) - oy) / ey, ((iy * pitch + sy * half) - oy) / ey
        t0, t1 = max(a, c), min(b, d)
        if t0 < t1 and 1e-4 < t0 < best:
            return t0, (3 if a > c else 4)
        enter = min(tx, ty)
        if enter > best:
            break
        if tx < ty:
            ix, tx = ix + sx, tx + pitch / abs(ex)
        else:
            iy, ty = iy + sy, ty + pitch / abs(ey)
    return best, what


@njit(cache=True, fastmath=True)
def _salt(what, x, y, z, foot, seed, out):
    """Salt: pale grey, with the dark bands that stand nearly upright in a dome, the marks of the cutter low on a wall, and dirt on the floor."""
    octs = max(1.0, min(5.0, np.log2(max(1.01, 4.0 / max(foot, 0.01)))))
    warp = 3.4 * fbm(x / 17, (y + 0.35 * z) / 17, seed + 3, 3.0)
    band = np.sin(0.62 * (x + 0.45 * y) + 0.16 * z + 5.2 * warp) * 0.5 + 0.5
    fine = np.sin(2.9 * (x + 0.45 * y) + 0.6 * z + 13 * warp) * 0.5 + 0.5
    n = fbm(x / 1.9 + z, y / 1.9 - 0.7 * z, seed, octs)
    g = 0.74 - 0.28 * smooth(0.58, 0.95, band) - 0.09 * fine * smooth(0.3, 0.05, foot) + 0.26 * (n - 0.5)
    r, gg, b = g, g * 0.985, g * 0.955
    if what == 1:
        d = 0.55 + 0.45 * fbm(x / 6, y / 6, seed + 8, octs)
        r, gg, b = 0.56 * d, 0.54 * d, 0.51 * d
        track = 0.0
        for k in range(4):
            track = max(track, _line(value_noise(x / 30, 3.0 * k, 21) * 3 + y - 38.0 - 2.1 * (k % 2) - 5.5 * (k // 2), 0.32, foot))
        r, gg, b = r * (1 - 0.3 * track), gg * (1 - 0.3 * track), b * (1 - 0.3 * track)
    elif what >= 3:
        h = _line(np.mod(z + 0.25 * n, 3.1) - 1.55, 0.05, foot)                     # each cut's lower edge
        u = x if what == 4 else y
        v = _line(np.mod(u, 0.9) - 0.45, 0.03, foot) * smooth(0.25, 0.05, foot) * 0.5
        k = 1 - 0.25 * h - 0.3 * v
        dirt = 1 - 0.35 * smooth(2.4, 0.0, z)
        r, gg, b = r * k * dirt, gg * k * dirt, b * k * dirt
    out[0], out[1], out[2] = max(0.03, r), max(0.03, gg), max(0.03, b)


@njit(cache=True, fastmath=True)
def _light(x, y, z, nx, ny, nz, lamps, beams, pitch, half, high, base, out):
    out[0], out[1], out[2] = base * 0.9, base * 0.95, base * 1.1
    for q in range(lamps.shape[0]):
        lx, ly, lz = lamps[q, 0] - x, lamps[q, 1] - y, lamps[q, 2] - z
        d2 = lx * lx + ly * ly + lz * lz + 40.0
        d = np.sqrt(d2)
        c = (lx * nx + ly * ny + lz * nz) / d
        p = lamps[q, 3] / d2
        if p < 0.0008:
            continue
        c = max(0.0, 0.82 * c + 0.18)
        if c > 0:
            s, _ = _trace(x + 0.05 * nx, y + 0.05 * ny, min(high - 0.05, z + 0.05 * nz), lx / d, ly / d, lz / d, pitch, half, 1e9, d)
            if s >= d - 0.05:
                w = lamps[q, 4]
                out[0] += p * c
                out[1] += p * c * (0.98 - 0.20 * w)
                out[2] += p * c * (0.97 - 0.46 * w)
    for q in range(beams.shape[0]):
        lx, ly, lz = beams[q, 0] - x, beams[q, 1] - y, beams[q, 2] - z
        d2 = lx * lx + ly * ly + lz * lz + 1.0
        d = np.sqrt(d2)
        a = -(lx * beams[q, 3] + ly * beams[q, 4] + lz * beams[q, 5]) / d
        k = smooth(beams[q, 6], 1 - 0.35 * (1 - beams[q, 6]), a)
        c = max(0.0, 0.85 * (lx * nx + ly * ny + lz * nz) / d + 0.15)
        if k * c > 0:
            s, _ = _trace(x + 0.05 * nx, y + 0.05 * ny, z + 0.05 * nz, lx / d, ly / d, lz / d, pitch, half, 1e9, d)
            if s >= d - 0.05:
                p = beams[q, 7] / (d2 + 25) * k * c
                out[0] += p
                out[1] += p * 0.93
                out[2] += p * 0.78


@njit(cache=True, fastmath=True)
def _point(ox, oy, oz, dx, dy, dz, s, what, scale, lamps, beams, pitch, half, high, base, seed, c, li):
    x, y, z = ox + s * dx, oy + s * dy, oz + s * dz
    nx = ny = nz = 0.0
    if what == 1:
        nz = 1.0
    elif what == 2:
        nz = -1.0
    elif what == 3:
        nx = -1.0 if dx > 0 else 1.0
    else:
        ny = -1.0 if dy > 0 else 1.0
    face = abs(dx * nx + dy * ny + dz * nz)
    foot = s / scale / max(0.06, face) ** 0.7
    a, b, e = (x, y, 0.35)
    if what >= 3:
        a, b = (y if what == 3 else x), z
    octs = max(0.0, min(4.0, np.log2(max(1.0, 2.0 / max(foot, 0.02)))))
    if octs > 0:
        n0 = fbm(a / 1.5, b / 1.5, seed + 40, octs)
        ga, gb = (fbm((a + e) / 1.5, b / 1.5, seed + 40, octs) - n0) * 1.1, (fbm(a / 1.5, (b + e) / 1.5, seed + 40, octs) - n0) * 1.1
        if what <= 2:
            nx, ny = nx - ga, ny - gb
        elif what == 3:
            ny, nz = ny - ga, nz - gb
        else:
            nx, nz = nx - ga, nz - gb
        m = 1 / np.sqrt(nx * nx + ny * ny + nz * nz)
        nx, ny, nz = nx * m, ny * m, nz * m
    _salt(what, x, y, z, foot, seed, c)
    _light(x, y, z, nx, ny, nz, lamps, beams, pitch, half, high, base, li)
    for k in range(3):
        c[k] *= li[k]


@njit(parallel=True, fastmath=True)
def _mine(img, dep, eye, basis, scale, t, lamps, beams, pitch, half, high, water, fx, fy, base, see, air, seed):
    h, w = img.shape[0], img.shape[1]
    for j in prange(h):
        c, li, r = np.zeros(3), np.zeros(3), np.zeros(3)
        v = (h / 2 - j - 0.5) / scale
        for i in range(w):
            u = (i + 0.5 - w / 2) / scale
            dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
            dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
            dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            ln = np.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx / ln, dy / ln, dz / ln
            s, what = _trace(eye[0], eye[1], eye[2], dx, dy, dz, pitch, half, high, 900.0)
            wet = water > 0 and dz < 0 and (eye[2] - water) / -dz < s
            if wet:
                s = (eye[2] - water) / -dz
                x, y = eye[0] + s * dx, eye[1] + s * dy
                foot = s / scale / max(0.04, -dz) ** 0.6
                sx = sy = 0.0
                for k in range(3):                                                    # ridges that the current carries along
                    size = (3.2, 1.15, 0.42)[k]
                    keep = smooth(0.7, 0.2, foot / size)
                    if keep > 0:
                        a, b = (x - fx * t * (1.0 - 0.18 * k)) / size, (y - fy * t * (1.0 - 0.18 * k)) / size
                        n0 = fbm(a, b, seed + 60 + k, 2.0)
                        sx += (fbm(a + 0.25, b, seed + 60 + k, 2.0) - n0) * keep * 0.75
                        sy += (fbm(a, b + 0.25, seed + 60 + k, 2.0) - n0) * keep * 0.75
                m = 1 / np.sqrt(sx * sx + sy * sy + 1)
                nx, ny, nz = -sx * m, -sy * m, m
                dn = min(-0.02, dx * nx + dy * ny + dz * nz)
                rx, ry, rz = dx - 2 * dn * nx, dy - 2 * dn * ny, abs(dz - 2 * dn * nz) + 0.004
                fres = 0.03 + 0.97 * (1 + dn) ** 5
                _light(x, y, water, nx, ny, nz, lamps, beams, pitch, half, high, base, li)
                tone = 0.75 + 0.5 * fbm((x - fx * t) / 4, (y - fy * t) / 4, seed + 70, 3.0)
                foam = smooth(0.60, 0.78, fbm((x - fx * t) / 1.7, (y - fy * t) / 1.7, seed + 75, max(1.0, min(4.0, np.log2(max(1.01, 1.7 / max(foot, 0.02)))))))
                c[0], c[1], c[2] = 0.235 * tone + 0.26 * foam, 0.165 * tone + 0.27 * foam, 0.098 * tone + 0.26 * foam
                for k in range(3):
                    c[k] *= li[k]
                q, wh = _trace(x, y, water + 0.02, rx, ry, rz, pitch, half, high, 400.0)
                r[0] = r[1] = r[2] = 0.0
                if wh:
                    _point(x, y, water + 0.02, rx, ry, rz, q, wh, scale * 0.3, lamps, beams, pitch, half, high, base, seed, r, li)
                spec = 0.0
                for q_ in range(lamps.shape[0]):
                    lx, ly, lz = lamps[q_, 0] - x, lamps[q_, 1] - y, lamps[q_, 2] - water
                    d = np.sqrt(lx * lx + ly * ly + lz * lz)
                    a = (lx * rx + ly * ry + lz * rz) / d
                    if a > 0.96:
                        spec += smooth(0.975, 0.9998, a) ** 4 * min(0.9, lamps[q_, 3] / 400)
                for k in range(3):
                    c[k] = c[k] * (1 - fres) + r[k] * fres + spec * (1.0, 0.86, 0.62)[k]
            elif what == 0:
                c[0] = c[1] = c[2] = 0.0
            else:
                _point(eye[0], eye[1], eye[2], dx, dy, dz, s, what, scale, lamps, beams, pitch, half, high, base, seed, c, li)
            fade = np.exp(-s / see)
            dep[j, i] = ln / s
            for k in range(3):
                img[j, i, k] = c[k] * fade + air[k] * (1 - fade)


def _sky_from(at, lamps, beams, base) -> Sky:
    """The light on something small at ``at``: from where most of it comes, and how strong."""
    d = np.array([0.0, 0.0, 1e-6])
    p = 0.0
    for l in lamps:
        v = np.array(l[:3]) - at
        r2 = v @ v + 2.0
        d += v / np.sqrt(r2) * l[3] / r2
        p += l[3] / r2
    for b in beams:
        v = np.array(b[:3]) - at
        r = np.sqrt(v @ v) + 1e-6
        if -(v @ np.array(b[3:6])) / r > np.cos(np.radians(b[6])):
            d += v / r * b[7] / (r * r + 25)
            p += b[7] / (r * r + 25)
    p = min(p, 2.2)
    k = 0.10 * p + base
    n = d / np.linalg.norm(d)
    return Sky(sun=tuple(n if abs(n[2]) < 0.995 else (0.05, 0.05, 1)), zenith=(k * .5,) * 3, horizon=(k * .5, k * .45, k * .4), haze=(0, 0, 0), glow=(p * .3, p * .25, p * .18), light=(p, p * 0.86, p * 0.66), shade=(k, k * 0.95, k * 0.92), see=1e9)


def view(cam: Camera, w: int, h: int, t: float, lamps, rooms=(48.0, 40.0, 23.0), water: float = 0.0, flow=(1.2, 0.0), things=(), beams=(), base: float = 0.004, see: float = 260.0,
         air=(0.012, 0.011, 0.010), seed: int = 9, glow: float = 0.10) -> np.ndarray:
    """One frame.  ``rooms``: how wide a room is, how wide a pillar is, how high the roof."""
    room, pillar, high = rooms
    img, dep = np.empty((h, w, 3), np.float32), np.empty((h, w), np.float32)
    ls = np.array([(*q[:3], q[3], q[4] if len(q) > 4 else 0.5) for q in lamps if q[3] > 0], float).reshape(-1, 5)
    bs = []
    for b in beams:
        d = np.array(b[3:6], float)
        bs.append((*b[:3], *(d / np.linalg.norm(d)), b[6], b[7]))
    ba = np.array([(*b[:6], np.cos(np.radians(b[6])), b[7]) for b in bs], float).reshape(-1, 8)
    scale = (w / 2) / np.tan(np.radians(cam.fov) / 2)
    _mine(img, dep, np.asarray(cam.eye, float), cam.basis(), scale, float(t), ls, ba, room + pillar, pillar / 2, high, float(water), float(flow[0]), float(flow[1]), base, see, np.asarray(air, float), seed)
    for m in things:
        mid = 0.5 * (m.v.min(0) + m.v.max(0))
        lay(img, dep, cam, m, _sky_from(mid, ls, bs, base * 3))
    eye = np.asarray(cam.eye, float)
    for l in ls:                                                                       # the lamps themselves, and the dust round them
        v = l[:3] - eye
        d = np.linalg.norm(v)
        s, _ = _trace(*eye, *(v / d), room + pillar, pillar / 2, high, d + 1)
        if s >= d - 0.3:
            warm = np.array([1.0, 0.97 - 0.27 * l[4], 0.95 - 0.55 * l[4]])
            p = min(1.0, l[3] / 60)
            puff(img, cam, l[:3], 7.0 + 0.03 * d, warm * 1.6, glow * p)
            f = max(0.22, p)
            puff(img, cam, l[:3], f * (1.6 + 0.012 * d), warm * 2.4, 0.45 * max(0.5, p))
            puff(img, cam, l[:3], f * (0.35 + 0.004 * d), warm * 4.0, 1.0)
    return img

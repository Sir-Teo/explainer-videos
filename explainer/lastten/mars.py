"""Mars for the films of *The Last Ten Minutes*: its real hills and its colours, from any height, under a thin air full of dust.

    img = heavens(cam, w, h, sun, [], 0.6)
    mars(img, cam, over(lat, lon, km), sun)

The heights are those of the Mars Orbiter Laser Altimeter (MEGDR, 16 points to a degree; NASA / JPL / GSFC, from the Planetary Data System), the colours Solar
System Scope's map (after NASA's pictures; CC BY 4.0).  Both are fetched on first use, checked, and kept in ``.cache/lastten/heavens/mars.npz``.  Craters and
dunes finer than about three kilometres are invented, and so are the clouds.  ``heavens.py`` draws the stars, the Earth and the Moon."""

from __future__ import annotations

import io
from functools import lru_cache

import numpy as np
from numba import njit, prange

from .brush import smooth
from .heavens import Body, _bowls, _levels, _look, facing, fbm3, unit
from .heavens_data import HOME, _checked, _get

MARS = 3_389_500.0
HEIGHTS = ("https://pds-geosciences.wustl.edu/mgs/mgs-m-mola-5-megdr-l3-v1/mgsl_300x/meg016/megt90n000eb.img", "d18d9b9ab8c5516d02e157dd2cde0f1d0d160c21940e953ba22391269a545e7b")
COLOURS = ("https://www.solarsystemscope.com/textures/download/8k_mars.jpg", "4cc52149924abc6ae507d63032f994e1d42a55cb82c09e002d1a567ff66c23ee")


@lru_cache(maxsize=1)
def _maps():
    from PIL import Image
    p = HOME / "mars.npz"
    if not p.exists():
        HOME.mkdir(parents=True, exist_ok=True)
        h = np.frombuffer(_checked(_get(HEIGHTS[0]), HEIGHTS[1], "MOLA MEGDR 16"), ">i2").reshape(2880, 5760).astype(np.float32)
        c = np.asarray(Image.open(io.BytesIO(_checked(_get(COLOURS[0]), COLOURS[1], "the colours of Mars"))).convert("RGB").resize((5760, 2880), Image.LANCZOS))
        step = MARS * np.pi / 180 / 16
        lat = np.radians(90 - (np.arange(2880) + 0.5) / 16)
        east = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2 / (step * np.maximum(np.cos(lat), 0.05))[:, None]
        up = -np.gradient(h, axis=0) / step
        tmp = p.with_name("mars_part.npz")
        np.savez(tmp, slope=np.clip(np.stack([east, up], -1) * 10000, -32000, 32000).astype(np.int16), colour=c)
        tmp.replace(p)
    with np.load(p) as z:
        c, s = z["colour"], z["slope"]
    col = (c.astype(np.float32) / 255) ** 2.2
    grey = col.mean(-1, keepdims=True)
    warm = np.clip((grey - 0.03) / 0.14, 0, 1) * np.clip((col[..., :1] - col[..., 2:]) * 8, 0, 1) * np.clip((0.42 - grey) / 0.14, 0, 1)      # dust butterscotch, bare rock brown, ice white
    col = 1.45 * grey * ((1 - warm) * np.array([1.10, 0.98, 0.88], np.float32) + warm * np.array([1.46, 0.93, 0.58], np.float32)) + 0.10 * (col - grey)
    top = col.max(-1, keepdims=True)
    col = np.clip(col * np.minimum(1, (0.55 + 0.25 * np.tanh((top - 0.55) / 0.25)) / np.maximum(top, 0.55)), 0.004, 1).astype(np.float32)
    return (*_levels(col, 7), *_levels(s.astype(np.float32) / 10000, 7))


def body(way, km: float, lat: float = 0.0, lon: float = 0.0, big: float = 1.0) -> Body:
    """Mars in the direction ``way``, ``km`` from the eye at the origin to its middle, with a place in the middle of what is seen."""
    d = unit(way)
    return Body("mars", tuple(d * km * 1000), MARS * big, facing(lat, lon, -d))


def over(lat: float, lon: float, km: float) -> Body:
    """Mars under the origin (up is z, north y, east x), ``km`` down."""
    return Body("mars", (0, 0, -(MARS + km * 1000)), MARS, facing(lat, lon, (0, 0, 1), (0, 1, 0)))


@njit(cache=True, fastmath=True)
def _ground(px, py, pz, sx, sy, sz, vx, vy, vz, foot, col, cat, csz, slo, sat, ssz, out):
    la, lo = np.arcsin(min(1.0, max(-1.0, pz))), np.arctan2(py, px)
    u0, v0 = lo / (2 * np.pi) % 1.0, 0.5 - la / np.pi
    c, s = np.zeros(3), np.zeros(2)
    lev = np.log2(max(foot / 3700.0, 1e-3))
    _look(col, cat, csz, lev, (u0 + 0.5) % 1.0, v0, c)
    _look(slo, sat, ssz, lev, u0, v0, s)
    ex, ey = -py, px
    q = np.sqrt(ex * ex + ey * ey) + 1e-9
    ex, ey = ex / q, ey / q
    nx, ny, nz = -pz * ey, pz * ex, px * ey - py * ex
    white = smooth(0.42, 0.70, c[2])
    if foot < 2600:                                                       # finer than the maps
        e, amp = 0.35 * max(foot, 30.0) / 3389500.0, 0.42 * (1 - 0.85 * white) * smooth(0.36, 0.72, fbm3(px * 21, py * 21, pz * 21, 81, 4) - 0.10 * smooth(0.5, 0.8, pz))
        for o in range(6):
            wave = 15000.0 / 2.1 ** o
            w = 1 - smooth(wave / 9, wave / 4, foot)
            if w <= 0:
                break
            f = 3389500.0 / wave
            h0 = _bowls(px, py, pz, f, 400 + 10 * o)
            s[0] += amp * w * (_bowls(px + e * ex, py + e * ey, pz, f, 400 + 10 * o) - h0) / e
            s[1] += amp * w * (_bowls(px + e * nx, py + e * ny, pz + e * nz, f, 400 + 10 * o) - h0) / e
        f, oc = 3389500.0 / 26000.0, min(8.0, np.log2(26000.0 / max(foot, 30.0)))
        h0 = fbm3(px * f, py * f, pz * f, 61, oc)
        s[0] += 1500.0 / 3389500.0 * (fbm3((px + e * ex) * f, (py + e * ey) * f, pz * f, 61, oc) - h0) / e
        s[1] += 1500.0 / 3389500.0 * (fbm3((px + e * nx) * f, (py + e * ny) * f, (pz + e * nz) * f, 61, oc) - h0) / e
        k = 1 + 0.55 * (fbm3(px * 2.3 * f, py * 2.3 * f, pz * 2.3 * f, 67, oc) - 0.5) * smooth(2600.0, 900.0, foot)
        c[0], c[1], c[2] = c[0] * k, c[1] * k, c[2] * k
    steep = 1.8
    m0, m1, m2 = px - steep * (s[0] * ex + s[1] * nx), py - steep * (s[0] * ey + s[1] * ny), pz - steep * s[1] * nz
    q = 1 / np.sqrt(m0 * m0 + m1 * m1 + m2 * m2)
    day = px * sx + py * sy + pz * sz
    mu0 = max(0.0, (m0 * sx + m1 * sy + m2 * sz) * q) * smooth(-0.06, 0.10, day)
    mu = max(0.03, px * vx + py * vy + pz * vz)
    sky = 0.10 * smooth(-0.14, 0.30, day)                                 # light that the dust in the air throws down
    low = smooth(-0.05, 0.25, day)
    # thin cloud and frost haze over the north and along the edges of the day
    z = fbm3(5 * px + 2 * fbm3(3 * px, 3 * py, 3 * pz, 71, 4), 5 * py, 11 * pz, 73, min(8.0, 3 + max(0.0, np.log2(300000.0 / max(foot, 50.0)))))
    cloud = smooth(0.58, 0.90, z + 0.16 * smooth(0.55, 0.95, pz) + 0.05 * smooth(0.5, 0.1, day)) * 0.62
    air = 1 - np.exp(-0.085 / mu)
    lit = smooth(-0.10, 0.25, day)
    for m in range(3):
        L = mu0 * (1.0, 0.90 + 0.10 * low, 0.72 + 0.28 * low)[m] + sky * (1.0, 0.82, 0.62)[m]
        x = 1.95 * c[m] * L
        cl = 0.85 * (max(0.0, day) + 0.05 * lit) * (0.86, 0.90, 0.98)[m]
        x = x * (1 - cloud) + cloud * cl
        haze = (0.52, 0.36, 0.25)[m] * lit * (0.18 + 0.82 * max(0.0, day))
        out[m] = x * (1 - 0.8 * air) + haze * air


@njit(cache=True, parallel=True, fastmath=True)
def _ball(img, basis, scale, cx, cy, cz, R, sun, turn, bright, a1, b1, c1, a2, b2, c2, tall):
    h, w = img.shape[:2]
    sb = turn @ sun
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
            miss = np.sqrt(max(0.0, (cx - t * dx) ** 2 + (cy - t * dy) ** 2 + (cz - t * dz) ** 2))
            px = t * q / scale
            toward = dx * sun[0] + dy * sun[1] + dz * sun[2]                                              # looking at the Sun, the air beyond the edge glows
            if miss > R - px:
                x0, x1, x2 = t * dx - cx, t * dy - cy, t * dz - cz
                day = (x0 * sun[0] + x1 * sun[1] + x2 * sun[2]) / max(miss, 1.0)
                hi = max(0.0, miss - R)
                thick = max(px * 0.8, tall)
                g = min(1.0, tall / (0.8 * px) + 0.25) * smooth(-0.24, 0.16, day) * bright * (0.62 + 1.5 * max(0.0, toward) ** 6)
                g1, g2 = np.exp(-hi / thick), 0.055 * smooth(2e5, 7e5, t) * np.exp(-((hi - 4.6 * thick) / (0.9 * thick)) ** 2)   # the dust, and a thin blue layer of ice above it
                blue = smooth(0.15, -0.12, day)                                                           # near the edge of night the dust scatters blue
                edge = min(1.0, max(0.0, (miss - R) / px + 0.5))
                img[j, i, 0] += edge * g * (g1 * (0.62 - 0.30 * blue) + g2 * 0.42)
                img[j, i, 1] += edge * g * (g1 * (0.44 - 0.02 * blue) + g2 * 0.58)
                img[j, i, 2] += edge * g * (g1 * (0.33 + 0.27 * blue) + g2 * 0.80)
            if miss >= R + 0.5 * px:
                continue
            cover = min(1.0, (R - miss) / px + 0.5)
            half = np.sqrt(max(0.0, R * R - miss * miss))
            s = t - half
            if s <= 0:
                continue
            n0, n1, n2 = (s * dx - cx) / R, (s * dy - cy) / R, (s * dz - cz) / R
            p0, p1, p2 = turn[0, 0] * n0 + turn[0, 1] * n1 + turn[0, 2] * n2, turn[1, 0] * n0 + turn[1, 1] * n1 + turn[1, 2] * n2, turn[2, 0] * n0 + turn[2, 1] * n1 + turn[2, 2] * n2
            e0, e1, e2 = -(turn[0, 0] * dx + turn[0, 1] * dy + turn[0, 2] * dz), -(turn[1, 0] * dx + turn[1, 1] * dy + turn[1, 2] * dz), -(turn[2, 0] * dx + turn[2, 1] * dy + turn[2, 2] * dz)
            foot = s * q / scale / np.sqrt(max(0.06, half / R))
            _ground(p0, p1, p2, sb[0], sb[1], sb[2], e0, e1, e2, foot, a1, b1, c1, a2, b2, c2, out)
            for m in range(3):
                img[j, i, m] = img[j, i, m] * (1 - cover) + cover * out[m] * bright


def mars(img: np.ndarray, cam, b: Body, sun, tall: float = 13_000.0) -> None:
    """Lay the planet over the sky in ``img``; ``tall``: how fast the glow at its edge thins with height, in metres."""
    h, w = img.shape[:2]
    c = np.asarray(b.at, float) - np.asarray(cam.eye, float)
    scale = (w / 2) / np.tan(np.radians(cam.fov) / 2)
    _ball(img, cam.basis(), scale, *c, float(b.radius), unit(sun), b.turn, float(b.bright), *_maps(), float(tall))

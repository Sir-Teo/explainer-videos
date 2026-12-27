"""Where the film happens: over Mars, on the way there, on the launch pad, beside a dish, and in two rooms.  Metres.

Over Mars the camera is near the origin, up is z, and the ship flies towards +x with its engine in front.  ``GUESSED`` says what is made up."""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from numba import njit

from explainer.lastten import apollo as A
from explainer.lastten import orbiter as O
from explainer.lastten.brush import fbm, smooth
from explainer.lastten.heavens import _spots, _stars, far, unit
from explainer.lastten.render3d import Camera, Mesh, Shade, Sky, box, draw_mesh, make_backdrop, rotation

GUESSED = ("how the ship was turned, and where the Sun stood, in each picture", "everything after the signal stopped: nobody saw it", "the clouds of Mars, and its ground below about three kilometres",
           "the people in the rooms, the rooms, and what their screens showed", "the small gear of the spacecraft", "the weather over the launch pad, and which dish was listening")


def ease(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def aim(eye, look, fov=40.0, roll=0.0) -> Camera:
    return Camera(tuple(np.asarray(eye, float)), tuple(np.asarray(look, float)), fov, roll)


def shake(t: float, much: float = 1.0) -> np.ndarray:
    return much * np.array([np.sin(1.7 * t) + 0.5 * np.sin(3.9 * t + 1), np.sin(2.1 * t + 2) + 0.5 * np.sin(4.7 * t), np.sin(1.3 * t + 4) + 0.5 * np.sin(5.3 * t + 2)]) * 0.5


AHEAD = np.array([[0.0, 0, -1], [0, 1, 0], [1, 0, 0]])                # the ship's own axes to flight: the engine to +x, the wing to one side, the dish up


def light(sun, power: float = 1.0, red: float = 0.0) -> Sky:
    """Sunlight, and ``red``: how much of the planet's own light falls on the ship."""
    s = A.space(unit(sun), 1.35 * power, 0.0)
    return Sky(sun=s.sun, zenith=s.zenith, horizon=tuple(np.array(s.horizon) + red * np.array([0.10, 0.06, 0.035])), haze=s.haze, glow=s.glow, light=s.light, shade=tuple(1.6 * np.array(s.shade) + red * np.array([0.13, 0.075, 0.045])), see=s.see)


@lru_cache(maxsize=24)
def _still(which: str, turn: tuple, sun: tuple):
    m = {"orbiter": lambda: O.orbiter(0), "bus": lambda: O.bus()}[which]().moved(np.array(turn).reshape(3, 3))
    return m, Shade(m, np.array(sun), 1800)


def ship(img, cam, sun, turn=None, which: str = "orbiter", red: float = 0.0, power: float = 1.0) -> None:
    """The ship at the origin, holding still."""
    turn = np.eye(3) if turn is None else np.asarray(turn, float)
    m, s = _still(which, tuple(np.round(turn, 5).ravel()), tuple(np.round(unit(sun), 5)))
    draw_mesh(img, cam, m, light(sun, power, red), 2, fog=False, shade=s)


def loose(img, cam, mesh: Mesh, sun, red: float = 0.0, power: float = 1.0) -> None:
    draw_mesh(img, cam, mesh, light(sun, power, red), 2, fog=False, shade=Shade(mesh, unit(sun), 1000))


# ------------------------------------------------------------------------------------------------------------ Cape Canaveral
@njit(cache=True)
def _cape(x, y, d, foot, out):
    """Scrub, a road, the concrete of the pad, and the sea beyond."""
    q = max(0.0, min(5.0, np.log2(max(1.0, 90 / foot))))
    n = fbm(x / 260, y / 180, 3, min(4.0, q + 1))
    k = 0.75 + 0.5 * fbm(x / 14, y / 14, 9, q)
    out[0], out[1], out[2] = 0.115 * k, 0.13 * k, 0.065 * k
    sand = smooth(0.52, 0.60, n)
    out[0] += (0.34 - out[0]) * sand
    out[1] += (0.30 - out[1]) * sand
    out[2] += (0.22 - out[2]) * sand
    r = np.sqrt(x * x + y * y)
    road = max(smooth(68.0, 64.0, r), smooth(7.0, 6.0, abs(y - 0.25 * x)) if x < 0 else 0.0)
    c = 0.36 + 0.06 * fbm(x / 4, y / 4, 4, q)
    out[0] += (c - out[0]) * road
    out[1] += (0.98 * c - out[1]) * road
    out[2] += (0.93 * c - out[2]) * road
    sea = smooth(620.0, 660.0, x * 0.35 + y * 0.94 + 60 * fbm(x / 300, y / 300, 8, 3.0))
    s = 0.8 + 0.4 * fbm(x / 60, y / 18, 12, q)
    out[0] += (0.035 * s - out[0]) * sea
    out[1] += (0.13 * s - out[1]) * sea
    out[2] += (0.21 * s - out[2]) * sea


cape = make_backdrop(_cape)
NOON = Sky(sun=(-0.55, -0.62, 0.56), zenith=(0.17, 0.36, 0.72), horizon=(0.80, 0.90, 1.02), haze=(0.72, 0.81, 0.93), glow=(1.1, 1.05, 0.95), light=(1.30, 1.22, 1.08), shade=(0.46, 0.55, 0.70), see=24_000.0, high=0.75)


# ------------------------------------------------------------------------------------------------------------------ the desert
@njit(cache=True)
def _desert(x, y, d, foot, out):
    q = max(0.0, min(5.0, np.log2(max(1.0, 60 / foot))))
    k = 0.72 + 0.56 * fbm(x / 30, y / 30, 3, q)
    b = smooth(0.60, 0.68, fbm(x / 3.2, y / 3.2, 7, min(q, 3.0))) * smooth(500.0, 120.0, d)
    out[0], out[1], out[2] = 0.33 * k * (1 - 0.6 * b), 0.255 * k * (1 - 0.45 * b), 0.17 * k * (1 - 0.5 * b)


desert = make_backdrop(_desert)
NIGHT = Sky(sun=(0.3, -0.8, 0.45), zenith=(0.004, 0.006, 0.013), horizon=(0.020, 0.024, 0.040), haze=(0.016, 0.019, 0.032), glow=(0, 0, 0), light=(0.10, 0.12, 0.17), shade=(0.016, 0.020, 0.034), see=9_000.0)
LAMPS = Sky(sun=(0.25, -0.75, -0.35), zenith=(0.01, 0.012, 0.02), horizon=(0.03, 0.03, 0.04), haze=(0.016, 0.019, 0.032), glow=(0, 0, 0), light=(0.66, 0.58, 0.44), shade=(0.075, 0.085, 0.12), see=9_000.0)
DAWN = Sky(sun=(0.80, 0.50, 0.075), zenith=(0.06, 0.11, 0.25), horizon=(0.92, 0.50, 0.30), haze=(0.52, 0.36, 0.34), glow=(1.1, 0.60, 0.28), light=(0.95, 0.58, 0.34), shade=(0.16, 0.19, 0.28), see=20_000.0, high=0.5)


def stars_above(img, cam, much: float = 1.0) -> None:
    """Stars in a night sky over the ground."""
    h, w = img.shape[:2]
    d, c = _stars()
    x, y, z = far(cam, d, w, h)
    ok = (z > 0) & (d[:, 2] > 0.03) & (x > -4) & (x < w + 4) & (y > -4) & (y < h + 4)
    _spots(img, x[ok], y[ok], c[ok] * much * min(1.0, w / 1920 + 0.25) * np.clip(d[ok, 2:3] / 0.18, 0, 1), max(0.45, 0.72 * w / 1920))


@lru_cache(maxsize=2)
def hills(seed: int = 4) -> Mesh:
    """Low bare mountains round the desert floor."""
    from explainer.lastten.render3d import surface
    a = np.linspace(-np.pi, np.pi, 361)
    rng = np.random.default_rng(seed)
    up = sum(rng.uniform(0.3, 1) / (1 + 0.35 * k) * np.sin(k * a + rng.uniform(0, 6.28)) for k in range(3, 60, 2))
    up = 90 + 60 * np.clip(up - up.min(), 0, None) / np.ptp(up) * 3
    rows = []
    for r, q in ((4200, 0.0), (4500, 0.45), (4800, 0.8), (5100, 1.0)):
        j = 1 + 0.10 * np.sin(40 * a + r) * (0 < q < 1)
        rows.append(np.stack([r * np.cos(a), r * np.sin(a), up * q * j], -1))
    return surface(np.stack(rows), (0.30, 0.22, 0.16), 0.02)


# --------------------------------------------------------------------------------------------------------------------- the rooms
NIGHTROOM = Sky(sun=(-0.35, 0.15, 0.92), zenith=(0.05, 0.05, 0.055), horizon=(0.04, 0.045, 0.05), haze=(0, 0, 0), glow=(0, 0, 0), light=(0.46, 0.44, 0.39), shade=(0.32, 0.34, 0.39), see=1e12)
DAYROOM = Sky(sun=(-0.25, 0.55, 0.80), zenith=(0.12, 0.12, 0.115), horizon=(0.10, 0.10, 0.10), haze=(0, 0, 0), glow=(0.2, 0.2, 0.18), light=(0.85, 0.83, 0.76), shade=(0.85, 0.85, 0.82), see=1e12)


def people(t: float, rows: int = 3, across: int = 4, uneasy: float = 0.0, empty: float = 0.15, seed: int = 0) -> Mesh:
    k = []
    for r in range(rows):
        for q in range(across):
            s = 100 * seed + 10 * r + q
            rng = np.random.default_rng(s)
            if rng.random() < empty:
                continue
            up = rng.random() < 0.06 + 0.34 * uneasy
            turn = float(rng.uniform(-14, 14) + uneasy * rng.uniform(-60, 60)) + (4 + 9 * uneasy) * np.sin(0.45 * t * rng.uniform(0.6, 1.4) + s)
            m = O.person(s, round(float(rng.uniform(0.04, 0.22) + 0.10 * uneasy) * 20) / 20, 3.0 * round(turn / 3), bool(up))
            k.append(m.moved(rotation(float(rng.uniform(-6, 6) + 0.3 * uneasy * turn)), (2.6 * r - 0.06, (q - (across - 1) / 2) * 2.15 + rng.uniform(-0.15, 0.15), 0)))
    return Mesh.join(*k)


@lru_cache(maxsize=8)
def bigscreen(kind: str) -> Mesh:
    """What is thrown on the far wall: the planet and the way round it, or nothing but a flat line where a signal was."""
    h, w = 180, 320
    y, x = np.mgrid[0:h, 0:w].astype(float)
    p = np.zeros((h, w, 3)) + (0.02, 0.03, 0.055)
    p[(y % 30 < 1) | (x % 32 < 1)] = (0.05, 0.075, 0.10)
    if kind == "way":
        d = np.hypot(y - 118, x - 170)
        p[d < 52] = (0.80, 0.33, 0.13)
        p[(d < 52) & (x - 170 + 0.4 * (y - 118) > 18)] = (0.24, 0.09, 0.045)
        a = np.linspace(-2.2, 2.2, 1500)
        for q, c in ((60, (1.2, 1.2, 1.0)),):
            r = q * 2.35 / (1 + 1.35 * np.cos(a))
            i, j = (118 - r * np.cos(a)).astype(int), (170 + r * np.sin(a)).astype(int)
            ok = (i > 1) & (i < h - 2) & (j > 1) & (j < w - 2)
            for di in (0, 1):
                p[i[ok] + di, j[ok]] = c
    else:
        rng = np.random.default_rng(5)
        for q in range(w - 20):
            top = 34 if q < 150 else 0
            v = 128 - top + int(rng.normal(0, 3.0 if q < 150 else 1.6))
            p[max(0, v): v + 2, 10 + q] = (0.45, 1.5, 0.65) if q < 150 else (1.5, 0.42, 0.30)
    return O.picture(1.9, -1.9, 0.85, 2.95, p, 9.48)

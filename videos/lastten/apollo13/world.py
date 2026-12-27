"""Where the film happens: between the Earth and the Moon, on the launch pad, in Houston, and over the Pacific.  Metres.

In space the docked ships lie still along x (see explainer/lastten/apollo.py) and everything else goes round them.  ``GUESSED`` says what is made up."""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from numba import njit

from explainer.lastten import apollo as A
from explainer.lastten.brush import fbm, smooth
from explainer.lastten.heavens import EARTH, MOON, Body, facing, gas, heavens, motes, unit
from explainer.lastten.render3d import Camera, Mesh, Shade, Sky, box, draw_mesh, make_backdrop, puff, rotation

GUESSED = ("how the ships were turned, and where the Sun stood, in each picture", "the clouds on the Earth", "how the gas looked from outside: nobody was there",
           "the wall as it flew off: it was never seen", "the men in the control room, and what their screens showed", "the small craters of the Moon, below about half a kilometre", "the weather over the launch pad and the sea")


def ease(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def aim(eye, look, fov=40.0, roll=0.0) -> Camera:
    return Camera(tuple(np.asarray(eye, float)), tuple(np.asarray(look, float)), fov, roll)


def shake(t: float, much: float = 1.0) -> np.ndarray:
    return much * np.array([np.sin(1.7 * t) + 0.5 * np.sin(3.9 * t + 1), np.sin(2.1 * t + 2) + 0.5 * np.sin(4.7 * t), np.sin(1.3 * t + 4) + 0.5 * np.sin(5.3 * t + 2)]) * 0.5


def earth(way, km: float = 330_000.0, lat: float = -10.0, lon: float = -120.0, big: float = 1.0, bright: float = 1.0) -> Body:
    """The Earth in the direction ``way``; ``lat``, ``lon``: the place in the middle of it; ``big``: drawn that much larger than it was."""
    d = unit(way)
    return Body("earth", tuple(d * km * 1000), EARTH * big, facing(lat, lon, -d), bright)


def moon(way, km: float, lat: float = 0.0, lon: float = 0.0, big: float = 1.0, bright: float = 1.0) -> Body:
    d = unit(way)
    return Body("moon", tuple(d * km * 1000), MOON * big, facing(lat, lon, -d), bright)


@lru_cache(maxsize=16)
def _lit(which: str, sun: tuple) -> tuple:
    m = {"stack": lambda: A.stack(), "torn": lambda: A.stack(True), "drum": lambda: A.drum(True), "lander": lambda: A.lander(), "home": lambda: Mesh.join(A.capsule(), A.around(A.lander(), 60).moved(None, (A.NOSE, 0, 0))),
         "capsule": lambda: A.capsule()}[which]()
    return m, Shade(m, unit(sun), 2000)


def ship(img, cam, which: str, sun, blue: float = 0.0, light: float = 1.0) -> None:
    """The ship where it always is, with its shadow on itself worked out once."""
    m, s = _lit(which, tuple(np.round(unit(sun), 6)))
    draw_mesh(img, cam, m, A.space(unit(sun), light, blue), 2, fog=False, shade=s)


def loose(img, cam, mesh: Mesh, sun, blue: float = 0.0, light: float = 1.0, shadows: bool = True) -> None:
    """A thing that turns."""
    draw_mesh(img, cam, mesh, A.space(unit(sun), light, blue), 2, fog=False, shade=Shade(mesh, unit(sun), 1200) if shadows else None)


# ------------------------------------------------------------------------------------------------------------ low over the far side
SUN_AT = 73.0                                               # degrees east where the Sun stood overhead (the half Moon was a day and a half old)


def over_moon(lat: float, lon: float, km: float = 254.0):
    """The Moon under a camera at the origin (up is z, north is y, east is x) and the way to the Sun."""
    turn = facing(lat, lon, (0, 0, 1), (0, 1, 0))
    b = Body("moon", (0, 0, -(MOON + km * 1000)), MOON, turn)
    a = np.radians(SUN_AT)
    return b, turn.T @ np.array([np.cos(a), np.sin(a), 0.0])


# ----------------------------------------------------------------------------------------------------------------- Cape Kennedy
@njit(cache=True)
def _cape(x, y, d, foot, out):
    """Scrub, lagoons, the gravel road the rocket came on, and the concrete under it."""
    q = max(0.0, min(5.0, np.log2(max(1.0, 90 / foot))))
    n = fbm(x / 420, y / 260, 3, min(4.0, q + 1))
    k = 0.75 + 0.5 * fbm(x / 22, y / 22, 9, q)
    out[0], out[1], out[2] = 0.12 * k, 0.135 * k, 0.065 * k
    wet = smooth(0.50, 0.525, n) * smooth(260.0, 420.0, np.sqrt(x * x + y * y) + 60 * n)
    out[0] += (0.20 - out[0]) * wet
    out[1] += (0.25 - out[1]) * wet
    out[2] += (0.31 - out[2]) * wet
    road = max(smooth(33.0, 30.0, abs(y + 0.02 * x)) if x < 0 else 0.0, smooth(150.0, 146.0, max(abs(x) * 0.9, abs(y))))
    c = 0.30 + 0.05 * fbm(x / 5, y / 5, 4, q)
    out[0] += (c - out[0]) * road
    out[1] += (0.97 * c - out[1]) * road
    out[2] += (0.90 * c - out[2]) * road


cape = make_backdrop(_cape)
EVENING = Sky(sun=(-0.80, -0.55, 0.10), zenith=(0.045, 0.085, 0.20), horizon=(0.62, 0.36, 0.24), haze=(0.36, 0.27, 0.28), glow=(0.95, 0.52, 0.25), light=(0.62, 0.40, 0.26), shade=(0.16, 0.19, 0.28), see=14_000.0, high=0.55)
NOON = Sky(sun=(-0.35, -0.75, 0.62), zenith=(0.16, 0.36, 0.74), horizon=(0.80, 0.92, 1.05), haze=(0.72, 0.82, 0.95), glow=(1.1, 1.05, 0.95), light=(1.30, 1.22, 1.08), shade=(0.46, 0.55, 0.70), see=26_000.0, high=0.45)
LAMPS = Sky(sun=(-0.45, -0.85, -0.10), zenith=(0.03, 0.05, 0.10), horizon=(0.12, 0.10, 0.10), haze=(0.36, 0.27, 0.28), glow=(0.6, 0.6, 0.6), light=(1.45, 1.38, 1.22), shade=(0.16, 0.17, 0.21), see=14_000.0)


@lru_cache(maxsize=1)
def pad() -> Mesh:
    return Mesh.join(A.saturn(), A.tower()).moved(None, (0, 0, 24.5))


# ---------------------------------------------------------------------------------------------------------------------- Houston
INSIDE = Sky(sun=(-0.25, 0.10, 0.95), zenith=(0.09, 0.09, 0.085), horizon=(0.07, 0.075, 0.075), haze=(0, 0, 0), glow=(0.2, 0.2, 0.18), light=(0.62, 0.60, 0.54), shade=(0.48, 0.49, 0.47), see=1e12)


@lru_cache(maxsize=1)
def _land(w: int = 420, h: int = 210) -> np.ndarray:
    """Where there is land, as a small picture."""
    from explainer.lastten.heavens_data import maps
    e = maps()["earth"].astype(np.float32)
    e = e[: h * (e.shape[0] // h), : w * (e.shape[1] // w)].reshape(h, e.shape[0] // h, w, -1, 3).mean((1, 3))
    return np.clip((np.maximum(e[..., 0], e[..., 1] * 0.95) - 0.62 * e[..., 2] - 4) / 10, 0, 1)


def _figures(rng, h, w, rows, cols) -> np.ndarray:
    """Columns of figures too small to read."""
    m = np.zeros((h, w))
    for r in range(rows):
        y = int((r + 0.6) * h / (rows + 0.6))
        for c in range(cols):
            x = int((c + 0.25) * w / cols)
            n = int(rng.integers(3, 8))
            for q in range(n):
                if rng.random() < 0.85:
                    m[y: y + max(2, h // (3 * rows)), x + 4 * q: x + 4 * q + 3] = rng.uniform(0.6, 1)
    return m


@lru_cache(maxsize=2)
def screens(wrong: bool = False) -> Mesh:
    """What is on the front wall: the map, the way to the Moon, and columns of figures."""
    rng = np.random.default_rng(7)
    k = _land()
    k = np.roll(k, 30, 1)
    big = 0.10 + 0.0 * k[..., None] + np.array([0.02, 0.07, 0.13]) + k[..., None] * np.array([0.12, 0.24, 0.20])
    yy, xx = np.mgrid[0:210, 0:420]
    for q in range(2):
        line = np.abs(yy - 105 - 48 * np.sin((xx + 60 + 150 * q) / 420 * 2 * np.pi)) < 1.3
        big[line] = (0.95, 0.80, 0.25) if q == 0 else (0.8, 0.8, 0.8)
    big[::30] *= 0.75
    big[:, ::35] *= 0.75
    way = np.full((210, 200, 3), (0.03, 0.05, 0.07))
    yy, xx = np.mgrid[0:210, 0:200]
    way[np.hypot(yy - 105, xx - 24) < 13] = (0.25, 0.55, 0.95)
    way[np.hypot(yy - 105, xx - 172) < 6] = (0.85, 0.85, 0.8)
    from videos.lastten.apollo13 import compute as C
    _, p = C.path()
    for x, y in p[::2]:
        a, b = int(105 - y / 384400 * 148 * 2.0), int(24 + x / 384400 * 148)
        if 1 < a < 208 and 1 < b < 198:
            way[a - 1: a + 1, b - 1: b + 1] = (0.55, 0.62, 0.62)
    x, y = C.place(-21.3)
    a, b = int(105 - y / 384400 * 148 * 2.0), int(24 + x / 384400 * 148)
    way[a - 4: a + 4, b - 4: b + 4] = (1.6, 0.4, 0.3) if wrong else (1.3, 1.2, 0.5)
    fig = np.full((210, 200, 3), (0.03, 0.05, 0.06)) + _figures(rng, 210, 200, 13, 3)[..., None] * (np.array([0.5, 0.75, 0.8]))
    if wrong:
        fig[60:112] = np.where(fig[60:112] > 0.3, np.array([1.8, 0.35, 0.3]), fig[60:112])
    return Mesh.join(A.wallscreen(3.6, -3.6, -0.15, 3.05, big), A.wallscreen(7.7, 4.0, -0.15, 3.05, way), A.wallscreen(-4.0, -7.7, -0.15, 3.05, fig))


@lru_cache(maxsize=16)
def crew(seed: int, lean: float, look: float, up: bool) -> Mesh:
    return A.sitting(seed, lean, look, up)


def men(t: float, uneasy: float = 0.0) -> Mesh:
    """Who sits where; ``uneasy``: 0 a quiet evening, 1 everybody turned to somebody."""
    k = []
    for row in range(4):
        for q in range(9):
            y = (q - 4) * 1.55
            s = 100 * row + q
            rng = np.random.default_rng(s)
            if abs(y) > 6.8 or rng.random() < 0.18:
                continue
            up = rng.random() < 0.10 + 0.30 * uneasy
            turn = float(rng.uniform(-14, 14) + uneasy * rng.uniform(-55, 55))
            turn += (5 + 10 * uneasy) * np.sin(0.5 * t * rng.uniform(0.6, 1.4) + s)
            m = crew(s, round(float(rng.uniform(0.05, 0.25) + 0.12 * uneasy) * 20) / 20, 3.0 * round(turn / 3), bool(up))
            k.append(m.moved(rotation(float(rng.uniform(-8, 8) + 0.3 * uneasy * turn)), (3.4 * row - (0.42 if not up else 0.25), y + rng.uniform(-0.2, 0.2), -0.42 * row)))
    return Mesh.join(*k)


# --------------------------------------------------------------------------------------------------------------------- the Pacific
MORNING = Sky(sun=(0.22, 0.92, 0.34), zenith=(0.12, 0.30, 0.66), horizon=(0.92, 0.86, 0.80), haze=(0.78, 0.82, 0.90), glow=(1.15, 0.90, 0.62), light=(1.30, 1.12, 0.88), shade=(0.50, 0.60, 0.76), see=42_000.0, high=0.6, high_z=7000.0)


@njit(cache=True)
def _ocean(x, y, d, foot, out):
    q = max(0.0, min(5.0, np.log2(max(1.0, 60 / foot))))
    n = fbm(x / 90, y / 40, 5, q)
    far = 1 - np.exp(-d / 9000)
    out[0], out[1], out[2] = 0.022 + 0.03 * n + 0.10 * far, 0.095 + 0.05 * n + 0.17 * far, 0.20 + 0.06 * n + 0.24 * far


pacific = make_backdrop(_ocean)


def carrier() -> Mesh:
    """USS Iwo Jima from far away: a flat deck, an island, a mast."""
    g = (0.30, 0.33, 0.36)
    return Mesh.join(box((180, 25, 13), (0, 0, 6.5), g), box((186, 31, 3), (0, 0, 15), (0.22, 0.23, 0.24)), box((30, 7, 15), (5, -12, 24), g), box((12, 5, 8), (8, -12, 35), g), A.rod((6, -12, 38), (6, -12, 56), 0.7, g))


def helicopter(t: float, at, heading: float) -> Mesh:
    """A Sea King, white and grey, its blades a blur of eight."""
    w, g = (0.80, 0.80, 0.78), (0.32, 0.35, 0.38)
    hull = A.turned([(-9.5, 0.12), (-4.5, 0.55), (-2.5, 1.15), (3.6, 1.25), (5.4, 0.95), (6.1, 0.35), (6.2, 0.0)], w, 0.2, 20)
    k = [hull, box((5.0, 1.5, 0.9), (0.6, 0, 1.5), g), box((1.6, 0.16, 2.6), (-9.4, 0, 1.3), w), box((1.4, 1.9, 0.6), (4.8, 0, 0.55), (0.05, 0.06, 0.08), 0.6), box((2.2, 0.6, 0.6), (0.5, 1.9, -0.9), g), box((2.2, 0.6, 0.6), (0.5, -1.9, -0.9), g), box((0.5, 0.5, 0.8), (0.6, 0, 2.2), g)]
    for q in range(5):
        a = 21.0 * t + q * 2 * np.pi / 5
        k.append(A.rod((0.6, 0, 2.6), (0.6 + 9.4 * np.cos(a), 9.4 * np.sin(a), 2.75), 0.12, (0.10, 0.10, 0.11), 0.1, 4))
    for q in range(4):
        a = 40.0 * t + q * np.pi / 2
        k.append(A.rod((-9.5, 0.35, 2.4), (-9.5 + 1.6 * np.cos(a), 0.35, 2.4 + 1.6 * np.sin(a)), 0.06, (0.1, 0.1, 0.1), 0.1, 4))
    return Mesh.join(*k).moved(rotation(heading, -4), at)

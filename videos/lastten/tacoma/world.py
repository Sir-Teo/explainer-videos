"""The Narrows in November 1940, and on a fine day in July: water, shores, the bridge, cars, people and a cutter.

Metres; x runs along the bridge from Gig Harbor (west, below zero) to Tacoma (east), y is north, z up; mid-span is the origin.

The bridge's measures are the report's.  See GUESSED for the rest.  ``python -m videos.lastten.tacoma.world [names]`` writes test pictures."""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from explainer.lastten.brush import fbm
from explainer.lastten.bridge import Build, StormSea, firs, frame_at, motor_car, rods, span, still, van
from explainer.lastten.render3d import Camera, Mesh, Sky, box, draw_mesh, puff, rotation, surface
from explainer.lastten.sea import Sea, Water
from videos.lastten.tacoma import compute as C

GUESSED = ("the shape of the shores and every tree on them", "the colours of the bridge, the cars and the clothes", "how the towers' cross-pieces and the piers looked in detail", "how each piece of the roadway turned as it fell",
           "where the clouds were", "what the cutter looked like")

OLD = Build()
STATE = Build(deep=25 * 0.3048, truss=True)                                                  # the state's first plan, on the same spans to compare
NEW = Build(deep=33 * 0.3048, truss=True, wide=60 * 0.3048, road=48 * 0.3048, color=(0.20, 0.29, 0.245), struts=(0.22, 0.45, 0.975))

STORM = Sky(sun=(0.35, -0.80, 0.30), zenith=(0.30, 0.33, 0.37), horizon=(0.92, 0.95, 0.96), haze=(0.84, 0.88, 0.90), glow=(1.0, 0.97, 0.88), light=(0.70, 0.66, 0.58), shade=(1.50, 1.58, 1.68), see=5200)
JULY = Sky(sun=(0.42, -0.72, 0.62), zenith=(0.20, 0.40, 0.76), horizon=(0.86, 0.96, 1.05), haze=(0.76, 0.87, 0.98), glow=(1.2, 1.12, 1.0), light=(1.42, 1.32, 1.14), shade=(0.70, 0.80, 0.96), see=16000, high=0.5, high_z=5200)
DUSK = Sky(sun=(-0.93, -0.30, 0.085), zenith=(0.17, 0.25, 0.40), horizon=(0.92, 0.74, 0.56), haze=(0.60, 0.53, 0.50), glow=(1.05, 0.74, 0.46), light=(1.0, 0.68, 0.44), shade=(0.62, 0.66, 0.78), see=11000, high=0.6, high_z=5200)


def noise(x, y, seed=0, octaves=4.0):
    f = np.vectorize(lambda a, b: fbm(a, b, seed, octaves), otypes=[float])
    return f(*np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)))


def ease(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# ------------------------------------------------------------------------------------------------------------- the shores
def shore(sign: int, y):
    """How far from mid-span the water's edge is."""
    y = np.asarray(y, float)
    out = 640 + 150 * (noise(y / 900 + 40 * sign, 3.0, 5 + sign, 3.0) - 0.5) * ease(60, 500, np.abs(y))
    return out + ease(1500, 4200, np.abs(y)) * np.where(np.sign(y) == sign, 1500, -170)        # the channel opens to the north-east and the south-west


def ground(sign: int, x, y):
    """The height of the land at ``x`` metres from the water's edge."""
    n = noise(x / 420 + 7 * sign, np.asarray(y) / 420, 21 + sign, 4.0)
    n2 = noise(x / 70, np.asarray(y) / 60, 23 + sign, 4.0)
    bluff = 48 * ease(4, 125, x + 60 * (n2 - 0.5) * ease(0, 30, x)) + 50 * ease(150, 1500, x) * n + 26 * (n - 0.5) * ease(40, 220, x)
    return bluff + 5 * (n2 - 0.5) * ease(5, 60, x) - 1.5


@lru_cache(maxsize=1)
def land() -> Mesh:
    out = []
    for sign in (-1, 1):
        d = np.r_[-12, 0, 6, 14, 24, 36, 50, 66, 84, 104, 126, 150, 180, 220, 280, 360, 470, 620, 820, 1100, 1500, 2100]
        y = np.r_[np.linspace(-9000, -1500, 34), np.linspace(-1400, 1400, 113), np.linspace(1500, 9000, 34)]
        D, Y = np.meshgrid(d, y)
        s = shore(sign, y)[:, None]
        Z = np.where(D <= 0, -3 + 0.12 * (D + 12), ground(sign, D, Y))
        near = np.abs(Y) < 24                                                                  # the cut for the road
        cut = OLD.level(OLD.main / 2 + OLD.side) - 1.2
        Z = np.where(near & (D > 100), cut, Z)
        P = np.stack([sign * (s + D), Y, Z], -1)

        def paint(v):
            q = np.abs(v[:, 0])
            g = noise(v[:, 0] / 35, v[:, 1] / 35, 61, 3.0)[:, None]
            earth = np.array([0.20, 0.165, 0.115]) * (0.7 + 0.6 * g)
            grass = np.array([0.060, 0.072, 0.038]) * (0.7 + 0.6 * g)
            k = ease(3, 17, v[:, 2] + 22 * (g[:, 0] - 0.5))[:, None]
            beach = np.array([0.23, 0.215, 0.18])
            low = ease(4.5, 1.0, v[:, 2])[:, None]
            return (earth * (1 - k) + grass * k) * (1 - low) + beach * low
        out.append(surface(P, paint, 0.02, flip=sign > 0))
        rng = np.random.default_rng(80 + sign)
        many = 9000
        yy = np.where(rng.random(many) < 0.72, rng.normal(0, 750, many), rng.uniform(-5200, 5200, many))
        dd = 14 + 430 * rng.random(many) ** 1.9
        clear = (np.abs(yy) < 32) | ((np.abs(yy) < 62) & (dd > 70) & (dd < 210))
        yy, dd = yy[~clear], dd[~clear]
        z = ground(sign, dd, yy)
        steep = (z < 12) & (rng.random(len(z)) < 0.45)
        yy, dd, z = yy[~steep], dd[~steep], z[~steep]
        out.append(firs(np.stack([sign * (shore(sign, yy) + dd), yy], 1), z - 0.6, rng.uniform(13, 31, len(z)), 3 + sign))
    return Mesh.join(*out)


@lru_cache(maxsize=1)
def hills() -> Mesh:
    """What lies beyond the ends of the channel."""
    out = []
    for k, (r, high) in enumerate(((9500, 170), (13500, 330))):
        a = np.linspace(0, 2 * np.pi, 150)
        top = high * (0.35 + 0.9 * noise(8 * np.cos(a) + 20 * k, 8 * np.sin(a), 90 + k, 4.0))
        p = np.stack([np.stack([r * np.cos(a), r * np.sin(a), np.full_like(a, -5)], -1), np.stack([1.08 * r * np.cos(a), 1.08 * r * np.sin(a), top], -1)], 1)
        out.append(surface(p, (0.055, 0.075, 0.065), 0.01))
    return Mesh.join(*out)


@lru_cache(maxsize=2)
def ends(b: Build = OLD) -> Mesh:
    """The anchorages, the piers of the approach, the toll house at the Tacoma end."""
    e = OLD.main / 2 + OLD.side
    z = float(OLD.level(e))
    out = []
    for s in (-1, 1):
        out.append(box((34, 20, 26), (s * (e + 14), 0, z - 13.6), (0.42, 0.41, 0.385)))
        out.append(box((900, 11.5, 1.0), (s * (e + 480), 0, z - 0.62), (0.37, 0.365, 0.35)))
        for y in (-5.9, 5.9):
            out.append(box((30, 1.6, 4.4), (s * (e + 13), y, z + 1.7), (0.45, 0.44, 0.41)))
    x = e + 95
    out += [box((9, 5, 3.6), (x, 12.5, z + 1.7), (0.56, 0.54, 0.48)), box((10, 6, 0.4), (x, 12.5, z + 3.7), (0.25, 0.24, 0.23)), box((4, 24, 0.5), (x, 2, z + 5.4), (0.5, 0.49, 0.45))]
    out += [box((3.2, 1.6, 2.8), (x, y, z + 1.3), (0.54, 0.52, 0.46)) for y in (-3.4, 0, 3.4)]
    for q in range(8):
        for y in (-7.2, 7.2):
            xx = e + 50 + 45 * q
            out.append(rods([[xx, y, z - 1]], [[xx, y, z + 8]], 0.10, (0.16, 0.17, 0.16)))
    return Mesh.join(*out)


# --------------------------------------------------------------------------------------------------------------- on the bridge
def ride(b: Build, mesh: Mesh, x: float, y: float, motion, turn: float = 0.0, up: float = 0.0) -> Mesh:
    """Set something on the roadway, heading ``turn`` degrees from +x: it goes where the roadway goes."""
    lift, tilt = motion(np.array([x - 1.5, x, x + 1.5]))
    p = frame_at(b, np.array([x - 1.5, x, x + 1.5]), y, up, lift, tilt)
    a = (p[2] - p[0]) / np.linalg.norm(p[2] - p[0])
    n = np.array([0, -np.sin(tilt[1]), np.cos(tilt[1])])
    n -= a * (n @ a)
    n /= np.linalg.norm(n)
    R = np.stack([a, np.cross(n, a), n], 1)
    return mesh.moved(R @ rotation(turn), p[1])


@lru_cache(maxsize=None)
def folk(seed: int = 0, stride: float = 0.0, pose: str = "stand", who: str = "man") -> Mesh:
    from videos.lastten.molasses.world import folk as f
    return f(seed, who, stride, pose)


def walker(seed: int, t: float, pace: float = 1.7) -> Mesh:
    """Somebody on the move: ``pace`` steps a second."""
    k = np.round(np.sin(np.pi * pace * t) * 8) / 8
    return folk(seed, float(k) * (1.0 if pace < 2.2 else 1.45))


def crawler(seed: int, t: float) -> Mesh:
    """On hands and knees, heading +x."""
    from videos.lastten.vasa.world import tube, turned
    s = np.sin(np.pi * 1.1 * t)
    coat, legs, skin = np.array((0.23, 0.19, 0.14)), np.array((0.09, 0.095, 0.115)), np.array((0.40, 0.29, 0.22))
    k = [tube([(-0.52, 0, 0.56), (-0.30, 0, 0.66), (0.02, 0, 0.68), (0.30, 0, 0.62), (0.40, 0, 0.58)], (0.15, 0.17, 0.17, 0.18, 0.10), coat, 12), turned([(0, 0), (0.07, 0.03), (0.088, 0.12), (0.075, 0.20), (0, 0.235)], skin, 12).moved(rotation(0, -78), (0.42, 0, 0.60))]
    k.append(turned([(0.0, 0.0), (0.115, 0.03), (0.125, 0.05), (0.09, 0.055), (0.088, 0.13), (0.05, 0.16), (0, 0.165)], (0.10, 0.085, 0.07), 14).moved(rotation(0, 12), (0.52, 0, 0.66)))      # his hat
    for y, q in ((-1, s), (1, -s)):
        k.append(tube([(0.30, 0.17 * y, 0.60), (0.33 + 0.07 * q, 0.20 * y, 0.34), (0.38 + 0.13 * q, 0.19 * y, 0.08)], (0.065, 0.052, 0.045), coat * 0.92, 8))
        k.append(tube([(-0.50, 0.10 * y, 0.52), (-0.44 - 0.12 * q, 0.13 * y, 0.10), (-0.92 - 0.12 * q, 0.14 * y, 0.08)], (0.10, 0.075, 0.055), legs, 8))
        k.append(box((0.22, 0.09, 0.09), (-1.02 - 0.12 * q, 0.14 * y, 0.06), (0.03, 0.025, 0.02)))
        k.append(box((0.12, 0.07, 0.035), (0.42 + 0.13 * q, 0.19 * y, 0.025), skin))
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def cutter() -> Mesh:
    """A coast guard cutter of the size of the *Atalanta*, white, heading +x, afloat at z = 0."""
    x = np.linspace(-25, 25, 26)
    wide = 3.7 * np.clip(1 - np.clip((x - 4) / 21.0, 0, 1) ** 2.2, 0, 1) * (0.86 + 0.14 * ease(-25, -14, x)) + 0.03
    top = 2.0 + 1.3 * ease(0, 25, x) + 0.2 * ease(-10, -25, x)
    P = np.stack([np.stack([x - 0.6 * ease(16, 25, x), -wide * 0.72, np.full_like(x, -1.4)], -1), np.stack([x, -wide, 0.3 * top], -1), np.stack([x, -wide, top], -1)], 1)
    Q = P * [1, -1, 1]
    white, dark = (0.82, 0.82, 0.79), (0.10, 0.10, 0.10)
    out = [surface(P, white, 0.12), surface(Q, white, 0.12, flip=True), surface(np.stack([P[:, 2], Q[:, 2]], 1), (0.36, 0.30, 0.22), 0.02), box((0.1, 6, 3), (-24.9, 0, 0.5), white)]
    out += [box((17, 4.6, 2.3), (-2, 0, 3.3), white), box((6, 4.2, 2.3), (4.5, 0, 5.5), white), box((6.4, 4.8, 0.2), (4.4, 0, 6.75), (0.5, 0.5, 0.48)), box((0.1, 3.8, 0.8), (7.56, 0, 5.9), dark, 0.4), box((5.0, 0.1, 0.8), (4.6, 2.12, 5.9), dark, 0.4), box((5.0, 0.1, 0.8), (4.6, -2.12, 5.9), dark, 0.4)]
    out += [rods([[-3.5, 0, 4.2]], [[-4.1, 0, 8.8]], 1.0, (0.62, 0.50, 0.28), 0.05, 12), rods([[2.6, 0, 6.5], [-13, 0, 2.4]], [[2.3, 0, 16.5], [-13.4, 0, 11.5]], 0.11, (0.45, 0.36, 0.22), 0.05, 6), rods([[2.3, 0, 16.2]], [[23.5, 0, 3.6]], 0.03, dark), rods([[2.3, 0, 16.2]], [[-13.4, 0, 11.3]], 0.03, dark)]
    out += [rods([[14.5, 0, 2.8]], [[14.5, 0, 4.0]], 0.4, (0.5, 0.5, 0.48), 0.05, 10), rods([[14.2, 0, 4.1]], [[17.0, 0, 4.5]], 0.09, (0.4, 0.4, 0.4), 0.05, 6)]
    return Mesh.join(*out)


# ------------------------------------------------------------------------------------------------------------------ a picture
def view(cam: Camera, w: int, h: int, t: float, motion=still, b: Build = OLD, sky: Sky = STORM, extra=(), rough: float = 0.95, foam=(), sea_time: float | None = None, shores: bool = True, **kw) -> np.ndarray:
    """A frame: the sky, the sea, the shores, the bridge and what is on it."""
    storm = sky is STORM
    water = Water(time=t if sea_time is None else sea_time, wind=82, rough=rough, deep=(0.075, 0.125, 0.118) if storm else (0.018, 0.070, 0.075), foam=[*foam], seed=9)
    sea = StormSea(cam, w, h, sky, water, t) if storm else Sea(cam, w, h, sky, water)
    m = Mesh.join(*([land(), ends()] if shores else []), span(b, motion, cam, w, **kw), *extra)
    far = hills()
    sea.mirror(far)
    sea.mirror(m)
    img = sea.surface()
    sea.draw(img, far)
    sea.draw(img, m)
    return img


def shake(t: float, much: float = 1.0) -> np.ndarray:
    """A camera held in the hand, in a wind."""
    return much * np.array([np.sin(1.7 * t) + 0.6 * np.sin(3.1 * t + 1), np.sin(1.3 * t + 2) + 0.5 * np.sin(3.7 * t), 0.7 * np.sin(2.1 * t + 0.5) + 0.4 * np.sin(4.3 * t)])

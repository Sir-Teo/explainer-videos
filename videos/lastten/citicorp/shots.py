"""The film's moving pictures: each shot is a function of the time since it began (seconds) that returns a frame, linear colour.
``python -m videos.lastten.citicorp.shots [names]`` writes a contact sheet, ``renders/citicorp_shots.jpg``.

All of them are reconstructions (see ``world``): the tower's measures and the hurricane's track are from the record, the views are ours."""

from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from numba import njit, prange

from explainer.lastten import city as X
from explainer.lastten import sea
from explainer.lastten import street as K
from explainer.lastten.brush import fbm, smooth
from explainer.lastten.render3d import Camera, Mesh, Shade, Sky, box as lump, puff, rotation

from . import compute as C
from . import world as W

DRAWN_WITH = ("city", "street", "sea", "brush")


# ------------------------------------------------------------------------------------------------------------ helpers
def ease(a, b, t):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def _go(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def _round(r, deg, z, at=(0, 0)):
    a = math.radians(deg)
    return (at[0] + r * math.cos(a), at[1] + r * math.sin(a), z)


def _flick(t, k):
    """An arc is never still: struck, held, broken off."""
    on = math.sin(0.9 * t + 1.7 * k) + 0.6 * math.sin(2.3 * t + 2.9 * k) > -0.55
    return on * (0.72 + 0.28 * math.sin(61 * t + 5 * k) * math.sin(43 * t + 3 * k))


@lru_cache(maxsize=8)
def _places(n, seed, low=0, high=6):
    js = [j for j in W.joints() if W.BASE + low * W.TIER <= j[2] <= W.BASE + high * W.TIER]
    r = np.random.default_rng(seed)
    return [js[i] for i in r.choice(len(js), min(n, len(js)), replace=False)]


def _arcs(t, n=14, seed=1, low=0, high=6, much=1.0):
    """Welding behind the tower's windows: what the glass shows, and the points themselves."""
    arcs, points = [], []
    for k, (f, u, z) in enumerate(_places(n, seed, low, high)):
        v = _flick(t, k) * much
        if v <= 0:
            continue
        z = W.BASE + (math.floor((z - W.BASE) / W.STOREY) + 0.56) * W.STOREY
        arcs.append((f, u, z, 1.6 * v))
        x, y, _ = W._face(f, u, z, -0.7)
        points += [(x, y, z, 5.5 * v, 7.0 * v, 9.0 * v, 0.55), (x, y, z, 0.11 * v, 0.15 * v, 0.23 * v, 6.0)]
    return np.array(arcs).reshape(-1, 4), points


EXPOSE = {"night": 1.9, "storm": 1.35, "dusk": 1.0, "day": 1.0, "west": 1.0, "evening": 1.0, "clear": 1.0, "grey": 1.35}
NIGHT = {"night": 1.0, "storm": 0.9, "dusk": 0.6}


def _town(cam, w, h, t, kind="day", city=None, arcs=0, seed=1, people=0, lit=None, cars=1.0, low=0, high=6, extra=(), **look):
    c = city or W.city()
    n = NIGHT.get(kind, 0.0)
    boxes, lamps = W.traffic(t, eye=cam.eye, much=cars, near=900 if cam.eye[2] < 700 else 0) if cars else ([], [])
    boxes = boxes + (W.crowd(t, people) if people else []) + list(extra)
    if boxes:
        c = c.with_(boxes)
    a, points = _arcs(t, arcs, seed, low, high) if arcs else (np.zeros((0, 4)), [])
    base = dict(night=n, lit={"night": 0.26, "storm": 0.20, "dusk": 0.42}.get(kind, 0.0) if lit is None else lit, floors=W.awake(base={"dusk": 0.45}.get(kind, 0.06)))
    img, far = X.render(cam, w, h, W.sky(kind), c, X.Look(t=t, arcs=a, **(base | look)))
    if n:
        k = 1.0 if kind != "dusk" else 0.6
        X.lights(img, far, cam, [(*q[:3], k * q[3], k * q[4], k * q[5], q[6]) for q in lamps + W.lanterns(cam.eye)] + points)
    return img * EXPOSE.get(kind, 1.0)


def _steel(t, w, h, cam, skin, tiers=6, kind="dusk", **k):
    return _town(cam, w, h, t, kind, city=W.city(steel=True, tiers=tiers), skin=skin, **k)


# ------------------------------------------------------------------------------------------------------------------ 1 September 1978
def before_dawn(t, w, h):
    """The tower over midtown an hour before sunrise, and the work going on in it."""
    u = ease(-4, 26, t)
    cam = Camera(_round(610 - 90 * u, -128 + 13 * u, 330 - 40 * u), (0, 0, 160), 44)
    return _town(cam, w, h, t, "storm", arcs=18)


def close_night(t, w, h):
    """Beside the tower, high up: storeys of dark glass, and the arcs behind it."""
    u = ease(-3, 20, t)
    cam = Camera(_go((-92, -96, 118), (-82, -104, 165), u), _go((-8, -6, 140), (-6, -8, 172), u), 48)
    return _town(cam, w, h, t, "night", arcs=34, seed=4, low=2, high=5)


def under(t, w, h):
    """The plaza of a working day, looking up at what stands on it."""
    u = ease(-2, 18, t)
    cam = Camera(_go((-61, -47, 1.9), (-55, -36, 2.0), u), _go((-16, 0, 22), (-12, 2, 38), u), 80)
    return _town(cam, w, h, t, "west", people=60)


# ------------------------------------------------------------------------------------------------------------------ on stilts
@lru_cache(maxsize=1)
def _before():
    return X.City(np.concatenate([W.houses(False), np.array([[*q[:6], q[6], q[7], *q[8:12]] for q in W.lots()], float)]), W.tower(W.FOOT, "old", 0), (), list(W.AVENUES.values()), W.PITCH)


def old_corner(t, w, h):
    """Lexington Avenue and 54th Street before the bank: a stone church on the corner of a block of small houses."""
    u = ease(-2, 20, t)
    cam = Camera(_go((-79, 74, 21), (-84, 58, 14), u), _go((-28, 14, 12), (-26, 14, 13), u), 58)
    return _town(cam, w, h, t, "grey", city=_before(), people=26)


def _raised(z):
    """The tower as it stood when its steel had reached ``z``: the frame, and the skin some way behind it."""
    s = W.tower(W.FOOT + 0.6 if z < W.FOOT + 47 else z - 46 if z - 46 < W.TOP - 45 else W.TOP, "none", min(1.0, z / W.FOOT))
    tiers = int(np.clip(math.ceil((z - W.BASE) / W.TIER), 0, 6))
    b = [q for q in W.frame(tiers, 0.30, deep=1.4) if max(q[2], q[5]) <= z + 1] if tiers else []
    if W.FOOT + 0.6 < z - 46 < W.TOP - 45:
        s = s + [X.block(-W.HALF + 0.4, -W.HALF + 0.4, z - 47, W.HALF - 0.4, W.HALF - 0.4, z - 45.4, X.CONCRETE, (0.20, 0.195, 0.19))]
    return s, b


def rising(t, w, h):
    """The tower goes up: three years in a few seconds."""
    u = ease(0.3, 11.5, t)
    z = 2 + 325 * u
    cam = Camera(_round(345, -150 + 26 * ease(-2, 14, t), 235), (0, 0, 84 + 72 * u), 56)
    s, b = _raised(z)
    c = W.city().with_(solids=s, bars=b or np.zeros((0, 11)))
    return _town(cam, w, h, 3 * t, "day", city=c, skin=2.0 if b else 1.0)


def stilts(t, w, h):
    """Along Lexington Avenue, at the church's corner, up under the overhang."""
    u = ease(-1, 17, t)
    cam = Camera(_go((-75, 62, 3.0), (-70, 34, 2.2), u), _go((-20, 8, 16), (-13, 4, 37), u), 80)
    return _town(cam, w, h, t, "evening", people=60)


def bones(t, w, h):
    """The skin goes, and the braces show: six tiers of them."""
    cam = Camera(_round(400, -135 + 34 * ease(-2, 24, t), 170), (0, 0, 138), 47)
    return _steel(t, w, h, cam, max(0.0, 1 - ease(0.8, 3.2, t)) * 0.92 + 0.08)


def bones_near(t, w, h):
    """One tier, close."""
    cam = Camera(_round(118, -62 + 26 * ease(-2, 22, t), 150), (0, 0, 150), 52)
    return _steel(t, w, h, cam, 0.10)


# ------------------------------------------------------------------------------------------------------------------ the wind tunnel
@lru_cache(maxsize=1)
def _model():
    return W.model_city()


TURN = (2.0, 9.0)


def _smoke(t, a):
    """Threads of smoke in a steady wind along +x of the room, parted by the tower; ``a``: how far the turntable has turned (radians)."""
    out = []
    for z, n in ((150, 9), (205, 9), (95, 7)):
        for j in range(n):
            y0 = (j - (n - 1) / 2) * 15.0 + 3
            for k in range(300):
                x = -270 + 1.87 * k
                r = 33.0
                q = x * x + y0 * y0
                push = r * r * y0 / max(q, r * r * 0.9) if x < 0 else r * r * y0 / max(y0 * y0 + 0.12 * x * x, r * r * 0.9)
                wake = 0.0 if x < 0 else min(1.0, x / 60)
                y = y0 + push + wake * (9 * math.sin(0.085 * x - 5.2 * t + 0.7 * j) + 5 * math.sin(0.19 * x - 7.1 * t + 2 * j + z)) * math.exp(-abs(y0) / 60)
                zz = z + wake * 5 * math.sin(0.11 * x - 4.4 * t + j)
                v = 0.75 + 0.25 * math.sin(0.05 * x - 6 * t + 2.1 * j)
                c, s = math.cos(a), math.sin(a)
                g = 0.062 * v * min(1.0, k / 28) * min(1.0, (300 - k) / 70) * (1 - 0.35 * wake)
                out.append((c * x - s * y, s * x + c * y, zz, 0.80 * g, 0.92 * g, 1.1 * g, 2.0 + 2.6 * wake))
    return out


def _tunnel(t, w, h, deg, eye, look, fov):
    a = math.radians(deg)                                                                # the table turns; it is the room that is turned here
    r = lambda p: (math.cos(a) * p[0] - math.sin(a) * p[1], math.sin(a) * p[0] + math.cos(a) * p[1], p[2])
    s = W.sky("studio")
    s.sun = r(s.sun)
    cam = Camera(r(eye), r(look), fov)
    img, far = X.render(cam, w, h, s, _model(), X.Look(t=t, model=1.0, river=(1e7, 2e7)))
    X.lights(img, far, cam, _smoke(t, a))
    return img


def tunnel(t, w, h):
    """The model on its table: first the wind meets a flat side, then the table turns by half a right angle."""
    return _tunnel(t, w, h, 45 * ease(*TURN, t), _go((-330, -370, 290), (-280, -380, 275), ease(-2, 16, t)), (0, 0, 152), 58)


def tunnel_flat(t, w, h):
    return _tunnel(t, w, h, 0, _go((-60, -430, 300), (-30, -430, 300), ease(-2, 20, t)), (0, 0, 146), 56)


# ------------------------------------------------------------------------------------------------------------------ the island
def island(t, w, h):
    """Sebago Lake, Maine: a quarter of a mile of water, a house with a light on."""
    s = Sky(sun=(-0.80, 0.55, 0.09), zenith=(0.15, 0.20, 0.36), horizon=(0.95, 0.60, 0.40), haze=(0.40, 0.36, 0.40), glow=(1.2, 0.74, 0.40), light=(0.85, 0.50, 0.30), shade=(0.50, 0.53, 0.72), see=4200, high=0.7, high_z=5000)
    u = ease(-2, 22, t)
    cam = Camera(_go((-62, -262, 9), (-28, -205, 7.5), u), _go((10, 0, 9), (6, 0, 8), u), 42)
    x, y = 8 - 74 + 2.9 * t, -196 + 4.9 * t
    k = min(1.0, max(0.0, (-80 - y) / 30))
    boat = W.outboard().moved(rotation(59, 2.0 * k), (x, y, 0.02))
    wake = [(x - 3.2 * q * 0.52 * 1.4, y - 3.2 * q * 0.86 * 1.4, 0.8 + 0.42 * q, 0.75 * math.exp(-0.22 * q)) for q in range(1, 15)] if y < -76 else []
    if y > -76:
        boat = W.outboard().moved(rotation(59), (8 - 74 + 2.9 * 24.49, -76, 0.02))
    img = sea.scene(cam, w, h, s, sea.Water(time=t, wind=30, rough=0.30, deep=(0.016, 0.026, 0.034), foam=wake), [W.far_hills(), W.island(), boat])
    for q in (0.2, 3.0):
        puff(img, cam, (q, -26.2, 5.6), 5.5, (1.3, 0.75, 0.32), 0.33)
    return img


# ------------------------------------------------------------------------------------------------------------------ nights in August
def _room(shade=(0.20, 0.20, 0.26)):
    return Sky(sun=(0, -1, 0.3), zenith=(0.016, 0.020, 0.036), horizon=(0.085, 0.062, 0.055), haze=(0.05, 0.05, 0.06), glow=(0, 0, 0), light=(0, 0, 0), shade=shade, see=3000)


def office(t, w, h):
    """Half past nine at night on somebody's floor: a house of plywood round a joint, and a man welding in it."""
    u = ease(-2, 20, t)
    cam = Camera(_go((3.4, 9.6, 1.75), (1.7, 7.9, 1.65), u), _go((-1.2, 0.8, 1.25), (-0.9, 0.8, 1.35), u), 62)
    v = max(_flick(t, 3), 0.0) if t > 0.4 else 0
    p = W.seam((0.06 * t) % 1.0)
    welder = W.man("reach", (0.16, 0.13, 0.10), (0.10, 0.12, 0.20), "mask", 3).moved(rotation(-108), (p[0] + 0.10, p[1] + 0.80, 0))
    mate = W.man("stand", (0.30, 0.07, 0.05), (0.10, 0.12, 0.20), "hat", 5, 0.4).moved(rotation(205), (3.3, 3.5, 0))
    lamps = [(*(p + [0, 0.16, 0.05]), 0.62, 0.80, 1.15, 15.0 * v), (10, 5, 2.2, 1.0, 0.86, 0.62, 14.0), (-11, 5, 2.2, 1.0, 0.86, 0.62, 14.0), (0.6, 5.2, 2.0, 1.0, 0.8, 0.5, 4.0)]
    img = K.render(cam, w, h, _room((0.46, 0.46, 0.56)), [W.floor30(), W.plywood(), welder, mate], None, K.Look(t=t), lamps=lamps)
    if v:
        puff(img, cam, p, 0.55, (3.2, 3.9, 5.0), 0.95 * v)
        puff(img, cam, p, 2.2, (0.75, 0.95, 1.35), 0.30 * v)
    _sparks(img, cam, p, t, 34, v, 0.9)
    for k in range(5):                                                                     # smoke under the plywood ceiling
        q = (0.17 * t + k / 5) % 1
        puff(img, cam, (p[0] + 0.3 * math.sin(k + t * 0.4), p[1] + 0.35, p[2] + 1.4 * q), 0.25 + 0.5 * q, (0.30, 0.33, 0.40), 0.20 * (1 - q) * (0.4 + v))
    return img


def _sparks(img, cam, p, t, n, v, far):
    for k in range(n):
        r = np.random.default_rng(k)
        life = r.uniform(0.35, 0.8)
        q = (t / life + r.random()) % 1.0
        born = t - q * life
        if _flick(born, 3) <= 0 or not v and q < 0.1:
            continue
        s = q * life
        a = r.uniform(0, 6.283)
        d = np.array([math.cos(a), 0.9 + 0.5 * math.sin(a), r.uniform(0.2, 1.8)]) * r.uniform(0.4, 1.5) * far
        x = p + d * s - np.array([0, 0, 4.9 * s * s])
        puff(img, cam, x, (0.022 if far > 0.8 else 0.010), (4.0, 2.2 * (1 - 0.5 * q), 0.7 * (1 - q)), 1.0 - 0.6 * q)


JOINT_FROM = 1.2


def joint(t, w, h):
    """The bolted joint, bare; then two inches of steel are laid over it and welded down."""
    down = ease(3.6, 5.6, t)
    u = float(np.clip((t - 6.6) / 11.0, 0, 1))
    cam = Camera(_go((1.45, 2.35, 1.10), (0.55, 2.10, 1.00), ease(0, 16, t)), _go((0.0, 0.35, 0.02), (0.02, 0.36, 0.06), ease(0, 16, t)), 52)
    p = np.array([-0.86 + 1.72 * u, 0.41, 0.215])
    v = _flick(t + 0.7, 1) if 0 < u < 1 else 0.0
    if 0 < u < 1:
        v = 0.55 + 0.45 * v
    wall = lump((9, 0.1, 5), (0, -1.6, 0.4), (0.33, 0.235, 0.135), 0.0)
    ms = [W.joint(), wall]
    if down > 0:
        ms.append(W.NEWPLATE.moved(np.eye(3), (0.30 * (1 - down), 1.7 * (1 - down), 0.65 * (1 - down))))
    if u > 0:
        ms.append(W.bead(u))
    if 0 < u < 1:
        from videos.lastten.vasa.world import tube
        ms.append(tube([p + [0.01, 0.02, 0.02], p + [0.10, 0.18, 0.24]], (0.006, 0.006), (0.35, 0.33, 0.30), 6))
        ms.append(tube([p + [0.10, 0.18, 0.24], p + [0.17, 0.30, 0.38], p + [0.42, 0.75, 0.55]], (0.022, 0.025, 0.05), (0.10, 0.08, 0.06), 9))
    lamps = [(1.6, 1.8, 1.7, 1.0, 0.82, 0.58, 9.0), (-2.6, 1.6, 1.2, 0.55, 0.65, 0.9, 5.0), (*(p + [0, 0.10, 0.10]), 0.62, 0.80, 1.15, 2.2 * v)]
    img = K.render(cam, w, h, _room((0.42, 0.42, 0.50)), ms, None, K.Look(t=t), lamps=lamps)
    if v:
        puff(img, cam, p, 0.11, (4.5, 5.2, 6.0), 1.0)
        puff(img, cam, p, 0.60, (0.8, 1.05, 1.5), 0.34 * v)
        _sparks(img, cam, p, t, 26, v, 0.55)
    return img


def damper(t, w, h):
    """The block at the top of the tower, sliding on its film of oil against the sway."""
    a = 1.15 * ease(0, 3, t)
    s = math.sin(2 * math.pi * t / 6.7)
    cam = Camera(_go((11.2, 10.4, 5.4), (10.6, 9.0, 4.7), ease(-2, 18, t)), (-1.2, -1.2, 1.0), 62)
    men = [W.man("bend", (0.36, 0.38, 0.40), (0.12, 0.13, 0.16), "hair", 4).moved(rotation(80), (9.0, -6.3, 0)), W.man("point", (0.50, 0.46, 0.38), (0.10, 0.10, 0.11), "hair", 7).moved(rotation(178), (7.5, 2.4, 0))]
    lamps = [(-5, -7, 7.2, 1.0, 0.95, 0.82, 26), (6, -6, 7.2, 1.0, 0.95, 0.82, 26), (4, 6, 7.2, 1.0, 0.95, 0.82, 20)]
    return K.render(cam, w, h, _room((0.62, 0.64, 0.68)), [W.damper_room(), W.damper(a * s, 0.25 * a * math.sin(2 * math.pi * t / 6.7 + 1)), *men], None, K.Look(t=t), lamps=lamps)


def flicker(t, w, h):
    """The whole tower at night from over the roofs, storey after storey of it alight."""
    u = ease(-3, 22, t)
    cam = Camera(_round(430, 40 - 18 * u, 150 + 50 * u), (0, 0, 150), 50)
    return _town(cam, w, h, t, "night", arcs=46, seed=9)


def from_plane(t, w, h):
    """Coming in to LaGuardia on a Sunday night, over Queens: the skyline, and one tower burning."""
    u = t / 24
    eye = np.array(_go((3300, -1500, 560), (3080, 420, 430), u))
    b = 0.8 * math.sin(0.5 * t)
    cam = Camera(tuple(eye), (0, 60 + 120 * u, 185 + 6 * math.sin(0.4 * t)), 25, roll=2.0 + b * 0.4)
    img = _town(cam, w, h, t, "night", arcs=70, seed=9, cars=0.5)
    for f, uu, z in _places(40, 9):
        x, y, _ = W._face(f, uu, z, -0.7)
        if x > 20 or y < -20:
            puff(img, cam, (x, y, z), 24, (0.9, 1.2, 1.9), 0.30 * _flick(t, uu))
    puff(img, cam, (10, 0, 150), 230, (0.26, 0.36, 0.60), 0.42)
    return _window(img, t)


def _window(img, t):
    """The cabin's window round the picture."""
    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    x, y = (xx - 0.5 * w) / (0.43 * w), (yy - (0.50 + 0.004 * math.sin(1.3 * t)) * h) / (0.53 * h)
    d = (np.abs(x) ** 3.4 + np.abs(y) ** 3.4) ** (1 / 3.4)
    k = np.clip((d - 1.0) * 90, 0, 1)[..., None]
    rim = 0.055 + 0.10 * np.exp(-((d - 1.10) / 0.035) ** 2) * np.clip(-y + 0.3, 0, 1) + 0.05 * np.clip((d - 1.0) / 0.10, 0, 1)
    rim = rim[..., None] * np.array([0.92, 0.90, 1.0], np.float32)
    glare = (0.018 * np.exp(-((x + 0.55) ** 2 * 9 + (y - 0.35) ** 2 * 3)))[..., None] * np.array([1.0, 0.8, 0.6], np.float32)
    return ((img + glare) * (1 - k) + rim * k).astype(np.float32)


def above(t, w, h):
    """Straight down on the neighbourhood by day."""
    cam = Camera((0.0, -14 + 1.5 * ease(-2, 20, t), 1500 - 60 * ease(-2, 20, t)), (0.0, 0.0, 0.0), 34)
    return _town(cam, w, h, t, "day", people=0) * 0.8


# ------------------------------------------------------------------------------------------------------------------ the storm
MAP = (36.5, -74.0, 15.5)                                                                # the middle of the map and the degrees of latitude it shows


def on_map(la, lo, W_=14.222, H_=8.0):
    """A place on the map, in the drawing's units."""
    k = H_ / MAP[2]
    return np.array([(lo - MAP[1]) * math.cos(math.radians(MAP[0])) * k, (la - MAP[0]) * k, 0.0])


@lru_cache(maxsize=2)
def _land(w, h):
    from PIL import Image, ImageDraw
    d = json.loads(Path("explainer/industry/data/world_land.json").read_text())
    k = h / MAP[2]
    im = Image.new("L", (2 * w, 2 * h), 0)
    dr = ImageDraw.Draw(im)
    for p in d["polygons"]:
        for ring in (p if isinstance(p[0][0], (list, tuple)) else [p]):
            q = [((x - MAP[1]) * math.cos(math.radians(MAP[0])) * k * 2 + w, h - (y - MAP[0]) * k * 2) for x, y in ring]
            if max(a for a, _ in q) > 0 and min(a for a, _ in q) < 2 * w and max(b for _, b in q) > 0 and min(b for _, b in q) < 2 * h:
                dr.polygon(q, fill=255)
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255


@njit(parallel=True, cache=True, fastmath=True)
def _weather(land, la0, lo0, span, sla, slo, kn, t, out):
    h, w = land.shape
    c = np.cos(np.radians(la0))
    for j in prange(h):
        la = la0 + (0.5 - (j + 0.5) / h) * span
        for i in range(w):
            lo = lo0 + ((i + 0.5) - w / 2) / h * span / c
            L = land[j, i]
            n = fbm(lo * 3, la * 3, 4, 4.0)
            o0, o1, o2 = 0.020 + 0.012 * n, 0.050 + 0.024 * n, 0.090 + 0.034 * n
            e0, e1, e2 = 0.105 + 0.09 * n, 0.115 + 0.08 * n, 0.085 + 0.05 * n
            r0, r1, r2 = o0 + (e0 - o0) * L, o1 + (e1 - o1) * L, o2 + (e2 - o2) * L
            shore = min(1.0, 4 * L * (1 - L))
            r0, r1, r2 = r0 + 0.05 * shore, r1 + 0.07 * shore, r2 + 0.08 * shore
            x, y = (lo - slo) * c, la - sla
            r = np.sqrt(x * x + y * y) + 1e-6
            a = np.arctan2(y, x)
            size = 2.6 + 1.5 * kn / 110
            b = a - 0.16 * t + 1.25 * np.log(r + 0.25)                                        # it turns against the clock, its bands trailing outwards
            band = 0.5 + 0.5 * np.cos(2 * b)
            u, v = r * np.cos(b), r * np.sin(b)
            f = fbm(1.5 * u + 9, 1.5 * v, 11, 6.0) * 0.55 + fbm(4.5 * u, 4.5 * v + 5, 12, 5.0) * 0.45
            k = smooth(size, 0.15 * size, r * (0.70 + 0.6 * f)) * (0.40 + 0.60 * band ** 0.8) + 0.9 * smooth(0.34 * size, 0.12 * size, r)
            k = smooth(0.26, 0.86, k * (0.45 + 1.10 * f))
            eye = smooth(0.22, 0.09, r) * smooth(75.0, 100.0, kn)
            k *= 1 - 0.92 * eye
            g = fbm(lo * 0.55 + 0.02 * t, la * 0.8 - 0.01 * t, 21, 5.0)
            far = 0.35 * smooth(0.52, 0.74, g) * smooth(1.8, 4.2, r)
            k = max(k, far)
            sh = 0.44 + 0.95 * f + 0.10 * (y - x) / (r + 0.3)
            out[j, i, 0] = r0 * (1 - k) + k * 0.86 * sh
            out[j, i, 1] = r1 * (1 - k) + k * 0.90 * sh
            out[j, i, 2] = r2 * (1 - k) + k * 0.98 * sh


def _chart(day, t, w, h):
    la, lo, kn = C.at(day)
    out = np.zeros((h, w, 3), np.float32)
    _weather(_land(w, h), MAP[0], MAP[1], MAP[2], la, lo, float(kn), t, out)
    return out


def day_of(t):
    """The date the map stands at in ``ella``: it waits at Friday's dawn, then runs on to Tuesday."""
    return 1.42 + 0.06 * min(t, 6) / 6


ELLA_FROM, ELLA_TO, ELLA_DAYS = 5.0, 17.0, (1.45, 4.55)


def day_run(t):
    return ELLA_DAYS[0] + (ELLA_DAYS[1] - ELLA_DAYS[0]) * float(np.clip((t - ELLA_FROM) / (ELLA_TO - ELLA_FROM), 0, 1))


def coming(t, w, h):
    """The hurricane off the Carolinas on the first of September."""
    return _chart(1.05 + 0.030 * t, t, w, h)


def ella(t, w, h):
    """Where it went."""
    return _chart(day_run(t), t, w, h)


# ------------------------------------------------------------------------------------------------------------------ after
def saturday(t, w, h):
    """The morning after, washed clean."""
    u = ease(-3, 24, t)
    cam = Camera(_round(560 - 60 * u, -112 - 16 * u, 290 - 30 * u), (0, 0, 165), 46)
    return _town(cam, w, h, t, "clear")


def today(t, w, h):
    """The tower at the end of the day, from further and further off."""
    u = ease(-1, 30, t)
    cam = Camera(_round(420 + 620 * u, -150 + 24 * u, 210 + 190 * u), (0, 0, 150 - 20 * u), 46)
    return _town(cam, w, h, t, "dusk")


ALL = {"before_dawn": 5, "coming": 6, "under": 6, "close_night": 5, "old_corner": 6, "rising": 6, "stilts": 9, "bones": 8, "bones_near": 6, "tunnel": 1, "tunnel_flat": 5, "island": 9, "office": 6, "joint": 11, "damper": 5,
       "flicker": 6, "from_plane": 10, "above": 5, "ella": 13, "saturday": 8, "today": 10}

if __name__ == "__main__":
    import sys
    import time

    from PIL import Image

    from explainer.lastten.render3d import develop
    names = sys.argv[1:] or list(ALL)
    rows = []
    for n in names:
        n, _, at = n.partition(":")
        t0 = time.time()
        f = globals()[n](float(at or ALL[n]), 960, 540)
        rows.append(develop(f, vignette=0.16, bloom=0.5)[..., :3])
        print(n, round(time.time() - t0, 1), flush=True)
    if len(rows) % 2:
        rows.append(np.zeros_like(rows[0]))
    Image.fromarray(np.concatenate([np.concatenate(rows[i:i + 2], 1) for i in range(0, len(rows), 2)])).save("renders/citicorp_shots.jpg", quality=90)

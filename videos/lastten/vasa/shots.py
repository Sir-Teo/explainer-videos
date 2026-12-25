"""The film's moving pictures: each shot is a function of the time since it began (seconds) that returns a frame, linear colour,
``h`` by ``w`` by 3.  ``kit.StoryScene.film`` plays one behind whatever a scene draws.  Contact sheet: ``python -m
videos.lastten.vasa.shots [names]`` writes ``renders/vasa_shots.jpg``.

The harbour's axes are ``world``'s (x east, y north).  The ship sails east with the cliffs to the south of her, on her starboard side; the
wind comes over them from the south-south-west and pushes her over to port, to the north.  The camera is always level: only she leans.

Her positions, the timing of the gusts and everything the camera sees are a reconstruction from the witnesses' words; the angles are
``compute``'s."""

from __future__ import annotations

import math
from functools import lru_cache

import numpy as np

from explainer.lastten import ship as V
from explainer.lastten.render3d import PAINT, Camera, Mesh, Shade, Sky, box, puff, rotation
from explainer.lastten.sea import Water, scene

from . import world as W

DRAWN_WITH = ("sea", "ship", "brush", "paint_ship", "paint_town")       # the frames kept in .cache are redrawn when one of these changes

FOUR = ("fore topsail", "main topsail", "mizzen", "fore course")
WIND = 67.5                         # the way the wind blows to, degrees from east: from the south-south-west
HOUR = 16.3


# ------------------------------------------------------------------------------------------------------------ helpers
def ease(a, b, t):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def keys(t, *marks):
    """A smooth curve through (time, value) marks, at rest at each of them and flat outside."""
    if t <= marks[0][0]:
        return float(marks[0][1])
    for (a, x), (b, y) in zip(marks, marks[1:]):
        if t <= b:
            return x + (y - x) * ease(a, b, t)
    return float(marks[-1][1])


def _go(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


@lru_cache(maxsize=24)
def _hull(sails=FOUR, ports="open", guns=True, state="new", ropes=1.0, belly=1.0) -> Mesh:
    return V.vasa(sails, belly, ports, guns, state, 28.0, ropes)


def _filled(belly, ropes=1.0) -> Mesh:
    """The ship with her four sails between slack (0) and full (1): the two meshes have the same points."""
    a, b = _hull(FOUR, belly=0.35, ropes=ropes), _hull(FOUR, belly=1.0, ropes=ropes)
    k = min(1.0, max(0.0, belly))
    return Mesh(a.v + (b.v - a.v) * k, b.f, a.n + (b.n - a.n) * k, b.c, b.s, b.o, b.m)


def _wet(m: Mesh, k: float) -> Mesh:
    """Her sails when they have been in the water: grey, and no longer bright against the sky."""
    cloth = m.m == PAINT["canvas sail"]
    c = m.c.copy()
    c[cloth] *= 1 + (np.array([0.42, 0.44, 0.46]) - 1) * k
    return Mesh(m.v, m.f, m.n, c, m.s, m.o, m.m)


def _blow(heading):
    a = math.radians(WIND - heading)
    return math.cos(a), math.sin(a)


def _ship(cam, sky, t, at, heel=0.0, trim=0.0, sink=0.0, mesh=None, flags=0.5, crew=0, rock=0.35) -> list:
    """The ship, her flags and her people as (mesh, shade) pairs.  ``at``: (x, y, heading)."""
    x, y, h = at
    heel = heel + rock * math.sin(0.9 * t + 1.0)
    put = dict(heel=heel, trim=trim, heading=h, at=(x, y), sink=sink, eye=cam.eye, sun=sky.sun)
    body = mesh if mesh is not None else _hull()
    if flags:
        body = Mesh.join(body, V.flags(t, _blow(h), flags))
    if crew:
        body = Mesh.join(body, V.crew(crew, 1))
    m = V.launch(body, **put)
    shade = Shade(m, sky.sun, 2000)
    _ropes_seen(m, _rope_rings(mesh if mesh is not None else _hull()), cam)
    return [(m, shade)]


_RINGS: dict = {}


def _rope_rings(m: Mesh) -> list:
    """The ship's ropes are thin prisms: the rows of three or four points that stand round each end of one, as two arrays of indices."""
    key = len(m.v)
    if key not in _RINGS:
        _RINGS[key] = []
        for n in (4, 3):
            k = np.flatnonzero((m.m == 0) & (m.s < 0.0301))
            k = k[k + n <= len(m.v)][:, None] + np.arange(n)
            out = m.v[k] - m.v[k].mean(1, keepdims=True)
            r = np.linalg.norm(out, axis=2)
            ok = ((r > 1e-4) & (r < 0.15) & (np.einsum("ijk,ijk->ij", out, m.n[k]) > 0.999 * r)).all(1)      # their normals point straight out from the middle
            _RINGS[key].append(k[ok])
    return _RINGS[key]


def _ropes_seen(m: Mesh, rings: list, cam, least: float = 0.55) -> None:
    """Make every rope at least about a pixel thick (``least``: half of that, in pixels of the film), or it breaks up and crawls as things move."""
    for k in rings:
        p = m.v[k]
        c = p.mean(1, keepdims=True)
        r = np.linalg.norm(p - c, axis=2, keepdims=True)
        far = np.linalg.norm(c - np.asarray(cam.eye, float), axis=2, keepdims=True)
        want = least * far * math.tan(math.radians(cam.fov) / 2) / 960
        m.v[k] = c + (p - c) * np.maximum(1.0, want / np.maximum(r, 1e-6))


def _view(cam, w, h, t, sky, extra=(), rough=0.42, gusts=(), foam=(), people=True, ships=True, near=None, far=True) -> np.ndarray:
    water = Water(t, wind=WIND, rough=rough, gusts=list(gusts), foam=list(foam))
    return scene(cam, w, h, sky, water, W.ordered(cam, t if people else None, extra, near=near, far=far, ships=ships, sky_=sky))


def _wake(at, speed=1.0, long=5) -> list:
    """A little white water along her sides and behind her."""
    x, y, h = at
    c, s = math.cos(math.radians(h)), math.sin(math.radians(h))
    return [(x + c * d, y + s * d, r, 0.5 * speed * k) for d, r, k in ((23, 2.6, 1.0), (-25, 5.0, 0.8), (-34, 6.5, 0.55), (-46, 8.0, 0.35), (-60, 9.0, 0.2))[:long]]


def _gust(t, at, hits, strength=0.9, radius=46.0, speed=11.0):
    """A patch of wind that runs over the water and reaches ``at`` when ``t`` is ``hits``."""
    a = math.radians(WIND)
    d = speed * (t - hits)
    far = math.hypot(d, 0)
    return (at[0] + math.cos(a) * d, at[1] + math.sin(a) * d, radius, strength * (1 - ease(110, 190, far)))


# --------------------------------------------------------------------------------------------------------------- the quay
def quay_crowd(t, w, h):
    """The crowd on the quay from behind, the ship beyond them and the castle to the left."""
    s = W.sky(HOUR)
    cam = Camera(_go((-18.0, -78, 7.6), (-16.6, -67, 6.6), t / 16), (-3.5, 12, 14.0 - 0.17 * t), 56)
    return _view(cam, w, h, t, s, _ship(cam, s, t, W.route(0), mesh=_hull(()), crew=30, flags=0.35), rough=0.3)


def castle_quay(t, w, h, people=True):
    """She lies moored under the castle; men on her deck."""
    s = W.sky(14.5)
    cam = Camera(_go((62, -78, 9), (50, -70, 9), t / 20), (-22, 14, 17), 50)
    return _view(cam, w, h, t, s, _ship(cam, s, t, W.route(0), mesh=_hull(()), crew=44 if people else 0, flags=0.35), rough=0.3)


def casting_off(t, w, h):
    """10 August: she moves off along the quay, people watching."""
    s = W.sky(15.7)
    cam = Camera(_go((-19.0, 47, 6.6), (-18.0, 39, 6.0), t / 18), (-3, -30, 10), 56)
    at = W.route(0.004 + 0.0016 * t)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, mesh=_hull(()), crew=44, flags=0.4) + _tow(at, t), rough=0.3)


def castle_dusk(t, w, h):
    """The castle in the evening."""
    s = W.sky(19.05)
    cam = Camera(_go((95, 52, 5), (88, 58, 5), t / 24), (-150, 75, 30), 50)
    return _view(cam, w, h, t, s, rough=0.25, people=False)


# ------------------------------------------------------------------------------------------------------- close to the ship
def along_hull(t, w, h):
    """From a boat, along her starboard side to the carved stern."""
    s, at = W.sky(16.8), W.route(0.44)
    u = ease(-3, 13, t + 0.05 * t * t)
    eye = _place(at, *_go((30, -17, 3.0), (-37, -17, 6.0), u))
    cam = Camera(eye, _place(at, *_go((8, 0, 6.0), (-24.5, -1, 8.0), u)), 58)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, mesh=_hull(()), flags=0.4), people=False, rough=0.35)


def lion(t, w, h):
    """The figurehead, close."""
    s, at = W.sky(16.8), W.route(0.44)
    cam = Camera(_place(at, *_go((39.0, -10.2, 6.6), (41.2, -7.4, 7.2), t / 9)), _place(at, 32.1, 0, 8.3), 38)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, mesh=_hull(()), flags=0.4), people=False, rough=0.35)


def royal_arms(t, w, h):
    """Her carved stern, close: the king's arms between two lions, and the camera rising past them."""
    s, at = W.sky(16.8), W.route(0.44)
    cam = Camera(_place(at, *_go((-41.5, -10.5, 6.5), (-38.5, -4.5, 10.0), t / 9)), _place(at, -24.5, *_go((-0.6, 9.4), (0.0, 11.2), t / 9)), 48)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, mesh=_hull(()), flags=0.4), people=False, rough=0.35)


def _place(at, x, y, z) -> tuple:
    """A point given from the ship (x forward, y to port, z above the water) in the harbour's axes."""
    p = rotation(at[2]) @ np.array([x, y, 0.0])
    return at[0] + p[0], at[1] + p[1], z


# ------------------------------------------------------------------------------------------------------ from the cliffs
def cliff_first(t, w, h):
    """From the south cliff: four sails; a dark patch of wind runs over the water to her, she leans eight degrees away at t=8.3 and is back at t=10.3."""
    s = W.sky(HOUR)
    at = W.route(0.632 + 0.0011 * t)
    cam = Camera((425, -893, 46), (at[0] - 2, at[1] - 4, 14.5 + 0.40 * t), 28.4 - 0.40 * t)
    lean = keys(t, (5.9, 1.2), (8.3, 8.0), (10.3, 1.4))
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, lean, mesh=_filled(0.45 + 0.55 * lean / 8), flags=0.30 + 0.55 * ease(5.5, 7.5, t) * (1 - ease(9, 12, t))),
                 gusts=[_gust(t, at, 6.8, 3.0, 40)], foam=_wake(at, 0.7))


def cliff_last(t, w, h):
    """From the end of the cliffs: she starts to lean at t=1, hangs at 15 degrees until t=5, and does not stop (t = 0 to 15)."""
    s = W.sky(16.8)
    at = W.route(0.86 + 0.0008 * min(t, 6))
    cam = Camera((846, -978, 36), (at[0] - 3 + 0.2 * t, at[1], keys(t, (4.5, 21.3), (12.0, 9.0))), keys(t, (3.0, 18.4), (14.0, 17.0)))
    lean = keys(t, (0.7, 2.0), (4.0, 13.5), (5.0, 15.0), (12.0, 66.0), (15.0, 75.0))
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, lean, mesh=_filled(0.6 + 0.4 * ease(1, 4, t)), flags=0.8, sink=1.6 * ease(7, 15, t)),
                 gusts=[_gust(t, at, 1.6, 1.3, 60)], foam=_wake(at, 0.6 * (1 - ease(4, 7, t))) + _boil(at, ease(6.5, 11.5, t)))


def _boil(at, k) -> list:
    return [(*_place(at, x, y, 0)[:2], r, 0.9 * k) for x, y, r in ((-20, 3, 7), (-8, 5, 8), (5, 5, 8), (17, 4, 6), (0, 26, 7), (12, 30, 6))] if k > 0 else []


# --------------------------------------------------------------------------------------------------------- the last voyage
def _tow(at, t, long=78.0) -> list:
    """A boat ahead, carrying out the rope she is to be hauled by."""
    x, y, _ = _place(at, 31 + long, 2, 0)
    boat = V.launch(V.boat(6, "longboat", round((t / 2.6 % 1) * 40) / 40), heading=at[2], at=(x, y))
    k = np.linspace(0, 1, 15)
    rope = np.array([_place(at, 24 + (long + 2) * u, 2 * u, max(0.25, 4.6 * (1 - u) + 0.7 * u - 7.5 * u * (1 - u))) for u in k])
    return [boat, V.ropes(np.stack([rope[:-1], rope[1:]], 1), 0.07, (0.30, 0.25, 0.17))]


def _warp(at, t) -> list:
    """The rope she is hauled along the shore by, made fast ahead of her under the south cliffs, and a boat that rows ahead with the next one."""
    ring, bow = np.array([318.0, -838.0, 5.0]), np.array(_place(at, 24, -1.2, 4.6))
    u = np.linspace(0, 1, 41)[:, None]
    rope = bow * (1 - u) + ring * u - np.array([0, 0, 1.0]) * 13.0 * u * (1 - u)                      # its middle hangs in the water
    x, y, _ = _place(at, 88 + 0.4 * t, -7, 0)
    boat = V.launch(V.boat(6, "longboat", round((t / 2.6 % 1) * 40) / 40), heading=at[2] - 6, at=(x, y))
    return [V.ropes(np.stack([rope[:-1], rope[1:]], 1), 0.11, (0.55, 0.47, 0.33)), boat]


def hauled(t, w, h):
    """No sails, a rope ahead, the cliffs to the right of her; she leans three degrees at t=7.6, stays over until t=12.5 and is back at t=15.5."""
    s = W.sky(15.9)
    at = W.route(0.372 + 0.0006 * t)
    cam = Camera(_place(at, -62 + 0.35 * t, 21, 8.0), _place(at, 14, -5, 12), 50)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, keys(t, (4.4, 0.3), (7.6, 3.6), (12.5, 3.2), (15.5, 0.2)), mesh=_hull(()), crew=44, flags=0.4) + _warp(at, t), foam=_wake(at, 0.3))


def towed(t, w, h):
    """No sails: from ahead of her, the rope from her bow to the shore on the left, a boat rowing ahead, the ship, the city's quays behind her (t = 0 to 8)."""
    s = W.sky(15.9)
    at = W.route(0.366 + 0.0012 * t)
    cam = Camera(_place(at, *_go((139, 11.7, 3.3), (128, 13.5, 3.8), t / 8)), _place(at, 60, -3.0, 13.0), 50)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, 0.3, mesh=_hull(()), crew=44, flags=0.4) + _warp(at, t), foam=_wake(at, 0.3))


def guns_below(t, w, h):
    """The lower gun deck with a slight slope to port: along it, quickly, with a lantern (t = 0 to 8)."""
    go, step = -2.6 - 0.85 * t, math.sin(4.4 * t)
    rise = float(V.sheer(go))                                                     # the deck climbs towards the stern
    cam = Camera((go, 1.3 + 0.08 * step, 1.80 + rise + 0.035 * abs(step)), (go - 5.0, -3.0, 0.95 + rise), 74)
    lamp = (go - 2.4, -1.2 + 0.10 * step, 1.13 + rise + 0.04 * abs(step))
    return _lamplit(cam, w, h, V.launch(_inside(-2.4), heel=3.4 + 0.3 * math.sin(0.6 * t)), lamp, 4.6, color=(1.0, 0.76, 0.50), power=8.0, dark=0.06)


@lru_cache(maxsize=8)
def _new_cloth(sail: str, before: tuple):
    """Which points of the ship with ``before`` and ``sail`` set belong to that sail's cloth, and the height it hangs from."""
    full, less = _hull(before + (sail,), belly=0.35), _hull(before, belly=0.35)
    thin = lambda m: (m.m == PAINT["canvas sail"]) & (m.s < 0.025)
    old = {tuple(p) for p in np.round(less.v[thin(less)], 3)}
    is_new = thin(full) & np.array([tuple(p) not in old for p in np.round(full.v, 3)])
    top = full.v[is_new]
    return is_new, float(top[:, 2].max()), float(top[:, 2].min())


def sails_view(t):
    """Where she is and where the camera stands in ``sails_set``, so that names can be pinned to her sails."""
    at = W.route(0.40 + 0.0007 * t)
    return at, Camera(_place(at, -54 + 0.4 * t, 52, 9.0), _place(at, 1, 0, 22), 63)


def sails_lean(t):
    return 0.4 + 1.6 * ease(6.4, 8.8, t)


SAIL_STARTS = (0.5, 2.0, 3.6, 5.1)              # when each of them begins to be set in ``sails_set``


def sails_set(t, w, h):
    """The topsails go up, the mizzen is set, the fore course falls, and all of them fill (t = 0 to 9, then she sails on)."""
    s = W.sky(HOUR)
    at, cam = sails_view(t)
    order = ("fore topsail", "main topsail", "mizzen", "fore course")
    starts = SAIL_STARTS
    n = sum(t > q for q in starts)
    if n == 0:
        m = _hull(())
    elif t > 6.7:
        m = _filled(ease(6.7, 9.0, t))
    else:
        before, sail = order[:n - 1], order[n - 1]
        m = _hull(before + (sail,), belly=0.35)
        is_new, top, low = _new_cloth(sail, before)
        u = max(0.04, ease(0, 1.5, t - starts[n - 1]))
        v = m.v.copy()
        flap = 0.25 * np.sin(9 * t + 1.3 * v[is_new, 2] + 0.6 * v[is_new, 1]) * (1 - u)
        v[is_new, 2] = top - (top - v[is_new, 2]) * u
        v[is_new, 0] += flap
        m = Mesh(v, m.f, m.n, m.c, m.s, m.o, m.m)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, sails_lean(t), mesh=m, crew=44, flags=0.45), foam=_wake(at, 0.15 + 0.3 * ease(6.4, 8.8, t)))


def salute(t, w, h):
    """Two guns; the smoke drifts away to port.  Shots at t = 0.6 and 2.0."""
    s = W.sky(HOUR)
    at = W.route(0.50 + 0.0009 * t)
    cam = Camera(_place(at, -58, 46, 9.0), _place(at, 4, 4, 14), 50)
    img = _view(cam, w, h, t, s, _ship(cam, s, t, at, 2.0, mesh=_filled(0.8), crew=44, flags=0.5), foam=_wake(at, 0.5))
    return _smoke(img, cam, at, t, ((0.6, 9.0, 4.05), (2.0, -2.0, 4.0)), s)


def _smoke(img, cam, at, t, shots, sky):
    drift = np.array([math.cos(math.radians(WIND)), math.sin(math.radians(WIND))]) * 1.9
    rng = np.random.default_rng(3)
    for t0, x, z in shots:
        q = t - t0
        a = [(rng.uniform(0, 1), rng.normal(0, 1, 3)) for _ in range(80)]
        if q < 0:
            continue
        for far, jit in a:
            out = 6.6 + 17.0 * far * (1 - math.exp(-q * 2.6))
            size = (0.4 + 1.5 * math.sqrt(q) + 1.0 * far * min(1, q)) * (0.65 + 0.35 * abs(jit[1]))
            p = np.array(_place(at, x + 0.10 * jit[0] * size * 2, out + 0.25 * jit[1] * size, z)) + [0, 0, (0.55 + 0.5 * far) * q + 0.6 * jit[2] * size]
            p[:2] += drift * q
            k = 0.42 * (1 - ease(1.2, 6.0, q)) * min(1.0, q / 0.08) / (1 + 0.10 * q)
            shade = min(1.05, max(0.5, 0.82 + 0.16 * jit[2]))
            puff(img, cam, tuple(p), size, tuple(np.array([1.45, 1.40, 1.32]) * shade), max(0.0, k))
        if q < 0.16:
            p = _place(at, x, 7.2, z)
            puff(img, cam, p, 1.5, (9.0, 5.2, 1.8), 0.95)
            puff(img, cam, _place(at, x, 9.0, z), 2.6, (5.0, 2.4, 0.8), 0.6)
    return img


def under_sail(t, w, h):
    """From astern and to port: a small gust throws her eight degrees over at t=7; she is back at t=8.9."""
    s = W.sky(16.5)
    at = W.route(0.565 + 0.0011 * t)
    cam = Camera(_place(at, -120, 24, 13.0), _place(at, 6, -7, 22.3), 43)
    lean = keys(t, (5.2, 1.2), (7.0, 8.0), (8.9, 1.6))
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, lean, mesh=_filled(0.6 + 0.4 * lean / 8), crew=44, flags=0.4 + 0.4 * ease(4.6, 6.2, t) * (1 - ease(8, 11, t))),
                 gusts=[_gust(t, at, 5.6, 1.2, 50)], foam=_wake(at, 0.8))


def open_ports(t, w, h):
    """Her lower ports, close, and the water under them."""
    s = W.sky(16.5)
    at = W.route(0.60)
    cam = Camera(_place(at, -8 + 0.35 * t, 13.0, 2.4), _place(at, 3 + 0.35 * t, 4, 2.3), 50)
    return _view(cam, w, h, t, _lit(s, 1.5), _ship(cam, s, t, at, 2.5, mesh=_filled(0.8), flags=0, rock=0.8), people=False, foam=_wake(at, 0.4))


def _lit(s: Sky, k: float) -> Sky:
    """The same sky with more light in the shadows, for her side that is turned from the sun."""
    from dataclasses import replace
    return replace(s, shade=tuple(k * q for q in s.shade))


# ------------------------------------------------------------------------------------------------------------- the last gust
def tegelviken(t, w, h):
    """The wind from the gap where the cliffs end, seen from astern: 11 degrees at t=5, back to 6 at t=10, 12 at t=14.5, 9.5 at t=19, and held.
    Before t=1.5 there is hardly any wind."""
    s = W.sky(16.8)
    at = W.route(0.735 + 0.0011 * min(t, 24))
    cam = Camera(_place(at, -64, 27, 4.2), _place(at, 6, -9, 22.2), 70)
    lean = keys(t, (1.3, 1.6), (5.0, 11.0), (6.4, 10.5), (10.2, 6.0), (14.5, 12.0), (19.0, 9.5))
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, lean, mesh=_filled(0.55 + 0.45 * lean / 12), crew=44, flags=0.30 + 0.45 * ease(0.5, 4, t)),
                 gusts=[_gust(t, at, 2.6, 2.4, 56), _gust(t, at, 12.0, 2.4, 56)], foam=_wake(at, 0.7))


def _sill(x, heel):
    """How high above the water the sill of a lower port on the port side stands."""
    p = V.hull(x, V.LOWER[0][1], 1, 0.0)
    q = V.launch(Mesh(np.array([p, p, p], float), np.array([[0, 1, 2]]), np.zeros((3, 3)), np.zeros((3, 3)), np.zeros(3), np.zeros((3, 3)), np.zeros(3, int)), heel=heel)
    return float(q.v[0, 2])


@lru_cache(maxsize=1)
def _first_under():
    """The lean at which the first lower port meets the water, and that port's station."""
    xs = [q[0] for q in V.LOWER[2:-2]]
    a = [(next(k for k in np.arange(4, 30, 0.05) if _sill(x, k) <= 0), x) for x in xs]
    return min(a)


def ports_under(t, w, h):
    """From a boat's height on her port side: one port reaches the water at t=4, then its neighbours."""
    s = W.sky(16.8)
    at = W.route(0.93)
    h0, x0 = _first_under()
    lean = h0 + 0.72 * (t - 4) + (0.022 * (t - 4) ** 2 if t > 4 else 0.0)                 # it does not stop, and with the water in her it goes faster
    cam = Camera(_place(at, x0 - 9, 17.5, 1.7), _place(at, x0 + 1.5, 5, 1.7), 44)
    foam = []
    for x, sill, *_ in V.LOWER:
        k = min(1.0, max(0.0, -_sill(x, lean) / 0.35))
        if k > 0:
            p = V.launch(_dot(V.hull(x, sill, 1, 0.3)), heel=lean, heading=at[2], at=at[:2]).v[0]
            foam.append((p[0], p[1], 1.10, 0.75 * k))
    img = _view(cam, w, h, t, _lit(s, 1.8), _ship(cam, s, t, at, lean, mesh=_hull(FOUR), flags=0, rock=0), people=False, foam=foam, rough=0.35)
    return _pouring(img, cam, at, lean, t)


def _pouring(img, cam, at, lean, t):
    """The sea going in at the lower ports that are under: streaks of white water that run up to each opening and down over its sill."""
    rng = np.random.default_rng(12)
    for x, sill, half, high in V.LOWER:
        deep = -_sill(x, lean)
        n = [(rng.uniform(-1, 1), rng.uniform(0, 1), rng.uniform(0.7, 1.3)) for _ in range(150)]
        k = min(1.0, max(0.0, deep / 0.30)) * (1 - ease(high * 0.95, high * 1.3, deep))                 # none when the whole port is under
        if k <= 0:
            continue
        for a, late, size in n:
            u = (0.85 * t * size + late) % 1.0
            out = 0.95 - 1.45 * u ** 1.3                                                    # from outside her planks to inside them
            p = V.launch(_dot(V.hull(x + a * half * (1.25 - 0.35 * u), sill, 1, out)), heel=lean, heading=at[2], at=at[:2]).v[0]
            z = 0.10 * late * size - 0.55 * max(0.0, u - 0.62) / 0.38 * min(1.0, deep / 0.25 + 0.3)
            puff(img, cam, (p[0], p[1], z), (0.030 + 0.030 * size) * (1 + 0.8 * u), (0.95, 1.02, 1.05) if u < 0.65 else (0.55, 0.63, 0.68), 0.62 * k * math.sin(math.pi * u) ** 0.6)
    return img


def _dot(p) -> Mesh:
    return Mesh(np.array([p, p, p], float), np.array([[0, 1, 2]]), np.zeros((3, 3)), np.zeros((3, 3)), np.zeros(3), np.zeros((3, 3)), np.zeros(3, int))


def _down(t):
    """Lean, trim (bow down) and how deep she has settled, while she sinks."""
    return keys(t, (0, 24.0), (9, 72.0), (30, 82.0)), keys(t, (0, 0.0), (30, -3.0)), keys(t, (3, 0.0), (16, 3.2), (32, 8.0))


def goes_down(t, w, h):
    """On her side, her sails on the water, settling (t = 0 to 30)."""
    s = W.sky(16.95)
    at = W.route(0.985)
    lean, trim, sink = _down(t)
    up = keys(t, (1.0, 1.0), (8.5, 0.0))                                              # it looks up at her masts, and down again with them
    cam = Camera((at[0] - 104 + 0.5 * t - 9 * up, at[1] + 46, 11.5), (at[0] - 2, at[1] + 12, 6.0 + 9.5 * up), 44 + 3 * up)
    boats = [V.launch(V.boat(6, "longboat", round(((t / 3.0 + q) % 1) * 40) / 40), heading=math.degrees(math.atan2(-y, -x)), at=(at[0] + x * (1 - 0.8 * t / math.hypot(x, y)), at[1] + y * (1 - 0.8 * t / math.hypot(x, y))))
             for x, y, q in ((-52, 16, 0.0), (-30, 48, 0.4))]                         # two that pull towards her
    return _view(cam, w, h, t, s, boats + _ship(cam, s, t, at, lean, trim, sink, mesh=_wet(_filled(1 - 0.7 * ease(4, 12, t)), ease(6, 14, t)), flags=0.45, rock=0.2),
                 foam=_boil(at, ease(1, 7, t) * (1 - 0.6 * ease(18, 30, t))), rough=0.35)


def flags_under(t, w, h):
    """Her flags reach the water, close."""
    s = W.sky(16.95)
    at = W.route(0.985)
    lean, sink = 79.0 + 0.45 * t, 5.2 + 0.32 * t
    top = V.launch(_dot(V._on("main", 46.0)), heel=lean, heading=at[2], at=at[:2], sink=sink).v[0]
    cam = Camera((top[0] - 25, top[1] + 9, 3.0), (top[0] + 1, top[1] - 5, 2.6), 46)
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, lean, -2, sink, mesh=_wet(_filled(0.2), 1.0), flags=0.30, rock=0.3), rough=0.3)


def _masts_eye(t) -> Camera:
    x, y, _ = W.route(1.0)
    return Camera((x - 76 + 0.3 * t, y - 12, 5.0), (x, y + 38, 8.0), 60)


def to_shore(t) -> tuple:
    """Where the foot of her masts, and the shore straight north of her, stand in the frame of ``masts_left`` (scene units)."""
    cam, (x, y, _) = _masts_eye(t), W.route(1.0)
    out = []
    for p in ((x + 1, y + 4.0, 0.0), (x, y + 122.0, 0.0)):
        q = cam.basis() @ (np.array(p) - np.asarray(cam.eye, float))
        k = 14.222 / 2 / math.tan(math.radians(cam.fov) / 2) / q[2]
        out.append((k * q[0], k * q[1]))
    return tuple(out)


def masts_left(t, w, h):
    """Still water, slanting mast tops, small boats; to the left of her the shore of Beckholmen, 120 m north of her."""
    s = W.sky(17.3)
    at = W.route(1.0)
    cam = _masts_eye(t)
    boats = [V.launch(V.boat(k, "longboat", round(((t / 3.4 + q) % 1) * 40) / 40), heading=a, at=(at[0] + x + v * t, at[1] + y))
             for x, y, a, q, k, v in ((-24, 13, 28, 0.0, 6, 0.35), (16, 24, 200, 0.4, 6, -0.35), (-44, -2, 12, 0.7, 4, 0.35))]
    m = V.launch(_slack(), heel=13, trim=-4, heading=at[2], at=at[:2], sink=27.2, eye=cam.eye, sun=s.sun)
    fl = V.launch(V.flags(t, _blow(at[2]), 0.15), heel=13, trim=-4, heading=at[2], at=at[:2], sink=27.2)
    return _view(cam, w, h, t, s, [m, fl] + boats, rough=0.18)


def still_water(t, w, h):
    """The mast tops from the east, late in the afternoon, small boats beside them; the castle and the city behind come slowly into sight."""
    s, at = _lit(W.sky(16.7), 1.5), W.route(1.0)
    a = math.atan2(330 - at[1], 60 - at[0])                                              # towards the city and the yard
    c, n, side = math.cos(a), math.sin(a), -8.4 - 0.9 * t
    cam = Camera((at[0] - 235 * c - side * n, at[1] - 235 * n + side * c, 4.0 + 7.0 * ease(0, 12, t)), (at[0], at[1] + 4, 9.0), 21)
    boats = [V.launch(V.boat(k, "longboat", round(((t / 3.4 + q) % 1) * 40) / 40), heading=b, at=(at[0] + x + v * t, at[1] + y))
             for x, y, b, q, k, v in ((-24, 13, 28, 0.0, 6, 0.35), (16, 24, 200, 0.4, 6, -0.35))]
    m = V.launch(_slack(), heel=13, trim=-4, heading=at[2], at=at[:2], sink=27.2, eye=cam.eye, sun=s.sun)
    fl = V.launch(V.flags(t, _blow(at[2]), 0.15), heel=13, trim=-4, heading=at[2], at=at[:2], sink=27.2)
    return _view(cam, w, h, t, s, [m, fl] + boats, ships=False, rough=0.18)


@lru_cache(maxsize=1)
def _slack() -> Mesh:
    m = _wet(_hull(FOUR, belly=0.35), 1.0)
    high = m.v[:, 2] > 20
    return Mesh(m.v, m.f[high[m.f].any(1)], m.n, m.c, m.s, m.o, m.m)


# ----------------------------------------------------------------------------------------------------------------- the yard
def yard_winter(t, w, h):
    """The shipyard in snow, a keel on the slip."""
    cam = Camera(W.yard_point(*_go((-40, -17, 4.2), (-34, -18, 4.6), t / 16)), W.yard_point(2, 1, 3.5), 56)
    return W.yard_view(w, h, t, cam, winter=True)


def yard_frames(t, w, h):
    """The shipyard in summer, the ship in frames."""
    cam = Camera(W.yard_point(*_go((-46, -20, 4.0), (-39, -23, 5.0), t / 20)), W.yard_point(1, 1, 6.0), 58)
    return W.yard_view(w, h, t, cam)


def afloat(t, w, h):
    """The finished hull at the quay, riding high, a boat of stones beside her."""
    s, at = W.sky(14.5), W.route(0)
    cam = Camera(_go((38, -52, 5.2), (31, -48, 5.0), t / 16), (-1, 2, 9), 50)
    x, y, _ = _place(at, 6, 9.5, 0)
    turn = dict(heading=at[2], at=(x, y))
    stones = [V.launch(m, **turn) for m in _load()]
    return _view(cam, w, h, t, s, _ship(cam, s, t, at, mesh=_hull(()), crew=18, sink=-1.3, flags=0) + [V.launch(V.boat(2, "longboat", 0.2), **turn)] + stones, rough=0.3)


@lru_cache(maxsize=1)
def _load() -> list:
    rng = np.random.default_rng(4)
    out = []
    for k in range(46):
        m, r = V._stone(k % 6), rng.uniform(0.20, 0.34)
        q = (m.v - m.v.mean(0)) / np.abs(m.v - m.v.mean(0)).max() * r
        out.append(Mesh(q + [rng.uniform(-3.2, 2.4), rng.uniform(-0.75, 0.75), 0.30 + 0.45 * rng.random()], m.f, m.n, m.c, m.s, q * 3, m.m))
    return [Mesh.join(*out)]


# ----------------------------------------------------------------------------------------------------------- below decks
def _lamplit(cam, w, h, mesh, lamp, reach=4.0, color=(1.0, 0.62, 0.28), power=2.6, dark=0.012, blue=(0.012, 0.016, 0.026)) -> np.ndarray:
    """A picture by the light of one lantern: shadows as from the lantern, light falling off with the distance from it."""
    eye, lamp = np.asarray(cam.eye, float), np.asarray(lamp, float)
    m = W.front_first(mesh, eye)
    aim = np.asarray(cam.look, float)
    way = lamp - aim
    deep, lit = W._solid(cam, w, h, m, way, np.ones(3), np.ones(3) * dark, Shade(m, way, 1500))
    _, soft = W._solid(cam, w, h, m, (0.1, 0.2, 1.0), np.zeros(3), np.ones(3), None)
    b, q = cam.basis(), (w / 2) / math.tan(math.radians(cam.fov) / 2)
    u, v = np.meshgrid((np.arange(w) + 0.5 - w / 2) / q, (h / 2 - np.arange(h) - 0.5) / q)
    p = eye + (u[..., None] * b[0] + v[..., None] * b[1] + b[2]) * deep[..., None]
    d = np.linalg.norm(p - lamp, axis=-1)
    fall = 1 / (1 + (d / reach) ** 2.4)
    img = lit * (power * fall)[..., None] * np.array(color) + soft * (0.35 * power * fall ** 1.4)[..., None] * np.array(color) + soft * np.array(blue)
    return np.where((deep > 0)[..., None], img, 0.0).astype(np.float32)


@lru_cache(maxsize=4)
def _inside(x0=4.0) -> Mesh:
    return V.half(x0)


def hold(t, w, h):
    """Inside the hold by lantern light, stones between the timbers."""
    cam = Camera(_go((-3.0, 0.5, -1.95), (-3.7, 0.4, -2.0), t / 20), (-12.0, -0.3, -3.1), 70)
    sway = 0.10 * math.sin(1.1 * t)
    glow = 1 + 0.05 * math.sin(7.3 * t) + 0.04 * math.sin(11.9 * t + 1)
    return _lamplit(cam, w, h, _inside(-2.4), (-6.0 + sway, -0.5, -1.75), 3.4, color=(1.0, 0.70, 0.40), power=6.0 * glow)


def gun_deck(t, w, h):
    """The lower gun deck, sloping down to port, light coming in at the ports."""
    cam = Camera((-2.9 - 0.30 * t, 0.9, 1.80), (-16.0, 0.2, 1.45), 80)
    s = (-0.12, -0.92, 0.36)
    lean = keys(t, (2.0, 9.5), (5.0, 13.0))
    m = V.launch(_inside(-2.4), heel=lean)
    deep, lit = W._solid(cam, w, h, W.front_first(m, cam.eye), s, np.array([27.0, 22.5, 15.5]), np.array([4.6, 4.7, 4.8]), Shade(m, s, 2400))
    fog = np.exp(-deep / 40.0)[..., None]
    out = lit * fog + (1 - fog) * np.array([0.10, 0.11, 0.12])
    return np.where((deep > 0)[..., None], out, np.array([0.75, 0.86, 0.95])).astype(np.float32)


@lru_cache(maxsize=1)
def _steps() -> Mesh:
    """A plank wall, a deck and a ladder."""
    oak, k = (0.20, 0.145, 0.095), []
    for i in range(18):
        k.append(box((0.10, 0.335, 4.0), (-0.05 - 0.012 * (i % 3), -3.0 + 0.34 * i, 1.6), tuple(np.array(oak) * (0.8 + 0.12 * (i * 7 % 5))), 0.03))
    for i in range(14):
        k.append(box((0.335, 6.4, 0.10), (0.16 + 0.34 * i, 0, -0.05 - 0.01 * (i % 2)), tuple(np.array(oak) * (0.75 + 0.10 * (i * 5 % 4))), 0.03))
    for y in (-0.32, 0.32):
        rail = box((0.07, 0.10, 3.9), (0, 0, 1.95), (0.27, 0.19, 0.12), 0.05)
        k.append(rail.moved(rotation(0, -17), (1.25, y, 0)))
    for j in range(10):
        z = 0.32 + 0.35 * j
        k.append(box((0.17, 0.64, 0.045), (1.25 - z * math.tan(math.radians(17)), 0, z), (0.30, 0.21, 0.13), 0.05))
    return Mesh.join(*k)


def ladder(t, w, h):
    """A ladder in the dark below decks; from t=4 to t=11 the camera goes down it to its foot."""
    k = ease(3.0, 11.5, t)
    cam = Camera(_go((4.6, -1.9, 1.75), (4.35, -1.75, 1.25), k + 0.02 * t), (0.7, *_go((0.05, 1.75), (0.25, 0.55), k)), 48)
    return _lamplit(cam, w, h, _steps(), (3.3, 1.7, 2.6), 2.0, color=(0.62, 0.80, 0.74), power=7.0, dark=0.03)


# ------------------------------------------------------------------------------------------------------------- the deep, 1961
@lru_cache(maxsize=2)
def _lying(state) -> Mesh:
    """The ship on the bottom, upright, her keel in the clay."""
    m = _hull((), guns=False) if state == "new" else _hull(state="raised")
    return V.launch(m, heel=4.0, at=(0, 0), sink=W.DEPTH - 4.0)


@lru_cache(maxsize=1)
def _bell() -> Mesh:
    lead = (0.30, 0.31, 0.32)
    bell = W.turned([(0.62, 0.0), (0.60, 0.10), (0.56, 0.45), (0.50, 0.85), (0.38, 1.12), (0.16, 1.27), (0.0, 1.30)], lead, 28)
    k = [bell, W.turned([(0.66, -0.02), (0.66, 0.07), (0.60, 0.09)], (0.24, 0.25, 0.26), 28), box((0.85, 0.85, 0.09), (0, 0, -0.62), lead)]
    for a in range(4):
        x, y = 0.40 * math.cos(math.pi / 4 + a * math.pi / 2), 0.40 * math.sin(math.pi / 4 + a * math.pi / 2)
        k.append(W.beam((x, y, -0.6), (0.58 * x / 0.40, 0.58 * y / 0.40, 0.05), 0.018, (0.12, 0.10, 0.08)))
    for y in (-0.11, 0.11):
        k.append(W.beam((0, y, -0.55), (0, y, 0.25), 0.085, (0.20, 0.15, 0.11), 0.10, 8))
    k.append(W.beam((0, 0, 1.28), (0, 0, 30.0), 0.035, (0.22, 0.18, 0.12)))
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def _slung() -> Mesh:
    """One of her guns in two loops of rope, on its way up."""
    rope, k = (0.42, 0.34, 0.22), [V._cannon((-1.35, 0, 0), (0.985, 0, -0.17), 3.0, True, 16, 1.0)]
    for x, r in ((-0.95, 0.26), (0.75, 0.22)):
        z = -0.17 * (x + 1.35)
        ring = [(x, r * math.cos(a), z + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 11)]
        k += [W.beam(a, b, 0.032, rope) for a, b in zip(ring, ring[1:])] + [W.beam((x, 0, z + r), (0, 0, 1.9), 0.03, rope)]
    k.append(W.beam((0, 0, 1.9), (0, 0, 30.0), 0.035, rope))
    return Mesh.join(*k)


def wreck(t, w, h, bell=False):
    """The hull on the bottom in green darkness; with ``bell`` a diving bell comes down beside her, and from t=6 a gun goes up on a rope."""
    z = -W.DEPTH
    cam = Camera(_go((-37, -12, z + 2.6), (-32, -14, z + 3.2), t / 18), (-17, -1, z + 7.5), 62)
    ms = [_lying("new")]
    if bell:
        ms.append(_bell().moved(rotation(20 * math.sin(0.2 * t)), (-23.0 + 0.15 * math.sin(0.6 * t), -9.5, z + 5.0 + 7.5 * (1 - ease(0, 11, t)))))
        ms.append(_slung().moved(rotation(35 + 14 * math.sin(0.33 * t)), (-26.4 + 0.10 * math.sin(0.5 * t), -9.3, z + 1.2 + 0.72 * max(0.0, t - 5.5) * ease(5.5, 8.0, t))))
    return W.bed(cam, w, h, t, ms, see=14.0, light=1.7)


def diver(t, w, h):
    """Down through the dark (t = 0 to 5), a wall of oak close enough to touch (5.5 to 7.5), a row of square openings (8 to 10), and, climbing from
    t=10 to 13, a second row."""
    z = -W.DEPTH
    back = 11.0 * (1 - ease(0.5, 6.2, t)) + 1.6 * ease(7.0, 9.2, t)
    x = keys(t, (0, 8.6), (6.0, 7.2), (7.0, 7.0), (10.6, 3.6), (15.5, 2.0))
    up = 3.0 * (1 - ease(-1, 5.5, t)) + 1.65 * ease(6.9, 8.6, t) + 2.15 * ease(10.0, 12.8, t)
    eye = (x, -9.3 - back + 0.10 * math.sin(0.7 * t), z + 3.7 + up)
    aim = (x + 0.55 + 0.25 * math.sin(0.5 * t), -4.6, z + 3.85 + 0.97 * up + 0.10 * math.sin(0.8 * t))
    lamp = (np.array(eye) + [0.35, 0.1, 0.35], np.array(aim) - np.array(eye) - [0.35, 0.1, 0.35])
    return W.bed(Camera(eye, aim, 58), w, h, t, [_lying("raised")], lamp=lamp, see=5.0, light=0.10)


def _april() -> Sky:
    return Sky(sun=(-0.45, -0.62, 0.64), zenith=(0.40, 0.50, 0.62), horizon=(0.95, 0.98, 1.00), haze=(0.84, 0.88, 0.92), glow=(1.1, 1.06, 1.0),
               light=(0.78, 0.74, 0.67), shade=(0.66, 0.73, 0.82), see=5200, high=0.9, high_z=4200.0)


@lru_cache(maxsize=1)
def _pontoon() -> Mesh:
    """A steel lifting pontoon, 48 m long, with bollards, a low deckhouse and the cables that go down from it."""
    grey, dark, k = (0.23, 0.26, 0.28), (0.13, 0.14, 0.15), []
    k.append(box((48, 9, 3.2), (0, 0, 0.6), grey, 0.10))
    k.append(box((48.3, 9.3, 0.25), (0, 0, 2.2), dark, 0.05))
    for x in np.arange(-22, 23, 4.0):
        k += [box((0.7, 0.7, 0.9), (x, -3.6, 2.7), dark), W.beam((x, -4.65, 2.5), (x, -5.4, -1.5), 0.06, (0.10, 0.10, 0.10)), box((0.10, 0.10, 1.1), (x, 4.2, 2.8), (0.5, 0.5, 0.48))]
    k += [box((46, 0.05, 0.05), (0, 4.2, z), (0.5, 0.5, 0.48)) for z in (2.85, 3.3)]
    k += [box((7, 4, 2.6), (-14, 1.0, 3.6), (0.62, 0.60, 0.54)), box((7.5, 4.5, 0.2), (-14, 1.0, 5.0), dark), box((3.0, 2.6, 2.2), (12, 1.4, 3.4), (0.55, 0.30, 0.18))]
    k += [box((0.9, 0.06, 0.8), (x, -1.02, 3.9), (0.10, 0.13, 0.16)) for x in (-16, -14, -12)]
    return Mesh.join(*k)


def raised(t, w, h):
    """24 April 1961: still water between two pontoons; the first timber breaks the surface at t=2, more and more of them follow."""
    s, sink = _april(), 3.6 + 8.4 * math.exp(-max(t - 1.0, 0.0) / 3.2)
    at = (1500.0, -420.0, 12.0)
    cam = Camera(_place(at, -52 + 0.4 * t, -7.0, 9.5), _place(at, 0, 3.6, 0.6), 50)
    hull = V.launch(_hull(state="floated"), heel=1.5, trim=0.5, heading=at[2], at=at[:2], sink=sink, eye=cam.eye, sun=s.sun)
    ps = [_pontoon().moved(rotation(at[2] + (0 if q < 0 else 180)), (*_place(at, 2, -q * 15.0, 0)[:2], 0)) for q in (1, -1)]
    k = 0.42 * ease(0.5, 3, t) * (1 - 0.6 * ease(7, 16, t))
    foam = [(*_place(at, x, y, 0)[:2], 1.5, k) for x, y in ((-25.5, -1), (-23, 3.5), (-22, -4), (-15, 4.5), (-14, -4.5), (-6, 5), (-4, -5), (6, 4.5))]
    return _modern(cam, w, h, t, s, ps + [hull], foam)                                         # the pontoons stand behind her from here


@lru_cache(maxsize=1)
def _dock() -> Mesh:
    """The way into the dry dock: a long wall of cut stone with bollards and iron ladders, on the far side of the ship."""
    k, rng = [], np.random.default_rng(61)
    for j in range(5):
        for i in range(66):
            g = 0.27 * rng.uniform(0.72, 1.18) * (0.55 if j < 2 else 1.0)                    # dark and wet near the water
            k.append(box((2.92, 0.9, 0.80), (-76 + 3.0 * i + 1.5 * (j % 2), 13.0 + 0.04 * rng.random(), -0.25 + 0.82 * j), (g, g * 0.96, g * 0.90), 0.05))
    k.append(box((200, 0.9, 3.4), (22, 13.12, 1.3), (0.07, 0.07, 0.07), 0.0))                  # the joints
    k.append(box((200, 16, 0.30), (22, 20.3, 3.62), (0.40, 0.39, 0.36), 0.05))
    for i in range(16):
        k.append(W.turned([(0.0, 0.0), (0.30, 0.0), (0.22, 0.45), (0.38, 0.62), (0.38, 0.78), (0.0, 0.82)], (0.09, 0.09, 0.10), 12).moved(np.eye(3), (-58 + 11.0 * i, 13.6, 3.77)))
    for x in (3.0, 47.0, 91.0):
        k += [box((0.08, 0.10, 4.0), (x + q, 12.42, 1.8), (0.10, 0.09, 0.08)) for q in (-0.25, 0.25)] + [box((0.5, 0.07, 0.06), (x, 12.42, 0.1 + 0.36 * n), (0.10, 0.09, 0.08)) for n in range(10)]
    return Mesh.join(*k)


def docked(t, w, h):
    """4 May 1961: the dark hull afloat on her own, new hatches in her ports; she glides in along the wall of a dock."""
    s, berth = _april(), (1500.0, -420.0, 12.0)
    at = (*_place(berth, -4 + 1.0 * t, 0, 0)[:2], berth[2])
    cam = Camera(_place(berth, -44, -50, 7.0), _place(berth, -2 + 0.30 * t, 0, 4.6), 54)
    hull = V.launch(_hull(state="floated"), heel=0.8, heading=at[2], at=at[:2], sink=0.6, eye=cam.eye, sun=s.sun)
    walls = _dock().moved(rotation(berth[2]), (berth[0], berth[1], 0))
    return _modern(cam, w, h, t, s, [walls, hull], _wake(at, 0.25))


@lru_cache(maxsize=1)
def _wood() -> Mesh:
    """The strip of the wooded shore she lies off, with the trees that have grown on its slope by 1961, in groves."""
    rng, land, k = np.random.default_rng(1961), W.djurgarden(), []
    for q in range(13):
        i, d = int(rng.integers(len(land.p))), rng.uniform(26, 85)
        while not 1530 < land.p[i][0] < 1800:
            i = int(rng.integers(len(land.p)))
        mid = land.p[i] + land.u[i] * d
        kind = "birch" if q % 3 == 0 else "oak"
        for _ in range(int(rng.integers(3, 8))):
            x, y = mid + rng.normal(0, 9, 2)
            z = land.at(x, y)
            if z > 1.5:
                k.append(W.tree(rng, (x, y, z - 0.2), rng.uniform(8, 15), kind if rng.random() < 0.8 else "pine", 1))
    return Mesh.join(W._groups()["djurgarden"][2], *k)


def _modern(cam, w, h, t, s, extra, foam):
    """The harbour without the town of 1628: water, and wooded shores far off."""
    lo_hi = {q: b for q, b in W._boxes().items() if q[0] == "djurgarden"}                    # strips side by side from west to east: the far ones first
    off = lambda q: max(lo_hi[q][0][0] - cam.eye[0], cam.eye[0] - lo_hi[q][1][0], 0.0)
    shores = [_wood() if k == 2 else W._groups()[n][k] for n, k in sorted(lo_hi, key=off, reverse=True)]
    ps = [(m, None) for m in shores]
    return scene(cam, w, h, s, Water(t, wind=30, rough=0.38, foam=foam), ps + [(m, Shade(m, s.sun, 1500)) for m in extra])


# --------------------------------------------------------------------------------------------------------------- a look at it
LOOK_AT = {quay_crowd: (4,), along_hull: (1, 3.5, 6), lion: (1, 3), royal_arms: (0, 6), cliff_first: (2, 5, 8.3), cliff_last: (1, 4, 9, 13), flags_under: (3,), masts_left: (4,), still_water: (0, 6), castle_quay: (3,), hold: (3,),
           yard_winter: (3,), yard_frames: (3,), afloat: (4,), casting_off: (4,), towed: (0, 4), hauled: (7.6,), guns_below: (1, 5), sails_set: (1.4, 3.3, 6.4, 9), salute: (0.65, 1.6, 5), under_sail: (4, 7), open_ports: (3,),
           tegelviken: (-3, 5, 10), gun_deck: (3,), ports_under: (-1, 1, 4, 8, 12), goes_down: (1, 7, 14, 28), castle_dusk: (4,), wreck: (0, 6, 11), diver: (2, 6, 7, 9, 12.5), raised: (0, 2, 5, 9), docked: (4,), ladder: (3,)}


def main(names=(), w=960, h=540, path="renders/vasa_shots.jpg", keep=None) -> None:
    import time

    from PIL import Image, ImageDraw

    from explainer.lastten.render3d import develop
    cells = []
    for f, ts in LOOK_AT.items():
        if names and f.__name__ not in names:
            continue
        for t in ts:
            a = time.process_time()
            img = f(t, w, h, **({"bell": True} if f is wreck else {}))
            im = Image.fromarray(develop(img, vignette=0.16, grain=0.007, seed=1, bloom=0.5)[..., :3])
            if keep:
                im.save(f"{keep}/{f.__name__}_{t}.png")
            ImageDraw.Draw(im).text((8, 6), f"{f.__name__} t={t}  {time.process_time() - a:.1f} s", fill=(255, 235, 120))
            print(f.__name__, t, round(time.process_time() - a, 2), flush=True)
            cells.append(im.resize((640, 360)))
    out = Image.new("RGB", (4 * 644, 364 * math.ceil(len(cells) / 4)), (12, 14, 20))
    for i, c in enumerate(cells):
        out.paste(c, (644 * (i % 4), 364 * (i // 4)))
    out.save(path, quality=88)


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])

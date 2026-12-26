"""The film's moving pictures: each shot is a function of the time since it began (seconds) that returns a frame, linear colour.
``python -m videos.lastten.molasses.shots [names]`` writes a contact sheet, ``renders/molasses_shots.jpg``.

All of them are a reconstruction (see ``world``): the plan is the *Engineering News-Record*'s, the flow is our own calculation, the views are ours."""

from __future__ import annotations

import math
from functools import lru_cache

import numpy as np

from explainer.lastten import street as K
from explainer.lastten.render3d import Camera, Mesh, box, puff, rotation, surface

from . import world as W

DRAWN_WITH = ("street", "syrup", "brush")


# ------------------------------------------------------------------------------------------------------------ helpers
def ease(a, b, t):
    u = min(1.0, max(0.0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def keys(t, *marks):
    if t <= marks[0][0]:
        return float(marks[0][1])
    for (a, x), (b, y) in zip(marks, marks[1:]):
        if t <= b:
            return x + (y - x) * ease(a, b, t)
    return float(marks[-1][1])


def _go(a, b, u):
    return tuple(p + (q - p) * u for p, q in zip(a, b))


def _put(m, x, y, turn, z=0.0):
    return m.moved(rotation(turn), (x, y, z + float(W.hill(x, y))))


def _walk(seed, x, y, turn, t, who="man", pace=1.25, pose="stand"):
    d = math.radians(turn)
    s = pace * t
    return _put(W.folk(seed, who, math.sin(4.6 * t * pace / 1.25 + seed), pose), x + s * math.cos(d), y + s * math.sin(d), turn)


def _along(q, side, k):
    """A point in the street: ``q`` metres along it from the tank's middle, ``side`` 0 the north kerb, 1 the south; and which way it runs."""
    a, b = W.resample(W.NORTH_KERB[2:], 1.0), W.resample(W.SOUTH_KERB[2:], 1.0)
    i, j = int(np.argmin(np.abs(a[:, 0] - q))), int(np.argmin(np.abs(b[:, 0] - q + 6)))
    p = a[i] + side * (b[j] - a[i])
    d = a[min(i + 6, len(a) - 1)] - a[max(i - 6, 0)]
    return p, math.degrees(math.atan2(d[1], d[0])) + (180 if k < 0 else 0)


def _traffic(t):
    """What went along Commercial Street of a noon: wagons, trucks, people."""
    out = []
    for m, q, side, k, v in ((W.wagon(0), 44, 0.80, -1, 1.5), (W.truck(1), -4, 0.27, 1, 3.6), (W.wagon(1), 92, 0.26, 1, 1.4), (W.truck(0), 118, 0.80, -1, 3.8), (W.wagon(2), -36, 0.8, -1, 1.5)):
        p, h = _along(q + k * v * t, side, k)
        out.append(_put(m, *p, h))
    for i, (q, side, k, who) in enumerate(((20, 1.08, 1, "woman"), (31, 1.10, -1, "man"), (33, 1.07, -1, "man"), (60, 1.09, -1, "woman"), (75, 1.08, 1, "man"), (-8, 1.09, -1, "man"), (52, -0.05, -1, "man"), (66, -0.06, 1, "man"), (84, -0.05, -1, "police"))):
        p, h = _along(q + k * 1.2 * t, side, k)
        out.append(_put(W.folk(100 + i, who, math.sin(4.6 * t + i)), *p, h, 0.14))
    return out


@lru_cache(maxsize=1)
def _lunch():
    """The city's men at their noon meal in the paving yard, and at the freight sheds."""
    k = []
    for i, (px, py, turn, pose) in enumerate(((604, 1640, 200, "sit"), (610, 1632, 230, "sit"), (601, 1626, 300, "sit"), (595, 1633, 20, "sit"), (588, 1645, 60, "stand"), (571, 1622, 220, "stand"), (478, 1545, 30, "stand"), (472, 1540, 210, "stand"), (360, 1488, 100, "stand"), (333, 1500, 60, "carry"), (300, 1530, 200, "carry"))):
        x, y = W.at(px, py)
        k.append(_put(W.folk(20 + i, "man", 0, pose), x, y, turn))
        if pose == "sit":
            k.append(_put(box((0.5, 0.5, 0.42), (0, 0, 0.21), (0.3, 0.23, 0.15)), x, y, turn))
    k.append(_put(W.wagon(2), *W.at(600, 1585), 205))
    k.append(_put(W.horse(1), *W.at(500, 1545), 100))
    return Mesh.join(*k)


NOON_LOOK = dict(lamps=0.05, leak=0.35, brown=1.0)


def _before(cam, w, h, t, kind="noon", extra=(), light="before", tank=None, lit=(), **look):
    ms = [W.town(), W.tank() if tank is None else tank, W.deck(), W.bents(), *[m for m, _ in W.buildings().values()], *extra]
    return K.render(cam, w, h, W.sky(kind), ms, W.lighting(light), K.Look(t=t, **(NOON_LOOK | look)), lamps=lit)


def _let_go(cam, w, h, t, s, kind="noon", extra=(), sag=None, lit=(), stiff=0.0, wreck=True, **look):
    """``s`` seconds after the wall opened (before that, the tank stands)."""
    if s <= 0:
        ms = [W.tank(), W.deck(), W.bents()]
    else:
        u = ease(1.3, 3.4, s) if sag is None else sag
        ms = [W.torn(s), W.molasses(s), W.wreckage(s) if wreck else None, W.deck(round(u, 3)) if 0 < u else W.deck(), W.bents(u > 0)]
    ms += [W.town(), *W.falling(max(s, 0.0)), *extra]
    return K.render(cam, w, h, W.sky(kind), ms, W.lighting("after" if s > 1.0 else "before"), K.Look(t=t, stiff=stiff, **(NOON_LOOK | look)), been=W.been(s), lamps=lit)


def _mist(img, cam, s):
    """The spray and the dust that go up where buildings are struck."""
    for k in range(26):
        r = np.random.default_rng(k)
        a, at0 = r.uniform(0, 6.28), r.uniform(0.0, 1.6)
        q = s - at0
        if 0 < q < 4.5:
            d = 13 + 11 * q ** 0.7 + r.uniform(0, 5)
            puff(img, cam, (d * math.cos(a), d * math.sin(a), 1.5 + 2.8 * q ** 0.5 * r.uniform(0.4, 1.1)), 3.0 + 2.6 * q, (0.33, 0.27, 0.22), 0.26 * math.exp(-0.55 * q) * min(1, 4 * q))
    return img


# ------------------------------------------------------------------------------------------------------------------ noon
def noon(t, w, h):
    """The waterfront from over the roofs, a train coming round the bend."""
    u = ease(-3, 26, t)
    cam = Camera(_go((88, -138, 46), (66, -112, 36), u), _go((2, -4, 6), (2, -8, 6), u), 44)
    return _before(cam, w, h, t, extra=[W.tanker(), W.train(58 + 7.0 * t), *_traffic(t), _lunch()])


def burst(t, w, h):
    """The wall opens: a second and a half before, and what came out."""
    s = (t - 1.3) * 0.62
    cam = Camera(_go((58, -72, 21), (63, -75, 24), ease(0, 9, t)), (0, -13, 4), 52)
    jolt = 0.10 * math.exp(-1.2 * max(0, s)) * (s > 0)
    cam = Camera(tuple(np.array(cam.eye) + [jolt * math.sin(31 * t), 0, jolt * math.sin(43 * t)]), cam.look, cam.fov)
    return _mist(_let_go(cam, w, h, t, s, extra=[W.tanker(), W.train(62)]), cam, s)


def spread(t, w, h):
    """From higher, as it goes on through the yard and the street."""
    s = 2.2 + 0.75 * t
    cam = Camera(_go((-18, -122, 58), (-6, -128, 66), ease(-1, 14, t)), (14, -4, 0), 52)
    return _mist(_let_go(cam, w, h, t, s, extra=[W.tanker(), W.train(62)]), cam, s)


# ------------------------------------------------------------------------------------------------------------------ 1915
@lru_cache(maxsize=16)
def _rising(n):
    m = [W.tank(n, False)]
    if n < 7:
        z = W.HIGH * n / 7
        for k in range(24):                                                                # staging round the top, and plates being set
            a = k * 2 * math.pi / 24
            c, s = math.cos(a), math.sin(a)
            m.append(W._rod(((W.R + 0.9) * c, (W.R + 0.9) * s, 0), ((W.R + 0.9) * c, (W.R + 0.9) * s, z + 2.2), 0.07, (0.30, 0.22, 0.14)))
            b = a + 2 * math.pi / 24
            m.append(K.slabbed(((W.R + 0.8) * c, (W.R + 0.8) * s), ((W.R + 0.8) * math.cos(b), (W.R + 0.8) * math.sin(b)), 1.0, z - 1.25, z - 1.17, (0.33, 0.25, 0.16), K.TIMBER))
            if k % 2 == 0 and k < 16 and n:
                m.append(W.shell(z + W.HIGH / 7, W.R, a, b, 6, z))
    return Mesh.join(*m)


def _derrick(t):
    """A guyed pole and its boom, with a plate hanging from it."""
    c = np.array([0.0, 0.0])
    a = 0.7 + 0.30 * math.sin(0.23 * t)
    top, tip = (0, 0, 25), (12.6 * math.cos(a), 12.6 * math.sin(a), 21)
    k = [W._rod((0, 0, 0), top, 0.2, (0.30, 0.22, 0.14), 7), W._rod((0, 0, 2), tip, 0.14, (0.30, 0.22, 0.14), 6), W._rod(top, tip, 0.03)]
    for q in range(6):
        k.append(W._rod(top, (34 * math.cos(q * 1.05), 34 * math.sin(q * 1.05), 0.3), 0.022, k=3))
    z = 13.6 + 1.2 * math.sin(0.31 * t)
    k.append(W._rod(tip, (tip[0], tip[1], z + 2.0), 0.02, k=3))
    k.append(K.of(W.shell(2.1, 13.7, -0.13, 0.13, 6).moved(None, (-13.7, 0, 0)).moved(rotation(math.degrees(a) + 20 * math.sin(0.4 * t)), (tip[0], tip[1], z)), K.PLATES, None, 0.1))
    return Mesh.join(*k)


def _smiths(z, t, n=9, r=W.R + 0.9):
    k = []
    for i in range(n):
        a = -0.2 + 0.23 * i
        k.append(W.folk(200 + i, "man", 0, ("bend", "stand", "point", "bend")[i % 4]).moved(rotation(math.degrees(a) + 180 + 12 * math.sin(0.7 * t + i)), (r * math.cos(a), r * math.sin(a), z)))
    return k


def building(t, w, h):
    """The tank half made, in the last week of 1915."""
    n = 5
    z = W.HIGH * n / 7 - 1.17
    cam = Camera(_go((41.5, 40, 9.6), (36.5, 36.5, 8.0), ease(-2, 26, t)), (2, 1, 8.5), 50)
    fires = [(W.R * 1.09 * math.cos(a), W.R * 1.09 * math.sin(a), z + 0.7, 1.0, 0.55, 0.22, 14 + 3 * math.sin(9 * t + k)) for k, a in enumerate((0.25, 1.15))]
    img = K.render(cam, w, h, W.sky("dusk"), [W.town(), _rising(n), W.deck(), W.bents(), *[m for m, _ in W.buildings().values()], _derrick(t), *_smiths(z, t), _put(W.wagon(1), 26, 5, 100)], W.lighting("before"),
                 K.Look(t=t, brown=0.0, leak=0.0, lamps=0.35, snow=0.8), lamps=fires)
    for f in fires:
        puff(img, cam, f[:3], 0.9, (1.5, 0.75, 0.28), 0.75)
        puff(img, cam, (f[0], f[1], f[2] + 0.9), 1.4, (0.5, 0.45, 0.42), 0.16)
    rng = np.random.default_rng(4)                                                         # snow in the air
    b, e = cam.basis(), np.array(cam.eye)
    for q in range(420):
        a, u, d = rng.uniform(-0.55, 0.55), rng.uniform(-0.4, 0.4), rng.uniform(3, 26)
        x = (a + 0.03 * t * (1 + rng.random()) + 0.55) % 1.1 - 0.55
        y = (u - 0.05 * t * (1 + rng.random()) + 0.4) % 0.8 - 0.4
        p = e + d * (b[2] + x * b[0] + y * b[1])
        puff(img, cam, p, 0.045, (0.62, 0.65, 0.72), 0.75)
    return img


def six_inches(t, w, h):
    """Inside the empty tank: the whole test, on the floor of it."""
    wall = _inside()
    z = 0.36 + 0.1524 * ease(0.5, 6.5, t)
    x, y = np.meshgrid(np.linspace(-14, 14, 57), np.linspace(-14, 14, 57), indexing="ij")
    f = K.of(surface(np.dstack([x, y, 0 * x + z]), (0.05, 0.06, 0.065), 0.5), K.SEA)
    keep = (np.hypot(f.v[:, 0], f.v[:, 1]) < W.R + 0.6)[f.f].all(1)
    f = Mesh(f.v, f.f[keep], f.n, f.c, f.s, f.o, f.m)
    man_ = W.folk(301, "man", 0, "bend").moved(rotation(150), (4.4, 1.6, 0.36))
    two = W.folk(302, "man", 0, "stand").moved(rotation(205), (6.0, 2.9, 0.36))
    cam = Camera(_go((-9.8, -8.0, 2.5), (-8.8, -8.6, 2.1), ease(0, 14, t)), (3.5, 2.0, 3.6), 66)
    sky = W.sky("noon")
    sky.shade, sky.light = (1.25, 1.28, 1.36), (0, 0, 0)
    lamp = [(3.6, 0.9, 1.35, 1.0, 0.75, 0.45, 16.0)]
    img = K.render(cam, w, h, sky, [wall, f, man_, two, box((0.18, 0.18, 0.26), (3.75, 1.0, 1.3), (1.9, 1.4, 0.8))], None, K.Look(t=t, brown=0.0, leak=0.0, wind=0.25), lamps=lamp)
    puff(img, cam, (3.75, 1.0, 1.3), 0.6, (1.4, 1.0, 0.55), 0.6)
    return img


@lru_cache(maxsize=1)
def _inside():
    s = W.shell()
    floor = K.flat([(W.R * math.cos(a), W.R * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 49)[:-1]], 0.36, (0.20, 0.19, 0.19), K.CONCRETE)
    return Mesh.join(s, floor)


def ship_in(t, w, h):
    """New Year's Eve, or any of the ships after it: a steamer at the wharf by first light."""
    m = W.tanker()
    cam = Camera(_go((-66, 142, 12), (-54, 146, 11), ease(-1, 18, t)), (6, 60, 6), 50)
    x, y = W.at(448, 1330)
    return _before(cam, w, h, t, "dawn", [m, _hose()], brown=0.0, leak=0.15, lamps=0.35, wind=0.4)


@lru_cache(maxsize=1)
def _hose():
    a = W.at(455, 1285)
    p = [np.r_[a, 3.4], np.r_[a - [2, 5], 1.0], np.r_[W.at(515, 1330), 0.6], np.r_[W.at(500, 1420), 0.6], np.r_[W.at(440, 1545), 0.6], np.r_[W.at(425, 1560), 0.6]]
    return Mesh.join(*[W._rod(u, v, 0.17, (0.10, 0.09, 0.085), 8) for u, v in zip(p[:-1], p[1:])])


# ------------------------------------------------------------------------------------------------------------------ it leaks
WALL_A = math.radians(-62)


def _child(seed, who="child", **k):
    """A child of ten: the head is larger for the body than a man's."""
    m = W.folk(seed, who, **k)
    top = m.v[:, 2].max()
    neck = m.v[:, 2] > 0.835 * top
    mid = m.v[neck].mean(0)
    v = m.v.copy()
    v[neck] = [*mid[:2], 0.835 * top] + (v[neck] - [*mid[:2], 0.835 * top]) * 1.28
    return Mesh(v, m.f, m.n, m.c, m.s, m.o, m.m)


def seams(t, w, h):
    """A summer evening at the foot of the tank: what runs down it, and two children with a pail."""
    c, s = math.cos(WALL_A), math.sin(WALL_A)
    p = np.array([W.R * c, W.R * s])
    o, d = np.array([c, s]), np.array([-s, c])
    turn = math.degrees(WALL_A) + 180
    cam = Camera((*(p + 7.2 * o - (3.0 - 0.10 * t) * d), 1.9), (*(p + 0.5 * d), 2.3), 52)
    kids = [_child(401, stride=0.1, pose="bend").moved(rotation(turn - 8), (*(p + 1.0 * o + 0.5 * d), 0)), _child(405, pose="carry").moved(rotation(turn + 32), (*(p + 1.75 * o + 1.9 * d), 0))]
    q = p + 0.52 * o + 0.52 * d
    pail = W._rod((*q, 0.36), (*q, 0.66), (0.13, 0.17), (0.34, 0.35, 0.37), 14)
    q2 = p + 1.35 * o + 1.75 * d
    pail2 = W._rod((*q2, 0.52), (*q2, 0.80), (0.12, 0.16), (0.34, 0.35, 0.37), 14)
    sky = W.sky("summer")
    m = [W.town(), W.tank(), W.deck(), W.bents(), *[b for n, (b, _) in W.buildings().items()], *kids, pail, pail2, _puddles()]
    return K.render(cam, w, h, sky, m, W.lighting("before"), K.Look(t=t, brown=0.0, leak=1.0, lamps=0.0), shade=_summer_shade())


@lru_cache(maxsize=1)
def _puddles():
    rng = np.random.default_rng(6)
    k = []
    for _ in range(26):
        a, r = WALL_A + rng.uniform(-0.9, 0.9), W.R * 1.055 + rng.uniform(0.1, 0.7)
        q = np.linspace(0, 2 * np.pi, 13)[:-1]
        e = rng.uniform(0.25, 0.8)
        k.append(K.flat([(r * math.cos(a) + e * math.cos(b) * rng.uniform(.8, 1.1), r * math.sin(a) + 0.6 * e * math.sin(b)) for b in q], 0.06, (0.05, 0.02, 0.01), K.MOLASSES))
        k[-1].o[:] = (0.05, 0, 0)
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def _summer_shade():
    from explainer.lastten.render3d import Shade
    m = Mesh.join(W.tank(), W.deck(), W.bents(), *[b for b, _ in W.buildings().values()])
    return Shade(m, W.sky("summer").arrays()[0], 3000)


def painted(t, w, h):
    """The same tank from the street, going from grey to brown."""
    u = ease(1.2, 9.5, t)
    cam = Camera(_go((30, -36.5, 2.0), (27, -38, 2.4), ease(0, 14, t)), (1.5, -2, 8.0), 56)
    a = math.radians(-58)
    c, s, r = math.cos(a), math.sin(a), W.R + 0.55
    z = 11.5 - 7.5 * u
    stage = [K.slabbed((r * c - 1.6 * s * -1, r * s - 1.6 * c), (r * c + 1.6 * s * -1, r * s + 1.6 * c), 0.6, z, z + 0.07, (0.33, 0.25, 0.16), K.TIMBER)]
    stage += [W._rod((r * c + q * -s, r * s + q * c, z), (W.R * c + q * -s, W.R * s + q * c, W.HIGH + 0.6), 0.02, k=3) for q in (-1.4, 1.4)]
    stage += [W.folk(410 + i, "man", 0, "point").moved(rotation(math.degrees(a) + 180 + 10 * math.sin(1.7 * t + i)), (r * c + q * -s, r * s + q * c, z + 0.07)) for i, q in enumerate((-0.8, 0.8))]
    m = [W.town(), W.tank(), W.deck(), W.bents(), *[b for b, _ in W.buildings().values()], *stage]
    return K.render(cam, w, h, W.sky("summer"), m, W.lighting("before"), K.Look(t=t, brown=u, leak=0.9, lamps=0.0), shade=_summer_shade())


def night_ship(t, w, h):
    """The last ship, two nights before: lamps on the wharf, and the pump going."""
    cam = Camera(_go((43, 72, 13.5), (38, 66, 12), ease(-1, 16, t)), (0, 8, 6), 54)
    x, y = W.at(470, 1500)
    spots = [(*W.at(500, 1440), 4.2), (*W.at(450, 1545), 4.2), (*W.at(520, 1350), 4.2), (13.5, 10.5, 16.2)]
    lamps = [(a, b, c, 1.0, 0.72, 0.40, 60.0 + 2 * math.sin(7 * t + a)) for a, b, c in spots]
    k = [W._rod((a, b, 0), (a, b, c), 0.05) for a, b, c in spots[:3]] + [box((0.3, 0.3, 0.34), s, (1.9, 1.45, 0.85)) for s in spots]
    men = [_put(W.folk(501, "man"), x, y, 200), _put(W.folk(502, "man", 0, "carry"), x + 4.5, y - 3, 80), _put(W.folk(503, "man", 0, "point"), *W.at(438, 1530), 160)]
    img = _before(cam, w, h, t, "night", [W.tanker(), _hose(), *k, *men], lit=lamps, brown=1.0, leak=0.6)
    for s in (spots[0], spots[3]):
        puff(img, cam, s, 1.6, (1.1, 0.74, 0.38), 0.55)
    return img


# ------------------------------------------------------------------------------------------------------------------ the day
def lunch(t, w, h):
    """In the paving yard, the tank over the roofs."""
    cam = Camera(_go((78, -13, 1.7), (74.5, -13.6, 1.75), ease(-1, 16, t)), (14, -6, 6.4), 50)
    return _before(cam, w, h, t, extra=[*_traffic(0.3 * t), _lunch(), W.train(18 + 6 * t)])


def gatherers(t, w, h):
    """Two children looking for firewood, behind the tank; then only the tank."""
    a, b = np.array([-22.0, -4.0]), np.array([-25.5, -2.5])
    cam = Camera(_go((-29.8, -9.0, 1.35), (-29.0, -9.0, 1.4), ease(-1, 14, t)), (-14, 2.5, 4.6), 60)
    kids = [_put(_child(402, stride=0.0, pose="bend"), *a, 40), _put(_child(406, pose="carry"), *b, -20 + 5 * math.sin(t))]
    rng = np.random.default_rng(9)
    wood = [K.of(box((rng.uniform(0.5, 1.3), 0.12, 0.06), (0, 0, 0.05), (0.3, 0.23, 0.15)), K.TIMBER).moved(rotation(rng.uniform(0, 180)), (*(a + rng.normal(0, 1.3, 2) + [0.8, 0.6]), 0)) for _ in range(16)]
    return _before(cam, w, h, t, extra=[*kids, *wood, W.train(20 + 7 * t)])


WINDOW_AT = 9.0
WINDOW_BY = 285                                                                         # how far right of the middle it is, in thousandths of the height
SPLASH = 1.25


def window(t, w, h):
    """From a table by a window over the street, across from the tank: it gets dark, and then it comes."""
    s = (t - WINDOW_AT) * 0.30
    cam = Camera((17.5, -52.2, 7.0), (3.5, -8, 5.6), 58)
    img = _let_go(cam, w, h, t, s, extra=[*(_traffic(0.4 * t)[:3] if s <= 0 else ()), W.train(62) if t > 6 else W.train(20 + 7 * t)])
    if s > 0:
        img = _mist(img, cam, s)
    k = 1 - 0.20 * ease(0.0, 1.0, s) - 0.24 * ease(0.35, 1.1, s) * (1 - ease(1.6, 2.6, s))
    frame, a = _sash(w, h)
    shake = 0.004 * math.sin(41 * t) * math.exp(-0.5 * max(0, s)) * (s > 0) * w
    img = np.roll(img, int(round(shake + WINDOW_BY / 1000 * h)), 1)
    if s > SPLASH:
        wet = _spatter(w, h, (s - SPLASH) / 0.30)[..., None]
        img = img * (1 - wet) + np.array((0.055, 0.022, 0.009)) * wet
    return ((img * (1 - a) + frame * a) * k).astype(np.float32)


def _spatter(w, h, t):
    """What lands on the panes and runs down them, ``t`` seconds after it reaches the window; cover, 0 to 1."""
    from scipy.ndimage import gaussian_filter
    m = np.zeros((h, w), np.float32)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    x, y = (x / h - w / h / 2) * 1000 - WINDOW_BY, (y / h - 0.5) * 1000
    rng = np.random.default_rng(23)
    for k in range(190):
        cx, cy, r, at = rng.uniform(-500, 500), 390 - 700 * rng.random() ** 2.0, 4 + 20 * rng.random() ** 3, 0.55 * rng.random() + 0.35 * (k > 90) * rng.random()
        run, slow = (24 + 8 * r) * rng.uniform(0.5, 1.5), rng.uniform(1.5, 4.0)
        a = t - at
        if a <= 0:
            continue
        low = run * (1 - math.exp(-a / slow))
        i0, i1 = (np.array((cx - 1.4 * r, cx + 1.4 * r)) + WINDOW_BY) / 1000 * h + w / 2
        j0, j1 = (np.array((cy - 1.4 * r, cy + low + 1.4 * r)) / 1000 + 0.5) * h
        c = np.s_[max(int(j0), 0):max(int(j1) + 2, 0), max(int(i0), 0):max(int(i1) + 2, 0)]
        X, Y = x[c] - cx, y[c] - cy
        size = r * min(1.0, a / 0.10)
        blob = size - np.hypot(X * (1 + 0.2 * np.sin(3 * np.arctan2(Y, X) + k)), Y)
        down = np.clip(Y / max(low, 1), 0, 1)
        neck = 0.66 * size * (1 - 0.35 * down) - np.abs(X - 0.10 * size * np.sin(Y / 17 + k)) - 1e3 * ((Y < 0) | (Y > low))
        bead = 0.62 * size - np.hypot(X - 0.10 * size * np.sin(low / 17 + k), Y - low)
        m[c] = np.maximum(m[c], np.clip(np.maximum(np.maximum(blob, neck), bead) * h / 1000 + 0.5, 0, 1))
    return 0.94 * gaussian_filter(m, 0.0006 * h)


@lru_cache(maxsize=4)
def _sash(w, h):
    """The room's side of it, dark against the day: wall, casing, two sashes and their bars; colour and cover."""
    from scipy.ndimage import gaussian_filter
    q = 2
    y, x = np.mgrid[0:q * h, 0:q * w].astype(np.float32)
    x, y = (x / (q * h) - w / h / 2) * 1000 - WINDOW_BY, (y / (q * h) - 0.5) * 1000                     # thousandths of the height, from the middle
    c, a = np.zeros((q * h, q * w, 3), np.float32), np.ones((q * h, q * w), np.float32)
    c[:] = np.array((0.085, 0.078, 0.066)) * (1 + 0.05 * np.sin(x / 9.0))[..., None]                      # paper on the wall
    wood = np.array((0.20, 0.185, 0.155))
    ox, oy = np.abs(x), y + 10
    case = (ox < 640) & (oy > -470) & (oy < 430)
    c[case] = (wood * 0.62)
    c[case & (ox > 618)] = wood * 0.9
    sill = (ox < 690) & (oy >= 410) & (oy < 452)
    c[sill] = wood * 1.25
    c[(ox < 690) & (oy >= 452) & (oy < 470)] = wood * 0.45
    hole = (ox < 540) & (oy > -400) & (oy < 385)
    c[(ox < 556) & (oy > -416) & (oy < 392) & ~hole] = wood * 0.30
    c[hole] = wood * 0.75
    for lo, hi in ((-372, -22), (18, 345)):                                                 # two sashes, one behind the other
        for side in (-1, 1):
            pane = (side * x > 9) & (side * x < 505) & (oy > lo) & (oy < hi)
            a[pane] = 0
            rim = (side * x > 3) & (side * x < 511) & (oy > lo - 6) & (oy < hi + 6) & ~pane
            c[rim] = wood * 1.35
    c, a = c.reshape(h, q, w, q, 3).mean((1, 3)), a.reshape(h, q, w, q).mean((1, 3))
    lit = 1 + 0.8 * gaussian_filter(1 - a, 0.05 * h)[..., None]
    return c * lit, a[..., None]


def track(t, w, h):
    """From the front of the train, along the elevated: the line ahead goes down, and the train stops."""
    s = 74 + 7.2 * min(t, 2.2) + (7.2 * (min(max(t - 2.2, 0), 3.0) - min(max(t - 2.2, 0), 3.0) ** 2 / 6.0))
    p, a = W.rail_at(s, 2.1)
    p2, _ = W.rail_at(s + 24, 1.6)
    sag = ease(1.5, 3.3, t)
    shake = 0.035 * math.sin(17 * t) * math.exp(-0.4 * t) + 0.10 * math.sin(23 * t) * math.exp(-1.6 * max(0, t - 1.5)) * (t > 1.5)
    cam = Camera((*p, W.DECK + 3.0 + shake), (*p2, W.DECK + 0.6 - 1.6 * ease(1.5, 4, t)), 62)
    return _mist(_let_go(cam, w, h, t, max(0.02, 0.55 * (t - 1.0)), sag=sag), cam, 0.55 * (t - 1.0))


# --------------------------------------------------------------------------------------------------------------- afterwards
LATE = 45.0


def _wading(t, spots, seed=600, who="man"):
    k = []
    for i, (x, y, turn, pose) in enumerate(spots):
        k.append(_put(W.folk(seed + i, who if isinstance(who, str) else who[i % len(who)], 0.25 * math.sin(0.8 * t + i), pose), x + 0.10 * math.sin(0.5 * t + i), y, turn + 5 * math.sin(0.6 * t + 2 * i)))
    return k


def cadets(t, w, h):
    """Sailors from the training ship coming in off the street."""
    cam = Camera(_go((56, -58, 3.4), (52, -57, 3.0), ease(-1, 14, t)), (12, -26, 1.8), 54)
    men = []
    for i in range(16):
        r = np.random.default_rng(i)
        x, y, turn = 50 - 2.7 * (i % 8) + r.uniform(-.8, .8), -46 + 1.0 * (i % 8) - 3.4 * (i // 8) + r.uniform(-.7, .7), 157 + r.uniform(-8, 8)
        q = 0.85 * t
        d = math.radians(turn)
        men.append(_put(W.folk(700 + i, "sailor", math.sin(3.6 * t + 1.7 * i)), x + q * math.cos(d), y + q * math.sin(d), turn))
    return _let_go(cam, w, h, t, LATE, extra=men, sag=1.0)


def dusk(t, w, h):
    """The same afternoon going dark: lanterns, planks laid over it, men up to their knees."""
    cam = Camera(_go((44, -53, 5.2), (39, -51, 4.6), ease(-1, 22, t)), (6, -16, 1.0), 56)
    spots = [(24, -31, 150, "bend"), (21, -29, -30, "bend"), (15, -34, 100, "stand"), (29, -38, 170, "point"), (9, -28, 20, "carry"), (3, -30, 200, "bend"), (33, -29, 210, "bend"), (18, -21, 240, "stand")]
    at_ = [(23, -32.5, 1.6), (14, -33.2, 1.5), (32, -28, 1.7), (3.8, -28.6, 1.5), (-9, -30, 1.8)]
    lamps = [(x, y, z, 1.0, 0.66, 0.33, 16.0 + 1.6 * math.sin(6 * t + x)) for x, y, z in at_]
    boards = [K.of(box((5.0, 0.45, 0.06), (0, 0, 0), (0.33, 0.26, 0.17)), K.STAINED).moved(rotation(a), (x, y, 0.62)) for x, y, a in ((26, -35, 150), (20.5, -32.5, 158), (12, -31, 172))]
    img = _let_go(cam, w, h, t, LATE, "dusk", [*_wading(t, spots), *boards, *[box((0.2, 0.2, 0.28), a, (1.9, 1.35, 0.7)) for a in at_]], sag=1.0, lit=lamps, lamps=0.4, stiff=0.8)
    for a in at_:
        puff(img, cam, a, 0.9, (1.2, 0.76, 0.36), 0.55)
    return img


def digging(t, w, h):
    """What is left of the fireboat's quarters."""
    c = W.at(560, 1462)
    cam = Camera((c[0] - 17 + 0.12 * t, c[1] - 17, 3.4), (c[0], c[1], 2.0), 52)
    rng = np.random.default_rng(31)
    heap = []
    for _ in range(150):
        r, a = 5.5 * math.sqrt(rng.random()), rng.uniform(0, 6.28)
        z = 0.5 + 2.6 * (1 - r / 6.5) * rng.uniform(0.3, 1)
        heap.append(K.of(box((rng.uniform(1.0, 4.2), rng.uniform(.12, .35), rng.uniform(.05, .22)), (0, 0, 0), np.array((0.40, 0.37, 0.30)) * rng.uniform(0.4, 1.05)), K.STAINED).moved(rotation(rng.uniform(0, 360), rng.normal(0, 22), rng.normal(0, 15)), (c[0] + r * math.cos(a), c[1] + r * math.sin(a), z)))
    roof = K.gabled((c[0] - 1, c[1] - 6), (c[0] + 2, c[1] + 6), 9.5, 0.0, 1.3, 2.4, (0.42, 0.39, 0.33), (0.16, 0.16, 0.165), K.TIMBER, 30)
    v = roof.v.copy()
    v[:, 2] = np.maximum(0.2, v[:, 2] + 0.20 * (v[:, 1] - c[1]) - 0.1 * (v[:, 0] - c[0]))
    roof = Mesh(v, roof.f, roof.n, roof.c, roof.s, roof.o, roof.m)
    spots = [(c[0] - 6.4, c[1] - 6.0, 45, "bend"), (c[0] - 7.6, c[1] - 3.4, 20, "bend"), (c[0] - 4.2, c[1] - 7.6, 70, "carry"), (c[0] - 9.6, c[1] - 6.4, 50, "point"), (c[0] - 2.0, c[1] - 8.6, 95, "bend")]
    return _let_go(cam, w, h, t, LATE, extra=[roof, *heap, *_wading(t, spots, 640)], sag=1.0, wreck=False)


def far_tank(t, w, h):
    """The tank from the freight yard behind it, on a summer evening, and a man looking up at it."""
    cam = Camera(_go((38, 34, 2.0), (35, 31, 2.1), ease(-1, 22, t)), (4, 2, 7.6), 56)
    kids = [_put(W.folk(420, "man", 0, "stand"), 24.5, 17.5, 215), _put(W.wagon(0), 27, 4, 100)]
    m = [W.town(), W.tank(), W.deck(), W.bents(), *[b for b, _ in W.buildings().values()], *kids, _puddles()]
    return K.render(cam, w, h, W.sky("summer"), m, W.lighting("before"), K.Look(t=t, brown=0.0, leak=1.0, lamps=0.0), shade=_summer_shade())


def aftermath(t, w, h):
    """The street a few seconds later, seen along it from an upper window."""
    s = 7.0 + 0.8 * t
    cam = Camera(_go((74, -62, 13.0), (70, -60.5, 12.4), ease(-1, 18, t)), (6, -28, 1.0), 54)
    return _let_go(cam, w, h, t, s, extra=[W.train(62)])


def house(t, w, h):
    """A frame house against the legs of the elevated."""
    c = np.array(W.rail_at(116, 0)[0]) + [1.0, 3.6]
    cam = Camera((c[0] + 15.5 - 0.10 * t, c[1] - 15.5, 3.6), (c[0] - 1.5, c[1], 2.8), 56)
    a = math.radians(W.rail_at(116, 0)[1])
    d, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    b = K.gabled(c - 5.5 * d, c + 5.5 * d, 8.0, 0.0, 5.2, 2.4, (0.40, 0.37, 0.31), (0.15, 0.15, 0.155), K.BOARDS, 77)
    v = b.v - [*c, 0]
    q = np.stack([v[:, :2] @ d, v[:, :2] @ n, v[:, 2]], 1)
    q[:, 1] -= 0.36 * q[:, 2]                                                                # racked over towards the street, one end down
    q[:, 2] = q[:, 2] * 0.86 - 0.17 * (q[:, 0] + 5.5) + 0.3
    v = np.stack([q[:, 0] * d[0] + q[:, 1] * n[0] + c[0], q[:, 0] * d[1] + q[:, 1] * n[1] + c[1], q[:, 2]], 1)
    b = Mesh(v, b.f, b.n, b.c, b.s, b.o, b.m)
    rng = np.random.default_rng(12)
    bits = []
    for _ in range(110):
        x = c + d * rng.normal(0, 6.5) + n * rng.normal(-3.0, 3.0)
        z = 0.5 + 1.4 * rng.random() ** 2
        bits.append(K.of(box((rng.uniform(0.8, 4.0), rng.uniform(.10, .3), rng.uniform(.04, .12)), (0, 0, 0), np.array((0.42, 0.39, 0.32)) * rng.uniform(0.4, 1.05)), K.STAINED).moved(rotation(rng.uniform(0, 360), rng.normal(0, 20), rng.normal(0, 14)), (*x, z)))
    men = _wading(t, [(*(c - 8.0 * n + 3 * d), math.degrees(a) + 80, "point"), (*(c - 7.0 * n - 1.5 * d), math.degrees(a) + 95, "bend"), (*(c - 6.6 * n + 6 * d), math.degrees(a) + 130, "bend")], 680)
    return _let_go(cam, w, h, t, LATE, extra=[b, *bits, *men], sag=0.0, wreck=False)


def morning(t, w, h):
    """The next day: hoses, and the harbour gone brown."""
    cam = Camera(_go((-40, -84, 44), (-26, -92, 47), ease(-1, 20, t)), (22, 22, 0), 52)
    spots = [(20, -30, 100, "carry"), (8, -26, 40, "carry"), (36, -20, 170, "stand"), (30, 8, 90, "carry"), (-10, -24, 60, "stand"), (44, 6, 200, "stand"), (4, 24, 280, "carry"), (16, 28, 250, "stand")]
    return _let_go(cam, w, h, t, LATE, extra=_wading(t, spots, 660), sag=1.0, harbour=0.75, stiff=0.6)


@lru_cache(maxsize=1)
def _park():
    from videos.lastten.vasa.world import tree
    rng = np.random.default_rng(5)
    k = [W.ground(True), W.harbour(), W.houses(), W.far_shore()]
    for x, y in [(-58 + 13 * i, 44 + 1.6 * i) for i in range(9)] + [(-70 + 15 * i, -4 - 0.0 * i) for i in range(3)] + [(62, -8), (74, 6), (80, 26)]:
        m = tree(rng, (x, y, 0), rng.uniform(6.5, 9.5), "oak")
        m.m[:] = 0
        m.c = m.c * 1.7 + 0.015
        k.append(m)
    dirt = K.flat([(-24, -6)] + [(-24 + 30 * math.cos(a), -6 + 30 * math.sin(a)) for a in np.linspace(math.radians(2), math.radians(88), 16)], 0.05, (0.36, 0.23, 0.14), K.YARD)
    k.append(dirt)
    k.append(K.flat([(-23, -4.5), (-6, -4.4), (-6, 12), (-22.4, 12.5)], 0.07, (0.135, 0.185, 0.07), K.GRASS))
    for x in (-33, -30, -27, -24):                                                         # the backstop
        k.append(W._rod((x, -9, 0), (x, -9, 6), 0.05))
    for z in (0.1, 2, 4, 6):
        k.append(W._rod((-33, -9, z), (-24, -9, z), 0.03))
    return Mesh.join(*k)


def ballfield(t, w, h):
    """The place as it is: a ball field, the harbour, and, for a moment, the ring that is still under the grass."""
    cam = Camera(_go((40, -62, 26), (30, -66, 30), ease(-1, 22, t)), (0, 10, 0), 50)
    r = W.R * 1.05
    ring = []
    k = ease(7.5, 9.5, t)
    if k > 0:
        th = np.linspace(0, 2 * np.pi * k, 73)
        for a, b in zip(th[:-1], th[1:]):
            ring.append(K.flat([(r * math.cos(a), r * math.sin(a)), (r * math.cos(b), r * math.sin(b)), ((r - .5) * math.cos(b), (r - .5) * math.sin(b)), ((r - .5) * math.cos(a), (r - .5) * math.sin(a))], 0.10, (1.5, 1.0, 0.45), 0))
    sky = W.sky("summer")
    kids = [_put(W.folk(800 + i, "child", 0.3 * math.sin(2 * t + i)), x, y, a) for i, (x, y, a) in enumerate(((-22, -4, 40), (-7, 10, 200), (-4, -3, 160), (12, 20, 220)))]
    return K.render(cam, w, h, sky, [_park(), *ring, *kids], None, K.Look(t=t, lamps=0.0), shade=_park_shade())


@lru_cache(maxsize=1)
def _park_shade():
    from explainer.lastten.render3d import Shade
    m = _park()
    keep = ((np.abs(m.v[:, 0]) < 140) & (np.abs(m.v[:, 1]) < 110) & (m.v[:, 2] > -3))[m.f].all(1)
    return Shade(Mesh(m.v[np.unique(m.f[keep])], np.unique(m.f[keep], return_inverse=True)[1].reshape(-1, 3), m.n[np.unique(m.f[keep])], m.c[np.unique(m.f[keep])], m.s[np.unique(m.f[keep])]), W.sky("summer").arrays()[0], 3000)


# ------------------------------------------------------------------------------------------------------------------ the plan
PLAN = (24.0, -2.0, 232.0)               # what the middle of the frame shows, and how many metres the frame is wide


def on_plan(x, y, frame_width=128 / 9):
    """Where a place lies in a frame that shows ``plan``."""
    k = frame_width / PLAN[2]
    return np.array([(x - PLAN[0]) * k, (y - PLAN[1]) * k, 0.0])


@lru_cache(maxsize=2)
def _sheet(w, h):
    """The engineer's plan as a dark sheet: land, harbour, houses, the elevated; and which building each spot belongs to."""
    from PIL import Image, ImageDraw
    q = 2 * w / PLAN[2]
    px = lambda p: [(w + (x - PLAN[0]) * q, h - (y - PLAN[1]) * q) for x, y in p]
    im, who = Image.new("RGB", (2 * w, 2 * h), (47, 52, 62)), Image.new("L", (2 * w, 2 * h), 0)
    d, e = ImageDraw.Draw(im), ImageDraw.Draw(who)
    a, b = W.resample(W.NORTH_KERB, 1.0), W.resample(W.SOUTH_KERB, 1.0)
    d.polygon(px(np.concatenate([a, b[::-1]])), fill=(62, 67, 78))
    step = 0.25
    x0, y0, nx, ny = PLAN[0] - PLAN[2] / 2 - 2, PLAN[1] - 70, int((PLAN[2] + 4) / step), int(140 / step)
    town = K.heights([W.houses()], x0, y0, step, nx, ny)

    def lay(grid, value):
        g = Image.fromarray(((grid > 2.2) * 255).astype(np.uint8)[::-1]).resize((int(nx * step * q), int(ny * step * q)), Image.BICUBIC).point(lambda v: 255 if v > 127 else 0)
        at = (int(round(w + (x0 - PLAN[0]) * q)), int(round(h - (y0 + ny * step - PLAN[1]) * q)))
        return g, at, value
    shore = np.array(W.SHORE)
    sea = np.concatenate([shore, [[140, shore[-1, 1]], [140, 90], [-120, 90]]])
    d.polygon(px(sea), fill=(24, 40, 58))
    d.polygon(px(W.SLIP), fill=(24, 40, 58))
    g, at, _ = lay(town, 0)
    im.paste((86, 80, 80), at, g)
    who.paste(200, at, g)
    names = list(W.buildings())
    for k, n in enumerate(names, 1):
        g, at, _ = lay(K.heights([W.buildings()[n][0]], x0, y0, step, nx, ny), k)
        im.paste((150, 143, 128), at, g)
        who.paste(k, at, g)
    top = Image.new("RGBA", (2 * w, 2 * h), (0, 0, 0, 0))
    d = ImageDraw.Draw(top)
    s = np.arange(2, 260, 1.0)
    for side in (-3.6, 3.6):
        try:
            d.line(px([W.rail_at(v, side)[0] for v in s]), fill=(70, 140, 128, 235), width=int(0.7 * q), joint="curve")
        except Exception:
            break
    for v in np.arange(3, 255, 2.2):
        d.line(px([W.rail_at(v, -3.6)[0], W.rail_at(v, 3.6)[0]]), fill=(70, 140, 128, 110), width=max(1, int(0.22 * q)))
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255, np.asarray(who.resize((w, h), Image.NEAREST)), np.asarray(top.resize((w, h), Image.LANCZOS), np.float32) / 255


PLAN_FROM = 1.5


def plan(t, w, h):
    """The flood seen from straight above, on the plan, as fast as it went: our own calculation."""
    from scipy.ndimage import gaussian_filter, map_coordinates, maximum_filter
    base, who, top = _sheet(w, h)
    s = t - PLAN_FROM
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    k = PLAN[2] / w
    wx, wy = PLAN[0] + (x + 0.5 - w / 2) * k, PLAN[1] - (y + 0.5 - h / 2) * k
    img = base.copy()
    at = [(wy - W.Y0) / W.STEP - 0.5, (wx - W.X0) / W.STEP - 0.5]
    if s > 0:
        gone, stands = W.flood()["gone"], who > 0
        for q, n in enumerate(W.buildings(), 1):
            if 0 <= gone[n] < s:
                m = who == q
                stands &= ~m
                img[m] = img[m] * 0.0 + np.array((0.16, 0.17, 0.20)) + 0.10 * (((x + y)[m] // max(3, w // 240)) % 2)[:, None]
        d, v = W._frame(s)
        wet = np.maximum(0, map_coordinates(d, at, order=1, mode="constant"))
        fast = map_coordinates(v, at, order=1, mode="constant")
        wet = np.where(stands, 0, np.where(maximum_filter(stands, max(3, int(3.2 / k))), np.maximum(wet, gaussian_filter(maximum_filter(np.where(stands, 0, wet), max(3, int(2.4 / k))), 0.7 / k) * 0.98), wet))
        a = np.clip((wet - 0.03) / 0.12, 0, 1) * ~stands
        f = np.clip(wet / 6.0, 0, 1)[..., None] ** 0.6
        col = np.array((0.30, 0.165, 0.09)) * (1 - f) + np.array((0.66, 0.38, 0.17)) * f
        g = gaussian_filter(wet, 1.2 * w / 960)
        sl = np.clip((np.roll(g, 2, 1) - g + np.roll(g, 2, 0) - g) * 1.4, -0.35, 0.35)[..., None]
        col = np.clip(col * (1 + sl) + 0.05 * np.clip(fast / 10, 0, 1)[..., None], 0, 1)
        edge = np.clip(gaussian_filter(a, 1.6 * w / 960) * (1 - gaussian_filter(a, 1.6 * w / 960)) * 4, 0, 1)[..., None] * np.clip(fast * 0 + 1 - s / 60, 0.3, 1)[..., None]
        img = img * (1 - 0.94 * a[..., None]) + 0.94 * a[..., None] * col
        img = img * (1 - 0.65 * edge) + 0.65 * edge * np.array((1.0, 0.72, 0.36))
    r = np.hypot(wx, wy)
    ring = np.clip(1 - np.abs(r - W.R) / (0.55 * max(1, 960 / w)), 0, 1)[..., None] * (1.0 if s <= 0 else 0.55)
    if s <= 0:
        inside = np.clip((W.R - r) / 0.4, 0, 1)[..., None]
        img = img * (1 - inside) + inside * np.array((0.62, 0.36, 0.16))
    img = img * (1 - ring) + ring * np.array((0.86, 0.90, 0.95))
    img = img * (1 - 0.9 * top[..., 3:]) + 0.9 * top[..., 3:] * top[..., :3]
    y = np.clip(img, 0, 1)                                                                   # so that ``develop`` gives these colours back
    b = 1 - 0.72 * y
    return (1.6 * (np.sqrt(b * b + 1.25 * y) - b)).astype(np.float32)


# --------------------------------------------------------------------------------------------------------------- a look at it
LOOK_AT = {noon: (0, 14), burst: (1, 2.2, 4, 7), spread: (1, 5, 11), building: (4,), six_inches: (1, 7), ship_in: (3,), seams: (3,), painted: (0.5, 5, 10), night_ship: (4,), lunch: (3,), gatherers: (3,),
           window: (2, 10, 12, 16), track: (0.5, 2.5, 6), cadets: (3,), dusk: (4,), digging: (3,), far_tank: (3,), aftermath: (1, 9), house: (3,), morning: (4,), ballfield: (3, 11), plan: (0.5, 3.5, 6.5, 11.5, 21.5)}


def main(names=(), w=960, h=540, path="renders/molasses_shots.jpg") -> None:
    import time

    from PIL import Image, ImageDraw

    from explainer.lastten.render3d import develop
    cells = []
    for f, ts in LOOK_AT.items():
        if names and f.__name__ not in names:
            continue
        for t in ts:
            a = time.time()
            im = Image.fromarray(develop(f(t, w, h), vignette=0.16, grain=0.007, seed=1, bloom=0.5)[..., :3])
            ImageDraw.Draw(im).text((8, 6), f"{f.__name__} t={t}  {time.time() - a:.1f} s", fill=(255, 235, 120))
            print(f.__name__, t, round(time.time() - a, 1), flush=True)
            cells.append(im.resize((640, 360)))
    out = Image.new("RGB", (3 * 644, 364 * math.ceil(len(cells) / 3)), (12, 14, 20))
    for i, c in enumerate(cells):
        out.paste(c, (644 * (i % 3), 364 * (i // 3)))
    out.save(path, quality=88)


if __name__ == "__main__":
    import sys
    main(sys.argv[1:])

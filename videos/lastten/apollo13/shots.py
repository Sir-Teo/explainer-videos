"""The moving pictures: each a function ``shot(t, w, h)`` of seconds since it began.  See world.py for what is made up in them.
``python -m videos.lastten.apollo13.shots [names]`` draws a sheet of them."""

from __future__ import annotations

from dataclasses import replace
from functools import lru_cache

import numpy as np

from explainer.lastten import apollo as A
from explainer.lastten.heavens import EARTH, Body, facing, gas, heavens, motes, unit
from explainer.lastten.render3d import Camera, Mesh, Shade, box, draw_mesh, puff, rotation
from videos.lastten.apollo13 import compute as C
from videos.lastten.apollo13.world import (EVENING, INSIDE, LAMPS, MORNING, NOON, aim, carrier, cape, earth, ease, helicopter, loose, men, moon, over_moon, pacific, pad, screens, shake, ship)

DRAWN_WITH = ("heavens", "heavens_data", "apollo", "brush", "sea")
UP = np.array([0.0, np.cos(np.radians(92)), np.sin(np.radians(92))])        # out of the hole in the drum
HOLE = np.array([-1.8, 0.0, 0.0]) + 1.7 * UP


# ---------------------------------------------------------------------------------------------------------- on the way to the Moon
def coast(t, w, h):
    """Two ships nose to nose, and the Earth far behind them."""
    s = (0.55, -0.62, 0.42)
    cam = aim((17.0 - 0.18 * t, -15.0 - 0.10 * t, 5.0 + 0.05 * t), (1.6, 0.6, 0.6), 50)
    img = heavens(cam, w, h, s, [earth((-1.0, 1.02, -0.07), big=2.0)])
    ship(img, cam, "stack", s)
    return img


def side(t, w, h):
    """The whole of it from beside, to point at."""
    s = (0.30, -0.80, 0.52)
    cam = aim((2.0, -27.0, 6.0 + 0.02 * t), (2.0, 0, 0.35), 38)
    img = heavens(cam, w, h, s, [], 0.8)
    ship(img, cam, "stack", s)
    return img


def passing_by(t, w, h):
    """Close along Aquarius and Odyssey."""
    s = (0.62, -0.60, 0.50)
    x = 9.0 - 0.75 * t
    cam = aim((x + 1.5, -7.2, 3.6), (x - 2.0, 0, 0.3), 52)
    img = heavens(cam, w, h, s, [])
    ship(img, cam, "stack", s)
    return img


def _burst(img, cam, s):
    """The wall flies off, and what was behind it: ``s`` seconds after."""
    if s <= 0:
        return
    rng = np.random.default_rng(55)
    n = 1500
    d = rng.standard_normal((n, 3)) * 0.42 + UP * 1.0
    v = rng.uniform(1, 13, n)
    p = HOLE + d * (v * s)[:, None]
    fade = np.exp(-s / 5.0)
    motes(img, cam, p, 0.30 + 0.75 * s, (0.80, 0.88, 1.0), 0.030 * fade * np.exp(-s * 0.25) / (1 + 0.55 * s) ** 1.2)
    bits = rng.standard_normal((520, 3)) * 0.38 + UP
    q = HOLE + bits * (rng.uniform(1.5, 17, 520) * s)[:, None]
    flick = 0.5 + 0.5 * np.sin(rng.uniform(5, 17, 520) * s + rng.uniform(0, 6, 520))
    motes(img, cam, q, 0.030, (1.0, 0.90, 0.70), 1.8 * flick * fade, 0.8)
    if s < 0.5:
        motes(img, cam, HOLE[None], 1.6 + 4 * s, (1.0, 0.75, 0.45), 1.4 * np.exp(-s * 9))


def bang(t, w, h, at: float = 2.0):
    """The wall goes."""
    sun = (0.18, -0.55, 0.80)
    s = t - at
    cam = aim(np.array([-11.5 + 0.12 * t, -15.0, 9.5]) + shake(9 * t, 0.10 * float(np.exp(-max(0, s) * 1.6)) if s > 0 else 0), (-0.6, 0.4, 1.4 + 0.5 * float(ease(at, at + 3, t))), 50)
    img = heavens(cam, w, h, sun, [earth((0.75, 1.0, -0.35), big=1.4)])
    if s <= 0:
        ship(img, cam, "stack", sun)
        return img
    kick = 5.0 * (1 - np.exp(-s * 0.45)) * 0.8
    m = A.stack(True).moved(rotation(-0.5 * kick, 0.9 * kick, 0.35 * kick), (0, 0, -0.10 * s))
    loose(img, cam, m, sun)
    p = A.wall()
    turn = rotation(38 * s, 95 * s, 21 * s)
    loose(img, cam, p.moved(turn, HOLE + UP * (0.35 + 9.0 * s) + np.array([-3.4, -1.0, 0]) * s * 0.7), sun, shadows=False)
    _burst(img, cam, s)
    gas(img, cam, s, HOLE, UP + np.array([-0.15, -0.1, 0]), speed=6.0, wide=0.6, life=9.0, thick=0.8 * float(ease(0, 1.5, s)), start=0.0)
    return img


def bleeding(t, w, h):
    """Some minutes later: the drum with its side open, and the last of the oxygen going."""
    s = (0.10, -0.42, 0.88)
    cam = aim((15.0 - 0.15 * t, -19.0, 3.0 + 0.12 * t), (-0.6, 0, 3.0), 52)
    img = heavens(cam, w, h, s, [earth((-1.0, 1.0, 0.16), big=1.7)])
    m = A.stack(True).moved(rotation(0, 0.8 * np.sin(0.35 * t), 1.6 * np.sin(0.23 * t)))
    loose(img, cam, m, s, light=0.95)
    gas(img, cam, 40 + t, HOLE + np.array([0, 0, -0.3]), UP + np.array([-0.35, 0.05, 0]), speed=2.6, wide=0.62, life=15.0, thick=1.25, n=1300)
    return img


# ------------------------------------------------------------------------------------------------------------------- from inside
def _pane(w, h, cx, cy, a, b, tilt=0.0, n=3.2):
    """How far inside a window's edge each pixel is (above zero: outside), in halves of the picture's height."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    x, y = (x + 0.5 - w / 2) / (h / 2) - cx, (h / 2 - y - 0.5) / (h / 2) - cy
    c, s = np.cos(np.radians(tilt)), np.sin(np.radians(tilt))
    u, v = np.abs(c * x + s * y) / a, np.abs(-s * x + c * y) / b
    return ((u ** n + v ** n) ** (1 / n) - 1) * min(a, b)


def framed(img, d, lamp=(0.10, 0.105, 0.12), rim=0.055, glow=(0.0, 0.0, 0.0)):
    """The picture through a window: a dark cabin round it, a metal rim that catches a little light."""
    h, w = d.shape
    px = 2.0 / h
    inside = np.clip(0.5 - d / px, 0, 1)[..., None]
    y = np.linspace(1, -1, h, dtype=np.float32)[:, None]
    edge = np.clip(0.5 - (d - rim) / px, 0, 1)
    gx, gy = np.gradient(d)
    ln = np.sqrt(gx * gx + gy * gy) + 1e-6
    lit = 0.35 + 0.65 * np.clip(gx / ln * 0.8 + gy / ln * 0.45, 0, 1)                        # light from the lower right, where the panel is
    near = np.exp(-np.clip(d, 0, None) * 2.2)
    wall = (np.array(lamp, np.float32) * (0.22 + 0.25 * (1 - y))[..., None] * (0.35 + 0.65 * near)[..., None]) + np.asarray(glow, np.float32) * near[..., None]
    ring = np.array([0.20, 0.205, 0.22], np.float32) * (lit * (1 - np.abs(d / rim * 2 - 1) ** 3 * 0.6))[..., None]
    out = wall * (1 - edge[..., None]) + ring * edge[..., None]
    return (img * inside + out * (1 - inside)).astype(np.float32)


def window(t, w, h):
    """Out of Odyssey's window: something is going past."""
    s = (-0.35, 0.75, 0.55)
    cam = aim((0, 0, 0), (0.10 * np.sin(0.05 * t), 1.0, 0.16 + 0.03 * np.sin(0.21 * t)), 62, 2.0 * np.sin(0.13 * t))
    img = heavens(cam, w, h, s, [earth((-0.42, 1.0, 0.02), big=1.6)])
    grow = float(ease(0.0, 3.0, t))
    gas(img, cam, 60 + t, (-4.6, 3.4, -2.6), (0.62, 0.42, 0.55), speed=1.5, wide=0.50, life=14.0, thick=0.06 + 0.72 * grow, n=1500, seed=8)
    d = _pane(w, h, 0.02, 0.02, 1.02, 0.80, -6)
    return framed(img, d, glow=np.array([0.012, 0.016, 0.022]) * grow)


@lru_cache(maxsize=4)
def _drops(w, h, seed=2):
    """Water on the inside of a pane: for each pixel, where it looks instead, and how much of a drop's bright edge it has."""
    rng = np.random.default_rng(seed)
    dx, dy, edge = np.zeros((h, w), np.float32), np.zeros((h, w), np.float32), np.zeros((h, w), np.float32)
    for k in range(900):
        r = h * 0.0045 * (1 + rng.pareto(2.4))
        r = min(r, h * 0.034)
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        x0, x1, y0, y1 = int(max(0, x - r - 1)), int(min(w, x + r + 2)), int(max(0, y - 1.25 * r - 1)), int(min(h, y + 1.25 * r + 2))
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1]
        u, v = (xx + 0.5 - x) / r, (yy + 0.5 - y) / (1.2 * r)
        q = np.sqrt(u * u + v * v)
        m = q < 1
        dx[y0:y1, x0:x1] = np.where(m, -u * r * 7, dx[y0:y1, x0:x1])
        dy[y0:y1, x0:x1] = np.where(m, -v * r * 7, dy[y0:y1, x0:x1])
        e = np.clip(1 - np.abs(q - 0.86) / 0.16, 0, 1) * (0.35 + 0.65 * np.clip(0.6 * v - 0.5 * u, 0, 1))
        edge[y0:y1, x0:x1] = np.where(m, e, edge[y0:y1, x0:x1])
    return dx, dy, edge


def wet(t, w, h):
    """The same window on the way home: running with water, and the Moon behind it getting smaller."""
    from scipy.ndimage import gaussian_filter, map_coordinates
    s = (0.72, -0.62, 0.30)
    cam = aim((0, 0, 0), (0.05 * np.sin(0.06 * t), 1.0, 0.05), 46, 1.5 * np.sin(0.1 * t))
    img = heavens(cam, w, h, s, [moon((0.12, 1.0, 0.09), 13_500 + 90 * t, -8, 60)], 0.8)
    soft = np.stack([gaussian_filter(img[..., c], h * 0.010) for c in range(3)], -1)
    dx, dy, e = _drops(w, h)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    seen = np.stack([map_coordinates(img[..., c], [yy + dy, xx + dx], order=1, mode="nearest") for c in range(3)], -1)
    on = (e > 0) | (dx != 0) | (dy != 0)
    out = np.where(on[..., None], 0.75 * seen + e[..., None] * np.array([0.10, 0.12, 0.15]) + 0.004, 0.72 * soft + 0.18 * img + np.array([0.010, 0.013, 0.018]))
    return framed(out.astype(np.float32), _pane(w, h, 0.0, 0.0, 1.05, 0.80, 4), lamp=(0.045, 0.055, 0.075))


# -------------------------------------------------------------------------------------------------------------------- the ground
def pad_evening(t, w, h):
    """The rocket on its pad in the evening, under lamps, breathing cold oxygen."""
    cam = aim((-330, -470 + 1.5 * t, 30 + 0.5 * t), (6, 0, 74), 26)
    img = cape(cam, w, h, EVENING)
    m = pad()
    draw_mesh(img, cam, m, LAMPS, 2)
    rng = np.random.default_rng(3)
    for k in range(46):
        a = (t / 5.0 + k / 46) % 1.0
        z = 24.5 + (52, 73, 88)[k % 3]
        puff(img, cam, (-6 - 34 * a + rng.normal(0, 1.5), rng.normal(0, 2.0), z - 5 * a + rng.normal(0, 1.2)), 2.5 + 11 * a, (0.75, 0.74, 0.76), 0.30 * (1 - a) * min(1, 8 * a))
    return img


def pad_near(t, w, h):
    """Up the side of it, to where the ship stands."""
    cam = aim((-62, -74 + 0.6 * t, 118 + 0.5 * t), (3, 0, 113 + 0.35 * t), 42)
    img = cape(cam, w, h, EVENING)
    draw_mesh(img, cam, pad(), LAMPS, 2)
    rng = np.random.default_rng(9)
    for k in range(40):
        a = (t / 4.0 + k / 40) % 1.0
        puff(img, cam, (-4 - 16 * a + rng.normal(0, 0.8), -3 + rng.normal(0, 1.0), 24.5 + 84 - 3 * a + rng.normal(0, 0.8)), 1.2 + 6 * a, (0.78, 0.78, 0.80), 0.30 * (1 - a) * min(1, 8 * a))
    return img


def liftoff(t, w, h):
    """Eleventh of April: off it goes."""
    z = 0.5 * 2.6 * max(0.0, t - 1.0) ** 2
    cam = aim((-420, -640, 16), (0, 0, 60 + 0.85 * z), 32)
    sh = shake(6 * t, 0.7)
    cam = aim(np.array(cam.eye), np.array(cam.look) + sh, 32)
    img = cape(cam, w, h, NOON)
    draw_mesh(img, cam, A.tower().moved(None, (0, 0, 24.5)), NOON, 2)
    rng = np.random.default_rng(1)
    rocket = A.saturn().moved(None, (0, 0, 24.5 + z))
    for k in range(260):                                                 # smoke along the ground
        born = 4.2 * k / 260 - 1.0
        s = t - born
        if s <= 0 or t < 0.2:
            continue
        side_ = 1 if k % 2 else -1
        x = side_ * (14 + 62 * s ** 0.72 * rng.uniform(0.4, 1.1)) + rng.normal(0, 6)
        puff(img, cam, (x, rng.normal(0, 22), 6 + 9 * s ** 0.8 * rng.uniform(0.2, 1.2)), 11 + 13 * s ** 0.75, tuple(np.array([0.92, 0.88, 0.84]) * rng.uniform(0.72, 1.05)), 0.34)
    draw_mesh(img, cam, rocket, NOON, 2)
    q = rng.uniform(0, 1, 420)
    long = 14 + min(120, 0.9 * z + 60 * min(1, t))
    p = np.stack([rng.normal(0, 1, 420) * (2.4 + 9 * q), rng.normal(0, 1, 420) * (2.4 + 9 * q), 24.5 + z - 6 - long * q - 6 * ((3 * t + 9 * rng.uniform(0, 1, 420)) % 1)], -1)
    p[:, 2] = np.maximum(p[:, 2], 3.0)
    motes(img, cam, p, 3.2 + 6 * q, np.stack([np.ones_like(q), 0.72 - 0.34 * q, 0.36 - 0.28 * q], -1), 0.55 * (1 - 0.8 * q))
    return img


def _room(t, w, h, cam, uneasy, wrong):
    img = np.empty((h, w, 3), np.float32)
    img[:] = (0.02, 0.02, 0.02)
    m = Mesh.join(A.control(0.5 if wrong else 0.0), men(t, uneasy))
    draw_mesh(img, cam, Mesh.join(m, screens(wrong)), INSIDE, 2, fog=False)
    return img


def room(t, w, h):
    """Mission Control, a quiet evening."""
    return _room(t, w, h, aim((-5.2 + 0.10 * t, 3.4 - 0.10 * t, 2.65), (9.0, -0.6, 0.35), 56), 0.0, False)


def room_uneasy(t, w, h):
    """The same room, and nobody is leaning back."""
    return _room(t, w, h, aim((-3.4 + 0.08 * t, -4.6 + 0.12 * t, 2.35), (8.0, 1.4, 0.1), 50), 1.0, True)


def room_low(t, w, h):
    """Among the desks."""
    return _room(t, w, h, aim((0.9, -7.4 + 0.10 * t, 1.55), (5.8, 1.5, 0.55), 46), 0.8, True)


# ------------------------------------------------------------------------------------------------------------------ the lifeboat
def lifeboat(t, w, h):
    """Aquarius, close."""
    s = (0.55, -0.70, 0.45)
    cam = aim((13.0 - 0.10 * t, -8.8, 1.5 + 0.05 * t), (6.2, 0, 0.2), 52)
    img = heavens(cam, w, h, s, [])
    ship(img, cam, "torn", s)
    return img


def dark_ship(t, w, h):
    """Odyssey with nothing on, in front of nothing."""
    s = (-0.55, -0.12, 0.66)
    cam = aim((6.0 - 0.10 * t, -12.0, 2.2), (0.6, 0, 0.2), 50)
    img = heavens(cam, w, h, s, [])
    ship(img, cam, "torn", s, light=0.9)
    return img


def _flame(img, cam, t, power=1.0):
    """The lander's engine: next to nothing to see in space, a glow in the bell and a faint fan."""
    a = np.radians(60)
    at = np.array([A.NOSE + 5.75, 0, 0])
    rng = np.random.default_rng(6)
    q = rng.uniform(0, 1, 500) ** 1.4
    r = 0.55 + 4.2 * q
    b = rng.uniform(0, 2 * np.pi, 500)
    k = rng.uniform(0, 1, 500) ** 0.5
    p = at + np.stack([9 * q, r * k * np.cos(b + a), r * k * np.sin(b)], -1)
    motes(img, cam, p, 0.35 + 1.2 * q, (1.0, 0.72, 0.52), power * 0.028 * (1 - q) ** 1.5 * (0.9 + 0.2 * rng.uniform(0, 1, 500)))
    motes(img, cam, at[None] - [[0.3, 0, 0]], 0.55, (1.0, 0.62, 0.34), 1.7 * power)


def burn(t, w, h):
    """The engine meant for landing pushes all of them round the Moon."""
    s = (0.30, -0.75, 0.55)
    cam = aim((15.5, -17.0 - 0.1 * t, 4.0), (3.6, 0, 0.4), 50)
    img = heavens(cam, w, h, s, [moon((-1.0, 0.75, 0.24), 38_000 - 200 * t, 0, -40)])
    ship(img, cam, "torn", s)
    _flame(img, cam, t, float(ease(1.5, 2.6, t)))
    return img


def far_side(t, w, h):
    """The far side of the Moon from 250 kilometres up, near the edge of its night."""
    b, s = over_moon(-9.0, 168.0 - 0.055 * t)
    cam = aim((0, 0, 0), (-1.0, 0.03, -0.66), 58)
    return 1.15 * heavens(cam, w, h, s, [b], 0.7)


def far_on(t, w, h):
    """Farther on, over Tsiolkovsky's dark floor."""
    b, s = over_moon(-13.0, 143.5 - 0.055 * t)
    cam = aim((0, 0, 0), (-1.0, -0.42, -0.62), 54)
    return 0.95 * heavens(cam, w, h, s, [b], 0.7)


def earthrise(t, w, h):
    """And round the edge of it, home."""
    b, s = over_moon(-4.0, 103.0 - 0.055 * t, 900.0)
    up = 0.028 + 0.0046 * t
    horizon = -np.arccos(b.radius / np.linalg.norm(b.at))
    e = horizon + up
    d = (-np.cos(e), 0.10, np.sin(e))
    cam = aim((0, 0, 0), (-1.0, 0.02, np.tan(horizon) - 0.005), 26)
    turn_to = Body("earth", tuple(unit(d) * 3.9e8), EARTH, facing(-5, -40, -unit(d), (0, 1, 0)))
    return heavens(cam, w, h, s, [turn_to, b], 0.6)


def homeward(t, w, h):
    """Both ships dark, the Moon behind, a long way to go."""
    s = (0.35, -0.55, 0.62)
    cam = aim((20.0, -12.0 + 0.15 * t, 3.5), (0.8, 0.2, 0.4), 48)
    img = heavens(cam, w, h, s, [moon((-1.0, 0.92, 0.05), 24_000 + 150 * t, -5, 40)])
    ship(img, cam, "torn", s)
    return img


# ------------------------------------------------------------------------------------------------------------------ the last morning
def drifting(t, w, h):
    """The drum, let go: it turns, and there is the hole."""
    s = (-0.35, -0.72, 0.60)
    cam = aim((-3.0, -15.0 - 0.45 * t, 5.0), (-2.4, 0, 0.6), 40)
    img = heavens(cam, w, h, s, [earth((0.62, 1.0, -0.32), 66_000, 5, 80)])
    m = A.drum(True)
    c = np.array([2.2, 0, 0])
    r = rotation(-14 - 1.0 * t) @ np.array([[1, 0, 0], [0, np.cos(q := np.radians(-8 + 6.4 * t)), -np.sin(q)], [0, np.sin(q), np.cos(q)]])
    m = m.moved(None, tuple(c)).moved(r, (-2.2, 0, 0))
    loose(img, cam, m, s, blue=0.25)
    rng = np.random.default_rng(2)
    bits = rng.normal(0, 1, (70, 3)) * [4, 3, 3] + [0, -1, 1]
    motes(img, cam, bits * (1 + 0.02 * t), 0.02, (1, 0.95, 0.85), 1.2 * (0.5 + 0.5 * np.sin(rng.uniform(1, 5, 70) * t + rng.uniform(0, 6, 70))), 0.7)
    return img


def nearing(t, w, h):
    """The Earth, no longer small."""
    s = (0.40, -0.62, 0.45)
    cam = aim((19.0, -13.0 + 0.12 * t, 3.5), (0.8, 0.6, 0.6), 48)
    img = heavens(cam, w, h, s, [earth((-1.0, 0.62, 0.10), 74_000 - 260 * t, -10, 110)])
    ship(img, cam, "torn", s)
    return img


def seam(t, w, h):
    """Where the cabin sits on the drum, with the torn side above."""
    s = (0.30, -0.45, 0.80)
    cam = aim((3.6 - 0.14 * t, -5.4, 4.6), (-0.5, 0, 0.75), 50)
    img = heavens(cam, w, h, s, [])
    ship(img, cam, "torn", s)
    return img


def farewell(t, w, h):
    """Aquarius, let go, and the Earth filling half the sky."""
    s = (-0.25, -0.70, 0.52)
    cam = aim((-10.0, -11.0, 3.6), (3.4 + 0.25 * t, 0.6, 0.0), 46)
    img = heavens(cam, w, h, s, [earth((0.75, 1.0, -0.42), 19_000, -18, 95)], 0.7)
    m = A.lander()
    c = np.array([-3.4, 0, 0])
    m = m.moved(None, tuple(c)).moved(rotation(6 + 1.6 * t, 2.0 * t * 0.5, 38), (4.0 + 0.55 * t, 0.10 * t, 0.05 * t))
    loose(img, cam, m, s, blue=0.8)
    return img


def alone(t, w, h):
    """The capsule by itself, falling towards the night side."""
    s = (0.70, -0.45, 0.45)
    cam = aim((7.5, -9.5, 2.6 + 0.05 * t), (1.2, 0.4, 0.0), 44)
    img = heavens(cam, w, h, s, [earth((-0.62, 1.0, -0.52), 9300 - 60 * t, -20, 150)], 0.8)
    ship(img, cam, "capsule", s, blue=0.6)
    return img


def entry(t, w, h):
    """Into the air, bottom first."""
    alt = 70_000.0
    d = np.array([0.0, 0.0, -1.0])
    turn = facing(-24, 165, (0, 0, 1), (0, 1, 0))
    b = Body("earth", (0, 0, -(EARTH + alt)), EARTH, turn)
    s = unit((0.98, 0.18, 0.03))
    sh = shake(11 * t, 0.05 + 0.05 * float(ease(0, 6, t)))
    cam = aim(np.array((-13.5, -11.0, 3.2)) + sh, (-0.8, 0, 0.9), 46)
    img = heavens(cam, w, h, s, [b], 0.8)
    k = float(ease(0.0, 7.0, t))
    look = rotation(0, 12)                                                       # flying to +x: the shield ahead, the nose behind
    flip = np.array([[-1.0, 0, 0], [0, -1, 0], [0, 0, 1]])
    m = A.capsule(True).moved(look @ flip)
    hot = np.array([1.0, 0.50, 0.20])
    sky = replace(A.space((0.95, -0.1, 0.05), 0.55 + 1.5 * k), light=tuple(1.5 * k * hot + 0.05), shade=tuple(0.03 + 0.10 * k * hot))
    n = 1100
    rng = np.random.default_rng(12)
    age = (rng.uniform(0, 1, n) + t * rng.uniform(0.9, 1.6, n)) % 1.0
    a = rng.uniform(0, 2 * np.pi, n)
    r = 1.95 + 0.6 * age + 0.35 * rng.normal(0, 1, n) * (0.3 + age)
    p = np.stack([0.4 - 26 * age ** 1.25, r * np.cos(a) * (1 - 0.35 * age), r * np.sin(a) * (1 - 0.35 * age)], -1) @ look.T
    wake = np.stack([np.ones(n), 0.62 - 0.38 * age, 0.36 - 0.24 * age], -1)
    motes(img, cam, p, 0.55 + 1.5 * age, wake, k * 0.050 * (1 - age) ** 1.4)
    draw_mesh(img, cam, m, sky, 2, fog=False)
    q = rng.uniform(0, 1, 420) ** 0.5
    b2 = rng.uniform(0, 2 * np.pi, 420)
    front = np.stack([0.62 - 0.42 * q ** 2, 2.05 * q * np.cos(b2), 2.05 * q * np.sin(b2)], -1) @ look.T
    motes(img, cam, front, 0.42, (1.0, 0.74, 0.48), k * 0.050)
    sparks = (rng.uniform(0, 1, 90) + t * 1.9) % 1.0
    c = rng.uniform(0, 2 * np.pi, 90)
    motes(img, cam, np.stack([-34 * sparks, (1.9 + 1.5 * sparks) * np.cos(c), (1.9 + 1.5 * sparks) * np.sin(c)], -1) @ look.T, 0.05, (1.0, 0.75, 0.4), k * 1.7 * (1 - sparks), 0.8)
    return img


# -------------------------------------------------------------------------------------------------------------------- the Pacific
def _clouds(img, cam, t, seed=0, n=16, near=2600, far=9000, base=700, spread=0.9):
    """Fair-weather cumulus, a few heaps of soft patches each, far ones first."""
    rng = np.random.default_rng(500 + seed)
    f = np.array(cam.look) - np.array(cam.eye)
    head = np.arctan2(f[1], f[0])
    heaps = sorted(((rng.uniform(near, far), head + rng.uniform(-spread, spread), rng.uniform(0.6, 1.5), int(rng.integers(1 << 30))) for _ in range(n)), key=lambda q: -q[0])
    for d, a, big, s in heaps:
        r2 = np.random.default_rng(s)
        x, y = cam.eye[0] + d * np.cos(a) + 5 * t, cam.eye[1] + d * np.sin(a)
        fade = np.exp(-d / 15000)
        patches = sorted(((r2.normal(0, 230 * big), r2.normal(0, 120 * big), abs(r2.normal(0, 110 * big))) for _ in range(34)), key=lambda q: q[2])
        for u, v, z in patches:
            lit = 0.62 + 0.38 * np.clip((z / (150 * big)) + 0.15 * np.sign(u * np.cos(a + 1.57) * 0.72), 0, 1)
            col = np.array([1.02, 0.97, 0.92]) * lit * fade + np.array([0.80, 0.83, 0.88]) * (1 - fade)
            puff(img, cam, (x - u * np.sin(a), y + u * np.cos(a), base + z), (105 + 70 * r2.random()) * big * (1 - 0.25 * z / (200 * big)), tuple(col), 0.42)


def _sea(cam, w, h, t, sky=MORNING, rough=0.40, foam=()):
    from explainer.lastten.sea import Sea, Water
    return Sea(cam, w, h, sky, Water(time=t, wind=60, rough=rough, deep=(0.010, 0.060, 0.110), foam=list(foam), seed=4))


def empty_sky(t, w, h):
    """The sea where they ought to come down, and nothing above it."""
    cam = aim((0, 0, 17), (1000, -260, 175 + 1.0 * t), 50)
    img = _sea(cam, w, h, t).surface()
    _clouds(img, cam, t, 3)
    return img


@lru_cache(maxsize=1)
def _three():
    """The capsule under its three parachutes, hanging from the origin."""
    k = []
    for q, (a, lean) in enumerate(((90, 15.5), (212, 16.5), (330, 15.0))):
        d = np.array([np.sin(np.radians(lean)) * np.cos(np.radians(a)), np.sin(np.radians(lean)) * np.sin(np.radians(a)), np.cos(np.radians(lean))])
        k.append(A.canopy((0, 0, 0), d, 12.7, 1.0, q))
    up = rotation(0, 90)                                                        # nose up
    k.append(A.capsule(True, False).moved(rotation(20) @ up, (0, 0, -3.4)))
    return Mesh.join(*k)


def chutes(t, w, h):
    """Three good ones."""
    z = 1500 - 9.0 * t
    sway = rotation(9 * t, 2.2 * np.sin(0.7 * t), 1.8 * np.sin(0.55 * t + 1))
    at = np.array([0.0, 0.0, z])
    cam = aim((-118, -52, z + 16 - 0.8 * t), at + np.array([0, 0, 27]), 54)
    sky = replace(MORNING, cloud_top=780.0, cover=0.42, see=36_000.0)
    img = pacific(cam, w, h, sky)
    draw_mesh(img, cam, _three().moved(sway, at), MORNING, 2, fog=False)
    return img


def chutes_below(t, w, h):
    """From the ship: three small flowers in the morning sky."""
    z = 215 - 8.6 * t
    cam = aim((0, 0, 19), (1150, -90 + 40, 165 - 3.0 * t), 22)
    img = _sea(cam, w, h, t).surface()
    _clouds(img, cam, t, 5, 12, 5000, 14000, 900, 0.4)
    m = _three().moved(rotation(4 * t, 1.6 * np.sin(0.6 * t), 1.4 * np.sin(0.5 * t + 1)), (1150, -90, z))
    draw_mesh(img, cam, m, replace(MORNING, see=90_000.0), 2)
    return img


def splash(t, w, h, at: float = 3.6):
    """Down."""
    s = t - at
    z = -8.6 * s + 2.2 if s < 0 else 2.2 - 0.9 * np.exp(-s * 1.2) * np.cos(2.6 * s) + 0.25 * np.sin(1.1 * s)
    foam = [(0, 0, 9 + 5 * s, 1.0 * max(0, 1 - s / 14))] if s > 0 else []
    cam = aim((-78, -46, 6.0), (0, 0, 13 - 6.0 * float(ease(0.5, at + 2, t))), 50)
    sea = _sea(cam, w, h, t, foam=foam)
    fall = float(ease(0.2, 6.5, s))
    three = _three()
    if s > 0.2:                                                                  # the chutes sink aside, empty
        three = Mesh(three.v.copy(), three.f, three.n, three.c, three.s, three.o, three.m)
        v = three.v
        hi = v[:, 2] > 0.5
        v[hi, 2] = v[hi, 2] * (1 - 0.93 * fall)
        v[hi, 0] += 42 * fall * (v[hi, 2] / 46 + 0.6)
        v[hi, 1] += 26 * fall
    m = three.moved(rotation(20), (0, 0, z))
    sea.mirror(m)
    img = sea.surface()
    _clouds(img, cam, t, 7, 12)
    sea.draw(img, m)
    if s > 0:
        rng = np.random.default_rng(8)
        for k in range(110):
            a, v, u = rng.uniform(0, 2 * np.pi), rng.uniform(2, 7), rng.uniform(4, 11)
            zz = u * s - 4.9 * s * s
            if zz > -0.5:
                puff(img, cam, (2.2 * np.cos(a) + v * s * np.cos(a), 2.2 * np.sin(a) + v * s * np.sin(a), zz), 0.7 + 1.5 * s, (0.92, 0.95, 0.98), 0.55 * max(0, 1 - s / 2.2))
    return img


def afloat(t, w, h):
    """The capsule on the swell, a helicopter over it, the ship on her way."""
    foam = [(0, 0, 12, 0.35)]
    cam = aim((-19, -16, 3.6), (4, 3.5, 5.6), 58)
    sea = _sea(cam, w, h, 20 + t, foam=foam)
    big = carrier().moved(rotation(200), (3600, 1200, 0))
    cap = A.capsule(True, False).moved(rotation(20) @ rotation(0, 90 + 4 * np.sin(0.9 * t), 3 * np.sin(0.7 * t)), (0, 0, -1.0 + 0.22 * np.sin(0.8 * t)))
    heli = helicopter(t, (12 - 0.2 * t, 22, 13.5 + 0.4 * np.sin(0.6 * t)), 205)
    for m in (big, cap, heli):
        sea.mirror(m)
    img = sea.surface()
    _clouds(img, cam, t, 11, 14)
    for m in (big, heli, cap):
        sea.draw(img, m)
    return img


def lovely(t, w, h):
    """The planet."""
    s = (-0.72, -0.62, 0.30)
    cam = aim((0, 0, 0), (1, 0.06, 0.0), 40)
    img = heavens(cam, w, h, s, [earth((1.0, -0.02 - 0.002 * t, -0.04), 27_000 + 160 * t, -16, -165 + 0.35 * t)])
    return 1.1 * img


ALL = {f.__name__: f for f in (coast, side, passing_by, bang, bleeding, window, wet, pad_evening, pad_near, liftoff, room, room_uneasy, room_low, lifeboat, dark_ship, burn, far_side, far_on, earthrise, homeward, nearing, seam, drifting, farewell, alone, entry,
                               empty_sky, chutes, chutes_below, splash, afloat, lovely)}


if __name__ == "__main__":
    import sys
    import time
    from pathlib import Path

    from PIL import Image

    from explainer.lastten.render3d import develop
    names = [n for n in sys.argv[1:] if n in ALL] or list(ALL)
    at = [float(n) for n in sys.argv[1:] if n not in ALL] or [1.0, 6.0]
    W, H = 640, 360
    sheet = Image.new("RGB", (W * 3, H * -(-len(names) * len(at) // 3)))
    for k, (n, t) in enumerate((n, t) for n in names for t in at):
        a = time.time()
        im = Image.fromarray(develop(ALL[n](t, W, H), vignette=0.16, grain=0.007, bloom=0.5)[..., :3])
        print(n, t, round(time.time() - a, 2))
        sheet.paste(im, (k % 3 * W, k // 3 * H))
    Path("renders").mkdir(exist_ok=True)
    sheet.save(f"renders/apollo13_shots{'_' + names[0] if len(names) < len(ALL) else ''}.jpg", quality=90)

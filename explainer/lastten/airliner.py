"""A Boeing 767-200 as a mesh, to scale from its published dimensions: 48.5 m long, 47.6 m across the wings, 5.03 m through the
body, 15.8 m to the top of the fin.  Body axes: x forward, y to the left wing, z up; the origin is in the body's middle.
The paint is plain (white, a red fin and a red line): no airline's marks are drawn."""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from .render3d import Mesh, box, surface

LENGTH, SPAN, BODY = 48.5, 47.6, 5.03
WHITE, RED, GREY, DARK = (0.93, 0.94, 0.95), (0.74, 0.09, 0.10), (0.62, 0.65, 0.69), (0.07, 0.08, 0.10)
WHEELS = -5.6                   # z of the ground under the wheels with the gear down
BELLY = -2.52


def _radius(x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Body radius and the height of its centre line at stations ``x``."""
    nose, tail, r = LENGTH / 2, -LENGTH / 2, BODY / 2
    a = np.clip((nose - x) / 6.6, 0, 1)
    front = r * np.sqrt(np.clip(1 - (1 - a) ** 2.15, 0, 1))
    b = np.clip((x - tail) / 15.5, 0, 1)
    back = r * (0.10 + 0.90 * np.sin(b * np.pi / 2) ** 0.95)
    rad = np.minimum(front, back)
    z = -0.42 * (1 - a) ** 2 * (a < 1) + 1.55 * (1 - b) ** 1.6      # the nose droops a little, the tail sweeps up
    return rad, z


def _paint(lit: bool):
    def color(v):
        c = np.tile(np.array(WHITE), (len(v), 1))
        rad, zc = _radius(v[:, 0])
        up = v[:, 2] - zc
        c[(up < -0.42 * BODY / 2)] = GREY
        c[np.abs(up + 0.12) < 0.17] = RED
        row = (np.abs(up - 0.62) < 0.19) & (v[:, 0] < 17.2) & (v[:, 0] > -16.5)
        c[row & (np.mod(v[:, 0], 0.80) < 0.42)] = (1.55, 1.38, 1.05) if lit else DARK
        # the windscreen: a band that narrows towards the back, with two posts in it
        x, top, foot = v[:, 0], 1.18 - 0.22 * (v[:, 0] - 20.2), 0.46 - 0.05 * (v[:, 0] - 20.2)
        glass = (x > 20.0) & (x < 21.9) & (up > foot) & (up < top) & (np.abs(x - 20.75) > 0.045) & (np.abs(v[:, 1]) > 0.05)
        c[glass] = DARK
        return c
    return color


def _aerofoil(m: int = 15) -> tuple[np.ndarray, np.ndarray]:
    """A closed section, chord 1 (nose at 0), thickness 1: x and z around it."""
    t = np.linspace(0, 1, m) ** 1.6
    half = 5 * (0.2969 * np.sqrt(t) - 0.1260 * t - 0.3516 * t ** 2 + 0.2843 * t ** 3 - 0.1036 * t ** 4)
    return np.concatenate([t[::-1], t[1:]]), np.concatenate([half[::-1], -0.75 * half[1:]])


def _panel(stations, color, shine=0.25, vertical=False) -> Mesh:
    """A wing from ``(leading edge x, span position, height, chord, thickness ratio)`` stations, root to tip."""
    ax, az = _aerofoil()
    rows = []
    for x, s, z, chord, tc in stations:
        px, off = x - chord * ax, chord * tc * az
        rows.append(np.stack([px, off, np.full_like(px, z)], 1) if vertical else np.stack([px, np.full_like(px, s), z + off], 1))
    x, s, z, chord, tc = stations[-1]
    mid = [x - chord * ax, np.zeros_like(ax), np.full_like(ax, z)] if vertical else [x - chord * ax, np.full_like(ax, s), np.full_like(ax, z)]
    rows.append(np.stack(mid, 1))
    return surface(np.array(rows), color, shine)


def _blend(st, n):
    """More stations between the given ones, so that paint and light have something to sit on."""
    st = np.array(st, float)
    t = np.linspace(0, len(st) - 1, n)
    return [tuple(np.interp(k, range(len(st)), st[:, j]) for j in range(st.shape[1])) for k in t]


def _nacelle(y: float) -> list[Mesh]:
    x = np.array([0.0, 0.12, 0.5, 1.3, 2.4, 3.6, 4.6, 5.2])
    r = np.array([1.16, 1.27, 1.37, 1.43, 1.40, 1.24, 1.02, 0.86])
    th = np.linspace(0, 2 * np.pi, 33)
    at = np.array([9.6, y, -3.05])
    ring = lambda xs, rs: np.stack([np.stack([np.full_like(th, a), b * np.cos(th), b * np.sin(th)], 1) for a, b in zip(xs, rs)])  # noqa: E731
    skin = surface(ring(-x, r) + at, WHITE, 0.35, flip=True)
    lip = surface(ring(-np.array([0.0, 0.05, 0.6]), [1.16, 1.10, 1.08]) + at, GREY, 0.3)
    blades = lambda v: np.where((np.mod(np.arctan2(v[:, 2] - at[2], v[:, 1] - y) * 18 / np.pi, 1) < 0.5)[:, None], (0.10, 0.11, 0.13), (0.24, 0.26, 0.30))  # noqa: E731
    fan = surface(ring(-np.array([0.62, 0.62, 0.62]), [1.08, 0.7, 0.30]) + at, blades, 0.1)
    cone = surface(ring(-np.array([0.62, 0.45, 0.25]), [0.30, 0.18, 0.01]) + at, GREY, 0.3)
    tail = surface(ring(-np.array([5.2, 5.6, 6.5]), [0.62, 0.55, 0.12]) + at, DARK, 0.2)
    pylon = box((4.6, 0.36, 1.25), at + np.array([-3.6, 0, 1.55]), WHITE)
    return [skin, lip, fan, cone, tail, pylon]


def _wheel(at, r=0.58, w=0.42) -> Mesh:
    th = np.linspace(0, 2 * np.pi, 21)
    rows = [np.stack([rr * np.cos(th), np.full_like(th, yy), rr * np.sin(th)], 1) for rr, yy in
            ((0.02, -w / 2), (r, -w / 2), (r, w / 2), (0.02, w / 2))]
    return surface(np.array(rows) + np.asarray(at, float), (0.06, 0.06, 0.07), 0.05)


@lru_cache(maxsize=None)
def b767(gear: str = "up", lit: bool = True, turbine: bool = False) -> Mesh:
    """``gear``: 'up', 'main' (the main wheels down, the nose wheel not) or 'down'.  ``lit``: cabin lights on.  ``turbine``: the
    emergency ram-air turbine hanging under the body."""
    parts = []
    xs = LENGTH / 2 - LENGTH * np.concatenate([np.linspace(0, 1, 26)[:-1] ** 2.0 * 0.05, np.linspace(0.05, 0.10, 70)[:-1], np.linspace(0.10, 1, 330)])
    th = np.linspace(0, 2 * np.pi, 201)
    rad, zc = _radius(xs)
    body = np.stack([np.stack([np.full_like(th, x), r * np.cos(th), z + r * np.sin(th)], 1) for x, r, z in zip(xs, np.maximum(rad, 0.01), zc)])
    parts.append(surface(body, _paint(lit), 0.30, flip=True))
    for side in (1, -1):
        wing = _blend([(8.0, 1.8 * side, -1.35, 11.2, 0.145), (3.6, 7.9 * side, -0.72, 7.3, 0.115), (-6.6, 23.8 * side, 1.35, 2.3, 0.10)], 26)
        parts.append(_panel(wing, GREY, 0.30))
        stab = _blend([(-15.6, 1.0 * side, 1.35, 6.4, 0.10), (-21.4, 9.3 * side, 2.35, 2.0, 0.09)], 8)
        parts.append(_panel(stab, GREY, 0.25))
        parts += _nacelle(7.9 * side)
    parts.append(_panel(_blend([(-10.8, 0, 1.6, 10.5, 0.10), (-13.4, 0, 2.6, 8.6, 0.10), (-20.6, 0, 10.9, 3.2, 0.09)], 14), RED, 0.25, vertical=True))
    parts.append(surface(np.stack([np.stack([x + np.zeros(17), 1.9 * np.cos(a := np.linspace(np.pi, 2 * np.pi, 17)), -1.7 + k * 1.35 * np.sin(a)], 1)
                                   for x, k in ((8.5, 0.35), (6, 0.9), (0, 1.0), (-5.5, 0.9), (-8, 0.35))]), GREY, 0.2))
    if gear != "up":
        for side in (1, -1):
            y = 4.65 * side
            parts.append(box((0.34, 0.34, 3.4), (-2.1, y, -3.3), GREY, 0.3))
            parts.append(box((2.0, 0.22, 0.22), (-2.1, y, -5.02), GREY, 0.3))
            parts += [_wheel((-2.1 + dx, y + dy, WHEELS + 0.58)) for dx in (-0.72, 0.72) for dy in (-0.42, 0.42)]
    if gear == "down":
        parts.append(box((0.26, 0.26, 2.6), (17.0, 0, -3.8), GREY, 0.3))
        parts += [_wheel((17.0, dy, WHEELS + 0.48), 0.48, 0.3) for dy in (-0.3, 0.3)]
    if turbine:
        parts.append(box((0.16, 0.16, 1.5), (-4.6, -1.3, -3.4), GREY, 0.3))
        parts.append(box((0.10, 1.35, 0.16), (-4.35, -1.3, -4.15), DARK, 0.2))
    return Mesh.join(*parts)

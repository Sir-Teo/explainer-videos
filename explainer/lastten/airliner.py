"""A Boeing 767-200 as a mesh, to scale from its published dimensions: 48.5 m long, 47.6 m across the wings, 5.03 m through the
body, 15.8 m to the top of the fin.  Body axes: x forward, y to the left wing, z up; the origin is in the body's middle.
The paint is plain (white, a red fin and a red line): no airline's marks are drawn.  Windows, doors, the windscreen and the joints
of the skin are painted pixel by pixel (``render3d._paint``), so they stay sharp however near the camera comes."""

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
    a = np.clip((nose - x) / 8.2, 0, 1)
    front = r * np.clip(1 - (1 - a) ** 2.05, 0, 1) ** 0.60
    b = np.clip((x - tail) / 16.5, 0, 1)
    back = r * (0.09 + 0.91 * np.sin(b * np.pi / 2) ** 0.95)
    rad = np.minimum(front, back)
    z = -0.62 * (1 - a) ** 1.8 * (a < 1) + 1.60 * (1 - b) ** 1.6      # the nose droops a little, the tail sweeps up
    return rad, z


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
    m = surface(np.array(rows), color, shine)
    if vertical:
        return m
    span = np.array([abs(q[1]) for q in stations] + [abs(stations[-1][1])])
    return m.painted("wing", np.stack([np.tile(ax, len(span)), np.repeat(span, len(ax)), np.zeros(len(ax) * len(span))], 1))


def _blend(st, n):
    """More stations between the given ones, so that paint and light have something to sit on."""
    st = np.array(st, float)
    t = np.linspace(0, len(st) - 1, n)
    return [tuple(np.interp(k, range(len(st)), st[:, j]) for j in range(st.shape[1])) for k in t]


def _nacelle(y: float, turn: float = 0.0) -> list[Mesh]:
    x = np.array([0.0, 0.12, 0.5, 1.3, 2.4, 3.6, 4.6, 5.2])
    r = np.array([1.16, 1.27, 1.37, 1.43, 1.40, 1.24, 1.02, 0.86])
    th = np.linspace(0, 2 * np.pi, 33)
    at = np.array([9.6, y, -3.05])
    ring = lambda xs, rs: np.stack([np.stack([np.full_like(th, a), b * np.cos(th), b * np.sin(th)], 1) for a, b in zip(xs, rs)])  # noqa: E731
    skin = surface(ring(-x, r) + at, WHITE, 0.35, flip=True)
    lip = surface(ring(-np.array([0.0, 0.05, 0.6]), [1.16, 1.10, 1.08]) + at, GREY, 0.3)
    fr = np.linspace(1.08, 0.28, 5)
    fan = surface(ring(-np.full(5, 0.62), fr) + at, DARK, 0.15).painted("fan", np.stack([np.tile(th + turn, 5), np.repeat(fr, len(th)), np.zeros(5 * len(th))], 1))
    cone = surface(ring(-np.array([0.62, 0.45, 0.25]), [0.30, 0.18, 0.01]) + at, GREY, 0.3)
    tail = surface(ring(-np.array([5.2, 5.6, 6.5]), [0.62, 0.55, 0.12]) + at, DARK, 0.2)
    pylon = _panel([(at[0] - 0.9, 0, at[2] + 1.15, 7.2, 0.055), (at[0] - 2.6, 0, at[2] + 1.75, 6.6, 0.055), (at[0] - 4.6, 0, at[2] + 2.35, 5.2, 0.06)],
                   WHITE, 0.3, vertical=True).moved(None, (0, y, 0))
    skin.c[np.abs(skin.v[:, 0] - at[0]) < 0.2] = (0.80, 0.82, 0.86)         # the bare metal of the intake's lip
    return [skin, lip, fan, cone, tail, pylon]


def _wheel(at, r=0.58, w=0.42) -> Mesh:
    th = np.linspace(0, 2 * np.pi, 21)
    rows = [np.stack([rr * np.cos(th), np.full_like(th, yy), rr * np.sin(th)], 1) for rr, yy in
            ((0.02, -w / 2), (r, -w / 2), (r, w / 2), (0.02, w / 2))]
    tyre = surface(np.array(rows) + np.asarray(at, float), (0.055, 0.055, 0.06), 0.05)
    hubs = [np.stack([rr * np.cos(th), np.full_like(th, yy), rr * np.sin(th)], 1) for rr, yy in ((0.01, 0), (0.52 * r, 0))]
    return Mesh.join(tyre, *[surface(np.array(hubs) + np.asarray(at, float) + [0, side * (w / 2 + 0.012), 0], (0.55, 0.56, 0.58), 0.3) for side in (-1, 1)])


def _rod(a, b, r, color=(0.72, 0.74, 0.77)) -> Mesh:
    """A round strut from ``a`` to ``b``."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / np.linalg.norm(b - a)
    u = np.cross(d, [0, 1, 0] if abs(d[1]) < 0.9 else [1, 0, 0])
    u /= np.linalg.norm(u)
    th = np.linspace(0, 2 * np.pi, 11)[:, None]
    ring = r * (np.cos(th) * u + np.sin(th) * np.cross(d, u))
    return surface(np.array([a + ring, b + ring]), color, 0.35)


def _pod(at, length, r, color, shine=0.25) -> Mesh:
    """A slender closed body lying along x: a flap's fairing, a lamp."""
    t = np.linspace(0, 1, 13)
    th = np.linspace(0, 2 * np.pi, 13)
    rad = r * np.maximum(np.sin(np.pi * t ** 0.75), 0) ** 0.7 + 1e-3
    p = np.stack([np.stack([np.full_like(th, -length * k), 0.75 * q * np.cos(th), q * np.sin(th)], 1) for k, q in zip(t, rad)])
    return surface(p + np.asarray(at, float), color, shine, flip=True)


@lru_cache(maxsize=None)
def b767(gear: str = "up", lit: bool = True, turbine: bool = False, lamps: bool | None = None) -> Mesh:
    """``gear``: 'up', 'main' (the main wheels down, the nose wheel not) or 'down'.  ``lit``: cabin lights on.  ``turbine``: the
    emergency ram-air turbine hanging under the body.  ``lamps``: the lights at the wing tips and the tail (with the cabin's, unless told)."""
    parts = []
    xs = LENGTH / 2 - LENGTH * np.concatenate([np.linspace(0, 1, 30)[:-1] ** 2.0 * 0.06, np.linspace(0.06, 0.18, 24)[:-1], np.linspace(0.18, 1, 60)])
    th = np.linspace(0, 2 * np.pi, 97)
    rad, zc = _radius(xs)
    ring = [np.stack([np.full_like(th, x), r * np.cos(th), z + r * np.sin(th)], 1) for x, r, z in zip(xs, np.maximum(rad, 0.01), zc)]
    body = surface(np.stack(ring), WHITE, 0.32, flip=True)
    up = np.concatenate([r * np.sin(th) for r in np.maximum(rad, 0.01)])
    parts.append(body.painted("body lit" if lit else "body", np.stack([body.v[:, 0], body.v[:, 1], up], 1)))
    for side in (1, -1):
        wing = _blend([(8.0, 1.8 * side, -1.35, 11.2, 0.145), (3.6, 7.9 * side, -0.72, 7.3, 0.115), (-6.6, 23.8 * side, 1.35, 2.3, 0.10)], 26)
        parts.append(_panel(wing, GREY, 0.30))
        stab = _blend([(-15.6, 1.0 * side, 1.35, 6.4, 0.10), (-21.4, 9.3 * side, 2.35, 2.0, 0.09)], 8)
        parts.append(_panel(stab, GREY, 0.25))
        parts += _nacelle(7.9 * side)
        for y, x, z, long in ((4.9, 1.0, -1.52, 5.6), (10.9, -1.8, -0.68, 4.1), (15.3, -3.7, -0.06, 3.3)):      # the flaps' tracks
            parts.append(_pod((x, y * side, z), long, 0.27, GREY))
        if lit if lamps is None else lamps:
            parts.append(_pod((-6.75, 23.75 * side, 1.36), 0.7, 0.16, (4.0, 0.5, 0.4) if side > 0 else (0.5, 3.6, 1.2), 0))
    parts.append(_panel(_blend([(-10.8, 0, 1.6, 10.5, 0.10), (-13.4, 0, 2.6, 8.6, 0.10), (-20.7, 0, 10.9, 3.1, 0.085)], 14), RED, 0.25, vertical=True))
    parts.append(surface(np.stack([np.stack([x + np.zeros(17), 1.9 * np.cos(a := np.linspace(np.pi, 2 * np.pi, 17)), -1.7 + k * 1.35 * np.sin(a)], 1)
                                   for x, k in ((8.5, 0.35), (6, 0.9), (0, 1.0), (-5.5, 0.9), (-8, 0.35))]), GREY, 0.2))
    if gear != "up":
        for side in (1, -1):
            y = 4.65 * side
            parts += [_rod((-2.1, y, -1.5), (-2.1, y, -4.1), 0.19), _rod((-2.1, y, -4.0), (-2.1, y, -5.0), 0.13, (0.86, 0.87, 0.89)),
                      _rod((-2.9, y, -5.02), (-1.3, y, -5.02), 0.12), _rod((-2.1, y, -3.5), (-2.1, y - 2.3 * side, -1.9), 0.09),
                      _rod((-2.1, y, -3.6), (-0.5, y, -1.9), 0.08), box((1.7, 0.05, 2.0), (-2.1, y + 0.42 * side, -2.75), WHITE, 0.25)]
            parts += [_wheel((-2.1 + dx, y + dy, WHEELS + 0.58)) for dx in (-0.72, 0.72) for dy in (-0.42, 0.42)]
    if gear == "down":
        parts += [_rod((17.0, 0, -2.3), (17.0, 0, WHEELS + 0.48), 0.13), _rod((17.0, 0, -3.9), (18.3, 0, -2.4), 0.07),
                  *[box((1.7, 0.05, 0.9), (17.6, 0.5 * k, -2.85), WHITE, 0.25) for k in (-1, 1)]]
        parts += [_wheel((17.0, dy, WHEELS + 0.48), 0.48, 0.3) for dy in (-0.3, 0.3)]
    if turbine:
        parts += [_rod((-4.6, -1.3, -2.3), (-4.6, -1.3, -4.1), 0.08), _pod((-4.1, -1.3, -4.15), 0.9, 0.17, GREY),
                  box((0.07, 1.35, 0.15), (-4.05, -1.3, -4.15), DARK, 0.2)]
    return Mesh.join(*parts)

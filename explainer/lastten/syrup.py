"""Molasses let go: a thin-layer flow over streets and round buildings, for *The Last Ten Minutes*.

``run(h0, ground, solid, falls, ...)`` solves the shallow-layer equations on a square grid (finite volumes, HLL fluxes, a bed that may slope) with
the drag of a syrup of kinematic viscosity ``nu`` on what it runs over: deep and fast it goes like water, thin and slow it creeps.  Buildings are walls;
one with a depth in ``falls`` gives way once that much leans against it.  ``planks`` are carried along with it.  This shows *how* such a thing
moves; it is not a finding of what each street saw."""

from __future__ import annotations

import numpy as np
from numba import njit

G = 9.81


@njit(cache=True, inline="always")
def _hll(hl, ul, vl, hr, ur, vr):
    """Mass and momentum through a face, ``u`` across it."""
    if hl < 1e-4 and hr < 1e-4:
        return 0.0, 0.0, 0.0
    cl, cr = np.sqrt(G * hl), np.sqrt(G * hr)
    if hl < 1e-4:
        sl, sr = ur - 2 * cr, ur + cr
    elif hr < 1e-4:
        sl, sr = ul - cl, ul + 2 * cl
    else:
        sl, sr = min(ul - cl, ur - cr), max(ul + cl, ur + cr)
    f0, f1, f2 = hl * ul, hl * ul * ul + 0.5 * G * hl * hl, hl * ul * vl
    g0, g1, g2 = hr * ur, hr * ur * ur + 0.5 * G * hr * hr, hr * ur * vr
    if sl >= 0:
        return f0, f1, f2
    if sr <= 0:
        return g0, g1, g2
    d = 1 / (sr - sl)
    m = (sr * f0 - sl * g0 + sl * sr * (hr - hl)) * d
    return m, (sr * f1 - sl * g1 + sl * sr * (hr * ur - hl * ul)) * d, m * (vl if m > 0 else vr)


@njit(cache=True)
def _step(h, u, v, z, wall, dt, dx, nu, cd, sea):
    ny, nx = h.shape
    dh, dp, dq = np.zeros((ny, nx)), np.zeros((ny, nx)), np.zeros((ny, nx))
    for j in range(ny):
        for i in range(nx - 1):
            a, b = wall[j, i], wall[j, i + 1]
            if (a and b) or (h[j, i] < 1e-4 and h[j, i + 1] < 1e-4):
                continue
            if a or b:                                                                      # against a wall: only its push back
                q = i + 1 if a else i
                s = 1 if a else -1
                un = u[j, q] * (-s)
                p = 0.5 * G * h[j, q] ** 2 + h[j, q] * max(0.0, un) * (max(0.0, un) + np.sqrt(G * h[j, q]))
                dp[j, q] += s * p - s * 0.5 * G * h[j, q] ** 2
                continue
            zm = max(z[j, i], z[j, i + 1])
            hl, hr = max(0.0, h[j, i] + z[j, i] - zm), max(0.0, h[j, i + 1] + z[j, i + 1] - zm)
            m, p, q = _hll(hl, u[j, i], v[j, i], hr, u[j, i + 1], v[j, i + 1])
            dh[j, i] -= m
            dh[j, i + 1] += m
            dp[j, i] -= p - 0.5 * G * hl * hl
            dp[j, i + 1] += p - 0.5 * G * hr * hr
            dq[j, i] -= q
            dq[j, i + 1] += q
    for j in range(ny - 1):
        for i in range(nx):
            a, b = wall[j, i], wall[j + 1, i]
            if (a and b) or (h[j, i] < 1e-4 and h[j + 1, i] < 1e-4):
                continue
            if a or b:
                q = j + 1 if a else j
                s = 1 if a else -1
                un = v[q, i] * (-s)
                p = h[q, i] * max(0.0, un) * (max(0.0, un) + np.sqrt(G * h[q, i]))
                dq[q, i] += s * p
                continue
            zm = max(z[j, i], z[j + 1, i])
            hl, hr = max(0.0, h[j, i] + z[j, i] - zm), max(0.0, h[j + 1, i] + z[j + 1, i] - zm)
            m, q, p = _hll(hl, v[j, i], u[j, i], hr, v[j + 1, i], u[j + 1, i])
            dh[j, i] -= m
            dh[j + 1, i] += m
            dq[j, i] -= q - 0.5 * G * hl * hl
            dq[j + 1, i] += q - 0.5 * G * hr * hr
            dp[j, i] -= p
            dp[j + 1, i] += p
    k, top = dt / dx, 0.0
    for j in range(ny):
        for i in range(nx):
            if wall[j, i]:
                continue
            n = max(0.0, h[j, i] + k * dh[j, i])
            if sea[j, i]:
                n *= 0.9
            if n < 1e-3:
                h[j, i], u[j, i], v[j, i] = n, 0.0, 0.0
                continue
            p, q = (h[j, i] * u[j, i] + k * dp[j, i]) / n, (h[j, i] * v[j, i] + k * dq[j, i]) / n
            sp = np.sqrt(p * p + q * q)
            if sp > 26.0:
                p, q, sp = p * 26 / sp, q * 26 / sp, 26.0
            drag = 1 / (1 + dt * (3 * nu / (n * n) + cd * sp / n))
            h[j, i], u[j, i], v[j, i] = n, p * drag, q * drag
            top = max(top, sp + np.sqrt(G * n))
    return top


@njit(cache=True)
def _fall(h, wall, name, falls, gone, t, ny, nx):
    """Which buildings have more against them than they can bear."""
    lean, cells = np.zeros(len(falls)), np.zeros(len(falls))
    for j in range(1, ny - 1):
        for i in range(1, nx - 1):
            k = name[j, i]
            if k > 0 and wall[j, i]:
                d = max(h[j, i - 1], h[j, i + 1], h[j - 1, i], h[j + 1, i])
                if d > 0.02:
                    lean[k] = max(lean[k], d)
    for k in range(1, len(falls)):
        if gone[k] < 0 and falls[k] > 0 and lean[k] > falls[k]:
            gone[k] = t
            for j in range(ny):
                for i in range(nx):
                    if name[j, i] == k:
                        wall[j, i] = False


def run(h0, ground, solid, name, falls, sea, step=1.0, every=0.1, sec=40.0, nu=0.008, cd=0.012, planks=None):
    """Heights and speeds every ``every`` seconds: (h [n, y, x], speed, gone: when each building fell or -1, tracks [n, plank, (x, y)] in cells)."""
    h, u, v, z = h0.astype(float).copy(), np.zeros(h0.shape), np.zeros(h0.shape), ground.astype(float)
    wall, gone = solid.copy(), np.full(len(falls), -1.0)
    hs, ss, tr, t, top = [], [], [], 0.0, np.sqrt(G * h.max()) * 2
    p = None if planks is None else planks.astype(float).copy()
    ny, nx = h.shape
    while len(hs) <= round(sec / every):
        if t >= len(hs) * every - 1e-9:
            hs.append(h.astype(np.float16))
            ss.append(np.hypot(u, v).astype(np.float16))
            if p is not None:
                tr.append(p.copy())
        dt = min(0.40 * step / max(top, 2.0), len(hs) * every - t)
        top = _step(h, u, v, z, wall, dt, step, nu, cd, sea)
        _fall(h, wall, name, np.asarray(falls, float), gone, t, ny, nx)
        if p is not None:
            i, j = np.clip(p[:, 0].astype(int), 0, nx - 1), np.clip(p[:, 1].astype(int), 0, ny - 1)
            go = h[j, i] > 0.12
            q = p + 0.92 * dt / step * np.stack([u[j, i], v[j, i]], 1) * go[:, None]
            a, b = np.clip(q[:, 0].astype(int), 0, nx - 1), np.clip(q[:, 1].astype(int), 0, ny - 1)
            ok = ~wall[b, a]
            p[ok] = q[ok]
        t += dt
    return np.array(hs), np.array(ss), gone, (np.array(tr) if p is not None else None)

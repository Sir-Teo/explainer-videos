"""Air going past the section of a bridge, in two dimensions, computed: a lattice Boltzmann wind (D2Q9, a Smagorinsky closure) around an H of two plate
girders and a roadway that may turn about its middle, with lines of smoke let go upwind.  The solid is a partly saturated lattice (Noble and Torczynski), so
it can move, and the turning force on it falls out of the sum.

It is a picture of the mechanism, not a wind tunnel: two-dimensional, and far slower and thicker air than the real wind's.

    run = wind(tilt, seconds, period_steps)      # tilt(t) -> radians; kept in .cache/lastten/
    run["smoke"][k], run["curl"][k]              # frame k, thirty a second: smoke[line, bead, 2] in chords, and the turning of the air
"""

from __future__ import annotations

import hashlib
import inspect
from pathlib import Path

import numpy as np
from numba import njit, prange

NX, NY = 620, 300
CHORD, HIGH = 78.0, 16.0            # the deck's width and the girder's depth, in cells: 39 feet and 8 feet
CX, CY = 190.0, 150.0
U0 = 0.085
NU = 0.0045
LINES, BEADS, EVERY = 34, 760, 10

EX = np.array([0, 1, 0, -1, 0, 1, -1, -1, 1])
EY = np.array([0, 0, 1, 0, -1, 1, 1, -1, -1])
WT = np.array([4 / 9] + [1 / 9] * 4 + [1 / 36] * 4)
OP = np.array([0, 3, 4, 1, 2, 7, 8, 5, 6])


@njit(parallel=True, fastmath=True, cache=True)
def _step(f, g, ux, uy, a, spin, ex, ey, wt, op):
    """One step; returns the turning force on the deck (anticlockwise) and leaves the flow in ``ux``, ``uy``."""
    ca, sa = np.cos(a), np.sin(a)
    total = np.zeros(NX)
    for i in prange(NX):
        fi = np.zeros(9)
        for j in range(NY):
            for q in range(9):
                ii, jj = i - ex[q], j - ey[q]
                if jj < 0 or jj >= NY:                                  # top and bottom: smooth walls
                    jj = min(max(jj, 0), NY - 1)
                if ii < 0:
                    fi[q] = -1.0
                    continue
                if ii >= NX:
                    ii = NX - 1
                fi[q] = f[ii, jj, q]
            if i == 0:                                                 # the wind comes in
                for q in range(9):
                    eu = ex[q] * U0
                    fi[q] = wt[q] * (1 + 3 * eu + 4.5 * eu * eu - 1.5 * U0 * U0)
            r = 0.0
            u = v = 0.0
            for q in range(9):
                r += fi[q]
                u += fi[q] * ex[q]
                v += fi[q] * ey[q]
            u, v = u / r, v / r
            if j == 0 or j == NY - 1:
                v = 0.0
            # how much of this cell is steel
            px, py = i - CX, j - CY
            lx, ly = ca * px + sa * py, -sa * px + ca * py
            s = 0.0
            if abs(lx) < CHORD / 2 + 3 and abs(ly) < HIGH / 2 + 3:
                d1 = max(abs(abs(lx) - CHORD / 2) - 1.1, abs(ly) - HIGH / 2)      # the two girders
                d2 = max(abs(lx) - CHORD / 2, abs(ly - 1.5) - 1.3)                  # and the roadway between them
                s = min(1.0, max(0.0, 0.5 - min(d1, d2)))
            usq = u * u + v * v
            tau = 0.5 + 3 * NU
            pxx = pyy = pxy = 0.0
            for q in range(9):
                eu = ex[q] * u + ey[q] * v
                n = fi[q] - wt[q] * r * (1 + 3 * eu + 4.5 * eu * eu - 1.5 * usq)
                pxx += ex[q] * ex[q] * n
                pyy += ey[q] * ey[q] * n
                pxy += ex[q] * ey[q] * n
            strain = np.sqrt(pxx * pxx + pyy * pyy + 2 * pxy * pxy)
            tau = 0.5 * (tau + np.sqrt(tau * tau + 18 * 1.414 * 0.028 * strain / r))
            edge = max(0.0, (i - (NX - 60)) / 60)                        # thicker air near the way out, so nothing comes back
            om = 1 / (tau + 0.5 * edge)
            us, vs = -spin * py, spin * px
            usq2 = us * us + vs * vs
            b = 0.0
            if s > 0:
                b = s * (1 / om - 0.5) / ((1 - s) + (1 / om - 0.5))
            fx = fy = 0.0
            for q in range(9):
                eu = ex[q] * u + ey[q] * v
                eq = wt[q] * r * (1 + 3 * eu + 4.5 * eu * eu - 1.5 * usq)
                out = fi[q] - (1 - b) * om * (fi[q] - eq)
                if b > 0:
                    o = op[q]
                    es = ex[q] * us + ey[q] * vs
                    w = fi[o] - fi[q] + wt[q] * r * (1 + 3 * es + 4.5 * es * es - 1.5 * usq2) - wt[o] * r * (1 - 3 * eu + 4.5 * eu * eu - 1.5 * usq)
                    out += b * w
                    fx -= b * w * ex[q]
                    fy -= b * w * ey[q]
                g[i, j, q] = out
            total[i] += px * fy - py * fx
            ux[i, j], uy[i, j] = u * (1 - s) + us * s, v * (1 - s) + vs * s
    return total.sum()


@njit(cache=True, fastmath=True)
def _drift(p, ux, uy, dt):
    for l in range(p.shape[0]):
        for k in range(p.shape[1]):
            x, y = p[l, k, 0], p[l, k, 1]
            for _ in range(1):
                if not (0 <= x < NX - 2 and 1 <= y < NY - 2):
                    p[l, k, 0] += U0 * dt
                    break
                u = v = 0.0
                X, Y = x, y
                for half in range(2):
                    i, j = int(X), int(Y)
                    a, b = X - i, Y - j
                    u = (ux[i, j] * (1 - a) + ux[i + 1, j] * a) * (1 - b) + (ux[i, j + 1] * (1 - a) + ux[i + 1, j + 1] * a) * b
                    v = (uy[i, j] * (1 - a) + uy[i + 1, j] * a) * (1 - b) + (uy[i, j + 1] * (1 - a) + uy[i + 1, j + 1] * a) * b
                    X, Y = min(NX - 2.01, max(0.0, x + 0.5 * dt * u)), min(NY - 2.01, max(1.0, y + 0.5 * dt * v))
                p[l, k, 0], p[l, k, 1] = x + dt * u, y + dt * v


def wind(tilt, seconds: float, a_second: int = 1530, warm: int = 9000, name: str = "wind") -> dict:
    """``tilt(t)``: the deck's angle, seconds from the first frame (held as it is at 0 while the wind gets going)."""
    probe = tilt(np.linspace(0, seconds, 400))
    key = hashlib.sha1(inspect.getsource(_step.py_func).encode() + inspect.getsource(_drift.py_func).encode() + repr((NX, NY, CHORD, HIGH, CX, CY, U0, NU, LINES, BEADS, EVERY)).encode() + np.round(probe, 5).tobytes() + repr((seconds, a_second, warm)).encode()).hexdigest()[:12]
    path = Path(".cache/lastten") / f"{name}_{key}.npz"
    if path.exists():
        with np.load(path) as z:
            return {k: z[k] for k in z}
    f = np.empty((NX, NY, 9), np.float64)
    for q in range(9):
        eu = EX[q] * U0
        f[..., q] = WT[q] * (1 + 3 * eu + 4.5 * eu * eu - 1.5 * U0 * U0)
    g = np.empty_like(f)
    ux, uy = np.zeros((NX, NY)), np.zeros((NX, NY))
    ys = np.linspace(CY - 74, CY + 74, LINES)
    p = np.empty((LINES, BEADS, 2))
    p[..., 0] = -1 - np.arange(BEADS)[None] * 1e-3
    p[..., 1] = ys[:, None]
    per = a_second // 30
    n = int(seconds * 30)
    smoke, curl, turn, work = np.zeros((n, LINES, BEADS, 2), np.float16), np.zeros((n, NX // 4, NY // 4), np.int8), np.zeros(n), np.zeros(n)
    step = beads = 0
    for k in range(-(warm // per), n):
        for s in range(per):
            t = max(0.0, (k + s / per) / 30)
            a = float(tilt(np.array(t)))
            w = float(tilt(np.array(t + 1e-3)) - tilt(np.array(t))) / 1e-3 / a_second if t > 0 else 0.0
            m = _step(f, g, ux, uy, a, w, EX, EY, WT, OP)
            f, g = g, f
            if k >= 0:
                turn[k] += m / per
                work[k] += m * w
            step += 1
            if step % EVERY == 0:
                _drift(p, ux, uy, float(EVERY))
                p[:, 1:] = p[:, :-1].copy()
                p[:, 0, 0], p[:, 0, 1] = 0.5, ys
                beads += 1
        if k >= 0:
            smoke[k] = (p - [CX, CY]) / CHORD
            c = np.gradient(uy, axis=0) - np.gradient(ux, axis=1)
            curl[k] = np.clip(c[:NX // 4 * 4, :NY // 4 * 4].reshape(NX // 4, 4, NY // 4, 4).mean((1, 3)) / U0 * CHORD * 5, -127, 127).astype(np.int8)
    out = {"smoke": smoke, "curl": curl, "turn": turn, "work": work}
    path.parent.mkdir(parents=True, exist_ok=True)
    half = path.with_suffix(".part.npz")
    np.savez(half, **out)
    half.replace(path)
    return out


@njit(cache=True, fastmath=True)
def _draw(img, P, cx, cy, s, color, thick, fade):
    """The smoke: each line of beads drawn as one soft thread, thin where the air has pulled it out."""
    h, w = img.shape[:2]
    for l in range(P.shape[0]):
        for k in range(P.shape[1] - 1):
            x0, y0, x1, y1 = cx + s * P[l, k, 0], cy - s * P[l, k, 1], cx + s * P[l, k + 1, 0], cy - s * P[l, k + 1, 1]
            if P[l, k + 1, 0] < -2.43 or max(x0, x1) < -4 or min(x0, x1) > w + 4:
                continue
            long = np.sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
            if long > 0.5 * s:
                continue
            n = int(long / 1.1) + 1
            v = 0.95 * min(1.0, (0.0111 * s / max(long, 1e-3)) ** 0.75) * np.exp(-k * fade) * min(1.0, long / 1.1 + 0.25)
            for q in range(n):
                a = (q + 0.5) / n
                x, y = x0 + a * (x1 - x0), y0 + a * (y1 - y0)
                for j in range(int(y - 2 * thick), int(y + 2 * thick) + 2):
                    if j < 0 or j >= h:
                        continue
                    for i in range(int(x - 2 * thick), int(x + 2 * thick) + 2):
                        if 0 <= i < w:
                            d = ((i + 0.5 - x) ** 2 + (j + 0.5 - y) ** 2) / (thick * thick)
                            if d < 4:
                                z = v * np.exp(-d * 1.4) * 0.8
                                for c in range(3):
                                    img[j, i, c] += (color[c] - img[j, i, c]) * z


def picture(run: dict, t: float, w: int, h: int, tilt: float, at=(0.12, 0.0), wide: float = 4.3, warm: float = 1.0) -> np.ndarray:
    """A frame of the smoke and the section, light smoke on a dark ground; ``wide``: how many chords the frame is across, ``at``: its middle."""
    from PIL import Image
    k = min(len(run["smoke"]) - 1, max(0, int(round(t * 30))))
    s = w / wide
    cx, cy = w / 2 - at[0] * s, h / 2 + at[1] * s
    img = np.empty((h, w, 3), np.float32)
    img[:] = (0.020, 0.028, 0.042)
    c = run["curl"][k].astype(np.float32) / 127                                # the air's turning, very soft, under the smoke
    X, Y = (np.arange(w) - cx) / s * CHORD + CX, (cy - np.arange(h)) / s * CHORD + CY
    x0, x1, y0, y1 = X[0] / 4, X[-1] / 4, Y[-1] / 4, Y[0] / 4
    q = np.asarray(Image.fromarray(c.T[::-1]).transform((w, h), Image.AFFINE, ((x1 - x0) / w, 0, x0, 0, (y1 - y0) / h, c.shape[1] - y1), Image.BICUBIC))
    pos, neg = np.clip(q, 0, 1)[..., None], np.clip(-q, 0, 1)[..., None]
    img += warm * (pos * np.array([0.50, 0.15, 0.075], np.float32) + neg * np.array([0.06, 0.20, 0.42], np.float32))
    _draw(img, run["smoke"][k].astype(np.float64), cx, cy, s, np.array([0.80, 0.87, 0.93]), max(0.8, w / 1250), 0.0012)
    # the deck
    yy, xx = np.mgrid[0:h, 0:w]
    px, py = (xx + 0.5 - cx) / s * CHORD, (cy - yy - 0.5) / s * CHORD
    ca, sa = np.cos(tilt), np.sin(tilt)
    lx, ly = ca * px + sa * py, -sa * px + ca * py
    d = np.minimum(np.maximum(np.abs(np.abs(lx) - CHORD / 2) - 1.1, np.abs(ly) - HIGH / 2), np.maximum(np.abs(lx) - CHORD / 2, np.abs(ly - 1.5) - 1.3)) * s / CHORD
    k = np.clip(0.5 - d, 0, 1)[..., None]
    img = img * (1 - 0.6 * np.clip(1 - np.maximum(d, 0) / (0.012 * w), 0, 1)[..., None] ** 2)
    return (img * (1 - k) + np.array([0.86, 0.62, 0.20], np.float32) * k).astype(np.float32)

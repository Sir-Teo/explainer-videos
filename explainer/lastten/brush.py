"""What every painter of the 3D pictures uses: noise, and lines that cover part of a pixel."""

from __future__ import annotations

import numpy as np
from numba import njit

@njit(cache=True, inline="always")
def _hash(i: int, j: int, k: int) -> float:
    h = (i * 374761393 + j * 668265263 + k * 1442695041) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFFFF) / 16777215.0


@njit(cache=True)
def value_noise(x: float, y: float, seed: int) -> float:
    i, j = int(np.floor(x)), int(np.floor(y))
    fx, fy = x - i, y - j
    fx, fy = fx * fx * fx * (fx * (6 * fx - 15) + 10), fy * fy * fy * (fy * (6 * fy - 15) + 10)
    a = _hash(i, j, seed) * (1 - fx) + _hash(i + 1, j, seed) * fx
    b = _hash(i, j + 1, seed) * (1 - fx) + _hash(i + 1, j + 1, seed) * fx
    return a * (1 - fy) + b * fy


@njit(cache=True)
def fbm(x: float, y: float, seed: int, octaves: float) -> float:
    """Fractal noise in 0..1; a fractional number of ``octaves`` fades the last one in, so detail never pops."""
    total, amp, norm = 0.0, 0.5, 0.0
    k = 0
    while octaves > 0 and k < 8:
        w = min(1.0, octaves)
        total += amp * (w * value_noise(x, y, seed + k) + (1 - w) * 0.5)
        norm += amp
        x, y = 1.93 * x + 0.61 * y + 7.1, 1.93 * y - 0.61 * x + 3.7
        amp *= 0.5
        octaves -= 1
        k += 1
    return total / norm if norm else 0.5


@njit(cache=True, inline="always")
def smooth(a: float, b: float, x: float) -> float:
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


@njit(cache=True, inline="always")
def _line(e, half, foot):
    """How much of a pixel ``foot`` wide a painted line of half-width ``half`` covers, ``e`` from its middle."""
    f = max(foot, 1e-4)
    return max(0.0, min(half, e + f / 2) - max(-half, e - f / 2)) / f


@njit(cache=True, inline="always")
def _mix(c, k, r, g, b):
    c[0] += (r - c[0]) * k
    c[1] += (g - c[1]) * k
    c[2] += (b - c[2]) * k

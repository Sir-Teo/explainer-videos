"""The numbers of the Vasa film: the voyage, the gunports, and why a ship stands up.

    python -m videos.lastten.vasa.compute

The figures are sourced in the README.  No published value of the ship's centre of gravity or righting arm could be read, so the
stability drawing is a schematic: a hull section of the Vasa's breadth, draught and height, floated by the real arithmetic of
buoyancy, with the height of its weight chosen to show each case.  The film gives no number from it."""

from __future__ import annotations

import math
from functools import lru_cache

import numpy as np

# --- the ship and the voyage (README, "The numbers") -----------------------------------------------------------------------------
BEAM, DRAUGHT = 11.7, 4.8               # metres: greatest breadth, and depth of the keel under water
PORT_SILL = (1.04, 1.34)                # the lowest gunports above the water, by two witnesses of 1628
DISTANCE, UNDER_SAIL = 1300, 20         # metres from the start, minutes: the museum's estimates
DEPTH, OFF_SHORE = 32, 120              # metres
MASTS = {"fore": 47.0, "main": 52.4, "mizzen": 39.4}    # truck above the keel, by the museum's reconstruction
SHIP_T, GUNS_T, BALLAST_T = 1200, 60, 120


def years_down() -> tuple[int, int]:
    """10 August 1628 to 24 April 1961, in years and whole months."""
    m = (1961 - 1628) * 12 + (4 - 8)
    return divmod(m, 12)


def port_heel(sill: float, half: float = BEAM / 2) -> float:
    """The heel (degrees) that brings a port at the ship's side, ``sill`` metres above the water, down to it."""
    return math.degrees(math.atan2(sill, half))


# --- a hull section, floated ------------------------------------------------------------------------------------------------------
# half the outline from the keel to the rail, metres (breadth, height above the keel): narrow in the bottom, high above the water
HALF = ((0.0, 0.0), (0.45, 0.12), (1.7, 0.55), (3.1, 1.25), (4.35, 2.2), (5.2, 3.3), (5.7, 4.4), (5.85, 5.4), (5.8, 6.4), (5.55, 7.6),
        (5.2, 8.9), (4.95, 10.2), (4.85, 11.2))


@lru_cache(None)
def section(n: int = 8) -> np.ndarray:
    """The whole outline, counter-clockwise from the keel, smoothed; x to starboard is positive on the right of the picture."""
    from scipy.interpolate import PchipInterpolator
    h = np.array(HALF)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(h, axis=0).T))]
    u = np.linspace(0, s[-1], n * len(h))
    right = np.c_[PchipInterpolator(s, h[:, 0])(u), PchipInterpolator(s, h[:, 1])(u)]
    return np.r_[right, right[::-1] * [-1, 1]]


def turn(p, heel: float) -> np.ndarray:
    """Points of the ship turned by ``heel`` degrees about the keel; positive heels to the left of the picture."""
    a = math.radians(heel)
    c, s = math.cos(a), math.sin(a)
    p = np.asarray(p, float)
    return np.stack([p[..., 0] * c - p[..., 1] * s, p[..., 0] * s + p[..., 1] * c], -1)


def under(poly: np.ndarray, level: float) -> np.ndarray:
    """The part of a polygon below ``level`` (Sutherland and Hodgman)."""
    out = []
    for a, b in zip(poly, np.roll(poly, -1, axis=0)):
        ina, inb = a[1] <= level, b[1] <= level
        if ina:
            out.append(a)
        if ina != inb:
            k = (level - a[1]) / (b[1] - a[1])
            out.append(a + k * (b - a))
    return np.array(out) if out else np.zeros((0, 2))


def centroid(poly: np.ndarray) -> tuple[float, np.ndarray]:
    if len(poly) < 3:
        return 0.0, np.zeros(2)
    x, y = poly.T
    x1, y1 = np.roll(x, -1), np.roll(y, -1)
    k = x * y1 - x1 * y
    a = k.sum() / 2
    return a, np.array([((x + x1) * k).sum(), ((y + y1) * k).sum()]) / (6 * a)


@lru_cache(None)
def _displaced() -> float:
    return centroid(under(section(), DRAUGHT))[0]


@lru_cache(4096)
def float_at(heel: float) -> tuple[float, tuple[float, float]]:
    """The water's height over the keel and the middle of the drowned part, when the same weight of water is pushed aside."""
    p = turn(section(), heel)
    lo, hi = p[:, 1].min(), p[:, 1].max()
    for _ in range(48):
        mid = (lo + hi) / 2
        if centroid(under(p, mid))[0] < _displaced():
            lo = mid
        else:
            hi = mid
    return lo, tuple(centroid(under(p, lo))[1])


def arm(heel: float, kg: float) -> float:
    """How far the push stands on the low side of the weight (metres, level): above zero it rights the ship, below zero it turns her over."""
    b = float_at(round(heel, 4))[1]
    g = turn((0.0, kg), heel)
    return -(b[0] - g[0]) if heel > 0 else (b[0] - g[0])


def metacentre() -> float:
    """Height over the keel under which the weight must be for the ship to stand upright at all."""
    return -float_at(0.5)[1][0] / math.sin(math.radians(0.5))        # where the line of the push crosses the ship's middle line


def tipping(kg: float) -> float:
    """The heel past which she goes on over by herself."""
    h = np.arange(0.5, 70, 0.5)
    a = np.array([arm(x, kg) for x in h])
    return float(h[np.argmax(a < 0)]) if (a < 0).any() else math.inf


if __name__ == "__main__":
    print("years down", years_down(), "  heel to the ports", [round(port_heel(s), 1) for s in PORT_SILL])
    print("showing above the water if upright", {k: round(v - DEPTH, 1) for k, v in MASTS.items()})
    m = metacentre()
    print("breadth", section()[:, 0].max() * 2, "metacentre", round(m, 2), "displaced", round(_displaced(), 1), "m2")
    for kg in (4.0, m - 1.2, m - 0.5, m - 0.25, m - 0.1, m + 0.1):
        print(f"weight at {kg:.2f}: arm", [round(float(arm(h, kg)), 3) for h in (5, 10, 15, 20, 30, 45, 60)], "tips at", tipping(kg))

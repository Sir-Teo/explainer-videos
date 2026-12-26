"""The numbers of the film.  ``python -m videos.lastten.citicorp.compute`` prints them.

The bolts: the arithmetic behind "forty per cent becomes a hundred and sixty" (Morgenstern 1995).  Gravity presses the braces together, the wind pulls
them apart, and a bolted joint has to hold the difference.  One pair of numbers gives both of his: a wind of 100 against a weight of 75.
The storm: Hurricane Ella's best track (NOAA, IBTrACS 1978242N26300 / HURDAT)."""

from __future__ import annotations

import math

WIND, WEIGHT, MORE = 100.0, 75.0, 0.40
NYC = (40.758, -73.970)
HATTERAS = (35.25, -75.53)

# day of September 1978 (UTC), latitude, longitude, knots
ELLA = [(-1, 26.2, -59.7, 20), (-0.75, 26.5, -60.8, 20), (-0.5, 27, -62, 30), (-0.25, 27.3, -63.1, 40), (0, 27.6, -64.2, 50), (0.25, 28.2, -65.9, 55), (0.5, 28.8, -67.6, 60),
        (0.75, 29.3, -68.8, 70), (1, 29.6, -70, 90), (1.25, 30.1, -71.1, 100), (1.5, 30.7, -71.8, 110), (1.75, 31.1, -72.3, 110), (2, 31.2, -72.7, 105), (2.25, 31.4, -73.1, 100),
        (2.5, 31.6, -73.3, 80), (2.75, 31.9, -73, 70), (3, 32.3, -72.8, 70), (3.25, 33, -72.4, 80), (3.5, 33.8, -71.7, 85), (3.75, 35, -70.2, 95), (4, 36.2, -68.3, 110),
        (4.25, 38, -66, 115), (4.5, 40, -63, 120), (4.75, 42.5, -59.5, 115), (5, 45, -55, 105), (5.25, 47.2, -50.2, 80), (5.5, 49, -45, 65)]


def bolts(more: float = 0.0) -> float:
    """What is left for the bolts to hold when the wind pulls ``more`` harder."""
    return WIND * (1 + more) - WEIGHT


def worse() -> float:
    return bolts(MORE) / bolts() - 1


def within(years: float, storm: float = 16.0) -> float:
    """The chance that a storm which comes about once in ``storm`` years comes at least once in ``years``."""
    return 1 - (1 - 1 / storm) ** years


def miles(a, b) -> float:
    (p, q), (r, s) = [(math.radians(x), math.radians(y)) for x, y in (a, b)]
    h = math.sin((r - p) / 2) ** 2 + math.cos(p) * math.cos(r) * math.sin((s - q) / 2) ** 2
    return 2 * 3958.8 * math.asin(math.sqrt(h))


def closest():
    """The nearest the eye came to New York: miles, day of September."""
    return min((miles(NYC, (la, lo)), d) for d, la, lo, _ in fine())


def fine(n: int = 12):
    out = []
    for p, q in zip(ELLA, ELLA[1:]):
        out += [tuple(a + (b - a) * k / n for a, b in zip(p, q)) for k in range(n)]
    return out + [ELLA[-1]]


def at(day: float):
    """Where the storm was: latitude, longitude, knots."""
    for p, q in zip(ELLA, ELLA[1:]):
        if day <= q[0]:
            u = max(0.0, (day - p[0]) / (q[0] - p[0]))
            return tuple(a + (b - a) * u for a, b in zip(p[1:], q[1:]))
    return ELLA[-1][1:]


if __name__ == "__main__":
    print(f"bolts: {bolts():.0f} head on, {bolts(MORE):.0f} from the corner: {100 * worse():.0f} per cent more")
    print(f"a 16-year storm within 10 years: {within(10):.0%}; within 50: {within(50):.0%}")
    la, lo, k = at(1.5)
    print(f"1 September, 8 a.m. in New York: {la:.1f} N {-lo:.1f} W, {k * 1.1508:.0f} mph, {miles(NYC, (la, lo)):.0f} miles from the tower, {miles(HATTERAS, (la, lo)):.0f} from Cape Hatteras")
    m, d = closest()
    print(f"nearest: {m:.0f} miles, day {d:.2f}")

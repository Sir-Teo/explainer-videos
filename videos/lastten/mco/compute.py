"""Every number the film says or draws.  Sources: README.md."""

from __future__ import annotations

import numpy as np

# the reports
AIM, AFTER_FOURTH, HOUR_BEFORE, WAITING, TRUE = 226, (164, 173, 161, 150), 110, 95, 57           # km above Mars, first pass
WORST_SAID, SURVIVES = 140, 80
IGNITION, LOST = 9 * 3600 + 46, 9 * 3600 + 4 * 60 + 52                                           # seconds of the day, UTC, as heard on the Earth
EARLY, BURN, BEHIND = 49, 16 * 60 + 23, 21 * 60                                                 # seconds
EVERY_H, FUEL_G_DAY = 17, 7.0                                                                    # between firings; hydrazine for all of them
WAY_KM, FAR_KM, SPEED = 669e6, 196.2e6, 5.5                                                      # the journey, the distance at the end, km/s before the burn
COST_M, WEIGHT = 193.1, 629
TWO_ROOMS_KM = 1306

# nature
MU, R = 42_828.4, 3_389.5                                                                        # of Mars
POUND = 4.4482216                                                                                # newtons
G, C_KM = 9.80665, 299_792.458


def apple() -> float:
    """What weighs one newton, in grams."""
    return 1000 / G


def spoon() -> float:
    """Fuel for one firing, in grams (hydrazine: a gram to the millilitre)."""
    return FUEL_G_DAY * EVERY_H / 24


def light_min() -> float:
    return FAR_KM / C_KM / 60


def throw(alt: float = AIM, metres: float = 100_000.0) -> float:
    """The height above Mars, were the journey only ``metres`` long: in centimetres."""
    return alt / WAY_KM * metres * 100


def firings(days: float = (31 + 28 + 31 + 30 + 31 + 30 + 31 + 31 + 23) + 20) -> int:
    """How often the wheels were slowed on the way: 11 December to 23 September."""
    return round(days * 24 / EVERY_H)


def path(low_km: float, v: float = SPEED, at_km: float = 4_700.0, n: int = 400):
    """The way past Mars without a burn, the lowest point ``low_km`` above the ground: x, y in km, the lowest point at (0, R + low)."""
    vinf2 = v * v - 2 * MU / at_km
    rp = R + low_km
    e = 1 + rp * vinf2 / MU
    p = rp * (1 + e)
    lim = np.arccos(-1 / e) - 0.25
    f = np.linspace(-lim, lim, n)
    r = p / (1 + e * np.cos(f))
    return r * np.sin(f), r * np.cos(f)


def aside(a: float = AIM, b: float = TRUE) -> float:
    """How far apart, a long way out, two ways are that end at two heights, in km."""
    vinf2 = SPEED ** 2 - 2 * MU / 4_700.0
    d = lambda h: (R + h) * np.sqrt(1 + 2 * MU / ((R + h) * vinf2))
    return float(d(a) - d(b))


if __name__ == "__main__":
    print("a newton weighs", round(apple()), "g; fuel for a firing", round(spoon(), 1), "g; firings", firings(), "; light", round(light_min(), 1), "min")
    print("like", round(throw(), 1), "cm in 100 km; missed by", round(throw(AIM - TRUE), 1), "; ways apart", round(aside()), "km")
    print("speed", SPEED * 3600, "km/h; lost after", LOST - IGNITION, "s")

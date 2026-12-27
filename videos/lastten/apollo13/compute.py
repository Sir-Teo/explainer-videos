"""Apollo 13: its numbers, and the path round the Moon.

[B] the Board's report (June 1970); [M] the Mission Report, MSC-02680 (September 1970); [J] the Apollo Flight Journal's transcript; [L] James Lovell in
"Apollo Expeditions to the Moon", NASA SP-350 (1975).  Times are hours from lift-off."""

from __future__ import annotations

from functools import lru_cache

import numpy as np


def hms(h, m=0, s=0.0) -> float:
    return h + m / 60 + s / 3600


# ---------------------------------------------------------------------------------------------------------------- the flight
ASKED = hms(55, 52, 58)                             # "We'd like you to stir up your cryo tanks" [J]
FANS = hms(55, 53, 20)                              # the fans of tank number two switched on [B]
SPARK = hms(55, 53, 22.7)                           # the first short circuit [B]
BANG = hms(55, 54, 53.2)                            # [B]
SAID = hms(55, 55, 20)                              # "we've had a problem here" [J]
SEEN = hms(56, 9, 7)                                # "we are venting something" [J]
LIFEBOAT = hms(57, 36, 12)                          # "about fifteen minutes' worth of power left" [J]
DARK = hms(58, 40)                                  # Odyssey switched off [J]
BURN_1, BURN_2 = hms(61, 29, 43), hms(79, 27, 38)   # [B]
BURN_1_LONG, BURN_2_LONG = 31.0, 4 * 60 + 24.0      # seconds
APART = hms(138, 2, 6)                              # the service module let go [J]
FAREWELL = hms(141, 30, 5)                          # Aquarius let go [J]
AIR = hms(142, 40, 46)                              # the first of the atmosphere [J]
QUIET = (19, 3 * 60 + 38)                           # seconds after that between which no radio was expected to get through [J]
CALLED, ANSWERED = hms(142, 46, 3), hms(142, 46, 8)   # [J]
DOWN = hms(142, 54, 47)                             # [J] ("Photo 1 observes splashdown", and the Mission Report's 18:07 GMT)

AWAY_NM = 178_000                                   # nautical miles from the Earth at the bang [B: "about 200,000 miles"]
LOWEST_NM = 136                                     # nautical miles above the far side [J]

# ----------------------------------------------------------------------------------------------------------------- the tank
SHIP_VOLTS, GROUND_VOLTS = 28, 65                   # [B]
OPENS_F, HOT_F = 80, 1000                           # the switch should open; what the heater tube probably reached [B]
HEATED_H = 8                                        # hours with the heaters on [B]
FULL, AFTER_EMPTYING = 100, 92                      # per cent [B]
DROP_IN = 2                                         # inches [B]
STIRRED_BEFORE = 6                                  # the seventh time was the last [MSC anomaly report]

# ----------------------------------------------------------------------------------------------------------- living in Aquarius
MEN, DAYS = (2, 2), (3, 4)                          # built for, and asked for [B: finding 45]
WATTS = (350, 400)                                  # most of the way home [M 6.7]
COLD_F = 43                                         # Odyssey's cabin at its coldest [M]; Lovell remembered 38 [L]
WATER_OZ = 6                                        # a man a day [L]
LOST_LB = 31.5                                      # what the three of them lost in weight [L]
STALE = (7.5, 0.1)                                  # millimetres of carbon dioxide before and after the new filter [B: finding 46]
MOST_STALE = 14.9                                   # the most they let it reach, on the last of the round ones [M]


def celsius(f: float) -> float:
    return (f - 32) / 1.8


def fuse() -> float:
    """Seconds from the switch to the bang."""
    return (BANG - FANS) * 3600


def late() -> float:
    """Seconds of silence beyond what had been worked out."""
    return (ANSWERED - AIR) * 3600 - QUIET[1]


def silence() -> float:
    """Seconds with nothing heard."""
    return (ANSWERED - AIR) * 3600 - QUIET[0]


# ------------------------------------------------------------------------------------------------ round the Moon and back, by itself
GE, GM, APARTNESS = 398_600.44, 4_902.80, 384_400.0    # km^3/s^2, km
TURN = np.sqrt((GE + GM) / APARTNESS ** 3)
SHARE = GM / (GE + GM)


def _pull(_, q):
    x, y, u, v = q
    ex, mx = -SHARE * APARTNESS, (1 - SHARE) * APARTNESS
    a, b = np.hypot(x - ex, y) ** 3, np.hypot(x - mx, y) ** 3
    return [u, v, 2 * TURN * v + TURN ** 2 * x - GE * (x - ex) / a - GM * (x - mx) / b, -2 * TURN * u + TURN ** 2 * y - GE * y / a - GM * y / b]


def _run(speed: float, hours: float, n: int = 0):
    from scipy.integrate import solve_ivp
    r = 1737.4 + LOWEST_NM * 1.852
    x0 = (1 - SHARE) * APARTNESS + r
    f = solve_ivp(_pull, (0, hours * 3600), [x0, 0, 0, speed], rtol=1e-9, atol=1e-6, max_step=1800 if not n else np.inf, t_eval=np.linspace(0, hours * 3600, n) if n else None)
    return f.t / 3600, f.y


@lru_cache(maxsize=1)
def path(n: int = 600):
    """A way past the Moon that needs no engine: hours before (below zero) and after the lowest point, and kilometres in a picture that turns with the Moon
    (the Earth at the left end, the Moon at the right).  It is worked out from the pull of the two alone, and is the same going and coming."""
    from scipy.optimize import brentq

    def nearest(speed):
        t, y = _run(speed, 100)
        return np.hypot(y[0] + SHARE * APARTNESS, y[1]).min()
    best = brentq(lambda v: nearest(v) - 6500, -2.50, -2.44, xtol=1e-6)     # an entry 120 km up
    t, y = _run(best, 100)
    end = t[int(np.argmin(np.hypot(y[0] + SHARE * APARTNESS, y[1])))]
    t, y = _run(best, end, n)
    p = np.stack([y[0] + SHARE * APARTNESS, y[1]], 1)
    back = p * [1, -1]
    return np.concatenate([-t[::-1], t[1:]]), np.concatenate([back[::-1], p[1:]])


def place(hours: float) -> np.ndarray:
    """Where on that path the ship is, ``hours`` from the lowest point."""
    t, p = path()
    return np.array([np.interp(hours, t, p[:, 0]), np.interp(hours, t, p[:, 1])])


if __name__ == "__main__":
    t, p = path()
    print("hours each way", t[-1], "furthest", p.max(0), p.min(0))
    print("at the bang", place(-21.3), np.hypot(*place(-21.3)))
    print("fuse", fuse(), "late", late(), "silence", silence())

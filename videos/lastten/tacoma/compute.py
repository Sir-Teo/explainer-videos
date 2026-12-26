"""The numbers of the film: the bridge, how it moved, when it fell, and why.

Sources: [R] Ammann, von Kármán and Woodruff, *The Failure of the Tacoma Narrows Bridge*, 28 March 1941; [W] Washington State Department of
Transportation, *Tacoma Narrows Bridge history*; [G] Green and Unruh, *American Journal of Physics* 74, 706 (2006)."""

from __future__ import annotations

import numpy as np

FT, MPH = 0.3048, 0.44704
MAIN, SIDE, WIDE, DEEP = 2800, 1100, 39, 8                       # feet [R]
SPANS = (("Tacoma Narrows", 2800, 39), ("Golden Gate", 4200, 90), ("George Washington", 3500, 106), ("Bronx–Whitestone", 2300, 74))
RATIO = {"Tacoma Narrows": 72, "Golden Gate": 46.7, "George Washington": 33, "Bronx–Whitestone": 31}      # span to width [R]
BUILT_FOR, BLEW = 100, 42                                       # miles an hour [R]
COST, ASKED, OFFERED = 6.4, 11.0, 7.0                           # millions of dollars [R, W]
OPENED, FELL = (1940, 7, 1), (1940, 11, 7)

BOUNCE, TWIST = 37 / 60, 12 / 60                                # turns a second: before ten o'clock, and after [R]
EDGE = 28                                                       # feet between the two edges at the worst [R]
HOLES = 0.11                                                    # Strouhal's number for such a section: gives the one a second of [G]


def tilt_most() -> float:
    """The angle at which one edge stands ``EDGE`` feet over the other, in degrees."""
    return float(np.degrees(np.arcsin(EDGE / WIDE)))


def shed(mph: float = BLEW) -> float:
    """Eddies a second behind a still deck 8 feet deep."""
    return HOLES * mph * MPH / (DEEP * FT)


def crossing(mph: float = BLEW) -> float:
    """Seconds a large eddy takes across the deck, at a quarter of the wind's speed [G]."""
    return WIDE * FT / (0.25 * mph * MPH)


def turning_point() -> float:
    """The wind (mph) at which an eddy crosses in just one turn of the twist: faster than this, each eddy gives more than it takes."""
    return WIDE * FT * TWIST / 0.25 / MPH


def days() -> int:
    from datetime import date
    return (date(*FELL) - date(*OPENED)).days


# ------------------------------------------------------------------------------------------------------- how the roadway moves
H = MAIN * FT / 2


def bounce(x, t, feet: float = 3.0, n: int = 9, rate: float = BOUNCE):
    """Standing waves up and down, ``n`` of them between the towers; ``feet`` from crest to trough."""
    u = np.clip((np.asarray(x, float) + H) / (2 * H), 0, 1)
    side = np.where(np.abs(x) > H, np.sin(np.pi * np.clip((np.abs(x) - H) / (SIDE * FT), 0, 1)) * 0.25, 0.0)
    return feet * FT / 2 * (np.sin(n * np.pi * u) + side) * np.cos(2 * np.pi * rate * t)


def twist(x, t, most: float = 35.0, rate: float = TWIST):
    """The two halves of the span turning opposite ways, still in the middle: radians."""
    x = np.asarray(x, float)
    a = np.where(np.abs(x) <= H, np.sin(np.pi * x / H), 0.0)
    side = np.where(np.abs(x) > H, -np.sign(x) * 0.10 * np.sin(np.pi * np.clip((np.abs(x) - H) / (SIDE * FT), 0, 1)), 0.0)
    return np.radians(most) * (a + side) * np.sin(2 * np.pi * rate * t)


# ----------------------------------------------------------------------------------------------- the wind that is computed for the film
def still_deck(t):
    return 0.0 * np.asarray(t, float)


def turning_deck(t):
    """The twist as it was, five seconds a turn, growing from three degrees to thirty."""
    t = np.asarray(t, float)
    return np.radians(3 + 27 * np.clip(t / 24, 0, 1) ** 1.5) * np.sin(2 * np.pi * TWIST * t)


def flow(turning: bool) -> dict:
    """The air past the section.  ``a_second`` sets how fast the deck turns for the wind: a turn in the time the wind goes 7.9 decks, as at 42 mph."""
    from explainer.lastten import windflow as F
    a_second = int(round(F.CHORD / F.U0 * (BLEW * MPH) / (WIDE * FT) / 30)) * 30
    return F.wind(turning_deck if turning else still_deck, 40.0 if turning else 14.0, a_second, name="tacoma")

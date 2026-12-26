"""The numbers of the film, worked out from the tank's own.  ``python -m videos.lastten.molasses.compute`` prints them.

From Burtis S. Brown, "Details of the Failure of a 90-Foot Molasses Tank", *Engineering News-Record*, 15 May 1919, pp. 974-976: 90 feet across, 48 feet
10 inches of molasses at 90 pounds a cubic foot (11.75 a gallon), plates of 1/2 to 5/8 inch at the bottom, joints taken as 66 per cent as strong as the plate."""

from __future__ import annotations

import math

ACROSS, DEEP = 90.0, 48 + 10 / 12               # feet
HEAVY, WATER = 90.0, 62.4                       # pounds a cubic foot
THIN, THICK = 0.5, 0.625                        # inches
JOINT = 0.66
TEST = 0.5                                      # feet of water in the test
GALLON = 231 / 1728                             # cubic feet


def gallons() -> float:
    return math.pi * ACROSS ** 2 / 4 * DEEP / GALLON


def tons(metric: bool = False) -> float:
    return math.pi * ACROSS ** 2 / 4 * DEEP * HEAVY / (2204.62 if metric else 2000)


def pull(deep: float = DEEP, heavy: float = HEAVY) -> float:
    """Pounds that try to tear a ring of the wall one foot high, at the bottom: half the tank's width times the pressure there."""
    return heavy * deep * ACROSS / 2


def stress(thick: float = THIN, joint: float = 1.0) -> float:
    """Pounds on each square inch of the steel."""
    return pull() / (12 * thick) / joint


def tested() -> float:
    """What share of the full tank's pull the test put on the lowest ring."""
    return pull(TEST, WATER) / pull()


if __name__ == "__main__":
    print(f"{gallons():,.0f} gallons, {tons():,.0f} short tons, {tons(True):,.0f} tonnes")
    print(f"pull on a foot of the wall: {pull():,.0f} lb; on the test: {pull(TEST, WATER):,.0f} lb, 1/{1 / tested():.0f}")
    print(f"stress {stress():,.0f} and {stress(THICK):,.0f}; at the joints {stress(THIN, JOINT):,.0f} and {stress(THICK, JOINT):,.0f}")

"""The film's numbers, in the report's units and in metres, and what follows from them (tests/lastten/test_peigneur.py)."""

from __future__ import annotations

import datetime

FT = 0.3048
LEVELS = (1000, 1300, 1500)                 # feet: the mine's working levels in the story
ROOM = (160, 75)                            # feet: the lowest level's rooms, wide and high
RIG_DEPTH = 11                              # feet of water at the rig, at most
PLANNED = (50, 165)                         # feet from the salt
BIT = 14.75                                 # inches
STUCK = (1228, 1248)                        # feet
STRING, NEEDLE = 78_000, (78, 220, 40, 100, 400)       # pounds; thousands of pounds on the indicator, in the order they were seen
MINERS, VISITORS, TRIPS = 48, 3, 4
SHAFT_TO_HOLE = 2150                        # feet (a second-hand figure, used only to draw the section)
CRATER, WHIRL_MILES, SHORE_ACRES, LAKE_ACRES = 1500, 0.25, 65, 1000
SETTLED = 32_000_000

UNDERGROUND = MINERS + VISITORS
DAY = datetime.date(1980, 11, 20)
MEETING, SPUD = datetime.date(1980, 11, 17), datetime.date(1980, 11, 18)


def metres(ft: float) -> float:
    return ft * FT


def tonnes(lb: float) -> float:
    return lb * 0.45359237 / 1000


def lake_volume(depth_ft: float = 8.0) -> float:
    """Cubic metres in the lake at a mean depth (the report gives 4 to 15 feet)."""
    return LAKE_ACRES * 4046.86 * metres(depth_ft)

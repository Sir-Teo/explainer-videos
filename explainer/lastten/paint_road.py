"""The paint of a road bridge and of what stands on it, worked out pixel by pixel (see ``render3d._paint``)."""

from __future__ import annotations

import numpy as np
from numba import njit

from .brush import _hash, _line, _mix, fbm, smooth

ROAD_PAINT = {"concrete road": 60, "girder": 61, "tower steel": 62, "pier": 63, "motor car": 64, "wood": 65}


@njit(cache=True)
def paint_road(what, x, y, up, foot, c):
    """``x`` along, ``y`` across, ``up``; see ``render3d._paint``."""
    octs = max(0.6, min(5.0, np.log2(max(1.01, 3.0 / max(foot, 1e-3)))))
    if what == 60:                                                  # a concrete slab with a kerb line, joints, tyre tracks and a centre line
        g = 0.86 + 0.28 * fbm(x / 3.6, y / 2.2, 11, octs)
        worn = 0.10 * (np.exp(-((abs(y) - 1.25) / 0.33) ** 2) + np.exp(-((abs(y) - 2.75) / 0.33) ** 2))
        g *= (1 - worn) * (0.93 + 0.14 * _hash(int(np.floor(x / 7.62)), 1 if y > 0 else 2, 5))
        for k in range(3):
            c[k] *= g
        _mix(c, 0.65 * _line(np.mod(x, 7.62) - 3.81, 0.03, foot), 0.05, 0.05, 0.05)
        _mix(c, 0.85 * _line(y, 0.065, foot), 0.70, 0.66, 0.52)
    elif what == 61:                                                # plate girder: stiffeners, seams, rivets, rain streaks
        g = 0.86 + 0.28 * fbm(x / 1.1, up / 5.0, 31, octs)
        for k in range(3):
            c[k] *= g
        s = np.mod(x, 1.27) - 0.635
        _mix(c, 0.55 * _line(s - 0.05, 0.035, foot), 0.07, 0.08, 0.08)
        _mix(c, 0.35 * _line(s + 0.03, 0.03, foot), 0.52, 0.54, 0.52)
        _mix(c, 0.45 * _line(np.mod(x, 15.24) - 7.62, 0.16, foot), 0.16, 0.17, 0.17)
        if foot < 0.08:
            r = np.sqrt((np.mod(x, 0.15) - 0.075) ** 2 + (abs(up - 0.0) - 1.08) ** 2)
            _mix(c, 0.5 * _line(r, 0.02, foot), 0.5, 0.52, 0.5)
    elif what == 62:                                                # riveted boxes: seams across every few metres, and a darker edge
        g = 0.88 + 0.24 * fbm(x / 1.5 + 9 * y, up / 7.0, 41, octs)
        for k in range(3):
            c[k] *= g
        _mix(c, 0.40 * _line(np.mod(up, 9.6) - 4.8, 0.10, foot), 0.08, 0.09, 0.09)
        _mix(c, 0.28 * _line(np.mod(up, 2.4) - 1.2, 0.03, foot), 0.08, 0.09, 0.09)
    elif what == 63:                                                # cast concrete with the tide's marks on it
        g = 0.80 + 0.40 * fbm(x / 1.7 + 3.1 * y, up / 0.9, 51, octs)
        for k in range(3):
            c[k] *= g
        _mix(c, 0.5 * _line(np.mod(up, 1.6) - 0.8, 0.02, foot), 0.1, 0.1, 0.1)
        wet = smooth(3.4, 1.8, up + 0.8 * fbm(x / 1.1, y / 1.1, 52, octs))
        _mix(c, 0.75 * wet, 0.055, 0.065, 0.05)
    elif what == 64:                                                # a saloon of the thirties: x from its middle, up from the road
        if up > 1.06 and up < 1.52 and abs(x + 0.35) < 1.42:
            post = max(_line(x + 0.42, 0.05, foot), _line(x - 0.92 + 0.35 * (up - 1.06), 0.05, foot), _line(x + 1.55, 0.09, foot))
            side = smooth(0.42, 0.55, abs(y))
            _mix(c, (1 - post * side) * 0.95, 0.035, 0.04, 0.048)
        elif up > 1.06 and up < 1.52 and abs(y) < 0.56:
            _mix(c, 0.95 * (1 - _line(y, 0.025, foot)), 0.035, 0.04, 0.048)
        _mix(c, 0.6 * _line(up - 1.0, 0.015, foot), 0.45, 0.45, 0.42)
        for d in (-0.45, 0.72):
            if up < 1.0 and up > 0.45:
                _mix(c, 0.5 * _line(x - d, 0.012, foot), 0.02, 0.02, 0.02)
    elif what == 65:
        g = 0.75 + 0.5 * fbm(x / 0.9, y * 9.0, 61, octs)
        for k in range(3):
            c[k] *= g

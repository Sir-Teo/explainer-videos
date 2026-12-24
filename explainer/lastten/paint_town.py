"""The paints of shores and houses: rock, walls, tiles (numbers 40 to 59 of ``render3d.PAINT``), worked out pixel by pixel.

After editing this file, delete ``explainer/lastten/__pycache__/render3d._paint-*`` and ``render3d._raster-*``: numba (0.68) keeps the compiled
renderer by the content of ``render3d.py`` alone, so neither this change nor a ``touch`` of that file reaches it.

What a point's own coordinates mean, by paint (metres unless said):

    rock      the world's x, y, z; the vertex colour is not a colour but (share of grass, tone 0..1, share of bare trodden earth, or below
              zero how much a steep face is broken into blocks)
    ground    the world's x, y, z: gravel and cobbles of a street
    wall, logs, brick    x along the wall from its middle, z up from its foot, and y = wall_code(...): its length, windows and height
    tiles, copper, shingles    x along the ridge, y a seed, z up the slope from the eaves
    quay      x along the quay, z the world's: a timber front with posts
    planks    x along the boards, y across them, z a seed
    snow      the world's x, y, z
    leaves    any three coordinates that move with the tree
    cloth     x the way round the body, y a seed and, after the point, how deep the folds are, z up
    strakes   the side of a boat: x along, z up"""

from __future__ import annotations

import numpy as np
from numba import njit

from .brush import _hash, _line, _mix, fbm, smooth, value_noise

TOWN_PAINT = {"rock": 40, "ground": 41, "wall": 42, "logs": 43, "brick": 44, "tiles": 45, "copper": 46, "shingles": 47, "quay": 48, "planks": 49,
              "leaves": 50, "cloth": 51, "strakes": 52, "spar": 53, "gable": 54, "log gable": 55, "brick gable": 56, "snow": 57}

STOREY, PITCH = 3.1, 1.15        # metres from floor to floor; how steeply roofs rise


def wall_code(length: float, bays: int, high: float, seed: int) -> float:
    """What the wall paints need to know, in one number: length (under 100 m), windows in a row, height of the eaves, and a seed."""
    return int(seed % 100) * 100000 + int(bays) * 1000 + int(round(length * 10)) + round(high, 1) / 100


@njit(cache=True)
def _octaves(size, foot):
    """How many octaves of noise of this size a pixel can still show."""
    return max(0.6, min(5.0, np.log2(max(1.01, size / max(foot, 1e-3)))))


@njit(cache=True)
def _between(x, a, b, seed):
    """Which of the uneven steps along ``x`` this is: (its number, how far past its start, how far to its end)."""
    i = np.floor(x)
    lo = i + 0.64 * (_hash(int(i) + a, b, seed) - 0.5)
    if x < lo:
        i -= 1
        return i, x - i - 0.64 * (_hash(int(i) + a, b, seed) - 0.5), lo - x
    hi = i + 1 + 0.64 * (_hash(int(i) + 1 + a, b, seed) - 0.5)
    if x >= hi:
        i += 1
        return i, x - hi, i + 1 + 0.64 * (_hash(int(i) + 1 + a, b, seed) - 0.5) - x
    return i, x - lo, hi - x


@njit(cache=True)
def _broken(p, q, size, seed, foot):
    """Rock that has come away along its joints in blocks about ``size`` metres high: (light on this block's face, -1 to 1; how much of an open
    joint is here; the shade under a block that stands out above)."""
    j, y0, y1 = _between(q / size, 0, 0, seed)
    x = p / (1.7 * size) + 0.37 * j + 0.5 * (_hash(int(j), 4, seed) - 0.5) * (y0 - y1)              # the upright joints lean, each course its own way
    i, x0, x1 = _between(x, 0, int(j), seed + 1)
    ii, jj = int(i), int(j)
    k = _hash(ii, jj, seed + 2)
    face = (k - 0.5) * 1.3 + (_hash(ii, jj, seed + 3) - 0.5) * 1.3 * (x0 - x1) + 0.8 * (_hash(ii, jj, seed + 4) - 0.35) * (y0 - y1)
    w = foot + 0.015
    ragged = 0.5 + 1.0 * value_noise(p / 0.35, q / 0.35, seed + 9) if foot < 0.4 else 1.0
    gap = max(smooth(0.45, 0.85, _hash(ii, jj, seed + 5)) * _line(x0 * 1.7 * size, 0.035 * ragged, w), smooth(0.45, 0.85, _hash(ii + 1, jj, seed + 5)) * _line(x1 * 1.7 * size, 0.035 * ragged, w))
    gap = max(gap, smooth(0.35, 0.8, _hash(ii // 2, jj, seed + 6)) * _line(y0 * size, 0.04 * ragged, w), smooth(0.35, 0.8, _hash(ii // 2, jj + 1, seed + 6)) * _line(y1 * size, 0.04 * ragged, w))
    under = smooth(0.0, 0.5, _hash(ii // 2, jj + 1, seed + 7) - 0.4) * (1 - smooth(0.0, 0.42, y1))
    return max(-1.0, min(1.0, face)), gap, under


@njit(cache=True)
def _crack(p, q, gap, seed, foot):
    """The few long cracks of smooth, ice-worn rock: thin, wandering, and never far without a break."""
    s = p / gap + 0.9 * (fbm(q / (1.7 * gap), p / (2.5 * gap), seed, 3.0) - 0.5)
    i = np.floor(s)
    if _hash(int(i), 7, seed) < 0.35:
        return 0.0
    there = smooth(0.50, 0.62, value_noise(q / (0.9 * gap), 5.0 * i, seed + 1))
    return there * _line((s - i - 0.5) * gap, 0.012 + 0.035 * value_noise(q / 0.9, i, seed + 2) ** 2, foot + 0.02)


@njit(cache=True)
def _rock(x, y, z, foot, c):
    grass, tone, earth = c[0], c[1], max(0.0, c[2])
    broken = max(0.0, -c[2])
    a, b = 0.88 * x + 0.47 * y, -0.47 * x + 0.88 * y
    # a rock is seen from the side and from above, so its noise runs in slanted planes of the space it stands in
    b *= 1.0 if y > -685 else -1.0                                                           # up the slope on either shore, or it would smear
    u, v = a + 0.31 * z, z * 1.15 + 0.55 * b
    w = smooth(0.38, 0.62, grass + 0.95 * (fbm(x / 5.5, y / 5.5 + 0.2 * z, 19, _octaves(5.5, foot)) - 0.5)) if grass > -0.07 else 0.0
    we = smooth(0.40, 0.62, earth + 0.5 * (fbm(x / 4, y / 4, 23, _octaves(4.0, foot)) - 0.5)) if earth > 0.14 else 0.0
    r = g = bl = 0.0
    oc = _octaves(5.0, foot)
    n = fbm(u / 5.0, v / 5.0, 12, oc)
    if w < 0.99 and we < 0.99:
        big = fbm(u / 23, v / 23, 11, 2.0)
        e = max(0.10, 0.6 * foot)
        lee = fbm((u - 0.8 * e) / 5.0, (v + e) / 5.0, 12, oc)
        k = 1 + max(-0.45, min(0.45, (n - lee) / e * 1.0)) * (0.55 + 0.45 * broken)          # lit from the west and above
        r, g, bl = 0.300, 0.288, 0.270
        p = smooth(0.40, 0.70, big)
        r, g, bl = r + p * 0.060, g + p * 0.018, bl - p * 0.008                          # pink gneiss in grey granite
        band = fbm(u / 19 + 0.4 * n, v / 0.9 + 1.5 * n, 13, _octaves(0.9, foot)) - 0.5          # its veins
        k *= 1 + 0.38 * band
        run = fbm(a / 1.3 + 0.8 * n, z / 13 + b / 30, 14, _octaves(1.3, foot))                 # where the rain runs down it, black with algae
        d = 0.62 * smooth(0.52, 0.76, run) * (1 - 0.8 * grass) * (0.25 + 0.75 * broken) * smooth(1.5, 5.0, z)
        r, g, bl = r + (0.105 - r) * d, g + (0.102 - g) * d, bl + (0.096 - bl) * d
        if broken > 0.05 and foot < 6:                                                     # faces of blocks, large and small, and what gapes between them
            wx, wz = 1.1 * (fbm(a / 7, z / 7, 15, 3.0) - 0.5), 1.1 * (fbm(a / 7 + 9, z / 7, 16, 3.0) - 0.5)
            pa, pz = a + 0.22 * z + wx, z - 0.17 * a + 0.30 * b + wz
            some = smooth(0.40, 0.62, fbm(a / 8 + 30, z / 8, 27, 2.0))                                # shattered here, whole there
            f1, j1, u1 = _broken(pa, pz, 4.6, 116, foot)
            f2, j2, u2 = _broken(pa + 0.25 * pz, pz + 0.1 * pa, 1.7, 126, foot) if foot < 1.4 else (0.0, 0.0, 0.0)
            f3, j3, u3 = _broken(pa - 0.3 * pz, pz - 0.15 * pa, 0.62, 136, foot) if foot < 0.45 and some > 0.01 else (0.0, 0.0, 0.0)
            fade2, fade3 = 1 - smooth(0.6, 1.4, foot), 1 - smooth(0.18, 0.45, foot)
            k *= (1 + broken * (0.24 * f1 + (0.10 + 0.18 * some) * f2 * fade2 + 0.17 * some * f3 * fade3)) * (1 - broken * min(0.55, 0.34 * u1 + (0.12 + 0.20 * some) * u2 * fade2 + 0.16 * some * u3 * fade3))
            t = broken * max(0.60 * j1, (0.18 + 0.36 * some) * j2 * fade2, 0.34 * some * j3 * fade3)
            r, g, bl = r * (1 - t), g * (1 - t), bl * (1 - 0.95 * t)
        if foot < 0.8 and broken < 0.9:
            t = (1 - broken) * 0.55 * max(_crack(a + 0.2 * z, b, 9.0, 216, foot), 0.8 * _crack(b - 0.35 * a, a, 13.0, 226, foot)) * (1 - smooth(0.3, 0.8, foot))
            r, g, bl = r * (1 - t), g * (1 - t), bl * (1 - t)
        if foot < 0.5:                                                                   # the grain of the stone, and its pits
            fine = fbm(u / 0.42, v / 0.42, 17, _octaves(0.42, foot))
            k *= 1 + (1 - smooth(0.12, 0.5, foot)) * 0.95 * (fine - 0.5) - 0.30 * (1 - smooth(0.05, 0.2, foot)) * smooth(0.60, 0.74, fbm(u / 0.17 + 40, v / 0.17, 45, _octaves(0.17, foot)))
        l = smooth(0.56, 0.70, fbm(u / 0.9 + 50, v / 0.9, 18, _octaves(0.9, foot))) * (0.42 if foot < 0.6 else 0.25)       # lichen, grey and here and there yellow
        yel = 0.35 * smooth(0.66, 0.78, big)
        r, g, bl = r + (0.39 - r) * l, g + (0.385 - g) * l, bl + (0.33 - 0.2 * yel - bl) * l
        q = k * (0.78 + 0.44 * tone)
        r, g, bl = r * q, g * q, bl * q
    # grass and scrub hold where it is level enough, first in the hollows
    if w > 0 and we < 0.99:
        m = fbm(x / 9, y / 9, 20, _octaves(9.0, foot))
        f = fbm(x / 0.55, y / 0.55 + 0.7 * z, 21, _octaves(0.55, foot))
        s = 0.58 + 0.84 * f
        if foot < 0.12:                                                                  # blades
            s *= 1 + (1 - smooth(0.03, 0.12, foot)) * 0.9 * (value_noise(x / 0.045 + 9 * f, (y + z) / 0.16, 28) - 0.5)
        dry = 0.35 * smooth(0.40, 0.66, m) + 0.65 * smooth(0.34, 0.62, fbm(x / 47, y / 47, 25, 3.0))
        gr, gg, gb = (0.128 + 0.150 * dry) * s, (0.140 + 0.090 * dry) * s, (0.066 + 0.066 * dry) * s
        bush = smooth(0.56, 0.68, fbm(x / 3.4 + 20, y / 3.4, 22, _octaves(3.4, foot))) * 0.60
        gr, gg, gb = gr + (0.070 - gr) * bush, gg + (0.080 - gg) * bush, gb + (0.042 - gb) * bush
        lip = 1 - 0.45 * 4 * w * (1 - w)                                                  # a dark edge of turf where it meets the stone
        r, g, bl = (r + (gr - r) * w) * lip, (g + (gg - g) * w) * lip, (bl + (gb - bl) * w) * lip
    if we > 0:
        w = we
        s = (0.62 + 0.76 * fbm(x / 0.6, y / 0.6, 24, _octaves(0.6, foot))) * (0.66 + 0.68 * fbm(x / 5.5, y / 9.0, 26, _octaves(5.5, foot)))
        if foot < 0.10:                                                              # stones and straw trodden into it
            i, j = int(np.floor(x / 0.21)), int(np.floor(y / 0.19))
            st = _hash(i, j, 27)
            if st > 0.62:
                ax, ay = (i + 0.3 + 0.4 * _hash(i, j, 28)) * 0.21, (j + 0.3 + 0.4 * _hash(i, j, 29)) * 0.19
                rad = 0.018 + 0.055 * (st - 0.62)
                e = np.sqrt((x - ax) ** 2 + ((y - ay) * (1 + 0.8 * _hash(i, j, 30))) ** 2)
                s *= 1 + (1 - smooth(0.03, 0.10, foot)) * (0.75 * _hash(i, j, 31) - 0.30) * smooth(rad + 0.6 * foot, rad - 0.6 * foot, e)
        damp = smooth(0.52, 0.68, fbm(x / 13, y / 13, 29, _octaves(13.0, foot)))                # puddled and grassed-over patches
        r, g, bl = r + (0.33 * s - r) * w, g + (0.285 * s - g) * w, bl + (0.225 * s - bl) * w
        d = 0.45 * damp * w
        r, g, bl = r + (0.150 * s - r) * d, g + (0.140 * s - g) * d, bl + (0.090 * s - bl) * d
    if z < 2.2:                                                                    # the waterline: a dark band, weed at its foot
        lip = 0.10 + 0.95 * n + 0.5 * (fbm(a / 1.1, b / 1.1, 44, _octaves(1.1, foot)) - 0.5)
        w = (1 - smooth(lip, lip + 0.30 + 0.5 * foot, z)) * (0.80 + 0.40 * (n - 0.5))
        r, g, bl = r + (0.075 - r) * 0.80 * w, g + (0.074 - g) * 0.80 * w, bl + (0.058 - bl) * 0.80 * w
    c[0], c[1], c[2] = r, g, bl


@njit(cache=True)
def _wall(what, x, code, z, foot, c):
    """A house front.  ``what``: 0 plaster, 1 logs or boards, 2 brick; ten more for a gable."""
    gable, kind = what >= 10, what % 10
    whole = np.floor(code + 1e-7)
    high = (code - whole) * 100
    seed, rest = int(whole // 100000), whole % 100000
    bays, long = int(rest // 1000), (rest % 1000) / 10
    half = long / 2
    n = fbm((x + 31 * seed) / 3.1, z / 3.1, 30, _octaves(3.1, foot))
    if kind == 0:
        blot = fbm((x + 17 * seed) / 1.1, z / 4.5, 31, _octaves(1.1, foot))
        s = 0.86 + 0.28 * n
        s *= 1 - 0.17 * smooth(0.52, 0.80, blot) * smooth(0.0, high, z)                  # rain below the eaves
        old = smooth(0.42, 0.66, fbm((x + 11 * seed) / 6.5, z / 4.2 + seed, 42, _octaves(4.2, foot)))    # limewash of other years
        s *= 1 + 0.13 * (old - 0.5)
        c[0], c[1], c[2] = c[0] * s * (1 + 0.03 * old), c[1] * s, c[2] * s * (1.03 - 0.10 * old)
        if foot < 0.10:                                                              # trowelled by hand
            s = 1 + (1 - smooth(0.03, 0.10, foot)) * 0.30 * (fbm(x / 0.34, z / 0.34, 43, _octaves(0.34, foot)) - 0.5)
            c[0], c[1], c[2] = c[0] * s, c[1] * s, c[2] * s
        bare = 0.0
        if _hash(seed, 1, 33) > 0.6 and seed < 90 and bays > 0:
            bare = 0.42 * smooth(0.66, 0.74, fbm((x + 7 * seed) / 2.3, z / 1.9 + 3, 32, _octaves(2.3, foot)))
        if bare > 0.01:                                                              # brick where the plaster has come off
            row = np.floor(z / 0.09)
            joint = max(_line(np.mod(z, 0.09) - 0.045, 0.036, foot), 0.0) * _line(np.mod(x + 0.13 * np.mod(row, 2), 0.27) - 0.135, 0.122, foot)
            _mix(c, bare, 0.30 + 0.12 * joint, 0.20 + 0.02 * joint, 0.17)
        if bays == 0:                                                                 # a rampart: rough courses of stone
            row = np.floor(z / 0.42 + 0.5 * n)
            i = np.floor(x / 0.85 + 0.43 * row)
            j = _line(np.mod(z / 0.42 + 0.5 * n, 1.0) * 0.42 - 0.21, 0.185, foot) * _line(np.mod(x / 0.85 + 0.43 * row, 1.0) * 0.85 - 0.425, 0.39, foot)
            s = (0.70 + 0.34 * j) * ((0.78 + 0.44 * _hash(int(i), int(row), 40)) if foot < 0.7 else 1.0)
            c[0], c[1], c[2] = c[0] * s, c[1] * s, c[2] * s
        _mix(c, 0.55 * (1 - smooth(0.0, 1.3 + 1.6 * n, z)), 0.23, 0.215, 0.19)             # mud and damp at its foot
        if _hash(seed, 2, 33) > 0.35 and 0 < bays and (seed < 90 or long < 30):                                                # hewn stones at the corners
            t = _line(abs(x) - half + 0.35, 0.18 + 0.15 * np.mod(np.floor(z / 0.45), 2), foot)
            _mix(c, 0.45 * t, 0.40, 0.375, 0.34)
    elif kind == 1:
        row = np.floor(z / 0.27)
        s = (0.72 + 0.5 * _hash(int(row), seed, 34)) * (0.75 + 0.5 * n)
        s *= 0.55 + 0.45 * _line(np.mod(z, 0.27) - 0.135, 0.105, foot) / (0.78 if foot > 0.27 else 1)
        grain = fbm(x / 1.3 + 5 * row, z / 0.05, 35, _octaves(0.05, foot) if foot < 0.05 else 0.6)
        s *= 0.8 + 0.4 * grain
        for k in range(3):
            c[k] *= s
        _mix(c, 0.5 * _line(abs(x) - half + 0.12, 0.13, foot), 0.17, 0.14, 0.115)
    else:
        row = np.floor(z / 0.09)
        j = _line(np.mod(z, 0.09) - 0.045, 0.037, foot) * _line(np.mod(x + 0.13 * np.mod(row, 2), 0.27) - 0.135, 0.124, foot)
        s = (0.72 + 0.56 * n) * (0.62 + 0.42 * j) * (0.85 + 0.3 * _hash(int(row), int(np.floor(x / 0.27)), 36) if foot < 0.15 else 1.0)
        for k in range(3):
            c[k] *= s
    # windows, row over row
    if bays > 0:
        pitch = long / bays
        q = np.floor((x + half) / pitch)
        mid = x + half - (q + 0.5) * pitch
        floor_ = np.floor(z / STOREY)
        up = z - floor_ * STOREY - 1.15
        big = 1.0 if kind == 0 else 0.72
        wh, ww = 1.55 * big, min(0.50 * big + 0.10 * _hash(seed, 3, 33), 0.36 * pitch)
        room = floor_ * STOREY + 1.15 + wh + 0.35 < high
        if gable and not room:
            top = high + PITCH * half - (floor_ * STOREY + 1.15 + wh)
            room = PITCH * (abs(x - mid) + ww + 0.45) < top
            wh *= 0.8
        door = floor_ == 0 and _hash(int(q), seed, 37) > (0.72 if bays > 1 else 0.4)
        if door:
            up, wh, ww = z, 2.3, min(0.62 + (0.45 if _hash(int(q), seed, 38) > 0.6 else 0.0), 0.40 * pitch)
        blind = _hash(int(q) + 40 * int(floor_), seed, 39)
        if room and (door or blind > (0.07 if seed < 90 else 0.16)) and 0 <= q < bays:
            e = max(abs(mid) - ww, abs(up - wh / 2) - wh / 2)                              # below zero inside
            f = max(foot, 0.004)
            inside = max(0.0, min(1.0, 0.5 - e / f)) if f < 2 * ww else 0.8 * ww / f * min(1.0, wh / f)
            frame = max(0.0, min(1.0, 0.5 - (e - 0.13) / f)) - inside if f < 0.5 else 0.0
            if frame > 0 and kind != 1:
                _mix(c, 0.65 * frame, 0.50, 0.475, 0.43)
            elif frame > 0:
                _mix(c, 0.65 * frame, 0.34, 0.28, 0.21)
            if door:
                _mix(c, inside, 0.105, 0.078, 0.055)
                _mix(c, inside * 0.55 * _line(np.mod(mid, 0.22) - 0.11, 0.012, foot), 0.03, 0.025, 0.02)
            else:
                lit = _hash(int(q) + 40 * int(floor_), seed, 41)
                sky = 0.06 + 0.30 * lit * lit + 0.06 * (up / wh)                              # what the panes mirror
                _mix(c, inside, 0.66 * sky + 0.014, 0.76 * sky + 0.015, 0.88 * sky + 0.018)
                if foot < 0.12:
                    bar = max(_line(mid, 0.045, foot), _line(up - 0.62 * wh, 0.045, foot))
                    _mix(c, inside * bar, 0.42, 0.38, 0.32)
                    lead = max(_line(np.mod(mid + 5, 0.15) - 0.075, 0.007, foot), _line(np.mod(up, 0.17) - 0.085, 0.007, foot))
                    _mix(c, 0.7 * inside * lead, 0.05, 0.05, 0.05)
                deep = 0.22 if kind == 0 else 0.10                                          # the wall's thickness: a dark lintel, a pale side
                _mix(c, 0.80 * inside * _line(up - wh, deep, foot), 0.012, 0.012, 0.014)
                _mix(c, 0.60 * inside * _line(mid - ww, 0.45 * deep, foot), 0.02, 0.02, 0.02)
                _mix(c, 0.55 * inside * _line(mid + ww, 0.40 * deep, foot), 0.30, 0.28, 0.25)
                if _hash(seed, 4, 33) > 0.5 and seed < 90 and blind < 0.85 and f < 0.4 and pitch > 3.4 * ww:       # shutters, open
                    t = _line(abs(mid) - 1.55 * ww - 0.08, 0.5 * ww, foot) * _line(up - wh / 2, wh / 2, foot)
                    hue = _hash(seed, 5, 33)
                    _mix(c, 0.9 * t, 0.17 + 0.10 * (hue > 0.6), 0.135 + 0.020 * (hue < 0.4), 0.095 + 0.015 * (hue < 0.4))
                    _mix(c, 0.4 * t * _line(np.mod(abs(mid) - ww, 0.16) - 0.08, 0.010, foot), 0.04, 0.03, 0.03)
            sill = _line(up + 0.09, 0.05, foot) * _line(mid, ww + 0.16, foot)
            if not door:
                _mix(c, 0.6 * sill, 0.46, 0.44, 0.40)
                _mix(c, 0.45 * _line(up + 0.20, 0.06, foot) * _line(mid, ww + 0.14, foot), 0.12, 0.11, 0.10)          # its shadow, and drips from its ends
                if foot < 0.4 and -1.5 < up < -0.15:
                    drip = smooth(0.50, 0.80, value_noise(3.1 * x + 17 * floor_, 0.4 * up, 44)) * (1 - smooth(0.3, 1.4, -up)) * _line(mid, ww + 0.10, foot)
                    _mix(c, 0.22 * drip, 0.20, 0.185, 0.16)
    if not gable:
        s = 1 - 0.45 * smooth(high - 1.3, high - 0.05, z)                                  # under the eaves
        c[0], c[1], c[2] = c[0] * s, c[1] * s, c[2] * s
    s = 0.72 + 0.28 * smooth(0.0, 4.0, z)                                            # streets are narrow: less sky down there
    c[0], c[1], c[2] = c[0] * s, c[1] * s, c[2] * s


@njit(cache=True)
def paint_town(what, x, y, up, foot, c):
    """Change ``c``, the vertex's colour, at a point whose own coordinates are ``x``, ``y``, ``up``; ``foot``: metres to a pixel there."""
    if what == 40:
        _rock(x, y, up, foot, c)
    elif what == 41:
        n = fbm(x / 7, y / 7, 50, _octaves(7.0, foot))
        s = 0.70 + 0.60 * n
        if foot < 0.12:                                                              # cobbles
            i, j = np.floor(x / 0.24), np.floor(y / 0.21 + 0.5 * np.mod(np.floor(x / 0.24), 2))
            e = max(abs(np.mod(x / 0.24, 1) - 0.5), abs(np.mod(y / 0.21 + 0.5 * np.mod(i, 2), 1) - 0.5))
            k = 1 - smooth(0.02, 0.12, foot)
            s *= 1 + k * (0.40 * (_hash(int(i), int(j), 51) - 0.5) - 0.40 * smooth(0.36, 0.5, e))
        wet = smooth(0.60, 0.74, fbm(x / 3.3 + 9, y / 3.3, 52, _octaves(3.3, foot)))
        s *= 1 - 0.35 * wet
        for k in range(3):
            c[k] *= s
    elif 42 <= what <= 44:
        _wall(what - 42, x, y, up, foot, c)
    elif 54 <= what <= 56:
        _wall(what - 44, x, y, up, foot, c)
    elif what == 45:                                                                 # pantiles
        sd = int(y)
        n = fbm((x + 13 * sd) / 2.7, up / 2.7, 53, _octaves(2.7, foot))
        m = fbm((x + 5 * sd) / 0.9, up / 6, 54, _octaves(0.9, foot))
        s = 0.62 + 0.62 * n
        if foot < 0.5:
            k = 1 - smooth(0.05, 0.5, foot)
            row = np.floor(up / 0.33)
            s *= 1 + k * (0.55 * (_hash(int(np.floor(x / 0.24)), int(row), sd) - 0.5) - 0.45 * _line(np.mod(up, 0.33) - 0.02, 0.028, foot)
                          + 0.26 * np.cos(2 * np.pi * x / 0.24) * (1 - smooth(0.03, 0.14, foot)))
        for k in range(3):
            c[k] *= s
        _mix(c, 0.60 * smooth(0.50, 0.76, m), 0.105, 0.090, 0.062)                        # soot and moss
        _mix(c, 0.38 * smooth(0.55, 0.72, fbm((x + 7 * sd) / 1.3, up / 1.1, 45, _octaves(1.1, foot))), 0.27, 0.245, 0.19)      # lichen
    elif what == 46:                                                                 # copper, green with streaks of brown
        sd = int(y)
        n = fbm((x + 13 * sd) / 1.6, up / 7, 55, _octaves(1.6, foot))
        s = 0.72 + 0.56 * n
        for k in range(3):
            c[k] *= s
        _mix(c, 0.55 * smooth(0.40, 0.72, fbm((x + 3 * sd) / 1.1, up / 6, 56, _octaves(1.1, foot))), 0.185, 0.165, 0.130)
        seam = _line(np.mod(x, 0.62) - 0.31, 0.022, foot)
        _mix(c, 0.55 * seam, 0.10, 0.13, 0.115)
        _mix(c, 0.35 * _line(np.mod(up + 0.9 * np.mod(np.floor(x / 0.62), 2), 1.8) - 0.9, 0.016, foot), 0.10, 0.12, 0.11)
    elif what == 47:                                                                 # split shingles, grey with age, turf in places
        sd = int(y)
        row = np.floor(up / 0.36)
        s = 0.66 + 0.66 * fbm((x + 13 * sd) / 2.1, up / 2.1, 57, _octaves(2.1, foot))
        if foot < 0.4:
            k = 1 - smooth(0.05, 0.4, foot)
            s *= 1 + k * (0.5 * (_hash(int(np.floor(x / 0.15 + 0.4 * row)), int(row), sd) - 0.5) - 0.5 * _line(np.mod(up, 0.36) - 0.02, 0.03, foot))
        for k in range(3):
            c[k] *= s
        _mix(c, 0.65 * smooth(0.60, 0.72, fbm((x + 3 * sd) / 1.9, up / 1.9 + 7, 58, _octaves(1.9, foot))), 0.115, 0.135, 0.055)
    elif what == 48:                                                                 # the quay's front: logs laid flat behind posts
        row = np.floor(up / 0.34)
        s = 0.55 + 0.45 * _hash(int(row), int(np.floor(x / 7.3 + 0.37 * row)), 59) + 0.35 * fbm(x / 1.7, up / 0.5, 60, _octaves(0.5, foot))
        h = np.mod(up, 0.34) / 0.34
        s *= (0.55 + 0.75 * np.sqrt(max(0.0, h * (2 - h)))) * (1 - 0.5 * _line(np.mod(up, 0.34) - 0.01, 0.022, foot)) if foot < 0.3 else 0.95
        s *= 1 - 0.35 * _line(np.mod(x, 3.0) - 0.30, 0.13, foot)                             # beside each post its shadow
        for k in range(3):
            c[k] *= s
        w = 1 - smooth(0.35, 0.75, up + 0.35 * (fbm(x / 1.2, 0.5, 61, 3.0) - 0.5))
        _mix(c, 0.85 * w, 0.050, 0.055, 0.034)
    elif what == 49:                                                                 # sawn boards
        row = np.floor(y / 0.26)
        near = 1 - smooth(0.05, 0.22, foot)
        s = 0.90 + near * 0.40 * (_hash(int(row), int(np.floor(x / 4.1 + 0.37 * row)), 62 + int(up)) - 0.5) + 0.30 * (fbm(x / 2.6, y / 0.12, 63, _octaves(0.12, foot)) - 0.5)
        s *= 0.75 + 0.5 * fbm(x / 6, y / 6, 64, _octaves(6.0, foot))
        s *= 1 - (0.08 + 0.57 * (1 - smooth(0.05, 0.16, foot))) * _line(np.mod(y, 0.26) - 0.012, 0.018, foot)          # gone before they beat against the pixels
        s *= 1 - 0.55 * near * _line(np.mod(x + 1.517 * row, 4.1) - 0.02, 0.014, foot)
        for k in range(3):
            c[k] *= s
    elif what == 50:                                                                 # y has run through the tree's own seed; leaves are drawn, not painted
        n = fbm((x + 0.63 * up) / 1.9, (y - 0.41 * up + 0.3 * x) / 1.9, 65, _octaves(1.9, foot))
        f = fbm(x / 0.42 + 0.5 * up, y / 0.42 + 1.9 * up, 66, _octaves(0.42, foot))
        s = 0.48 + 0.62 * n + 0.55 * (f - 0.28)
        c[0], c[1], c[2] = c[0] * s * (0.90 + 0.35 * n), c[1] * s, c[2] * s * 0.95
    elif what == 51:                                                                 # wool and linen: x round the body, y (fold depth, seed), z up
        sd = np.floor(y)
        deep = y - sd
        if foot < 0.09:
            near = 1 - smooth(0.02, 0.09, foot)
            w = 0.9 * (value_noise(0.9 * x + 3 * sd, 1.7 * up, 67) - 0.5)
            f = value_noise(2.3 * x + 11 * sd + 1.6 * w * up, 0.9 * up + sd + w, 68) - 0.5 + 0.5 * (value_noise(5.1 * x + 3 * sd + 2.2 * w, 1.4 * up, 69) - 0.5)
            s = 1 + near * (1.5 * deep * f + 0.16 * (fbm(3.1 * x, 7 * up, 75, 3.0) - 0.5))
            if foot < 0.012:                                                          # the weave
                s *= 1 + 0.10 * (_hash(int(np.floor(x * 60)), int(np.floor(up * 160)), 76) - 0.5)
            for k in range(3):
                c[k] *= s
    elif what == 52:                                                                 # overlapping strakes of a boat
        t = np.mod(up, 0.24)
        s = (0.80 + 0.35 * _hash(int(np.floor(up / 0.24)), int(np.floor(x / 3.7)), 69)) * (0.78 + 0.44 * fbm(x / 1.9, up / 0.3, 70, _octaves(0.3, foot)))
        s *= 1 - 0.6 * _line(t - 0.015, 0.03, foot)
        for k in range(3):
            c[k] *= s
    elif what == 53:                                                                 # a round of timber, bark or bare
        s = 0.72 + 0.56 * fbm(x / 1.5, 9 * y + up / 0.12, 71, _octaves(0.12, foot) if foot < 0.1 else 0.7)
        for k in range(3):
            c[k] *= s
    elif what == 57:                                                                 # snow: the world's x, y, z
        n = fbm(x / 4.5, y / 4.5 + 0.3 * up, 72, _octaves(4.5, foot))
        s = 0.86 + 0.26 * n
        c[0], c[1], c[2] = c[0] * s * (0.96 + 0.06 * n), c[1] * s, c[2] * s
        if foot < 0.5:                                                               # trodden paths and tracks
            m = smooth(0.52, 0.66, fbm(x / 6 + 30, y / 6, 73, 4.0)) * (1 if up < 4 else 0)
            _mix(c, 0.35 * m * (0.4 + 0.9 * fbm(x / 0.5, y / 0.5, 74, 3.0)), 0.40, 0.36, 0.31)

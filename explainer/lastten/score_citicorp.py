"""The sound of the fifth film, *The Tower at Citicorp Center* (New York, 1978): an electric piano, a vibraphone, a double bass, brushes and a few strings,
and the noises of a city at night, a wind tunnel, a welder's arc and a lake.  Everything is computed here; ``score`` takes these tables in and lays them
on the marks.

* ``music:midtown`` ``stilts`` ``doubt`` ``leverage`` ``lake`` ``telling`` ``welders`` ``watch`` ``morning``, composed to the time they are given (see ``score``).
* ``city`` (a great many streets, from above), ``arc`` (welding), ``tunnel`` (the fan), ``outboard`` (a small motor on flat water), each ``:on`` … ``:off``.
* ``hit:phone`` ``strike`` ``plate`` ``presses`` ``jet`` ``tone`` ``pen``.
"""

from __future__ import annotations

import sys

import numpy as np

from explainer.lastten import score as S
from explainer.lastten.score import SR, _add, _band, _fade, _line, _noise, _press, _ringing, _set, _space, _swells, _t, _through, hz
from explainer.lastten.score_lake import _bars, _low

CITICORP = "citicorp_v1"


# ------------------------------------------------------------------------------------------------------------ instruments
def _keys(notes, sec: float, seed: int = 0) -> np.ndarray:
    """An electric piano: a tine struck beside a pickup, bright when it is hit hard and round a moment later."""
    n, rng = int((sec + 3) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        a = max(0.0, a + rng.uniform(-0.008, 0.008))
        f, t = hz(m), _t(d + 0.35)
        hold = np.exp(-t * (0.55 + 0.012 * (m - 48))) * np.clip((d + 0.30 - t) / 0.30, 0, 1)
        w = 2 * np.pi * f * t
        y = np.sin(w + (0.35 + 1.5 * v * np.exp(-t * 3.2)) * np.sin(w + 0.4)) + 0.28 * np.sin(2 * w) * np.exp(-t * 2.4) + 0.10 * v * np.sin(7.1 * w) * np.exp(-t * 16)
        y = _fade(v * y * hold * (60 / m) ** 0.6, 0.004, 0.06)
        i = int(a * SR)
        y = y[: max(0, n - i)]
        out[i: i + len(y)] += y
    t = np.arange(n) / SR
    return _band(out * (1 + 0.16 * np.sin(2 * np.pi * 4.6 * t)), 60, 5200)


def _vibes(notes, sec: float, seed: int = 0) -> np.ndarray:
    """A vibraphone with its motor on slow."""
    n, rng = int((sec + 4) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        a = max(0.0, a + rng.uniform(-0.008, 0.008))
        f, t = hz(m), _t(min(d + 1.6, 4.0))
        y = np.sin(2 * np.pi * f * t) * np.exp(-t * 1.0) + 0.30 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t * 5.5) + 0.07 * np.sin(2 * np.pi * 10.1 * f * t) * np.exp(-t * 22)
        y = _fade(v * y * (1 + 0.24 * np.sin(2 * np.pi * 3.9 * (t + a))), 0.002, 0.7)
        i = int(a * SR)
        y = y[: max(0, n - i)]
        out[i: i + len(y)] += y
    return out


def _brushes(strokes, sec: float, seed: int = 0) -> np.ndarray:
    """(start, force, kind): 0 a sweep round the skin, 1 a tap, 2 the pedal cymbal."""
    n, rng = int((sec + 2) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, v, kind in strokes:
        t = _t(0.34 if kind == 0 else 0.13)
        x = rng.standard_normal(len(t))
        if kind == 0:
            y = _band(x, 900, 5200) * np.sin(np.pi * np.clip(t / 0.34, 0, 1)) ** 1.4 * 0.5
        elif kind == 1:
            y = _band(x, 500, 4800) * np.exp(-t * 42) + 0.5 * np.sin(2 * np.pi * 185 * t) * np.exp(-t * 48)
        else:
            y = _band(x, 5200, 11000) * np.exp(-t * 55) * 0.8
        i = int(max(0.0, a + rng.uniform(-0.006, 0.006)) * SR)
        y = _fade(v * y, 0.002, 0.03)[: max(0, n - i)]
        out[i: i + len(y)] += y
    return out


def _bowed(notes, voice, sec, seed, vib=4, swell=0.3):
    return _through(_line(notes, voice, sec, seed, vib, 0.15, swell, 99), voice)


# ------------------------------------------------------------------------------------------------------------------ pieces
# D minor, four chords that turn on a held A: Dm9, B flat maj7, Gm9, A7 with a flat ninth.  The tune climbs by fourths, as the tower does.
ROOTS = (38, 34, 31, 33)
CHORDS = ((53, 57, 60, 64), (53, 57, 58, 62), (53, 57, 58, 62), (52, 55, 58, 61))
TUNE = ([(0, 1.5, 62), (1.5, .5, 67), (2, 2, 72), (4, 1, 69)], [(0, 1.5, 62), (1.5, .5, 65), (2, 2, 70), (4, 1, 69)], [(0, 1.5, 58), (1.5, .5, 62), (2, 2, 67), (4, 1, 65)], [(0, 1.5, 64), (1.5, .5, 67), (2, 1, 70), (3, 2, 69)])


def midtown(sec):
    """Five beats to the bar at two in the morning: bass, brushes, an electric piano, and the tune on the vibraphone."""
    k, span = _bars(sec, 3.7)
    b = span / 5
    keys, vib, bass, br, high = [], [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        r = ROOTS[q] + (12 if ROOTS[q] < 33 else 0)
        bass += [(a, 1.4 * b, r, .85), (a + 1.5 * b, 1.3 * b, r + 7, .5), (a + 3 * b, 0.9 * b, r + 12, .65), (a + 4 * b, 0.9 * b, r + (10 if q != 3 else 4), .5)]
        keys += [(a + s * b, d * b, m, v) for s, d, v in ((0, 1.3, .5), (3, 1.8, .42)) for m in CHORDS[q]]
        if not last:
            br += [(a + s * b, v, c) for s, v, c in ((0, .5, 0), (1, .45, 2), (1.5, .3, 1), (2, .45, 0), (3, .6, 1), (4, .45, 2), (4.5, .28, 1))]
        if i % 8 >= 2 or last:
            vib += [(a + s * b, d * b, m, .62) for s, d, m in (TUNE[q] if not last else [(0, 4, 69), (0, 4, 74)])]
        if i % 8 >= 4:
            high.append((a, span, CHORDS[q][1] + 12, .5))
    return _set(sec, [(_keys(keys, sec, 1101), -5, 0.40), (_vibes(vib, sec, 1102), -3, 0.64), (_low(bass, sec, 1103), 0, 0.5), (_brushes(br, sec, 1104), -15, 0.55), (_bowed(high, "treble", sec, 1105) if high else np.zeros(8), -13 if high else -60, 0.3)], 0.32)


def stilts(sec):
    """Going up: the tune's fourths stacked one on another, in the major."""
    k, span = _bars(sec, 3.0, 4)
    e = span / 8
    roots, up = (38, 43, 40, 45, 38, 43, 45, 38), (0, 5, 10, 12, 17, 12, 10, 5)
    pick, bass, br, line = [], [], [], []
    for i in range(k):
        a, r = i * span, roots[i % 8] if i < k - 1 else 38
        pick += [(a + s * e, 1.6 * e, r + 24 + up[s], .52 if s % 4 else .72) for s in range(8 if i < k - 1 else 5)]
        bass += [(a, 2.6 * e, r, .85), (a + 3 * e, 1 * e, r + 7, .45), (a + 4 * e, 2.6 * e, r + 12 if r < 43 else r, .6), (a + 7 * e, .9 * e, r + 7, .4)]
        br += [(a + s * e, v, c) for s, v, c in ((0, .5, 0), (2, .5, 1), (3, .25, 2), (4, .45, 0), (6, .55, 1), (7, .3, 2))]
        if i >= 2:
            line.append((a, span, {38: 66, 43: 67, 40: 67, 45: 69}[r], .4 + .3 * i / k))
    return _set(sec, [(_vibes(pick, sec, 1111), -3, 0.62), (_keys([(a, d, m - 12, v) for a, d, m, v in pick[::2]], sec, 1112), -7, 0.36), (_low(bass, sec, 1113), 0, 0.5), (_brushes(br, sec, 1114), -15, 0.5), (_bowed(line, "tenor", sec, 1115) if line else np.zeros(8), -10 if line else -60, 0.45)], 0.30)


def doubt(sec):
    """A question left standing: single notes, a long way apart, and a bass that answers late."""
    k, span = _bars(sec, 5.6, 2)
    asks = ((62, 67, 72), (62, 67, 70), (60, 65, 70), (61, 67, 69))
    keys, bass, vib, hold = [], [], [], []
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        keys += [(a + 0.05 + 0.42 * j, 2.4, m, .55) for j, m in enumerate(asks[q])]
        bass += [(a + 0.45 * span, 2.0, (38, 34, 36, 33)[q], .75), (a + 0.80 * span, 0.8, (38, 34, 36, 33)[q] + 7, .4)]
        if i % 2:
            vib.append((a + 0.62 * span, 2.0, (81, 79, 77, 76)[q], .32))
        hold.append((a, span, (57, 57, 55, 55)[q], .42))
    return _set(sec, [(_keys(keys, sec, 1121), 0, 0.44), (_low(bass, sec, 1122), -2, 0.5), (_vibes(vib, sec, 1123) if vib else np.zeros(8), -7 if vib else -60, 0.68), (_bowed(hold, "tenor", sec, 1124, 0, 0.1), -13, 0.55)], 0.42)


def leverage(sec):
    """A sum that gets worse: one figure, always the same, over a bass that goes down by semitones."""
    k, span = _bars(sec, 3.6, 3)
    e = span / 8
    down = (38, 37, 36, 35, 34, 33, 33, 38)
    fig, bass, one, two, br = [], [], [], [], []
    for i in range(k):
        a, r = i * span, down[i % 8] if i < k - 1 else 38
        fig += [(a + s * e, 0.9 * e, m, .58 if s in (0, 3, 6) else .38) for s, m in enumerate((69, 62, 65, 69, 62, 65, 70, 65))]
        bass += [(a, 2.7 * e, r, .85), (a + 3 * e, 1.0 * e, r, .4), (a + 6 * e, 1.6 * e, r, .55)]
        br += [(a + s * e, v, 2) for s, v in ((0, .35), (2, .2), (3, .35), (5, .2), (6, .35))]
        one.append((a, span, r + 19, .42 + .25 * i / k))
        if i >= k // 2:
            two.append((a, span, (74, 73, 72, 74, 74, 73, 76, 77)[i % 8] if i < k - 1 else 74, .45))
    return _set(sec, [(_keys(fig, sec, 1131), -1, 0.40), (_low(bass, sec, 1132), 0, 0.5), (_bowed(one, "tenor", sec, 1133, 0, 0.1), -9, 0.58), (_bowed(two, "treble", sec, 1134) if two else np.zeros(8), -13 if two else -60, 0.66), (_brushes(br, sec, 1135), -18, 0.5)], 0.32)


def lake(sec):
    """An evening on the water: the tune in long strings, and the vibraphone letting single notes fall."""
    k, span = _bars(sec, 6.6, 2)
    tops, mids = (69, 70, 67, 69), ((57, 65), (58, 65), (55, 62), (57, 64))
    v, bass, vib = ([], [], []), [], []
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        for line, m in zip(v, (*mids[q], tops[q])):
            line.append((a, span, m, .55))
        bass.append((a, 3.4, (38, 34, 31 + 12, 33)[q], .7))
        vib += [(a + 0.35 * span, 2.0, (81, 77, 79, 76)[q], .42), (a + 0.62 * span, 2.0, (76, 74, 74, 73)[q], .34)]
    return _set(sec, [*[(_bowed(x, "tenor" if j == 0 else "treble", sec, 1141 + j, 4, 0.3), -6, 0.34 + 0.16 * j) for j, x in enumerate(v)], (_low(bass, sec, 1145), -4, 0.5), (_vibes(vib, sec, 1146), -4, 0.62)], 0.44)


def telling(sec):
    """One office after another: a walking bass, short chords, and the tune in pieces."""
    k, span = _bars(sec, 2.8, 4)
    b = span / 4
    walk = ((38, 41, 45, 43), (34, 38, 41, 40), (43, 46, 50, 48), (45, 43, 40, 37))
    bass, keys, br, vib = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        bass += [(a + j * b, 0.95 * b, m, .8 if j % 2 == 0 else .6) for j, m in enumerate(walk[q][: 1 if last else 4])]
        keys += [(a + s * b, 0.45 * b if not last else 2 * b, m, v) for s, v in (((0.66, .5), (2.66, .42)) if not last else ((0.0, .5),)) for m in CHORDS[q]]
        if not last:
            br += [(a + s * b, v, c) for s, v, c in ((0, .5, 0), (1, .5, 2), (1.66, .25, 1), (2, .45, 0), (3, .5, 2), (3.66, .3, 1))]
        if i % 4 in (1, 3):
            vib += [(a + (s * 0.66) * b, d * 0.6 * b, m, .55) for s, d, m in TUNE[q]]
    return _set(sec, [(_low(bass, sec, 1151), 0, 0.5), (_keys(keys, sec, 1152), -4, 0.40), (_brushes(br, sec, 1153), -14, 0.55), (_vibes(vib, sec, 1154) if vib else np.zeros(8), -5 if vib else -60, 0.64)], 0.30)


def welders(sec):
    """Night work: the five-beat bar again, faster and closed in, going round and round."""
    k, span = _bars(sec, 2.75, 4)
    b = span / 5
    bass, fig, br, push = [], [], [], []
    for i in range(k):
        a, q = i * span, (i // 2) % 4 if i < k - 1 else 0
        r = (38, 38, 41, 36)[q]
        bass += [(a + s * b, d * b, r + m, v) for s, d, m, v in ((0, .9, 0, .9), (1, .4, 0, .4), (1.5, .9, 7, .6), (3, .9, 0, .75), (4, .8, 10, .5))]
        fig += [(a + s * b, 0.55 * b, r + 24 + m, v) for s, m, v in ((0.5, 7, .45), (1, 12, .5), (2, 10, .45), (2.5, 7, .4), (3.5, 12, .5), (4, 15, .5), (4.5, 10, .4))]
        br += [(a + s * b, v, c) for s, v, c in ((0, .5, 1), (1, .4, 2), (2, .35, 2), (3, .6, 1), (4, .4, 2), (4.5, .3, 2))]
        push.append((a, span, r + 19, .35 + .35 * (i % 8) / 8))
    return _set(sec, [(_low(bass, sec, 1161), 0, 0.5), (_keys(fig, sec, 1162), -4, 0.38), (_brushes(br, sec, 1163), -14, 0.55), (_bowed(push, "tenor", sec, 1164, 3, 0.2), -9, 0.62)], 0.30)


def watch(sec):
    """The storm on the map: a pulse, one note held, another a semitone off it, and nothing else."""
    k, span = _bars(sec, 3.4, 3)
    bass = [(i * span + j * span / 2, 0.9, 26 + 12 * (j == 1), .85 if j == 0 else .35) for i in range(k) for j in (0, 1)]
    low = [(i * span, span, 38 if i % 4 != 3 else 39, .45 + .3 * i / k) for i in range(k)]
    mid = [(i * span, span, (57, 58, 57, 56)[i % 4], .3 + .35 * i / k) for i in range(k)]
    vib = [(i * 2 * span + 0.7 * span, 1.4, 81 + i % 2, .32) for i in range(k // 2)]
    return _set(sec, [(_low(bass, sec, 1171), 0, 0.5), (_bowed(low, "bass", sec, 1172, 0, 0.1), -4, 0.42), (_bowed(mid, "tenor", sec, 1173, 2, 0.1), -6, 0.6), (_vibes(vib, sec, 1174) if vib else np.zeros(8), -8 if vib else -60, 0.68)], 0.40)


def morning(sec):
    """The tune in D major, slowly, everybody playing."""
    k, span = _bars(sec, 5.2)
    b = span / 5
    tune = ([(0, 1.5, 62), (1.5, .5, 67), (2, 2, 74), (4, 1, 73)], [(0, 1.5, 62), (1.5, .5, 66), (2, 2, 71), (4, 1, 69)], [(0, 1.5, 59), (1.5, .5, 62), (2, 2, 67), (4, 1, 66)], [(0, 1.5, 64), (1.5, .5, 67), (2, 1, 71), (3, 2, 69)])
    chords, roots = ((54, 57, 61, 66), (54, 57, 59, 62), (54, 57, 59, 62), (52, 55, 59, 62)), (38, 35, 43, 45)
    keys, vib, bass, br, v = [], [], [], [], ([], [])
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        vib += [(a + s * b, d * b, m, .6) for s, d, m in (tune[q] if not last else [(0, 4, 69), (0, 4, 74), (0, 4, 78)])]
        keys += [(a + s * b, d * b, m, w) for s, d, w in ((0, 2.7, .45), (3, 1.9, .36)) for m in chords[q]]
        bass += [(a, 2.6 * b, roots[q], .8), (a + 3 * b, 1.7 * b, roots[q] + (7 if roots[q] < 43 else -5), .5)]
        if not last:
            br += [(a + s * b, .4, 0) for s in (0, 2, 3)] + [(a + s * b, .3, 2) for s in (1, 4)]
        for line, m in zip(v, chords[q][1::2]):
            line.append((a, span, m + 12, .45))
    return _set(sec, [(_keys(keys, sec, 1181), -5, 0.38), (_vibes(vib, sec, 1182), -2, 0.62), (_low(bass, sec, 1183), -1, 0.5), (_brushes(br, sec, 1184), -17, 0.5), *[(_bowed(x, "treble", sec, 1185 + j, 4, 0.3), -10, 0.3 + 0.4 * j) for j, x in enumerate(v)]], 0.38)


PIECES = {"midtown": (midtown, -30.0), "stilts": (stilts, -30.5), "doubt": (doubt, -31.5), "leverage": (leverage, -31.5), "lake": (lake, -31.5), "telling": (telling, -31.0), "welders": (welders, -31.0),
          "watch": (watch, -31.0), "morning": (morning, -30.5)}


# ------------------------------------------------------------------------------------------------------------------ noises
def city(sec: float) -> np.ndarray:
    """A great many streets, from above, at night: a hum, tyres, and horns too far off to mean anybody."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(1201)
    out = _band(_noise(sec, 1202)[:n], 55, 380) * np.stack([_swells(t, 1203, (0.05, 0.13, 0.31), 0.35), _swells(t, 1204, (0.06, 0.15, 0.27), 0.35)], 1)
    out += 0.16 * _band(_noise(sec, 1205)[:n], 500, 1900, 1) * _swells(t, 1206, (0.09, 0.22, 0.5), 0.7)[:, None]
    a = 2.5
    while a < sec - 1.5:
        d, f = rng.uniform(0.18, 0.6), rng.choice([349.0, 392.0, 415.0, 440.0])
        u = _t(d)
        y = sum(np.sin(2 * np.pi * f * r * h * u) / h ** 1.2 for r in (1.0, 1.26) for h in range(1, 6))
        _add(out, _fade(_band(y, 250, 1500), 0.03, 0.1), a, rng.uniform(0.02, 0.05), rng.uniform(0.1, 0.9))
        a += rng.uniform(3.5, 9.0)
    return _space(out, "open", 0.45)[:n]


def arc(sec: float) -> np.ndarray:
    """Welding: a hundred and twenty small explosions a second, none of them quite on time, and broken off now and then."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(1211)
    beat = np.interp(t, np.linspace(0, sec, int(sec * 60) + 2), rng.standard_normal(int(sec * 60) + 2))
    fire = np.clip(np.sin(np.cumsum(2 * np.pi * (120 + 9 * beat) / SR)), 0, 1) ** 3 * (0.6 + 0.4 * np.interp(t, np.linspace(0, sec, int(sec * 40) + 2), rng.random(int(sec * 40) + 2)))
    y = _band(rng.standard_normal(n), 700, 6500, 1) * (0.16 + fire) + 0.9 * _band(rng.standard_normal(n), 90, 500) * (0.3 + fire)
    pops = np.zeros(n)
    for a in np.cumsum(rng.exponential(0.09, int(sec * 11))):
        if a < sec - 0.1:
            u = _t(0.03)
            i = int(a * SR)
            z = rng.standard_normal(len(u)) * np.exp(-u * 220) * rng.uniform(0.4, 1.6)
            pops[i: i + len(z)] += z[: n - i]
    y += 0.7 * _band(pops, 1200, 7500, 1)
    on = np.ones(n)
    a = rng.uniform(2.4, 3.6)
    while a < sec - 1:
        d = rng.uniform(0.35, 0.7)
        on *= 1 - np.clip(np.minimum((t - a) / 0.02, (a + d - t) / 0.004), 0, 1)
        a += d + rng.uniform(2.2, 4.6)
    y = y * on
    return _space(np.stack([y, 0.85 * y], 1), "open", 0.25)[:n]


def tunnel(sec: float) -> np.ndarray:
    """A big fan at the end of a long room."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    y = _band(_noise(sec, 1221)[:n], 45, 900, 1) * np.stack([_swells(t, 1222, (0.3, 0.8), 0.15), _swells(t, 1223, (0.27, 0.9), 0.15)], 1)
    hum = sum(a * np.sin(2 * np.pi * f * t + f) for f, a in ((58, 0.35), (116, 0.22), (174, 0.10), (232, 0.05)))
    return y + (0.5 * y.std() * hum)[:, None]


def outboard(sec: float) -> np.ndarray:
    """A small two-stroke on flat water, going away from us and round to the landing."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(1231)
    f = 58 + 2.2 * np.interp(t, np.linspace(0, sec, int(sec * 3) + 2), rng.standard_normal(int(sec * 3) + 2))
    ph = np.cumsum(f / SR)
    fire = np.exp(-(ph % 1.0) * 9) + 0.55 * np.exp(-((ph + 0.5) % 1.0) * 10)
    y = _band(fire - fire.mean(), 60, 1500, 1) + 0.25 * _band(rng.standard_normal(n), 300, 2600, 1) * fire
    y = y * (0.35 + 0.65 * np.exp(-t / 9.0))
    lap = _band(_noise(sec, 1232)[:n], 250, 1500, 1) * np.stack([_swells(t, 1233, (0.5, 1.1, 1.9), 0.8), _swells(t, 1234, (0.45, 1.2, 2.1), 0.8)], 1)
    return _space(np.stack([0.8 * y, y], 1) / y.std() + 0.55 * lap / lap.std(), "open", 0.35)[:n]


NOISES = (("city", city, -40.0), ("arc", arc, -37.0), ("tunnel", tunnel, -40.0), ("outboard", outboard, -39.0))


# ------------------------------------------------------------------------------------------------------------ single sounds
def phone():
    """A desk telephone with a bell in it, twice."""
    sec = 5.2
    out, rng = np.zeros((int(sec * SR), 2)), np.random.default_rng(1241)
    for start in (0.0, 2.9):
        for k in range(int(1.55 * 22)):
            f = 1180 if k % 2 else 1420
            t = _t(0.35)
            y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * q) for r, a, q in ((1, 1, 9), (2.71, .35, 16), (4.9, .12, 28)))
            _add(out, _fade(y, 0.0008, 0.05), start + k / 22, 0.3 * rng.uniform(0.85, 1), 0.45)
    return _fade(_space(_band(out, 500, 6500, 1), "open", 0.25), 0.001, 0.6)


def strike():
    """An arc being struck: a scratch, a snap, a hiss."""
    t, rng = _t(1.1), np.random.default_rng(1245)
    y = _band(rng.standard_normal(len(t)), 900, 7000, 1) * (np.exp(-t * 26) + 0.20 * np.exp(-t * 3.2) * (1 + np.sign(np.sin(2 * np.pi * 120 * t))) / 2) + 0.7 * np.sin(2 * np.pi * 85 * t) * np.exp(-t * 22)
    return _fade(y, 0.0006, 0.4)


def plate():
    """Two inches of steel coming to rest on steel."""
    t, rng = _t(2.4), np.random.default_rng(1251)
    y = sum(a * np.sin(2 * np.pi * f * t + f) * np.exp(-t * q) for f, a, q in ((112, 1.0, 3.2), (187, .8, 4.0), (301, .6, 5.0), (472, .4, 6.5), (743, .25, 9), (1190, .12, 13)))
    y += 1.0 * _band(rng.standard_normal(len(t)), 80, 2600) * np.exp(-t * 48) + 1.2 * np.sin(2 * np.pi * 52 * t) * np.exp(-t * 9)
    return _fade(_press(_space(np.stack([y, y], 1), "open", 0.4), 1.5), 0.001, 0.9)


def presses():
    """A newspaper's presses running, and running down."""
    sec = 6.0
    n, t = int(sec * SR), _t(sec)
    rate = 9.5 * np.interp(t, (0, 2.2, 5.4, 6), (1, 1, 0.05, 0.0))
    ph = np.cumsum(rate / SR)
    thump = np.exp(-(ph % 1.0) * 7) * (0.7 + 0.3 * (np.floor(ph) % 2))
    env = np.interp(t, (0, 0.5, 2.2, 5.2, 6), (0, 1, 1, 0.35, 0))
    y = _band(_noise(sec, 1261)[:n], 60, 2600, 1) * ((0.15 * rate / 9.5 + thump) * env)[:, None]
    body = _ringing(y[:, 0], 96, 5) + 0.6 * _ringing(y[:, 1], 171, 6)
    y += (0.8 * body / body.std() * y.std())[:, None]
    return _fade(_space(y, "open", 0.4), 0.2, 0.6)


def jet():
    """In the cabin, the flaps down and the engines back."""
    sec = 15.0
    n, t = int(sec * SR), _t(sec)
    y = _band(_noise(sec, 1271)[:n], 50, 750, 1) + 0.10 * _band(_noise(sec, 1272)[:n], 900, 3800, 1)
    whine = sum(a * np.sin(2 * np.pi * f * (t - 0.004 * t * t)) for f, a in ((212, .10), (424, .05), (1310, .012)))
    y += (whine * y.std() * 3)[:, None]
    return _fade(y * (np.clip(t / 1.8, 0, 1) * np.clip((sec - t) / 3.0, 0, 1))[:, None], 0.2, 1.0)


def tone():
    """The answering machine's tone."""
    t = _t(0.75)
    return _fade(np.sin(2 * np.pi * 1400 * t) + 0.12 * np.sin(2 * np.pi * 2800 * t), 0.006, 0.05)


def pen():
    """A few words on paper."""
    sec, rng = 1.7, np.random.default_rng(1281)
    t = _t(sec)
    n = int(sec * 13)
    env = np.clip(np.interp(t, np.linspace(0, sec, n), rng.uniform(-0.3, 1.0, n)), 0, 1)
    return _fade(_band(rng.standard_normal(len(t)), 1500, 6000, 1) * env, 0.02, 0.2)


HITS = {"phone": (phone, -31.0), "strike": (strike, -31.0), "plate": (plate, -27.0), "presses": (presses, -31.0), "jet": (jet, -33.0), "tone": (tone, -36.0), "pen": (pen, -38.0)}

S._take_in(sys.modules[__name__], CITICORP)

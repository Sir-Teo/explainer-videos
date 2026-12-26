"""The sound of the fourth film, *The Molasses Flood* (Boston, 1919): a mandolin, a concertina, a plucked bass and bowed strings, and the noises of a
street, a riveted tank and what came out of it.  Everything is computed here; ``score`` takes these tables in and lays them on the marks.

* ``music:noonday`` ``works`` ``seams`` ``load`` ``brim`` ``hearing`` ``grass``, composed to the time they are given (see ``score``).
* ``flood`` (a great weight of something thick on the move), ``street`` (hooves, wheels, a city some way off), ``hoses``, ``field`` (a park in summer), each ``:on`` … ``:off``.
* ``hit:rumble`` ``rivets`` ``burst`` ``crash`` ``elevated`` ``brakes`` ``horn`` ``gavel`` ``drop`` ``toll``.
"""

from __future__ import annotations

import sys
from functools import lru_cache

import numpy as np
from scipy.signal import oaconvolve

from explainer.lastten import score as S
from explainer.lastten.score import SR, _add, _band, _bubbles, _fade, _hall, _line, _noise, _press, _ringing, _set, _space, _swells, _t, _through, hz
from explainer.lastten.score_lake import _bars, _iron, _low, _strokes

MOLASSES = "molasses_v1"


# ------------------------------------------------------------------------------------------------------------ instruments
@lru_cache(maxsize=1)
def _bowl() -> np.ndarray:
    """The round body of a mandolin: small, so its resonances lie high."""
    t, rng = _t(0.09), np.random.default_rng(900)
    ir = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t * f / q) for f, a, q in ((205, 0.8, 7), (392, 1.0, 9), (610, 0.7, 11), (905, 0.7, 13), (1380, 0.55, 15), (2100, 0.4, 17), (3100, 0.2, 19)))
    ir = 0.06 * ir / np.sqrt((ir ** 2).sum())
    ir[0] += 0.05
    return ir / np.sqrt((ir ** 2).sum())


def _pluck(m: float, d: float, v: float, rng) -> np.ndarray:
    """One stroke on a pair of wire strings, not quite in tune with each other."""
    t = _t(min(d + 0.25, 1.9))
    f, y = hz(m), np.zeros(len(t))
    for cents, late in ((-3.2, 0.0), (3.4, 0.003)):
        ff = f * 2 ** (cents / 1200)
        for h in range(1, 19):
            if ff * h > 7800:
                break
            y += np.sin(np.pi * h * 0.13) / h ** (1.45 - 0.35 * v) * np.sin(2 * np.pi * ff * h * (1 + 0.00005 * h * h) * (t - late) + 0.4 * h) * np.exp(-t * (1.7 + 0.42 * h + 0.03 * h * h) * (m / 69) ** 1.5)
    return _fade(v * (y + 0.05 * _band(rng.standard_normal(len(t)), 1200, 5200) * np.exp(-t * 170)), 0.0015, 0.2)


def _mandolin(notes, sec: float, seed: int = 0, shake: float = 0.75) -> np.ndarray:
    """(start, length, midi, force): a note longer than ``shake`` seconds is kept alive by going back and forth over it."""
    n, rng = int((sec + 3) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        strokes = [(a, v, d)]
        if d > shake:
            k = max(4, int(d * 11.5))
            swell = lambda u: 0.55 + 0.45 * np.sin(np.pi * min(1.0, u * 1.05)) ** 0.8
            strokes = [(a + d * j / k, v * swell(j / k) * (0.74 if j % 2 else 0.88), 0.35) for j in range(k)]
        for b, w, long in strokes:
            b = max(0.0, b + rng.uniform(-0.006, 0.006))
            y = _pluck(m, long, w * rng.uniform(0.92, 1.05), rng)
            i = int(b * SR)
            y = y[: max(0, n - i)]
            out[i: i + len(y)] += y
    return oaconvolve(out, _bowl())[:n]


def _reeds(notes, sec: float, seed: int = 0) -> np.ndarray:
    """A concertina: two free reeds a hair apart for every note, and a hand on the bellows."""
    n, rng = int((sec + 3) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        a = max(0.0, a + rng.uniform(-0.012, 0.012))
        t = _t(d + 0.12)
        push = (0.72 + 0.28 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7) * (1 + 0.05 * np.sin(2 * np.pi * 4.3 * t + rng.uniform(0, 6)))
        y = np.zeros(len(t))
        for cents in (-2.6, 2.9):
            ph = 2 * np.pi * hz(m + cents / 100) * t + rng.uniform(0, 6)
            for h in range(1, 22):
                if hz(m) * h > 6500:
                    break
                y += (1.0 if h % 2 else 0.72) / h ** 1.05 * np.exp(-((h * hz(m) - 900) / 2600) ** 2) * np.sin(h * ph + 0.3 * h * h)
        y = _fade(v * y * push, 0.05, 0.10)
        i = int(a * SR)
        y = y[: max(0, n - i)]
        out[i: i + len(y)] += y
    return _band(out, 150, 5200)


def _bowed(notes, voice, sec, seed, vib=4, swell=0.3):
    return _through(_line(notes, voice, sec, seed, vib, 0.15, swell, 99), voice)


# ------------------------------------------------------------------------------------------------------------------ pieces
TUNE = ([(0, 1.5, 69), (1.5, 0.5, 71), (2, 1, 72), (3, 2, 76), (5, 1, 74)], [(0, 1.5, 72), (1.5, 0.5, 71), (2, 1, 69), (3, 3, 71)],
        [(0, 1.5, 69), (1.5, 0.5, 71), (2, 1, 72), (3, 2, 77), (5, 1, 76)], [(0, 1, 74), (1, 1, 72), (2, 1, 71), (3, 3, 69)])
ROOTS = ((45, 40, 57, 60, 64), (40, 47, 56, 59, 64), (41, 48, 57, 60, 65), (45, 40, 57, 60, 64))


def noonday(sec):
    """A waltz from the street in front of the tank: mandolin, concertina, and a bass that takes its time.  In A minor, and in no hurry."""
    k, span = _bars(sec, 5.4)                                                    # two bars of three
    b = span / 6
    lead, squeeze, bass, high = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 3 if last else i % 4
        lead += [(a + s * b, d * b * 0.98, m, .8) for s, d, m in TUNE[q]]
        r = ROOTS[q]
        bass += [(a, 2 * b, r[0], .85), (a + 3 * b, 2 * b, r[1], .6)]
        if i:
            squeeze += [(a + s * b, 0.42 * b, m, .5) for s in (1, 2, 4, 5) for m in r[2:]]
        if i % 4 >= 2 or last:
            high.append((a, span, r[3] + 12, .5))
    return _set(sec, [(_mandolin(lead, sec, 901), 0, 0.42), (_reeds(squeeze, sec, 902) if squeeze else np.zeros(8), -15 if squeeze else -60, 0.62), (_low(bass, sec, 903), -3, 0.5),
                      (_bowed(high, "treble", sec, 904) if high else np.zeros(8), -12 if high else -60, 0.3)], 0.36)


def works(sec):
    """Against the calendar: hammers on iron, a bass that runs, and a tune that keeps being cut short."""
    k, span = _bars(sec, 3.0, 4)
    e = span / 8
    walk, bass, iron, lead, push = (45, 45, 41, 40, 45, 48, 41, 40), [], [], [], []
    for i in range(k):
        a, r = i * span, walk[i % 8] if i < k - 1 else 45
        bass += [(a + s * e, 1.2 * e, r - 12 + m if r > 44 else r + m, v) for s, m, v in ((0, 0, .9), (2, 7, .5), (3, 0, .5), (4, 12, .7), (6, 7, .5), (7, 0, .4))]
        iron += [(a + s * e, v, p) for s, v, p in ((0, .8, .25), (1.5, .4, .7), (3, .6, .35), (4, .8, .75), (5.5, .4, .3), (6, .5, .6), (7, .6, .5))]
        up = (0, 3, 7, 12, 7, 3) if r != 40 else (0, 4, 7, 12, 7, 4)
        stop = 6 if i % 4 != 3 else 4
        lead += [(a + (s + 0) * e, 0.9 * e, r + 24 + up[s] - (12 if r > 44 else 0), .75 if s == 0 else .5) for s in range(stop)]
        push.append((a, span, r + 12 if r < 48 else r, .5 + .3 * i / k))
    return _set(sec, [(_low(bass, sec, 911), 0, 0.5), (_band(_strokes(iron, sec, _iron), None, 2600), -12, 0.5), (_mandolin(lead, sec, 912), -4, 0.36), (_bowed(push, "tenor", sec, 913), -8, 0.64)], 0.28)


def seams(sec):
    """The waltz again, but it seeps: notes that hang on, a step that is always a little late, and a B flat where nobody wants one."""
    k, span = _bars(sec, 6.3)
    b = span / 6
    lead, squeeze, bass, under = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 3 if last else i % 4
        r = ROOTS[q]
        lead += [(a + (s + 0.08) * b, min(d * b, 0.7), m + (-1 if m == 71 and i % 2 else 0), .62) for s, d, m in TUNE[q]]
        bass += [(a, 2.5 * b, r[0], .8), (a + 3.1 * b, 2 * b, r[0] + 1 if q == 1 else r[1], .5)]
        squeeze += [(a + 0.2 * b, 2.7 * b, r[2], .5), (a + 3.1 * b, 2.7 * b, r[2] + (1 if not last else 0), .5)]
        under.append((a, span, r[0] + 12, .5))
    return _set(sec, [(_mandolin(lead, sec, 921), -1, 0.36), (_reeds(squeeze, sec, 922), -14, 0.66), (_low(bass, sec, 923), -2, 0.5), (_bowed(under, "tenor", sec, 924, 0, 0.05), -13, 0.5)], 0.40)


def load(sec):
    """A sum being done: a plucked figure that never changes, and under it a floor that goes down a step at a time."""
    k, span = _bars(sec, 4.0, 3)
    e = span / 8
    down = (45, 44, 43, 42, 41, 40, 40, 45)
    pick, bass, one, two = [], [], [], []
    for i in range(k):
        a, r = i * span, down[i % 8] if i < k - 1 else 45
        pick += [(a + s * e, 0.8 * e, m, .62 if s in (0, 3, 6) else .42) for s, m in enumerate((69, 64, 60, 69, 64, 60, 71, 64))]
        bass += [(a, 3 * e, r, .85), (a + 6 * e, 1.6 * e, r, .45)]
        one.append((a, span, r + 12, .55))
        if i >= k // 2:
            two.append((a, span, (64, 64, 64, 66, 65, 64, 68, 69)[i % 8] if i < k - 1 else 69, .5))
    return _set(sec, [(_mandolin(pick, sec, 931), -2, 0.38), (_low(bass, sec, 932), 0, 0.5), (_bowed(one, "bass", sec, 933, 0, 0.1), -9, 0.55), (_bowed(two, "treble", sec, 934) if two else np.zeros(8), -12 if two else -60, 0.66)], 0.32)


def brim(sec):
    """Filling up: one long note that rises by semitones, a pulse under it, and nothing on top."""
    k, span = _bars(sec, 3.4, 4)
    bass = [(i * span + j * span / 2, 0.9, 33 + (0 if i % 4 != 3 else 1), .85 if j == 0 else .45) for i in range(k) for j in (0, 1)]
    steps = [45 + int(round(7 * i / max(1, k - 1))) for i in range(k)]
    low = [(i * span, span, m, .45 + .35 * i / k) for i, m in enumerate(steps)]
    mid = [(i * span, span, m + 7 if i % 3 else m + 6, .35 + .35 * i / k) for i, m in enumerate(steps)]
    bell = [(i * 2 * span + 0.75 * span, 0.6, 81 + (i % 2), .4) for i in range(k // 2)]
    return _set(sec, [(_low(bass, sec, 941), 0, 0.5), (_bowed(low, "bass", sec, 942, 0, 0.1), -4, 0.4), (_bowed(mid, "tenor", sec, 943, 3, 0.1), -7, 0.62), (_mandolin(bell, sec, 944) if bell else np.zeros(8), -13 if bell else -60, 0.7)], 0.38)


def hearing(sec):
    """Three hundred and forty-one days: question and answer, concertina and mandolin, and the same clock under both."""
    k, span = _bars(sec, 7.0)
    b = span / 7
    ask = ([(0.2, 0.8, 64), (1.0, 0.8, 69), (1.8, 1.5, 70)], [(0.2, 0.8, 65), (1.0, 0.8, 69), (1.8, 1.5, 72)], [(0.2, 0.8, 64), (1.0, 0.8, 68), (1.8, 1.5, 74)])
    reply = ([(3.6, 0.4, 69), (4.0, 0.4, 67), (4.4, 1.9, 64)], [(3.6, 0.4, 69), (4.0, 0.4, 68), (4.4, 1.9, 65)], [(3.6, 0.4, 71), (4.0, 0.4, 72), (4.4, 1.9, 69)])
    squeeze, lead, bass, hold = [], [], [], []
    for i in range(k):
        a = i * span
        squeeze += [(a + s * b, d * b, m, .5) for s, d, m in ask[i % 3]]
        lead += [(a + s * b, d * b, m, .75) for s, d, m in reply[i % 3 if i < k - 1 else 2]]
        bass += [(a + j * span / 4, 0.7, (45, 41, 40)[i % 3] if i < k - 1 else 45, .8 if j == 0 else .35) for j in range(4)]
        hold.append((a + 3.4 * b, 3.4 * b, (57, 57, 56)[i % 3] if i < k - 1 else 57, .5))
    return _set(sec, [(_reeds(squeeze, sec, 951), -9, 0.64), (_mandolin(lead, sec, 952, 0.6), 0, 0.36), (_low(bass, sec, 953), -2, 0.5), (_bowed(hold, "tenor", sec, 954), -9, 0.5)], 0.34)


def grass(sec):
    """The waltz in the major, slowly, in long strings; the mandolin has the tune once more and lets it go."""
    k, span = _bars(sec, 7.2)
    b = span / 6
    tune = ([(0, 1.5, 69), (1.5, 0.5, 71), (2, 1, 73), (3, 3, 76)], [(0, 1.5, 78), (1.5, 0.5, 76), (2, 1, 73), (3, 3, 74)], [(0, 1.5, 73), (1.5, 0.5, 71), (2, 1, 69), (3, 3, 71)], [(0, 1.5, 73), (1.5, 0.5, 71), (2, 1, 71), (3, 3, 69)])
    chords = ((45, 57, 61, 64), (38, 57, 62, 66), (40, 56, 59, 64), (45, 57, 61, 64))
    lead, bass, v = [], [], ([], [], [])
    for i in range(k):
        a, q = i * span, 3 if i == k - 1 else i % 4
        lead += [(a + s * b, d * b * 0.96, m, .7) for s, d, m in tune[q]]
        bass.append((a, 3.0, chords[q][0], .8))
        for line, m in zip(v, chords[q][1:]):
            line.append((a, span, m, .6))
    return _set(sec, [(_mandolin(lead, sec, 961), 0, 0.42), (_low(bass, sec, 962), -4, 0.5), *[(_bowed(x, "tenor" if q < 1 else "treble", sec, 963 + q, 4, 0.25), -7, 0.34 + 0.18 * q) for q, x in enumerate(v)]], 0.42)


PIECES = {"noonday": (noonday, -30.0), "works": (works, -30.5), "seams": (seams, -31.0), "load": (load, -31.5), "brim": (brim, -31.5), "hearing": (hearing, -31.5), "grass": (grass, -31.0)}


# ------------------------------------------------------------------------------------------------------------------ noises
def flood(sec: float) -> np.ndarray:
    """Twelve thousand tonnes of something thick: hardly any hiss in it, a great deal of weight, and timber going round in it."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(971)
    low = _band(_noise(sec, 972)[:n], 28, 130) * np.stack([_swells(t, 973, (0.17, 0.43, 0.9), 0.5), _swells(t, 974, (0.13, 0.5, 1.1), 0.5)], 1)
    mid = _band(_noise(sec, 975)[:n], 130, 620) * np.stack([_swells(t, 976, (0.6, 1.4, 2.7), 0.7), _swells(t, 977, (0.7, 1.6, 2.4), 0.7)], 1)
    hiss = _band(_noise(sec, 978)[:n], 700, 2600, 1) * _swells(t, 979, (0.2, 0.7), 0.5)[:, None]
    y = low + 0.42 * mid + 0.05 * hiss
    y += 0.55 * _bubbles(sec, np.sort(rng.uniform(0, max(0.1, sec - 0.5), int(9 * sec))), 60, 300, 980, 0.18)[:n]
    for a in np.cumsum(rng.uniform(0.7, 2.6, int(sec))):
        if a < sec - 1:
            _add(y, S._knock(int(a) % 5, rng.uniform(0.4, 0.7)), a, 0.10 * rng.uniform(0.4, 1), rng.uniform(0.15, 0.85))
    return y


def _hoof(k: int = 0) -> np.ndarray:
    t, rng = _t(0.13), np.random.default_rng(985 + k)
    return _fade(np.sin(2 * np.pi * 410 * rng.uniform(0.85, 1.15) * t) * np.exp(-t * 75) + 0.7 * np.sin(2 * np.pi * 860 * rng.uniform(0.9, 1.1) * t) * np.exp(-t * 95) + 0.6 * _band(rng.standard_normal(len(t)), 500, 3200) * np.exp(-t * 150), 0.001, 0.04)


def street(sec: float) -> np.ndarray:
    """A cobbled street at midday: a horse and wagon going by, another further off, and the city behind them."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(990)
    out = 0.55 * _band(_noise(sec, 991)[:n], 60, 420) * np.stack([_swells(t, 992, (0.06, 0.17, 0.4), 0.35), _swells(t, 993, (0.05, 0.2, 0.5), 0.35)], 1)
    for loud, step, seed, p0, p1 in ((0.55, 0.30, 994, 0.1, 0.9), (0.22, 0.37, 995, 0.85, 0.3)):
        r, a, k = np.random.default_rng(seed), 0.3, 0
        far = lambda u: np.exp(-((u % 15.0 - 7.5) / 3.6) ** 2)
        while a < sec - 0.3:
            _add(out, _hoof(k % 6), a, loud * (0.12 + 0.88 * far(a + (4 if seed == 995 else 0))) * r.uniform(0.6, 1) * (1.0 if k % 2 else 0.75), p0 + (p1 - p0) * ((a % 15.0) / 15.0))
            a += step * r.uniform(0.92, 1.08) * (0.86 if k % 2 else 1.14)
            k += 1
        wheel = _band(_noise(sec, seed + 5)[:n], 120, 900) * (np.clip(np.sin(2 * np.pi * 6.3 * t + seed), 0, 1) ** 2 * far(t + (4 if seed == 995 else 0)))[:, None]
        out += 0.35 * loud * wheel
    del rng
    return _space(out, "open", 0.35)[:n]


def hoses(sec: float) -> np.ndarray:
    """Water under pressure on stone."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    return _band(_noise(sec, 1001)[:n], 500, 5200, 1) * np.stack([_swells(t, 1002, (0.23, 0.7, 1.9), 0.3), _swells(t, 1003, (0.19, 0.6, 2.1), 0.3)], 1) + 0.8 * _band(_noise(sec, 1004)[:n], 60, 300)


def field(sec: float) -> np.ndarray:
    """Wind over grass and off the water, and once in a while, some way off, a bat on a ball."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(1010)
    out = _band(_noise(sec, 1011)[:n], 180, 1400, 1) * np.stack([_swells(t, 1012, (0.08, 0.21, 0.5), 0.5), _swells(t, 1013, (0.07, 0.24, 0.45), 0.5)], 1)
    for a in np.arange(3.2, sec - 1.5, 9.7):
        u = _t(0.12)
        _add(out, _fade(np.sin(2 * np.pi * 1150 * u) * np.exp(-u * 85) + 0.8 * _band(rng.standard_normal(len(u)), 700, 3600) * np.exp(-u * 160), 0.0008, 0.03), a, 0.9, 0.34)
    return _space(out, "open", 0.3)[:n]


NOISES = (("flood", flood, -31.0), ("street", street, -39.0), ("hoses", hoses, -40.0), ("field", field, -42.0))


# ------------------------------------------------------------------------------------------------------------ single sounds
def rumble():
    """Under the feet, before anything is seen."""
    sec = 4.5
    t = _t(sec)
    env = np.clip(t / 2.6, 0, 1) ** 1.6 * np.clip((sec - t) / 1.2, 0, 1)
    y = _band(_noise(sec, 1021)[: len(t)], 26, 95) * (env * _swells(t, 1022, (5.3, 7.9, 11), 0.5))[:, None]
    y += 0.10 * _band(_noise(sec, 1023)[: len(t)], 95, 420) * (env * (0.5 + 0.5 * np.sin(2 * np.pi * 9.1 * t)))[:, None]
    return _fade(_press(y, 1.4), 0.1, 0.7)


def rivets():
    """One after another, quicker and quicker, like a machine gun."""
    sec = 2.4
    out, rng, a, gap = np.zeros((int(sec * SR), 2)), np.random.default_rng(1025), 0.0, 0.34
    while a < sec - 0.4:
        t = _t(0.22)
        f = rng.uniform(520, 1500)
        y = np.sin(2 * np.pi * f * t) * np.exp(-t * 38) + 0.5 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 60) + 1.2 * _band(rng.standard_normal(len(t)), 250, 5000) * np.exp(-t * 120) + 0.8 * np.sin(2 * np.pi * 105 * t) * np.exp(-t * 40)
        _add(out, _fade(y, 0.0006, 0.06), a, rng.uniform(0.5, 1.0), rng.uniform(0.15, 0.85))
        a += gap * rng.uniform(0.7, 1.25)
        gap = max(0.05, gap * 0.80)
    return _fade(_press(_space(out, "open", 0.5), 1.8), 0.0006, 0.6)


def burst():
    """The wall goes: plates that tear and ring, and behind them the weight coming out."""
    sec = 7.0
    t, rng = _t(sec), np.random.default_rng(1030)
    tear = np.diff(np.floor(np.cumsum(90 + 240 * np.exp(-t * 1.4) + 25 * np.interp(t, np.linspace(0, sec, 90), rng.standard_normal(90))) / SR), prepend=0) * (0.5 + 0.5 * rng.random(len(t)))
    ring = sum(a * _ringing(_band(tear, 50, 4000), f, q) for f, a, q in ((58, 1.2, 9), (97, 1.0, 12), (151, 0.9, 14), (233, 0.8, 17), (379, 0.55, 20), (604, 0.35, 22), (1010, 0.18, 24)))
    env = np.clip(t / 0.08, 0, 1) * np.exp(-np.clip(t - 0.8, 0, None) * 1.1)
    y = (ring * env)[:, None] / (ring * env).std() * 0.55
    out = _band(_noise(sec, 1031)[: len(t)], 26, 210) * (np.clip(t / 0.7, 0, 1) ** 1.4 * np.clip((sec - t) / 4.5, 0, 1))[:, None] * 6.0
    crash = _band(_noise(sec, 1032)[: len(t)], 200, 2200) * (np.clip(t / 0.05, 0, 1) * np.exp(-t * 2.2) + 0.5 * np.clip((t - 1.4) / 0.1, 0, 1) * np.exp(-np.clip(t - 1.4, 0, None) * 2.0))[:, None] * 1.2
    return _fade(_press(_space(y + out + crash, "open", 0.4), 2.2), 0.003, 2.0)


def crash():
    """A wooden house, pushed."""
    sec = 4.2
    t, rng = _t(sec), np.random.default_rng(1035)
    y = _band(_noise(sec, 1036)[: len(t)], 40, 260) * (np.clip(t / 0.3, 0, 1) * np.exp(-np.clip(t - 0.5, 0, None) * 1.2))[:, None]
    for k in range(34):
        u = _t(0.2)
        f = rng.uniform(170, 900)
        crack = _fade(np.sin(2 * np.pi * f * u) * np.exp(-u * 45) + 1.1 * _band(rng.standard_normal(len(u)), 300, 4200) * np.exp(-u * 95), 0.0006, 0.05)
        _add(y, crack, 0.15 + 2.6 * rng.beta(1.3, 2.4), 0.35 * rng.uniform(0.3, 1), rng.uniform(0.1, 0.9))
    return _fade(_press(_space(y, "open", 0.4), 1.7), 0.01, 1.2)


def elevated():
    """A train going by overhead, on iron legs."""
    sec = 7.0
    n, t = int(sec * SR), _t(sec)
    near = np.exp(-((t - 3.2) / 1.5) ** 2)
    iron = _band(_noise(sec, 1041)[:n, 0], 45, 700)
    body = sum(a * _ringing(iron, f, q) for f, a, q in ((63, 1.0, 6), (118, 0.9, 7), (187, 0.6, 8), (330, 0.3, 9)))
    y = (body / body.std() * near)[:, None] * np.stack([np.cos((0.15 + 0.7 * t / sec) * np.pi / 2), np.sin((0.15 + 0.7 * t / sec) * np.pi / 2)], 1)
    a, k = 0.8, 0
    while a < sec - 1:
        _add(y, _fade(_iron(k % 4)[: int(0.3 * SR)], 0.001, 0.1), a, 0.9 * np.exp(-((a - 3.2) / 1.6) ** 2), 0.15 + 0.7 * a / sec)
        a += 0.13 if k % 2 == 0 else 0.42
        k += 1
    return _fade(_press(_space(y, "open", 0.4), 1.4), 0.3, 1.2)


def brakes():
    """Iron shoes on iron wheels."""
    sec = 3.6
    t, rng = _t(sec), np.random.default_rng(1045)
    env = np.clip(t / 0.15, 0, 1) * np.clip((sec - 0.4 - t) / 1.2, 0, 1)
    y = np.zeros(len(t))
    for f, a in ((1130, 1.0), (1710, 0.6), (2290, 0.35), (2840, 0.2)):
        wob = np.interp(t, np.linspace(0, sec, 60), rng.standard_normal(60))
        y += a * np.sin(2 * np.pi * np.cumsum(f * (1 - 0.05 * t / sec + 0.004 * wob)) / SR) * (1 + 0.5 * np.interp(t, np.linspace(0, sec, 130), rng.standard_normal(130)))
    grind = _band(rng.standard_normal(len(t)), 90, 900)
    return _fade(_press(_space((0.30 * y + 1.3 * grind) * env, "open", 0.5), 1.4), 0.02, 0.8)


def horn():
    """A steamer, a long way down the harbour."""
    sec = 3.4
    t = _t(sec)
    env = np.clip(t / 0.35, 0, 1) * np.clip((sec - 0.5 - t) / 0.5, 0, 1)
    y = sum(a * np.sin(2 * np.pi * f * h * t + h) / h ** 1.2 for f, a in ((92, 1.0), (138.6, 0.7)) for h in range(1, 8))
    return _fade(_band(_hall((y * env)[:, None] * np.ones(2), 0.7), 60, 900), 0.02, 1.5)


def gavel():
    """Wood on wood, once."""
    t, rng = _t(0.4), np.random.default_rng(1050)
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * q) for f, a, q in ((240, 1.0, 38), (560, 0.7, 50), (1240, 0.3, 80))) + 0.5 * _band(rng.standard_normal(len(t)), 300, 3500) * np.exp(-t * 140)
    return _fade(_press(_space(y, "court", 0.5), 1.4), 0.0008, 0.2)


def drop():
    """Something thick falling into a tin pail, four times."""
    out = np.zeros((int(3.4 * SR), 2))
    for k, a in enumerate((0.0, 0.9, 1.7, 2.6)):
        t = _t(0.35)
        y = np.sin(2 * np.pi * np.cumsum(170 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 20) + 0.22 * np.sin(2 * np.pi * 930 * t) * np.exp(-t * 16) + 0.12 * np.sin(2 * np.pi * 1610 * t) * np.exp(-t * 22)
        _add(out, _fade(y, 0.004, 0.1), a, 0.9 - 0.12 * k, 0.55)
    return _fade(_space(out, "open", 0.3), 0.002, 0.5)


def toll():
    """A church bell on the hill, once."""
    t = _t(6.0)
    y = sum(a * np.sin(2 * np.pi * 220 * r * t + r) * np.exp(-t * q) for r, a, q in ((0.5, 0.7, 0.5), (1.0, 1.0, 0.8), (1.19, 0.8, 1.0), (1.5, 0.45, 1.3), (2.0, 0.7, 1.5), (2.52, 0.3, 2.4), (3.01, 0.25, 3.0), (4.1, 0.15, 4.5)))
    return _fade(_space(y, "open", 0.6), 0.003, 2.0)


HITS = {"rumble": (rumble, -28.0), "rivets": (rivets, -28.0), "burst": (burst, -25.0), "crash": (crash, -28.0), "elevated": (elevated, -32.0), "brakes": (brakes, -30.0), "horn": (horn, -35.0), "gavel": (gavel, -30.0),
        "drop": (drop, -34.0), "toll": (toll, -34.0)}

S._take_in(sys.modules[__name__], MOLASSES)

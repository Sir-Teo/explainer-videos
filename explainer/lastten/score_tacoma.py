"""The sound of the sixth film, *The Tacoma Narrows Bridge* (Washington State, 1940): a piano, a clarinet, a double bass, brushes and strings, and the noises
of a gale on open water, a steel deck working, ropes that part, and a great deal of road going into the sea.  Everything is computed here; ``score``
takes these tables in and lays them on the marks.

The tune swings: each bar goes as far under one note as it went over it.  That note, the B in the middle, is the line down the middle of the road.

* ``music:gale`` ``narrows`` ``gallop`` ``model`` ``thursday`` ``ten`` ``line`` ``eddies`` ``fifty`` ``ebb``, composed to the time they are given.
* ``gale`` (the wind in the cables) and ``steel`` (the deck working), each ``:on`` … ``:off``.
* ``hit:slip`` ``turn`` ``break`` ``tear`` ``splash``.
"""

from __future__ import annotations

import sys

import numpy as np

from explainer.lastten import score as S
from explainer.lastten.score import SR, _add, _band, _fade, _line, _noise, _piano, _press, _ringing, _set, _space, _swells, _t, _through, hz
from explainer.lastten.score_citicorp import _brushes
from explainer.lastten.score_lake import _bars, _low

TACOMA = "tacoma_v1"


# ------------------------------------------------------------------------------------------------------------ instruments
def _grand(notes, sec: float, seed: int = 0) -> np.ndarray:
    n, rng = int((sec + 5) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        y = v * _piano(m, min(4.5, d + 1.4), 0.6 + 0.5 * v)
        i = int(max(0.0, a + rng.uniform(-0.008, 0.008)) * SR)
        y = _fade(y, 0.001, 0.5)[: max(0, n - i)]
        out[i: i + len(y)] += y
    return out


def _clarinet(notes, sec: float, seed: int = 0) -> np.ndarray:
    """A clarinet: odd partials, more of them the harder it is blown, and a little breath."""
    n, rng = int((sec + 2) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        a = max(0.0, a + rng.uniform(-0.01, 0.01))
        t = _t(d + 0.12)
        f = hz(m)
        sway = 1 + 0.0022 * np.sin(2 * np.pi * 4.7 * t) * np.clip((t - 0.35) / 0.5, 0, 1)
        w = 2 * np.pi * np.cumsum(f * sway) / SR
        env = np.clip(t / 0.05, 0, 1) * np.clip((d + 0.12 - t) / 0.12, 0, 1) * (0.72 + 0.28 * np.sin(np.pi * np.clip(t / (d + 0.1), 0, 1)))
        y = sum(b * (env * (0.55 + 0.6 * v)) ** (0.5 * k) * np.sin((2 * k + 1) * w) for k, b in enumerate((1.0, 0.42, 0.24, 0.12, 0.06)) if (2 * k + 1) * f < 6000)
        y = y + 0.06 * np.sin(2 * w) + 0.02 * _band(rng.standard_normal(len(t)), 900, 3500, 1)
        y = _fade(v * y * env, 0.01, 0.04)
        i = int(a * SR)
        y = y[: max(0, n - i)]
        out[i: i + len(y)] += y
    return _band(out, 110, 5200)


def _bowed(notes, voice, sec, seed, vib=4, swell=0.3):
    return _through(_line(notes, voice, sec, seed, vib, 0.15, swell, 99), voice)


def _or(notes, make, db, pan):
    """A track, or silence when nobody plays."""
    return (make(notes), db, pan) if notes else (np.zeros(8), -60, pan)


# ------------------------------------------------------------------------------------------------------------------ pieces
# E minor, six quavers to the bar.  Four chords that all hold the B: Em, Cmaj7, G, B7 (without its third until the end).
ROOTS = (40, 36, 43, 35)
CHORDS = ((55, 59, 64), (55, 59, 60), (55, 59, 62), (54, 59, 63))
TUNE = ([(0, 2, 76), (2, 1, 74), (3, 2, 66), (5, 1, 67)], [(0, 2, 79), (2, 1, 76), (3, 2, 64), (5, 1, 66)], [(0, 2, 74), (2, 1, 72), (3, 2, 67), (5, 1, 69)], [(0, 3, 71), (3, 3, 71)])


def _swing(a, e, q, v=.5, up=0):
    """The piano's left hand: over the B and back under it."""
    lo, mid, hi = CHORDS[q]
    return [(a + s * e, 1.5 * e, m + up, v * w) for s, m, w in ((0, lo, 1), (1, mid, .7), (2, hi, .85), (3, hi, .8), (4, mid, .7), (5, lo, .8))]


def gale(sec):
    """Low strings leaning one way and then the other, and the B between them that never moves."""
    k, span = _bars(sec, 3.4, 2)
    low, top, mid, bass = [], [], [], []
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        low.append((a, span, (40, 43, 36, 42)[q], .6 + .2 * (i % 2)))
        top.append((a, span, (67, 64, 67, 66)[q], .35 + .25 * i / k))
        bass += [(a, 1.6, (28, 31, 36, 35)[q] + (12 if q < 2 else 0), .85), (a + span / 2, 1.0, 35, .4)]
    mid = [(0, k * span, 59, .5)]
    return _set(sec, [(_bowed(low, "bass", sec, 2001, 2, .2), -3, .4), (_bowed(mid, "tenor", sec, 2002, 0, .1), -8, .5), (_bowed(top, "treble", sec, 2003, 4, .3), -10, .65), (_low(bass, sec, 2004), 0, .5)], .4)


def narrows(sec):
    """The tune, plainly: piano, and then the clarinet over it."""
    k, span = _bars(sec, 3.9)
    e = span / 6
    pn, cl, bass, st = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        pn += _swing(a, e, q) if not last else [(a, 3, m, .45) for m in CHORDS[0]]
        bass += [(a, 2.6 * e, ROOTS[q], .7), (a + 3 * e, 2.4 * e, ROOTS[q] + 7, .4)]
        if i % 8 >= 2 or last:
            cl += [(a + s * e, d * e, m, .55) for s, d, m in (TUNE[q] if not last else [(0, 4, 71)])]
        if i % 8 >= 4:
            st.append((a, span, CHORDS[q][2], .45))
    return _set(sec, [(_grand(pn, sec, 2011), -1, .42), (_low(bass, sec, 2012), -2, .5), _or(cl, lambda x: _clarinet(x, sec, 2013), -7, .6), _or(st, lambda x: _bowed(x, "tenor", sec, 2014), -11, .35)], .34)


def gallop(sec):
    """A summer's evening out: the same tune in the major, quick, with a bass that trots."""
    k, span = _bars(sec, 1.72, 4)
    e = span / 6
    roots = (43, 40, 36, 38)
    ch = ((59, 62, 67), (59, 64, 67), (60, 64, 67), (60, 62, 66))
    tune = ([(0, 2, 74), (2, 1, 71), (3, 2, 67), (5, 1, 69)], [(0, 2, 71), (2, 1, 76), (3, 3, 74)], [(0, 2, 76), (2, 1, 72), (3, 2, 67), (5, 1, 69)], [(0, 2, 72), (2, 1, 69), (3, 3, 66)])
    pn, cl, bass, br = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        bass += [(a, 1.8 * e, roots[q], .9), (a + 3 * e, 1.6 * e, roots[q] + (7 if roots[q] < 41 else -5), .7), (a + 5 * e, .8 * e, roots[q], .35)][: 1 if last else 3]
        pn += [(a + s * e, (.5 if not last else 3) * e, m, v) for s, v in (((2, .5), (5, .42)) if not last else ((0, .5),)) for m in ch[q]]
        if not last:
            br += [(a + s * e, v, c) for s, v, c in ((0, .5, 0), (2, .55, 1), (3, .4, 0), (5, .5, 1), (5.5, .25, 2))]
        if i % 16 >= 4 or last:
            octave = 12 if i % 16 >= 12 and not last else 0
            cl += [(a + s * e, d * e * .92, m + octave * (m < 72), .6) for s, d, m in (tune[q] if not last else [(0, 3, 67)])]
    return _set(sec, [(_low(bass, sec, 2021), 0, .5), (_grand(pn, sec, 2022), -4, .38), _or(cl, lambda x: _clarinet(x, sec, 2023), -4, .62), (_brushes(br, sec, 2024), -13, .55)], .28)


def model(sec):
    """A workshop: small even notes on the piano, one hand over the other, and a bass that comes in by steps."""
    k, span = _bars(sec, 3.0, 3)
    e = span / 6
    pn, bass, st = [], [], []
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        lo, mid, hi = CHORDS[q]
        pn += [(a + s * e / 2, e, m, .42 if s % 3 else .6) for s, m in enumerate((lo + 12, mid + 12, hi + 12, mid + 12, hi, mid + 12, hi + 12, mid + 12, lo + 12, mid + 12, hi, mid) if i < k - 1 else (64,))]
        bass += [(a, 2.5 * e, ROOTS[q], .75), (a + 4 * e, 1.6 * e, ROOTS[q] + 7, .35)]
        if i >= k // 3:
            st.append((a, span, (64, 64, 62, 63)[q], .35 + .25 * i / k))
    return _set(sec, [(_grand(pn, sec, 2031), 0, .42), (_low(bass, sec, 2032), -1, .5), _or(st, lambda x: _bowed(x, "tenor", sec, 2033, 2, .2), -9, .62)], .36)


def thursday(sec):
    """Morning, and a wind: a bass that will not settle, the clarinet low, and long rests."""
    k, span = _bars(sec, 4.4, 2)
    e = span / 6
    bass, cl, st, pn = [], [], [], []
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        bass += [(a, 1.6 * e, ROOTS[q], .8), (a + 2 * e, .9 * e, ROOTS[q], .35), (a + 3 * e, 1.6 * e, ROOTS[q] + 1, .6), (a + 5 * e, .9 * e, ROOTS[q], .35)]
        if i % 2:
            cl += [(a + s * e, d * e, m - 12, .5) for s, d, m in TUNE[q]]
        pn.append((a + 3 * e, 3, 71, .30))
        st.append((a, span, (59, 60, 59, 57)[q], .4 + .25 * i / k))
    return _set(sec, [(_low(bass, sec, 2041), 0, .5), _or(cl, lambda x: _clarinet(x, sec, 2042), -6, .6), (_bowed(st, "tenor", sec, 2043, 2, .2), -8, .36), (_grand(pn, sec, 2044), -7, .66)], .40)


def ten(sec):
    """Twelve turns a minute: a chord above and a chord below, five seconds from one to the next and back."""
    k = max(2, round(sec / 2.53))
    half = sec / k
    lo, hi, bass, run = [], [], [], []
    for i in range(k):
        a, up, late = i * half, i % 2 == 0, i / k
        lo.append((a, half, 40 if up else 41, .55 + .25 * late))
        hi += [(a, half, 71 + (5 if up else -5) + (i % 4 == 3), .45 + .3 * late)]
        bass += [(a, 1.3, 28 + 12 if up else 29 + 12, .95), (a + half / 2, .7, 35, .5)]
        run += [(a + j * half / 8, half / 7, 59 + (j + 1 if up else -j - 1) + 0, .30 + .22 * late + .05 * j) for j in range(8)]
    return _set(sec, [(_low(bass, sec, 2051), 0, .5), (_bowed(lo, "bass", sec, 2052, 2, .35), -3, .4), (_bowed(hi, "treble", sec, 2053, 4, .35), -8, .64), (_grand(run, sec, 2054), -5, .44)], .36)


def line(sec):
    """One note held, and a heart going under it."""
    k, span = _bars(sec, 2.4, 3)
    bass = [(i * span + j * span * .28, .7, 28 + 12, .8 - .4 * j) for i in range(k) for j in (0, 1)]
    held = [(0, k * span, 71, .55)]
    low = [(i * 2 * span, 2 * span, (52, 53, 52, 50)[i % 4], .35 + .4 * 2 * i / k) for i in range((k + 1) // 2)]
    pn = [(i * 2 * span + span, 3, (71, 72, 71, 70)[i % 4] + 12, .28) for i in range(k // 2)]
    return _set(sec, [(_low(bass, sec, 2061), 0, .5), (_bowed(held, "treble", sec, 2062, 0, .05), -8, .5), (_bowed(low, "tenor", sec, 2063, 2, .2), -7, .4), _or(pn, lambda x: _grand(x, sec, 2064), -5, .62)], .42)


def eddies(sec):
    """A sum that works out: the piano rolls over the B and back, and each time somebody joins in."""
    k, span = _bars(sec, 3.3, 3)
    e = span / 6
    pn, bass, cl, st = [], [], [], []
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        pn += _swing(a, e, q, .52, 0 if i % 8 < 4 else 12)
        bass += [(a, 2.7 * e, ROOTS[q], .8), (a + 3 * e, 1.8 * e, ROOTS[q] + 12, .45)]
        if i % 8 in (3, 4, 5, 6):
            cl += [(a + s * e, d * e, m - 12, .45) for s, d, m in TUNE[q]]
        if i >= 2:
            st.append((a, span, (52, 52, 50, 51)[q], .4 + .25 * i / k))
    return _set(sec, [(_grand(pn, sec, 2071), 0, .42), (_low(bass, sec, 2072), -1, .5), _or(cl, lambda x: _clarinet(x, sec, 2073), -9, .62), _or(st, lambda x: _bowed(x, "tenor", sec, 2074, 2, .2), -9, .36)], .36)


def fifty(sec):
    """The tune in G major, in no hurry, with everybody playing."""
    k, span = _bars(sec, 4.4)
    e = span / 6
    roots = (43, 40, 36, 38)
    ch = ((55, 59, 62), (55, 59, 64), (55, 60, 64), (54, 60, 62))
    tune = ([(0, 2, 74), (2, 1, 71), (3, 2, 67), (5, 1, 69)], [(0, 2, 71), (2, 1, 67), (3, 3, 71)], [(0, 2, 76), (2, 1, 74), (3, 2, 72), (5, 1, 71)], [(0, 3, 69), (3, 3, 66)])
    pn, cl, bass, v = [], [], [], ([], [])
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        lo, mid, hi = ch[q]
        pn += [(a + s * e, 1.6 * e, m, w) for s, m, w in ((0, lo, .5), (1, mid, .35), (2, hi, .42), (3, hi, .4), (4, mid, .35), (5, lo, .4))] if not last else [(a, 4, m, .45) for m in (55, 59, 62, 67)]
        bass += [(a, 2.8 * e, roots[q], .8), (a + 3 * e, 2 * e, roots[q] + (7 if roots[q] < 41 else -5), .4)]
        if i >= 1:
            cl += [(a + s * e, d * e, m, .55) for s, d, m in (tune[q] if not last else [(0, 5, 71)])]
        for x, m in zip(v, (hi, mid + 12)):
            x.append((a, span, m, .5))
    return _set(sec, [(_grand(pn, sec, 2081), -2, .40), _or(cl, lambda x: _clarinet(x, sec, 2082), -5, .6), (_low(bass, sec, 2083), -2, .5), *[(_bowed(x, "treble", sec, 2084 + j, 4, .3), -9, .3 + .4 * j) for j, x in enumerate(v)]], .40)


def ebb(sec):
    """The last of it: the piano alone, coming to rest on the middle note."""
    k, span = _bars(sec, 3.6, 2)
    e = span / 6
    pn, st = [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = (0, 2, 1)[i % 3]
        pn += (_swing(a, e, q, .45) + [(a, 2.5, ROOTS[q] + 12, .4)]) if not last else [(a, 4, m, .42) for m in (43, 55, 62, 71)]
        st.append((a, span, 59 if not last else 62, .4))
    return _set(sec, [(_grand(pn, sec, 2091), 0, .45), (_bowed(st, "tenor", sec, 2092, 3, .2), -9, .55)], .44)


PIECES = {"gale": (gale, -30.5), "narrows": (narrows, -30.5), "gallop": (gallop, -30.5), "model": (model, -31.0), "thursday": (thursday, -31.0), "ten": (ten, -30.5), "line": (line, -31.5),
          "eddies": (eddies, -31.0), "fifty": (fifty, -30.0), "ebb": (ebb, -31.0)}


# ------------------------------------------------------------------------------------------------------------------ noises
def gale_wind(sec: float) -> np.ndarray:
    """Forty miles an hour over open water: gusts, a hiss, and the ropes singing when a gust gets up."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    gust = np.stack([_swells(t, 2101, (.09, .21, .5), .75), _swells(t, 2102, (.08, .23, .47), .75)], 1)
    y = _band(_noise(sec, 2103)[:n], 60, 520, 1) * gust + .30 * _band(_noise(sec, 2104)[:n], 520, 2400, 1) * gust ** 2
    x = _noise(sec, 2105)[:n]
    sing = np.zeros((n, 2))
    for j, f in enumerate((247.0, 331.0, 415.0, 497.0)):
        s = _ringing(x[:, j % 2], f * (1 + .004 * j), 45)
        s = s / s.std() * _swells(t, 2110 + j, (.07 + .01 * j, .19), .9) ** 2
        p = .2 + .2 * j
        sing += s[:, None] * np.array([np.cos(p * np.pi / 2), np.sin(p * np.pi / 2)])
    return y + .10 * y.std() * sing * gust


def steel(sec: float) -> np.ndarray:
    """A steel deck being bent one way and the other: a groan at each end of the swing, plates knocking, and a low boom."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(2121)
    phase = np.sin(2 * np.pi * t / 5.06)
    pull = np.abs(np.cos(2 * np.pi * t / 5.06)) ** 3
    rate = 20 + 26 * (1 - np.abs(phase)) + 3 * np.interp(t, np.linspace(0, sec, int(sec * 9) + 2), rng.standard_normal(int(sec * 9) + 2))
    ticks = np.diff(np.floor(np.cumsum(rate) / SR), prepend=0) * (.5 + .5 * rng.random(n))
    y = _band(ticks, 60, 2600)
    out = np.zeros((n, 2))
    for f, a, q, p in ((71, 1.0, 9, .5), (118, .9, 12, .35), (193, .7, 15, .65), (307, .4, 18, .3), (461, .2, 20, .7)):
        out += (a * _ringing(y, f, q) * pull)[:, None] * np.array([np.cos(p * np.pi / 2), np.sin(p * np.pi / 2)])
    out /= out.std()
    a = 1.2
    while a < sec - .8:
        u = _t(.7)
        f = rng.uniform(140, 320)
        k = sum(g * np.sin(2 * np.pi * f * r * u) * np.exp(-u * q) for r, g, q in ((1, 1, 14), (2.3, .5, 20), (3.9, .25, 30))) + .6 * _band(rng.standard_normal(len(u)), 200, 2500) * np.exp(-u * 60)
        _add(out, _fade(k, .001, .1), a, rng.uniform(.5, 1.5), rng.uniform(.15, .85))
        a += rng.uniform(.5, 2.0)
    return _space(out, "open", .4)[:n]


NOISES = (("gale", gale_wind, -38.5), ("steel", steel, -40.0))


# ------------------------------------------------------------------------------------------------------------ single sounds
def _twang(f: float, sec: float, seed: int) -> np.ndarray:
    """A steel rope that parts: a crack, and what is left of it whipping."""
    t, rng = _t(sec), np.random.default_rng(seed)
    y = 1.3 * _band(rng.standard_normal(len(t)), 500, 6500, 1) * np.exp(-t * 90)
    bend = np.cumsum(f * (1 + .9 * np.exp(-t * 9))) / SR
    return y + sum(a * np.sin(2 * np.pi * bend * r) * np.exp(-t * q) for r, a, q in ((1, 1, 5), (2.02, .6, 7), (3.07, .4, 9), (5.2, .25, 14)))


def slip():
    """A steel collar losing its hold on a cable: a shriek, a knock, and the boom of it along the deck."""
    sec = 3.6
    t, rng = _t(sec), np.random.default_rng(2131)
    rate = 95 + 120 * np.clip(t / .5, 0, 1) + 8 * np.interp(t, np.linspace(0, sec, 60), rng.standard_normal(60))
    ph = np.cumsum(rate) / SR
    y = _band(np.diff(np.floor(ph), prepend=0) * (.6 + .4 * rng.random(len(t))), 200, 4200)
    cry = sum(a * _ringing(y, f, q) for f, a, q in ((417, 1, 20), (689, .8, 24), (1130, .5, 26)))
    cry = cry / np.abs(cry).max() * np.clip(t / .12, 0, 1) * np.clip((.75 - t) / .15, 0, 1)
    out = .55 * cry
    out = out + np.where(t > .72, 1, 0) * (np.sin(2 * np.pi * 61 * (t - .72)) * np.exp(-np.clip(t - .72, 0, None) * 4) + .7 * np.sin(2 * np.pi * 143 * (t - .72)) * np.exp(-np.clip(t - .72, 0, None) * 7))
    return _fade(_press(_space(out, "open", .5), 1.5), .004, 1.0)


def turn():
    """The whole deck going over: one long groan, falling."""
    sec = 5.0
    t, rng = _t(sec), np.random.default_rng(2141)
    rate = 58 - 34 * np.clip(t / 4, 0, 1) + 4 * np.interp(t, np.linspace(0, sec, 50), rng.standard_normal(50))
    y = _band(np.diff(np.floor(np.cumsum(rate) / SR), prepend=0) * (.6 + .4 * rng.random(len(t))), 45, 2400)
    body = sum(a * _ringing(y, f, q) for f, a, q in ((54, 1.1, 8), (87, 1, 10), (146, .8, 13), (233, .5, 16), (391, .3, 20)))
    body = body / np.abs(body).max() * np.clip(t / .5, 0, 1) * np.clip((sec - .4 - t) / 3, 0, 1) ** 1.2
    return _fade(_press(_space(body + .5 * np.sin(2 * np.pi * 41 * t) * np.exp(-t * 1.6) * np.clip(t / .1, 0, 1), "open", .5), 1.6), .02, .8)


def _part(sec, times, seed, low):
    out, rng = np.zeros((int(sec * SR), 2)), np.random.default_rng(seed)
    for a in times:
        _add(out, _fade(_twang(rng.uniform(170, 420), 1.0, int(rng.integers(1 << 30))), .0006, .2), a, rng.uniform(.4, .8), rng.uniform(.15, .85))
    t = _t(sec)
    env = np.interp(t, (0, low, low + .6, sec), (0, .25, 1, 0))
    roar = _band(_noise(sec, seed + 1)[: len(t)], 35, 420) * env[:, None] + .25 * _band(_noise(sec, seed + 2)[: len(t)], 420, 2400) * (env ** 2)[:, None]
    return _fade(_press(_space(out + .8 * roar / np.abs(roar).max(), "open", .45), 1.7), .002, .8)


def break_():
    """Six hundred feet of road coming away: ropes, one, two, and then all of them."""
    return _part(4.4, (0, .38, .62, .80, .93, 1.02, 1.12, 1.2, 1.31, 1.45), 2151, .7)


def tear():
    """The rest of it, one length after another."""
    return _part(6.5, tuple(np.cumsum(np.linspace(.55, .22, 15))), 2161, 1.0)


def splash():
    """Concrete and steel hitting the sea from two hundred feet, and the water coming down again."""
    sec = 5.0
    t = _t(sec)
    n = len(t)
    hit = _band(_noise(sec, 2171)[:n], 35, 260) * (np.clip(t / .03, 0, 1) * np.exp(-t * 2.2))[:, None] * 1.5
    up = _band(_noise(sec, 2172)[:n], 300, 2600, 1) * (np.clip(t / .10, 0, 1) * np.exp(-t * 1.1))[:, None] * .55
    rain = _band(_noise(sec, 2173)[:n], 1500, 5500, 1) * (np.clip((t - .5) / 1.2, 0, 1) * np.exp(-np.clip(t - 1.7, 0, None) * 1.0))[:, None] * .22
    return _fade(_press(_space(hit + up + rain, "open", .35), 1.6), .004, 1.2)


HITS = {"slip": (slip, -32.0), "turn": (turn, -31.0), "break": (break_, -30.0), "tear": (tear, -30.5), "splash": (splash, -30.0)}

S._take_in(sys.modules[__name__], TACOMA)

"""The sound of the third film, *Lake Peigneur* (Louisiana, 1980): a steel guitar played with a slide, a plucked double bass, bowed strings, and
the noises of a rig, a mine and a lake that runs out.  Everything is computed here; ``score`` takes these tables in and lays them on the marks.

* ``music:bayou`` ``whirl`` ``salt`` ``stuck`` ``drums`` ``map`` ``still``, composed to the time they are given (see ``score``).
* ``roar`` (a great deal of water falling), ``mine`` (still air, a fan far off, a drip), ``rigs`` (diesels under a deck), each ``:on`` … ``:off``.
* ``hit:groan`` ``plunge`` ``stamp`` ``pops`` ``drums`` ``switch`` ``cage`` ``slide`` ``geyser``.
"""

from __future__ import annotations

import sys
from functools import lru_cache

import numpy as np
from scipy.signal import oaconvolve

from explainer.lastten import score as S
from explainer.lastten.score import SR, _add, _band, _bubbles, _fade, _hall, _line, _noise, _press, _ringing, _set, _space, _swells, _t, _through, hz

PEIGNEUR = "peigneur_v1"


# ------------------------------------------------------------------------------------------------------------ instruments
@lru_cache(maxsize=1)
def _cone() -> np.ndarray:
    """The body of a guitar with a metal cone in it: a handful of resonances, most of them between 300 and 2,500 hertz."""
    t, rng = _t(0.12), np.random.default_rng(700)
    ir = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t * f / q) for f, a, q in ((108, 0.5, 5), (214, 0.7, 7), (385, 1.0, 10), (560, 0.8, 12), (840, 0.9, 15), (1240, 0.7, 18), (1730, 0.5, 20), (2450, 0.32, 22), (3300, 0.15, 24)))
    ir = 0.05 * ir / np.sqrt((ir ** 2).sum())
    ir[0] += 0.06
    return ir / np.sqrt((ir ** 2).sum())


def _steel(notes, sec: float, seed: int = 0, bright: float = 1.0) -> np.ndarray:
    """A steel string under a glass slide.  ``notes``: (start, length, midi, force, from): ``from`` semitones away it starts, and slides in."""
    n, rng = int((sec + 3) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v, start in notes:
        a = max(0.0, a + rng.uniform(-0.012, 0.012))
        ring = min(d + 0.35, sec + 2.8 - a)
        if ring < 0.1:
            continue
        t = _t(ring)
        glide = start * np.exp(-(t / (0.10 + 0.045 * abs(start))) ** 1.5)
        shake = 0.22 * np.clip((t - 0.45) / 0.6, 0, 1) * np.sin(2 * np.pi * (4.6 + rng.uniform(-0.3, 0.3)) * t + rng.uniform(0, 1)) * (1 if start is not None and d > 0.9 else 0)
        ph = 2 * np.pi * np.cumsum(hz(m + glide + shake - 0.03)) / SR
        f, y = hz(m), np.zeros(len(t))
        for h in range(1, 27):
            if f * h > 7500:
                break
            y += np.sin(np.pi * h * 0.17) / h ** (1.25 - 0.25 * bright) * np.sin(h * ph * (1 + 0.00002 * h * h) + 0.7 * h) * np.exp(-t * (0.55 + 0.11 * h + 0.012 * h * h))
        y += 0.05 * _band(rng.standard_normal(len(t)), 900, 4500) * np.exp(-t * 130)                    # the nail
        y += 0.010 * _band(rng.standard_normal(len(t)), 1500, 5000) * np.minimum(1, abs(np.gradient(m + glide)) * SR / 12)       # glass on the winding
        i = int(a * SR)
        y = v * _fade(y, 0.003, 0.33)[: n - i]
        out[i: i + len(y)] += y
    return oaconvolve(out, _cone())[:n]


def _low(notes, sec: float, seed: int = 1) -> np.ndarray:
    """A double bass, plucked: (start, length, midi, force)."""
    n, rng = int((sec + 3) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        a = max(0.0, a + rng.uniform(-0.01, 0.01))
        t = _t(min(d + 0.25, 3.2))
        ph = 2 * np.pi * np.cumsum(hz(m) * (1 + 0.012 * np.exp(-t * 22))) / SR
        y = sum(w / h ** 0.9 * np.sin(h * ph) * np.exp(-t * (1.0 + 0.75 * h)) for h, w in ((1, 0.8), (2, 1.0), (3, 0.7), (4, 0.4), (5, 0.22), (6, 0.12)))
        y += 0.10 * _band(rng.standard_normal(len(t)), 90, 900) * np.exp(-t * 60)
        i = int(a * SR)
        y = v * _fade(y, 0.006, 0.22)[: max(0, n - i)]
        out[i: i + len(y)] += y
    return out


def _shut(k: int = 0) -> np.ndarray:
    """A hand laid on muted strings."""
    t, rng = _t(0.16), np.random.default_rng(720 + k)
    return _fade(_band(rng.standard_normal(len(t)), 250, 1900) * np.exp(-t * 48) + 0.5 * np.sin(2 * np.pi * 146 * t) * np.exp(-t * 34), 0.002, 0.05)


def _strokes(at, sec: float, make=_shut) -> np.ndarray:
    out = np.zeros((int((sec + 3) * SR), 2))
    for k, (t, v, p) in enumerate(at):
        _add(out, make(k % 4), max(0.0, t), v, p)
    return out


def _bars(sec: float, each: float, least: int = 2) -> tuple[int, float]:
    k = max(least, int(round(sec / each)))
    return k, sec / k


# ------------------------------------------------------------------------------------------------------------------ pieces
def bayou(sec):
    """Dawn on flat water: one slow line on the slide guitar over a low D, with a great deal of room round it."""
    say = ([(0.6, 1.6, 57, .8, -2), (2.4, 0.7, 60, .7, -1), (3.1, 2.6, 62, .9, -2)], [(0.5, 1.2, 65, .85, -2), (1.8, 0.8, 62, .7, 0), (2.7, 0.7, 60, .7, 1), (3.5, 2.4, 57, .8, 2)],
           [(0.6, 1.4, 62, .8, -3), (2.1, 0.8, 65, .8, -1), (3.0, 2.8, 69, .9, -2)], [(0.5, 1.0, 65, .8, 1), (1.6, 0.8, 62, .7, 0), (2.5, 0.8, 60, .7, 0), (3.4, 2.8, 62, .85, -2)])
    k, span = _bars(sec, 7.0)
    steel, bass, floor, air = [], [], [], []
    for i in range(k):
        a, b = i * span, span / 7.0
        steel += [(a + s * b, d * b, m, v, g) for s, d, m, v, g in say[i % 4 if i < k - 1 else 3]]
        steel += [(a + 0.05, 5.5 * b, 38, .40, 0), (a + 0.35 * b, 5 * b, 45, .26, 0)]
        root = (38, 34, 41, 38)[i % 4 if i < k - 1 else 3]
        bass += [(a + 0.05, 2.8 * b, root, .8), (a + 4.6 * b, 1.6 * b, root + 7, .45)]
        floor.append((a + 0.05, span, 38, .6))
        air.append((a + 0.4, span - 0.3, (57, 58, 57, 57)[i % 4], .4))
    return _set(sec, [(_steel(steel, sec, 701), 0, 0.42), (_low(bass, sec, 702), -4, 0.55), (_through(_line(floor, "bass", sec, 703, 0, 0.06, 0.4, 99), "bass"), -11, 0.5),
                      (_through(_line(air, "treble", sec, 704, 4, 0.12, 0.5, 99), "treble"), -15, 0.66)], 0.40)


def whirl(sec):
    """Something that always goes down and never arrives: tones an octave apart that slide, fade out below and come in again above, over a pulse."""
    n = int((sec + 3) * SR)
    t, u = np.arange(n) / SR, np.clip(np.arange(n) / SR / sec, 0, 1)
    turn = np.cumsum(0.055 + 0.075 * u) / SR                                     # octaves fallen
    out = np.zeros((n, 2))
    for v in range(7):
        place = (v - turn) % 7.0
        env = np.exp(-((place - 3.1) / 1.25) ** 2)
        jump = np.clip(np.minimum(place, 7 - place) / 0.25, 0, 1)
        for c, (cents, side) in enumerate(((-5, 0.3), (5, 0.7))):
            ph = 2 * np.pi * np.cumsum(27.5 * 1.3348 * 2.0 ** (place + cents / 1200)) / SR
            y = (np.sin(ph) + 0.42 * np.sin(2 * ph + 1) + 0.22 * np.sin(3 * ph + 2) + 0.10 * np.sin(4 * ph)) * env * jump
            out += y[:, None] * np.array([np.cos(side * np.pi / 2), np.sin(side * np.pi / 2)])
    sway = 1 + 0.25 * np.sin(2 * np.pi * np.cumsum(0.35 + 0.5 * u) / SR)
    out = _band(out * (sway * np.clip(t / 2.5, 0, 1))[:, None], None, 1500)
    k, span = _bars(sec, 2.1, 4)
    bass = [(i * span + s * span, 0.5, 38 if j != 2 else 41, 0.45 + 0.4 * i / k + 0.15 * (j == 0)) for i in range(k) for j, s in enumerate((0, 0.375, 0.75))]
    drum = [(i * span, 0.4 + 0.5 * i / k, 0.5) for i in range(k)]
    skin = np.zeros((n, 2))
    for q, (a, v, p) in enumerate(drum):
        _add(skin, S._drum(round(v, 1), q % 5, 0.0), a, 1.0, p)
    top = [(i * 4 * span + 0.3, 3.4 * span, (62, 65, 68, 69)[i % 4], .5) for i in range(max(1, k // 4))]
    return _set(sec, [(out, 0, 0.5), (_low(bass, sec, 711), -3, 0.5), (_band(skin, None, 500), -6, 0.5), (_through(_line(top, "treble", sec, 712, 5, 0.3, 0.6, 99), "treble"), -9, 0.35)], 0.36, ((0, -5), (0.75 * sec, 0), (sec, 0)))


def salt(sec):
    """How it was made: bass and a muted guitar walking, unhurried, with a word from the slide now and then."""
    k, span = _bars(sec, 5.2)
    beat, roots = span / 8, (38, 38, 43, 38, 41, 36, 38, 45)
    bass, shut, pick, slide, floor = [], [], [], [], []
    for i in range(k):
        a, r = i * span, roots[i % 8] if i < k - 1 else 38
        bass += [(a, 2.6 * beat, r, .85), (a + 3 * beat, beat, r + 7, .5), (a + 4 * beat, 2.4 * beat, r + 12, .55), (a + 7 * beat, 0.9 * beat, r + (10 if i % 2 else 7), .45)]
        shut += [(a + (2 * j + 1) * beat, 0.8 if j % 2 else 0.5, 0.42) for j in range(4)]
        minor = 3 if r in (38, 43, 45) else 4
        pick += [(a + b * beat, 1.5 * beat, r + 12 + m, v, 0) for b, m, v in ((1, 7, .34), (2.5, 12, .42), (4, 12 + minor, .34), (5.5, 7, .38), (6.5, 12, .30))]
        if i % 3 == 2 or i == k - 1:
            slide += [(a + 2 * beat, 1.6 * beat, r + 31 - (12 if r > 42 else 0), .7, -2), (a + 4 * beat, 3.4 * beat, r + 24, .8, 3)]
        floor.append((a, span, r if r > 40 else r + 12, .5))
    return _set(sec, [(_low(bass, sec, 721), 0, 0.5), (_strokes(shut, sec), -13, 0.42), (_steel(pick, sec, 722, 0.6), -4, 0.34), (_steel(slide, sec, 723), -3.5, 0.66),
                      (_through(_line(floor, "tenor", sec, 724, 0, 0.05, 0.4, 99), "tenor"), -13, 0.6)], 0.30)


def stuck(sec):
    """One note picked over and over, and under it a string being pulled tighter and tighter."""
    k, span = _bars(sec, 2.0, 4)
    pick = [(i * span + j * span / 4, span / 4, 50 + (1 if (j == 3 and i % 2) else 0), (.75 if j == 0 else .42) * (0.7 + 0.3 * i / k), 0) for i in range(k) for j in range(4)]
    bass = [(i * span, 1.6, 38 if i % 4 < 3 else 39, .8) for i in range(k)]
    n = int((sec + 3) * S.CTRL) + 2
    t = np.arange(n) / S.CTRL
    u = np.clip(t / sec, 0, 1)
    tracks = [(_steel(pick, sec, 731, 0.4), 0, 0.40), (_low(bass, sec, 732), -2, 0.5)]
    for i, (m, up) in enumerate(((45, 3.0), (45, 4.0), (57, 5.0))):
        rng = np.random.default_rng(735 + i)
        jerk = 0.12 * np.maximum(0, S._drift(n, 1.3, rng)) * u
        midi = m + up * u ** 1.6 + jerk + 0.02 * S._drift(n, 5, rng)
        amp = np.clip(t / 3, 0, 1) * np.clip((sec + 1.2 - t) / 1.4, 0, 1) * (0.25 + 0.75 * u ** 1.2) * (1 + (0.1 + 0.3 * u) * S._drift(n, 9, rng))
        name = "bass" if m < 50 else "tenor"
        y = S._osc(midi, amp, 0.12 + 0.55 * u, 0.12 + 0.22 * u, S._tables(name), float(S.VOICES[name][1]), int((sec + 3) * SR) - 200, 736 + i, S._bow(n, rng), 0.5)
        tracks.append((_through(y, name), -5.0 - i, 0.35 + 0.2 * i))
    return _set(sec, tracks, 0.28)


def _iron(k: int = 0) -> np.ndarray:
    """A knock on an empty steel drum."""
    t, rng = _t(0.7), np.random.default_rng(740 + k)
    y = sum(a * np.sin(2 * np.pi * f * rng.uniform(0.96, 1.04) * t + rng.uniform(0, 6)) * np.exp(-t * q) for f, a, q in ((94, 1.0, 11), (163, 0.8, 10), (287, 0.6, 12), (431, 0.45, 14), (688, 0.25, 19), (1130, 0.12, 27)))
    return _fade(y + 0.5 * _band(rng.standard_normal(len(t)), 200, 1800) * np.exp(-t * 130), 0.0015, 0.2)


def drums(sec):
    """Out, quickly and in order: a bass that does not stop, knocks on iron, and strings that climb a step at a time towards the light."""
    k, span = _bars(sec, 2.6, 4)
    e = span / 8
    walk = (38, 38, 41, 43, 38, 38, 36, 37)
    bass, knock, shut, climb, guitar = [], [], [], [], []
    steps = (50, 52, 53, 55, 57, 58, 60, 62, 64, 65)
    for i in range(k):
        a, r = i * span, walk[i % 8] if i < k - 1 else 38
        bass += [(a + b * e, 1.3 * e, r + m, v) for b, m, v in ((0, 0, .9), (2, 0, .55), (3, 7, .5), (4, 0, .75), (6, 10, .5), (7, 7, .45))]
        knock += [(a + b * e, v, p) for b, v, p in ((0, .9, .3), (3, .5, .7), (6, .6, .4))]
        shut += [(a + b * e, .7 if b % 4 == 2 else .4, .6) for b in range(8)]
        m = steps[min(9, int(10 * i / k))]
        climb.append((a, span, m, .55 + .3 * i / k))
        if i % 4 == 3:
            guitar += [(a + 2 * e, 2 * e, 57, .6, -2), (a + 4 * e, 4 * e, 62, .75, -2)]
    return _set(sec, [(_low(bass, sec, 741), 0, 0.5), (_strokes(knock, sec, _iron), -5, 0.5), (_strokes(shut, sec), -14, 0.5), (_through(_line(climb, "tenor", sec, 742, 4, 0.3, 0.3, 99), "tenor"), -5, 0.36),
                      (_through(_line([(a, d, m + 7, v) for a, d, m, v in climb], "treble", sec, 743, 4, 0.25, 0.3, 99), "treble"), -9, 0.64), (_steel(guitar, sec, 744) if guitar else np.ones(8) * 0, -6 if guitar else -60, 0.62)], 0.28)


def enquiry(sec):
    """A question three times, and no answer: the guitar asks and slides up at the end; two bowed notes think about it."""
    ask = ([(0.3, 1.0, 50, .7, 0), (1.3, 0.9, 53, .7, -1), (2.2, 2.6, 56, .85, -3)], [(0.3, 1.0, 53, .7, 0), (1.3, 0.9, 57, .7, -1), (2.2, 2.6, 59, .85, -2)], [(0.3, 1.0, 57, .7, 0), (1.3, 0.9, 60, .7, -1), (2.2, 2.6, 63, .85, -3)])
    k, span = _bars(sec, 8.4)
    b = span / 8.4
    steel, bass, one, two = [], [], [], []
    for i in range(k):
        a = i * span
        steel += [(a + s * b, d * b, m, v, g) for s, d, m, v, g in ask[i % 3]]
        bass += [(a + 0.02, 2.2, (38, 34, 36)[i % 3], .8), (a + 5.0 * b, 1.8, (38, 34, 33)[i % 3], .5)]
        x, y = ((57, 62), (58, 62), (57, 61))[i % 3] if i < k - 1 else (57, 62)
        one.append((a + 4.6 * b, 3.5 * b, x, .6))
        two.append((a + 5.4 * b, 2.8 * b, y, .55))
    ticks = [(i * span / 8, .5 if i % 2 else .3, .55) for i in range(8 * k)]
    return _set(sec, [(_steel(steel, sec, 751), 0, 0.40), (_low(bass, sec, 752), -3, 0.5), (_through(_line(one, "tenor", sec, 753, 5, 0.2, 0.4, 99), "tenor"), -6, 0.62), (_through(_line(two, "treble", sec, 754, 5, 0.2, 0.4, 99), "treble"), -8, 0.7),
                      (_strokes(ticks, sec), -17, 0.5)], 0.36)


def still(sec):
    """The dawn's tune again, in the major, in long held strings, and the guitar only where it has to be."""
    k, span = _bars(sec, 8.0)
    b = span / 8.0
    chords = ((38, 57, 62, 66), (43, 59, 62, 67), (35, 57, 62, 66), (45, 57, 61, 64), (43, 59, 62, 66), (38, 57, 62, 66))
    tune = ([(0.6, 1.8, 57, .8, -2), (2.6, 0.9, 59, .7, 0), (3.6, 3.6, 62, .85, -2)], [(0.6, 1.6, 66, .8, -2), (2.4, 1.0, 64, .7, 0), (3.6, 3.2, 62, .8, 2)], [(0.6, 1.6, 62, .75, 0), (2.4, 1.0, 59, .7, 0), (3.6, 3.4, 57, .8, 2)])
    steel, bass, v1, v2, v3 = [], [], [], [], []
    for i in range(k):
        a, c = i * span, chords[i % 6] if i < k - 1 else chords[5]
        steel += [(a + s * b, d * b, m, v, g) for s, d, m, v, g in tune[i % 3 if i < k - 1 else 0]]
        bass.append((a, 3.0, c[0], .8))
        for v, m in zip((v1, v2, v3), c[1:]):
            v.append((a, span, m, .6))
    return _set(sec, [(_steel(steel, sec, 761), 0, 0.42), (_low(bass, sec, 762), -5, 0.5), *[(_through(_line(v, "tenor" if q < 1 else "treble", sec, 763 + q, 4, 0.12, 0.35, 99), "tenor" if q < 1 else "treble"), -7.5, 0.35 + 0.17 * q) for q, v in enumerate((v1, v2, v3))]], 0.42)


PIECES = {"bayou": (bayou, -30.0), "whirl": (whirl, -30.0), "salt": (salt, -31.5), "stuck": (stuck, -31.0), "drums": (drums, -30.0), "map": (enquiry, -31.5), "still": (still, -31.0)}


# ------------------------------------------------------------------------------------------------------------------ noises
def roar(sec: float) -> np.ndarray:
    """A great deal of water falling a long way: weight under everything, and a hiss that comes and goes."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    pour = _band(_noise(sec, 771)[:n], 35, 260) * np.stack([_swells(t, 772, (0.13, 0.31, 0.77), 0.35), _swells(t, 773, (0.11, 0.37, 0.7), 0.35)], 1)
    mid = _band(_noise(sec, 774)[:n], 260, 1100) * np.stack([_swells(t, 775, (0.2, 0.53, 1.3), 0.45), _swells(t, 776, (0.17, 0.6, 1.1), 0.45)], 1)
    spray = _band(_noise(sec, 777)[:n], 1100, 3800, 1) * _swells(t, 778, (0.09, 0.23, 0.6), 0.6)[:, None]
    return pour + 0.30 * mid + 0.05 * spray


def mine(sec: float) -> np.ndarray:
    """Four hundred metres down: a fan a long way off, the air in the rooms, and now and then a drip."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(780)
    fan = sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in ((58.5, 1.0, 0), (117.2, 0.5, 1), (175.0, 0.25, 2), (234.6, 0.10, 3))) * _swells(t, 781, (0.07, 0.19), 0.3)
    air = _band(_noise(sec, 782)[:n], 60, 420) * np.stack([_swells(t, 783, (0.05, 0.12), 0.4), _swells(t, 784, (0.06, 0.1), 0.4)], 1)
    out = 0.12 * fan[:, None] + air
    at = np.cumsum(rng.uniform(1.4, 4.8, max(1, int(sec / 1.5))))
    return out + 0.5 * _hall(_bubbles(sec, at[at < sec - 0.4], 700, 1500, 785, 0.05), 0.6)[:n]


def rigs(sec: float) -> np.ndarray:
    """Two diesels under a wooden deck, and the table turning a chain."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for f, side, seed in ((21.3, 0.35, 791), (22.9, 0.65, 792)):
        ph = 2 * np.pi * np.cumsum(f * (1 + 0.006 * (_swells(t, seed, (0.3, 0.7, 1.9), 1.0) - 1))) / SR
        fire = np.exp(3.2 * (np.cos(ph) - 1))
        y = _band(fire * (1 + 0.6 * _noise(sec, seed)[:n, 0]), 38, 420) + 0.25 * _band(_noise(sec, seed + 5)[:n, 0], 300, 1300) * fire
        out += y[:, None] * np.array([np.cos(side * np.pi / 2), np.sin(side * np.pi / 2)])
    chain = _band(_noise(sec, 798)[:n], 900, 2600) * (np.clip(np.sin(2 * np.pi * 5.4 * t), 0, 1) ** 8)[:, None]
    return out + 0.035 * chain


NOISES = (("roar", roar, -33.0), ("mine", mine, -42.0), ("rigs", rigs, -37.0))


# ------------------------------------------------------------------------------------------------------------ single sounds
def groan():
    """Steel that is being bent."""
    sec = 3.0
    t, rng = _t(sec), np.random.default_rng(801)
    rate = 26 + 34 * np.clip(t / 1.2, 0, 1) - 22 * np.clip((t - 1.4) / 1.6, 0, 1) + 3 * np.interp(t, np.linspace(0, sec, 40), rng.standard_normal(40))
    ph = np.cumsum(rate) / SR
    pull = np.diff(np.floor(ph), prepend=0) * (0.6 + 0.4 * rng.random(len(t)))
    y = _band(pull, 60, 3000)
    body = sum(a * _ringing(y, f, q) for f, a, q in ((83, 1.0, 9), (139, 0.9, 12), (221, 0.8, 14), (347, 0.55, 18), (523, 0.35, 20), (811, 0.16, 22)))
    env = np.clip(t / 0.35, 0, 1) * np.clip((sec - 0.3 - t) / 1.5, 0, 1) ** 1.3
    return _fade(_press(_space(body * env, "open", 0.5), 1.6), 0.02, 0.5)


def plunge():
    """Tons of steel going under: a heavy splash, the water closing, and what boils up after it."""
    sec = 5.5
    t, rng = _t(sec), np.random.default_rng(805)
    env = np.clip(t / 0.25, 0, 1) * np.exp(-np.clip(t - 0.25, 0, None) * 1.0)
    y = _band(_noise(sec, 806)[: len(t)], 40, 300) * env[:, None] * 1.4 + 0.5 * _band(_noise(sec, 807)[: len(t)], 300, 2400) * (np.clip(t / 0.3, 0, 1) * np.exp(-np.clip(t - 0.4, 0, None) * 1.5))[:, None]
    at = np.sort(rng.uniform(0.7, 4.6, 130) ** 1.0)
    return _fade(_press(y + 0.9 * _bubbles(sec, at, 90, 480, 808, 0.2) * (np.clip((sec - t) / 3, 0, 1))[:, None], 1.6), 0.02, 1.2)


def stamp():
    """A rubber stamp on a desk."""
    t, rng = _t(0.35), np.random.default_rng(811)
    y = np.sin(2 * np.pi * np.cumsum(92 + 60 * np.exp(-t * 60)) / SR) * np.exp(-t * 24) + 0.6 * _band(rng.standard_normal(len(t)), 150, 1500) * np.exp(-t * 75)
    return _fade(_press(_space(y, "study", 0.3), 1.5), 0.0015, 0.15)


def pops():
    """From under the deck: dull reports, not evenly spaced."""
    out, rng = np.zeros((int(3.2 * SR), 2)), np.random.default_rng(815)
    for k, a in enumerate((0.0, 0.42, 0.61, 1.25, 1.42, 1.55, 2.3)):
        t = _t(0.5)
        y = np.sin(2 * np.pi * np.cumsum(rng.uniform(70, 120) * (1 + 0.8 * np.exp(-t * 55))) / SR) * np.exp(-t * 18) + 0.7 * _band(rng.standard_normal(len(t)), 120, 1300) * np.exp(-t * 60)
        _add(out, _fade(y, 0.0015, 0.1), a, rng.uniform(0.6, 1.0), rng.uniform(0.3, 0.7))
    return _fade(_press(_space(out, "open", 0.5), 1.8), 0.001, 0.6)


def knocks():
    """Fuel drums afloat in a tunnel, bumping together."""
    out, rng = np.zeros((int(3.4 * SR), 2)), np.random.default_rng(820)
    for k, a in enumerate((0.0, 0.33, 0.95, 1.12, 1.75, 2.35, 2.55)):
        _add(out, _iron(k), a, rng.uniform(0.45, 1.0), rng.uniform(0.25, 0.75))
    return _fade(_press(_hall(out, 0.45)[: int(4.6 * SR)], 1.5), 0.001, 1.4)


def switch():
    """A big switch thrown off and, half a second later, on again; the hum of the lamps stops and starts with it."""
    sec = 1.2
    out, t = np.zeros((int(sec * SR), 2)), _t(sec)
    for a, seed in ((0.0, 825), (0.62, 826)):
        u, rng = _t(0.16), np.random.default_rng(seed)
        y = sum(w * np.sin(2 * np.pi * f * u) * np.exp(-u * q) for f, w, q in ((190, 1.0, 45), (610, 0.6, 60), (1480, 0.35, 85), (2700, 0.15, 120))) + 0.7 * _band(rng.standard_normal(len(u)), 400, 4000) * np.exp(-u * 160)
        _add(out, _fade(y, 0.0008, 0.04), a, 1.0, 0.5)
    hum = sum(w * np.sin(2 * np.pi * f * t) for f, w in ((120, 1.0), (240, 0.5), (360, 0.2))) * np.clip((t - 0.64) / 0.06, 0, 1) * np.exp(-np.clip(t - 0.7, 0, None) * 5)
    return _fade(_press(_space(out + 0.10 * hum[:, None], "court", 0.5), 1.4), 0.0008, 0.4)


def cage():
    """The gate shuts, and the rope takes the weight."""
    sec = 2.6
    out, t, rng = np.zeros((int(sec * SR), 2)), _t(sec), np.random.default_rng(830)
    for a, v in ((0.0, 0.7), (0.16, 1.0)):
        u = _t(0.5)
        y = sum(w * np.sin(2 * np.pi * f * u + rng.uniform(0, 6)) * np.exp(-u * q) for f, w, q in ((131, 1.0, 16), (318, 0.7, 18), (577, 0.5, 22), (912, 0.3, 28), (1530, 0.15, 38)))
        _add(out, _fade(y + 0.6 * _band(rng.standard_normal(len(u)), 300, 2500) * np.exp(-u * 90), 0.0012, 0.1), a, v, 0.5)
    ph = 2 * np.pi * np.cumsum(48 + 44 * np.clip((t - 0.5) / 1.5, 0, 1)) / SR
    wind = sum(np.sin(h * ph) / h for h in (1, 2, 3, 4, 6)) * np.clip((t - 0.45) / 0.4, 0, 1) * np.clip((sec - 0.2 - t) / 1.2, 0, 1)
    return _fade(_press(_space(out + 0.30 * wind[:, None], "court", 0.4), 1.6), 0.001, 0.6)


def slide():
    """Ground giving way: a long low rumble, and trees in it."""
    sec = 6.5
    t, rng = _t(sec), np.random.default_rng(835)
    env = np.clip(t / 1.6, 0, 1) ** 1.3 * np.clip((sec - t) / 3.2, 0, 1)
    y = _band(_noise(sec, 836)[: len(t)], 28, 150) * (env * _swells(t, 837, (0.8, 1.7, 3.1), 0.6))[:, None] + 0.25 * _band(_noise(sec, 838)[: len(t)], 150, 900) * (env * _swells(t, 839, (1.1, 2.6, 5.3), 0.8) ** 2)[:, None]
    for k in range(9):
        _add(y, S._knock(k % 5, rng.uniform(0.45, 0.8)), rng.uniform(1.0, 4.8), 0.10 * rng.uniform(0.5, 1), rng.uniform(0.2, 0.8))
    return _fade(_press(y, 1.4), 0.05, 1.5)


def geyser():
    """Air, and then mud, out of a shaft."""
    sec = 7.0
    t = _t(sec)
    env = np.clip(t / 0.5, 0, 1) ** 1.5 * np.clip((sec - t) / 3.5, 0, 1)
    pipe = sum(a * _ringing(_noise(sec, 841)[: len(t), 0], f, 7) for f, a in ((47, 1.0), (94, 0.7), (152, 0.45), (243, 0.25)))
    y = 0.5 * pipe[:, None] / pipe.std() + 1.0 * _band(_noise(sec, 842)[: len(t)], 90, 900) * _swells(t, 843, (0.9, 2.3, 4.4), 0.5)[:, None] + 0.22 * _band(_noise(sec, 844)[: len(t)], 900, 4200)
    return _fade(_press(y * env[:, None], 1.4), 0.03, 1.6)


HITS = {"groan": (groan, -29.0), "plunge": (plunge, -27.5), "stamp": (stamp, -30.0), "pops": (pops, -28.0), "drums": (knocks, -29.0), "switch": (switch, -28.0), "cage": (cage, -31.0), "slide": (slide, -28.0), "geyser": (geyser, -28.0)}

S._take_in(sys.modules[__name__], PEIGNEUR)

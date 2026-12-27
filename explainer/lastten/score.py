"""The sound of *The Last Ten Minutes*: music that follows the story, and the noises the story turns on.  Every sample is computed here;
nothing is recorded.  ``tools/build.py`` mixes it under the narration (mastered to -16 LUFS); ``--no-score`` leaves it out.

A scene says what it wants with marks, and the score fills the time between them, however long the narration (or its translation) takes:

* ``music:<piece>`` starts a piece of :data:`PIECES` and lets the one before it die away; ``music:none`` leaves silence.
* ``engine:on`` … ``engine:off``: two turbofans as heard from the cabin; at ``off`` they wind down to nothing in six seconds.
  ``engine:one`` winds down the first of the two.
* ``wind:on`` … ``wind:off``: air over a body with no engines.
* ``crickets:on`` … ``crickets:off``: a warm evening on the grass.
* ``hit:<name>``: a single sound of :data:`HITS` (the all-engines-out bong, a screen going dark, tyres, the nose on concrete).
* ``card``: a low note under a chapter card.

The second film, *Vasa* (1628), has its own pieces, noises and sounds, in lute, viols, a small organ, a regal, a cornett and a field drum:

* ``music:harbour`` ``yard`` ``letters`` ``reckoning`` ``running`` ``voyage`` ``heel`` ``inquest`` ``deep`` ``raised`` ``names``.  They are composed to
  the time they are given, so each closes on the next ``music:`` mark instead of being faded there.
* ``water`` ``crowd`` ``rig`` ``rush`` ``under``, each with ``:on`` … ``:off``: waves on a quay, people and gulls, a wooden ship, water coming in, and
  the inside of the water.
* ``hit:gun`` ``gust`` ``bell`` ``feet`` ``timber`` ``loose`` ``quill`` ``axe`` ``bubbles`` ``hammer`` ``thud``.

The third, *Lake Peigneur* (1980), has its sounds in ``score_lake``.

``python -m explainer.lastten.score`` writes Vasa's to ``renders/score_vasa/`` with a sheet of spectrograms, and with the word ``lake`` the
third film's to ``renders/score_lake/``.
"""

from __future__ import annotations

import hashlib
from functools import lru_cache
from pathlib import Path

import numpy as np
from numba import njit
from scipy.signal import butter, fftconvolve, oaconvolve, resample_poly, sosfilt

from explainer.psychology.score import _lufs, _write

SR = 48_000
VERSION = "lastten_v4"


def _t(sec: float) -> np.ndarray:
    return np.arange(int(sec * SR)) / SR


def hz(midi: float) -> float:
    return 440.0 * 2 ** ((midi - 69) / 12)


def _fade(y: np.ndarray, a: float, r: float) -> np.ndarray:
    n = len(y)
    env = np.ones(n)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na:
        env[:na] *= np.sin(np.linspace(0, np.pi / 2, na)) ** 2
    if nr:
        env[n - nr:] *= np.cos(np.linspace(0, np.pi / 2, nr)) ** 2
    return y * (env[:, None] if y.ndim == 2 else env)


def _band(y, lo=None, hi=None, order=2):
    if lo:
        y = sosfilt(butter(order, lo, "high", fs=SR, output="sos"), y, axis=0)
    if hi:
        y = sosfilt(butter(order, hi, "low", fs=SR, output="sos"), y, axis=0)
    return y


_ROOM: list = []


def _room(y: np.ndarray, wet: float = 0.35) -> np.ndarray:
    """A large quiet room: stereo noise dying over three seconds."""
    if not _ROOM:
        rng, t = np.random.default_rng(4), _t(3.0)
        ir = rng.standard_normal((len(t), 2)) * np.exp(-t * 2.3)[:, None]
        ir = _band(ir, 180, 4200)
        ir[: int(0.012 * SR)] = 0
        _ROOM.append(ir / np.sqrt((ir ** 2).sum(0)))
    y = y if y.ndim == 2 else np.stack([y, y], 1)
    tail = np.concatenate([y, np.zeros((int(2.4 * SR), 2))])
    wetted = np.stack([fftconvolve(tail[:, c], _ROOM[0][:, c])[: len(tail)] for c in (0, 1)], 1)
    return (1 - wet) * tail + wet * wetted


def _at(y: np.ndarray, lufs: float, peak: float = 0.5) -> np.ndarray:
    y = y * 10 ** ((lufs - _lufs(y)) / 20)
    top = np.abs(y).max()
    return (y * min(1.0, peak / max(top, 1e-9))).astype(np.float32)


# ---------------------------------------------------------------------------------------------------------- instruments
def _strings(notes, sec: float, bright: float = 900.0, seed: int = 0) -> np.ndarray:
    """A held chord of soft strings: several players to a note, none quite together."""
    rng, t = np.random.default_rng(seed), _t(sec)
    out = np.zeros((len(t), 2))
    for m in notes:
        for k in range(4):
            f = hz(m + rng.uniform(-0.07, 0.07))
            ph = 2 * np.pi * f * t + rng.uniform(0, 6.28) + 0.0035 * f / 5 * np.sin(2 * np.pi * rng.uniform(4.2, 5.6) * t + rng.uniform(0, 6.28))
            y = sum(np.sin(h * ph) / h ** 1.25 for h in range(1, 9))
            pan = rng.uniform(0.2, 0.8)
            out += np.stack([y * np.cos(pan * np.pi / 2), y * np.sin(pan * np.pi / 2)], 1) / (1 + max(0, m - 60) / 16)
    return _band(out, 60, bright)


def _piano(m: float, sec: float = 4.5, soft: float = 1.0) -> np.ndarray:
    t, f = _t(sec), hz(m)
    y = np.zeros(len(t))
    for h, a in enumerate((1, 0.55, 0.28, 0.16, 0.09, 0.05), 1):
        fh = f * h * np.sqrt(1 + 0.0004 * h * h)
        if fh < 9000:
            y += a ** soft * np.sin(2 * np.pi * fh * t) * (0.7 * np.exp(-t * (0.9 + 0.55 * h) * (f / 260) ** 0.4) + 0.3 * np.exp(-t * 0.45 * h))
    knock = np.random.default_rng(int(m)).standard_normal(len(t)) * np.exp(-t * 90) * 0.05
    return _fade(y + _band(knock, None, 1500), 0.004, 0.5)


def _pulse(m: float = 38, sec: float = 0.5) -> np.ndarray:
    t = _t(sec)
    y = np.sin(2 * np.pi * hz(m) * t + 2.2 * np.exp(-t * 45)) * np.exp(-t * 9)
    return _fade(y, 0.003, 0.1)


def _tick() -> np.ndarray:
    t = _t(0.07)
    y = np.random.default_rng(1).standard_normal(len(t)) * np.exp(-t * 170) + 0.6 * np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 130)
    return _band(y, 900, 6000)


def _add(out, y, at, gain=1.0, pan=0.5):
    a = int(at * SR)
    if a >= len(out):
        return
    y = y if y.ndim == 2 else np.stack([y * np.cos(pan * np.pi / 2), y * np.sin(pan * np.pi / 2)], 1) * 1.3
    b = min(len(out), a + len(y))
    out[a:b] += gain * y[: b - a]


# --------------------------------------------------------------------------------------------------------------- pieces
# Each: seconds to a chord, the chords (MIDI), and what is laid over them.  D minor, turning to D major at the end.
def _bed(sec, chords, each, bright=900.0, overlap=2.2, seed=0):
    out = np.zeros((int((sec + 3) * SR), 2))
    k = 0
    while k * each < sec:
        span = min(each, sec - k * each) + overlap
        y = _fade(_strings(chords[k % len(chords)], span, bright * (1 + 0.12 * np.sin(k)), seed + k), min(1.8, span / 3), min(overlap, span / 2))
        _add(out, y, k * each)
        k += 1
    return out / (np.abs(out).max() + 1e-9)


def dusk(sec):
    """The opening: wide, still, and a few notes of the tune."""
    out = 0.55 * _bed(sec, [(38, 50, 57, 62), (34, 50, 58, 65), (41, 48, 57, 65), (36, 48, 55, 64)], 7.0, 760)
    tune = [(74, 1.2), (77, 2.6), (76, 4.0), (69, 5.4), (74, 8.4), (72, 9.9), (70, 11.4), (69, 12.9), (65, 15.6), (67, 17.1), (69, 18.6), (72, 20.4), (69, 22.8), (67, 24.4), (64, 26.0)]
    for loop in range(int(sec // 28) + 1):
        for m, at in tune:
            if at + 28 * loop < sec - 1:
                _add(out, _piano(m), at + 28 * loop, 0.30, 0.42)
    return out


def cruise(sec):
    """Everything is normal: a slow, even figure."""
    out = 0.42 * _bed(sec, [(38, 57, 62, 65), (41, 57, 60, 65), (36, 55, 60, 64), (43, 55, 59, 62)], 6.0, 820, seed=20)
    fig = [50, 57, 62, 65, 62, 57]
    for k in range(int(sec / 0.75)):
        lift = (0, 3, -2, 5)[int(k * 0.75 / 6.0) % 4]
        _add(out, _piano(fig[k % 6] + lift, 2.5), 0.75 * k, 0.15, 0.35 + 0.05 * (k % 6))
    return out


def alarm(sec):
    """The warnings: a clock, and a chord that will not settle."""
    out = 0.42 * _bed(sec, [(38, 50, 57, 63), (38, 50, 56, 62), (38, 51, 57, 63), (37, 49, 56, 62)], 5.0, 700, seed=40)
    for k in range(int(sec / 0.5)):
        _add(out, _tick(), 0.5 * k, 0.05 if k % 2 else 0.09, 0.7)
        if k % 4 == 0:
            _add(out, _pulse(26 + 12), 0.5 * k, 0.55)
            _add(out, _pulse(26 + 12), 0.5 * k + 0.28, 0.30)
    return out


def night(sec):
    """The hangar and the tape: sparse, curious."""
    out = 0.28 * _bed(sec, [(38, 53, 57), (34, 53, 58), (43, 55, 58), (33, 52, 57)], 8.0, 600, seed=60)
    cell = [(62, 0), (65, 0.5), (69, 1.0), (68, 2.0), (69, 2.5), (57, 4.0), (60, 4.5), (64, 5.0), (62, 6.5)]
    for loop in range(int(sec // 8) + 1):
        for m, at in cell:
            if 8 * loop + at < sec - 0.5:
                _add(out, _piano(m + (0, -4, 1, 0)[loop % 4] * (at < 4), 3.0), 8 * loop + at, 0.20, 0.55 - 0.02 * (m - 60))
    return out


def sums(sec):
    """Arithmetic: a small machine that keeps coming out even."""
    out = 0.24 * _bed(sec, [(38, 57, 62), (41, 57, 60), (34, 58, 62), (33, 57, 61)], 6.0, 620, seed=80)
    seq = [62, 69, 65, 69, 64, 69, 65, 69]
    for k in range(int(sec / 0.375)):
        lift = (0, 3, -4, -5)[int(k * 0.375 / 6.0) % 4]
        _add(out, _piano(seq[k % 8] + lift, 1.1, 1.4), 0.375 * k, 0.115 if k % 2 else 0.16, 0.3 + 0.4 * (k % 2))
        if k % 16 == 0:
            _add(out, _pulse(38 + lift), 0.375 * k, 0.45)
    return out


def glide(sec):
    """No engines: strings that keep going down by steps."""
    down = [(50, 57, 62, 69), (49, 57, 61, 69), (48, 57, 60, 67), (47, 55, 62, 67), (46, 53, 58, 65), (45, 52, 57, 64), (43, 50, 58, 62), (45, 52, 57, 61)]
    out = 0.55 * _bed(sec, down, 5.5, 980, seed=100)
    for k in range(int(sec / 1.0)):
        _add(out, _pulse(38), 1.0 * k, 0.32)
    for k in range(int(sec / 5.5)):
        _add(out, _piano(down[k % 8][3] + 12), 5.5 * k + 0.1, 0.18, 0.62)
    return out


def approach(sec):
    """One try: the pulse doubles and the strings climb."""
    up = [(38, 50, 57, 62), (39, 51, 58, 63), (41, 53, 60, 65), (43, 55, 62, 67), (44, 56, 63, 68), (45, 57, 64, 69)]
    out = 0.50 * _bed(sec, up, max(4.0, sec / 6), 1250, seed=120)
    n = int(sec / 0.4)
    for k in range(n):
        g = 0.25 + 0.35 * k / max(1, n)
        _add(out, _pulse(38 if k % 4 else 33), 0.4 * k, g * (1.0 if k % 4 == 0 else 0.55))
        _add(out, _tick(), 0.4 * k + 0.2, 0.05 + 0.05 * k / max(1, n), 0.65)
    return out


def after(sec):
    """It is over: the tune again, in the major."""
    out = 0.50 * _bed(sec, [(38, 50, 57, 66), (43, 50, 59, 67), (35, 54, 59, 66), (45, 52, 57, 61)], 7.0, 900, seed=140)
    tune = [(74, 0.8), (78, 2.2), (76, 3.6), (69, 5.0), (74, 7.6), (71, 9.1), (69, 10.6), (67, 12.1), (66, 14.6), (69, 16.0), (71, 17.4), (74, 18.8), (73, 21.4), (69, 23.0), (69, 24.6)]
    for loop in range(int(sec // 28) + 1):
        for m, at in tune:
            if at + 28 * loop < sec - 1:
                _add(out, _piano(m), at + 28 * loop, 0.27, 0.45)
    return out


PIECES = {"dusk": (dusk, -29.5), "cruise": (cruise, -31.5), "alarm": (alarm, -29.5), "night": (night, -31.5), "sums": (sums, -31.5), "glide": (glide, -29.5),
          "approach": (approach, -28), "after": (after, -29.5)}


# --------------------------------------------------------------------------------------------------------------- noises
def _noise(sec, seed):
    return np.random.default_rng(seed).standard_normal((int(sec * SR), 2))


def engine(sec: float, share: float = 1.0) -> np.ndarray:
    """A cabin's roar, with the fans' hum in it."""
    t = _t(sec)
    roar = _band(_noise(sec, 5), 35, 420) + 0.12 * _band(_noise(sec, 6), 500, 2600)
    hum = sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in ((87, 0.9, 0), (87.7, 0.9, 1), (174.6, 0.35, 2), (263, 0.18, 1)))
    beat = 0.88 + 0.12 * np.sin(2 * np.pi * 0.35 * t)
    return (1.0 * roar + 0.40 * (hum * beat)[:, None]) * share


def spin_down(sec: float = 6.0) -> np.ndarray:
    """An engine running down: the hum slides away and the roar goes with it."""
    t = _t(sec)
    k = np.exp(-t / 2.0)
    ph = 2 * np.pi * np.cumsum(87 * (0.18 + 0.82 * k)) / SR
    whine = 2 * np.pi * np.cumsum(1250 * (0.10 + 0.90 * k)) / SR
    y = 0.6 * (np.sin(ph) + 0.4 * np.sin(2 * ph)) * k + 0.10 * np.sin(whine) * k ** 0.7
    return _fade(_band(_noise(sec, 7), 35, 420) * (k ** 1.6)[:, None] + y[:, None], 0.02, 2.0)


def wind(sec: float) -> np.ndarray:
    """Air going past, in gusts."""
    t, rng = _t(sec), np.random.default_rng(8)
    y = _band(_noise(sec, 9), 160, 900) + 0.35 * _band(_noise(sec, 10), 900, 2600)
    gust = sum(np.sin(2 * np.pi * f * t + p) for f, p in zip((0.07, 0.13, 0.23, 0.41), rng.uniform(0, 6.28, 4)))
    return y * (0.75 + 0.10 * gust)[:, None]


def crickets(sec: float) -> np.ndarray:
    """A field at dusk: some crickets near, many far, no two keeping time."""
    t, rng = _t(sec), np.random.default_rng(15)
    out = 0.035 * _band(_noise(sec, 16), 3800, 6200) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.21 * t))[:, None]
    for k in range(9):
        near = k < 3
        f, rate = rng.uniform(4100, 5100), rng.uniform(1.5, 2.6)
        chirp = np.mod(t * rate + rng.uniform(), 1.0) / rate                     # seconds since this chirp began
        pulse = np.clip(np.sin(2 * np.pi * rng.uniform(27, 34) * chirp), 0, None) ** 2 * (chirp < rng.uniform(0.11, 0.17))
        sings = np.clip(1.6 * np.sin(2 * np.pi * rng.uniform(0.03, 0.08) * t + rng.uniform(0, 6.28)) + 0.9, 0, 1)
        y = np.sin(2 * np.pi * f * t) * pulse * sings * (1.0 if near else 0.35)
        pan = rng.uniform(0.05, 0.95) * np.pi / 2
        out += np.stack([y * np.cos(pan), y * np.sin(pan)], 1)
    return out


def tape():
    """Tape pulled off a roll and torn: small sticky cracks, faster and faster, then the rip."""
    t, rng = _t(0.62), np.random.default_rng(17)
    grip = np.repeat(rng.uniform(0.2, 1.0, 240), len(t) // 240 + 1)[: len(t)]
    pull = _band(rng.standard_normal(len(t)), 1400, 7000) * grip * np.clip(t / 0.30, 0, 1) ** 1.5 * (t < 0.42)
    rip = _band(rng.standard_normal(len(t)), 700, 5200) * np.exp(-np.abs(t - 0.44) * 60) * 2.0
    return _fade(pull + rip, 0.01, 0.08)


def pencil():
    """A few strokes on paper."""
    t, rng = _t(1.5), np.random.default_rng(18)
    env = np.zeros(len(t))
    at = 0.03
    while at < 1.3:
        d = rng.uniform(0.07, 0.15)
        u = (t - at) / d
        env += np.where((u > 0) & (u < 1), np.sin(np.pi * np.clip(u, 0, 1)) ** 0.7, 0) * rng.uniform(0.5, 1.0)
        at += d + rng.uniform(0.03, 0.11)
    return _fade(_band(rng.standard_normal(len(t)), 1700, 6500) * env * (0.8 + 0.2 * np.sin(2 * np.pi * 71 * t)), 0.005, 0.1)


def clunk():
    """A main leg locking down, heard through the floor."""
    t = _t(0.9)
    y = _pulse(31, 0.9) + 0.5 * _band(np.random.default_rng(19).standard_normal(len(t)) * np.exp(-t * 45), 200, 1800)
    y += 0.25 * np.sin(2 * np.pi * 330 * t) * np.exp(-t * 14)
    return _room(_fade(y, 0.002, 0.3), 0.15)


def hiss():
    """Fire extinguishers, some way off."""
    t = _t(4.2)
    env = sum(np.clip((t - a) / 0.12, 0, 1) * np.clip((a + d - t) / 0.35, 0, 1) for a, d in ((0.0, 1.5), (1.1, 1.2), (2.5, 1.6)))
    return _fade(_band(_noise(4.2, 20), 1200, 7500) * env[:, None], 0.02, 0.4)


def bong():
    t = _t(3.0)
    return _room(_fade(sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((415, 1, 1.5), (622, 0.5, 2.0), (831, 0.35, 2.6), (1245, 0.16, 4))), 0.004, 0.8), 0.25)


def chime():
    t = _t(1.6)
    return _room(_fade(np.sin(2 * np.pi * 880 * t) * np.exp(-t * 4) + 0.5 * np.sin(2 * np.pi * 1108 * t) * np.exp(-t * 5), 0.003, 0.4), 0.2)


def dark():
    t = _t(0.7)
    f = 5200 * np.exp(-t * 9) + 60
    return _fade(0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) + _pulse(33, 0.7), 0.002, 0.3)


def click():
    t = _t(0.12)
    return _fade(_band(np.random.default_rng(2).standard_normal(len(t)) * np.exp(-t * 90), 300, 5000) + 0.8 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 60), 0.001, 0.03)


def tyres():
    t = _t(2.2)
    y = _band(_noise(2.2, 12), 700, 3200) * (np.exp(-t * 2.2) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)))[:, None]
    return _room(_fade(y + 1.6 * np.pad(_pulse(31, 0.9), (0, len(t) - int(0.9 * SR)))[:, None], 0.004, 0.5), 0.2)


def nose():
    """The nose on the concrete: a blow, then a long grinding that slows."""
    t = _t(14.0)
    k = np.clip(1 - t / 14.0, 0, 1)
    rough = 0.6 + 0.4 * np.sin(2 * np.pi * np.cumsum(10 + 34 * k) / SR)
    y = _band(_noise(14.0, 13), 120, 1700) * (k ** 1.3 * rough)[:, None] * 0.55
    blow = _pulse(26, 1.4) * 3.0
    y[: len(blow)] += blow[:, None]
    return _room(_fade(y, 0.002, 2.0), 0.18)


def low():
    t = _t(4.0)
    return _room(_fade(np.sin(2 * np.pi * hz(38) * t) * np.exp(-t * 0.9) + 0.5 * np.sin(2 * np.pi * hz(26) * t) * np.exp(-t * 0.7), 0.02, 1.0) + 0.25 * _piano(62, 4.0), 0.3)


HITS = {"bong": (bong, -21), "chime": (chime, -30), "dark": (dark, -33), "click": (click, -29), "tyres": (tyres, -20), "nose": (nose, -23), "low": (low, -26), "tape": (tape, -31), "pencil": (pencil, -35), "clunk": (clunk, -27), "hiss": (hiss, -37)}
ENGINE_LUFS, WIND_LUFS, FIELD_LUFS = -34.0, -36.0, -40.0


# ====================================================================================================================
# 1628: the second film, *Vasa*.  Everything below was added for it; what is above belongs to the pilot film and must stay as it is,
# so the clips made here are kept under a version of their own.
VASA = "vasa_v5"
CTRL = 400                                                                       # control points a second for held notes


# ------------------------------------------------------------------------------------------------------------ the bodies
@lru_cache(maxsize=None)
def _box_of(name: str) -> np.ndarray:
    """What an instrument's body does to its strings, as a stereo impulse response.  The low modes are the same on both sides; above them the
    many small ones differ from left to right as they do around a real instrument.  (Mode frequencies: see :data:`BODIES`.)"""
    modes, lo, hi, hump, width, slope, straight, seed = BODIES[name]
    t, rng = _t(0.30), np.random.default_rng(seed)
    out = np.zeros((len(t), 2))
    for f, q, g in modes:
        s = np.pi * f / q
        out += (g * 2 * s / SR * np.sin(2 * np.pi * f * t) * np.exp(-s * t))[:, None]
    f = float(lo)
    while f < hi:
        g = (0.30 + 0.9 * np.exp(-(np.log2(f / hump) / width) ** 2)) * (lo / f) ** slope * rng.uniform(0.6, 1.3)
        s = np.pi * f / rng.uniform(18, 34)
        side = rng.uniform(-0.6, 0.6, 2) + rng.uniform(0, 2 * np.pi)
        for c in (0, 1):
            out[:, c] += g * 2 * s / SR * np.sin(2 * np.pi * f * t + side[c]) * np.exp(-s * t)
        f *= rng.uniform(1.045, 1.10)
    out[0] += straight
    return _fade(out, 0, 0.05)


# name: (low modes (Hz, Q, gain), then a haze of small modes from .. to .., where it swells, how widely in octaves, its fall, the straight-through part, seed)
BODIES = {
    "lute": (((122, 11, 0.75), (208, 17, 0.95), (262, 20, 0.75), (331, 22, 0.85), (418, 24, 0.75), (505, 24, 0.80)), 590, 7500, 1150, 1.3, 0.35, 0.05, 31),
    "bass": (((92, 10, 0.95), (148, 18, 0.80), (176, 20, 0.95), (232, 20, 0.75), (296, 22, 0.70), (372, 22, 0.72)), 440, 6000, 1000, 1.0, 0.45, 0.04, 32),
    "tenor": (((136, 11, 0.95), (214, 18, 0.85), (262, 20, 0.95), (338, 20, 0.75), (430, 22, 0.70), (520, 22, 0.72)), 620, 6500, 1250, 1.0, 0.45, 0.04, 33),
    "treble": (((205, 12, 0.90), (318, 18, 0.90), (388, 20, 0.95), (492, 20, 0.75), (610, 22, 0.70), (742, 22, 0.70)), 860, 7500, 1600, 1.0, 0.45, 0.04, 34),
    "regal": (((180, 3, 0.7), (420, 4, 0.9), (720, 5, 1.3), (1250, 6, 0.9)), 1500, 6500, 2300, 0.8, 0.9, 0.05, 35),
    "flue": (((150, 2, 0.6), (300, 2, 0.6), (600, 2, 0.6)), 800, 5000, 900, 1.5, 0.6, 0.35, 36),
    "cornett": (((330, 2.0, 0.6), (700, 2.5, 1.0), (1150, 4, 1.0), (1750, 5, 0.55)), 2200, 7000, 2600, 0.6, 1.0, 0.10, 37),
    "deck": (((58, 7, 1.0), (91, 9, 1.0), (128, 10, 0.9), (187, 11, 0.8), (266, 12, 0.6), (355, 12, 0.5)), 460, 3800, 620, 1.1, 0.75, 0.02, 38),
    "oak": (((74, 10, 0.7), (118, 12, 0.9), (171, 14, 1.0), (243, 14, 1.0), (352, 15, 0.9), (471, 16, 0.7)), 600, 5000, 950, 1.2, 0.55, 0.03, 39)}


@lru_cache(maxsize=None)
def _shape(name: str) -> np.ndarray:
    """The body's gain at every hertz (the mean of its two sides)."""
    return np.abs(np.fft.rfft(_box_of(name), SR, axis=0)).mean(1)


def _through(y: np.ndarray, name: str) -> np.ndarray:
    ir = _box_of(name)
    return np.stack([oaconvolve(y if y.ndim == 1 else y[:, c], ir[:, c])[: len(y)] for c in (0, 1)], 1)


def _hall(y: np.ndarray, wet: float) -> np.ndarray:
    """The same room as :func:`_room`, worked out in blocks, which is several times faster for a long piece."""
    if not _ROOM:
        _room(np.zeros(64))
    tail = np.concatenate([y, np.zeros((int(2.4 * SR), 2))])
    return (1 - wet) * tail + wet * np.stack([oaconvolve(tail[:, c], _ROOM[0][:, c])[: len(tail)] for c in (0, 1)], 1)


# name: (seconds to fall 60 dB, the first reflections in ms, how high the tail goes in Hz, how soon it starts in ms, seed)
SPACES = {"open": (0.75, (23, 41, 67, 118, 190), 2600, 30, 51), "planks": (0.42, (5, 9, 13, 19, 28), 3200, 6, 52), "study": (0.38, (4, 7, 11, 16, 23), 5200, 5, 53), "court": (1.5, (14, 22, 31, 47, 60), 3600, 20, 54)}


@lru_cache(maxsize=None)
def _space_of(name: str) -> np.ndarray:
    fall, first, top, late, seed = SPACES[name]
    t, rng = _t(fall * 1.25), np.random.default_rng(seed)
    ir = _band(rng.standard_normal((len(t), 2)) * np.exp(-6.91 * t / fall)[:, None] * np.clip((t - late / 2000) / (late / 1000), 0, 1)[:, None], 130, top)
    ir += 0.4 * _band(ir, None, 700) * np.exp(-2 * t / fall)[:, None]
    ir /= np.sqrt((ir ** 2).sum(0))
    for k, ms in enumerate(first):
        ir[int(ms * SR / 1000), k % 2] += 0.55 * 0.8 ** k
        ir[int((ms * 1.07 + 0.7) * SR / 1000), 1 - k % 2] += 0.40 * 0.8 ** k
    return _fade(_band(ir, None, top * 1.4, 1), 0, fall * 0.4)


def _space(y: np.ndarray, name: str, wet: float) -> np.ndarray:
    """A place other than the hall: ``open`` (a quay or a yard, a few walls about), ``planks`` (between decks), ``study`` (a small room), ``court``."""
    y, ir = _two(y), _space_of(name)
    tail = np.concatenate([y, np.zeros((len(ir), 2))])
    return tail + wet * np.stack([oaconvolve(tail[:, c], ir[:, c])[: len(tail)] for c in (0, 1)], 1)


# ------------------------------------------------------------------------------------------------------- lute and theorbo
@njit(cache=True, fastmath=True)
def _ring(f, a, s, p, n):
    """Partials that die away, each at its own rate: frequency, height, 1/s of decay and phase of each."""
    out = np.zeros(n)
    for k in range(len(f)):
        w, g = 2 * np.pi * f[k] / 48000.0, np.exp(-s[k] / 48000.0)
        cr, ci = g * np.cos(w), g * np.sin(w)
        x, y = a[k] * np.cos(p[k]), a[k] * np.sin(p[k])
        for i in range(n):
            out[i] += x
            x, y = x * cr - y * ci, x * ci + y * cr
            if i % 4096 == 0 and x * x + y * y < 1e-13:
                break
    return out


def _gut(m: float, pick: float = 0.16, soft: float = 1.0) -> tuple:
    """One gut string: its partials, their heights at the bridge and their decays.  The decays are the sum of three losses worked out from the
    string itself (the air around it, the gut's own friction, thick strings' stiffness), a little lost at the fret, and what the body takes at its modes."""
    f0 = hz(m)
    long = 0.60 + 0.055 * (43 - m) if m < 43 else 0.60 * 2 ** (-max(0, m - 67) / 12)   # a theorbo's long basses; the frets above the top string's G
    pull, dens = 31.0, 1300.0
    r = np.sqrt(pull / (4 * long ** 2 * f0 ** 2) / (np.pi * dens))               # radius that sounds this note at this pull
    young = 5.5e9 if m > 57 else 5.5e9 * 0.30                                    # thick strings are roped, and bend more easily
    stiff = young * np.pi * r ** 4 / 4 * (np.pi / long) ** 2 / pull
    n = np.arange(1, int(min(90, 10_000 / f0)) + 1)
    f = f0 * n * np.sqrt((1 + stiff * n ** 2) / (1 + stiff))
    mm = r / 2 * np.sqrt(2 * np.pi * f / 1.5e-5)
    air = 2 * np.pi * 1.2 * f / dens * (2 * np.sqrt(2) * mm + 1) / (2 * mm ** 2)
    bend = stiff * n ** 2
    inner = np.pi * f * (4.5e-4 + 0.035 * bend / (1 + bend))
    took = _shape("lute")[np.minimum(f.astype(int), SR // 2)]
    a = np.sin(np.pi * n * pick) / n * np.exp(-(f / (2700 / soft)) ** 1.15 / 2) * np.exp(-(n * 0.007 / long) ** 2)
    return f, a, 0.45 + air + inner, 1.5 * np.minimum(took, 1.2) ** 2 / (1 + (f / 700) ** 1.5)


@lru_cache(maxsize=512)
def _pluck(m: int, touch: int = 1, take: int = 0) -> np.ndarray:
    """A plucked note, still without its body.  Each string swings two ways, one feeding the body and dying fast, one hardly heard and lasting;
    below the top course there are two strings a hair apart, and the low courses have one at the octave.  ``touch`` 0..2: softer to brighter."""
    rng, sec = np.random.default_rng(1000 * m + 10 * touch + take), 6.0 if m < 55 else 4.5 if m < 67 else 3.4
    n, soft = int(sec * SR), (1.7, 1.15, 0.85)[touch]
    out = np.zeros(n)
    strings = [(m, 1.0, 0.0)] + ([] if m > 69 else [(m + 12, 0.42, 0.003)] if m < 47 else [(m, 0.8, 0.003)])
    for note, share, late in strings:
        f, a, s, body = _gut(note, 0.16 + (0.05 if touch == 0 else 0) + rng.uniform(-0.012, 0.012), soft)
        f = f * 2 ** (rng.uniform(-0.9, 0.9) / 1200)
        k = int((late + rng.uniform(0, 0.0015)) * SR)
        y = _ring(np.r_[f, f * 2 ** (0.5 / 1200)], share * np.r_[a, 0.16 * a], np.r_[s + body, s + 0.10 * body], np.r_[0 * f, 0 * f + 0.6], n - k)
        y[:48] *= np.linspace(0, 1, 48) ** 2
        out[k:] += y
    skin = _band(rng.standard_normal(1200) * np.exp(-np.arange(1200) / 190), 700, 3800) * 0.035
    out[: 1200] += skin
    heard = _lufs(_through(out[: SR // 2], "lute"))                              # the hand evens the notes out, though not quite
    return _fade(out * 10 ** (0.85 * (-10 - heard) / 20), 0, 0.4)


def _lute(events, sec: float) -> np.ndarray:
    """Plucked notes ``(start, length, midi, force 0..1)`` as one stereo track through the lute's body."""
    dry = np.zeros(int((sec + 6.5) * SR))
    for k, (t, d, m, v) in enumerate(events):
        y = _pluck(int(m), 0 if v < 0.45 else 1 if v < 0.8 else 2, k % 3)
        n = min(len(y), int((d + 0.09) * SR))
        y = y[:n].copy()
        if n < 5.9 * SR:                                                         # the finger leaves, or takes the next note
            r = min(n, int(0.085 * SR))
            y[n - r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2
        a = int(max(0.0, t) * SR)
        dry[a: a + n] += (y * (0.25 + 0.75 * v))[: len(dry) - a]
    return _through(_band(dry, 62), "lute")


# ------------------------------------------------------------------------------------------ viols, organ, regal, cornett
@njit(cache=True, fastmath=True)
def _osc(midi, amp, bright, hiss, tab, low, n, seed, bow, comb):
    """One line that sounds without a break, read from tables of one period; the controls come 400 a second.  The noise is a bow's: it comes in
    bursts, once a period, as the string slips.  ``bow`` is where on the string the bow stands (a share of its length): it takes out the partials
    that have a node there, by ``comb``, and as the hand is never still each partial keeps rising and falling on its own."""
    np.random.seed(seed)
    out, size, ph, nz, nl = np.zeros(n), tab.shape[2] - 1, 0.0, 0.0, 0.0
    step, top = 48000 // 400, len(midi) - 2
    for i in range(n):
        k = min(i // step, top)
        u = min(1.0, (i - k * step) / step)
        a = amp[k] + u * (amp[k + 1] - amp[k])
        f = 440.0 * 2.0 ** ((midi[k] + u * (midi[k + 1] - midi[k]) - 69.0) / 12.0)
        ph += f / 48000.0
        ph -= np.floor(ph)
        if a < 1e-6:
            continue
        z = min(max(np.log2(f / low), 0.0), tab.shape[0] - 1.001)
        b = min(max(bright[k] + u * (bright[k + 1] - bright[k]), 0.0), 1.0) * (tab.shape[1] - 1.001)
        zi, bi = int(z), int(b)
        zu, bu = z - zi, b - bi
        x = ph * size
        xi = int(x)
        xu = x - xi
        y = 0.0
        if comb > 0:
            q = ph - (bow[k] + u * (bow[k + 1] - bow[k]))
            q = (q - np.floor(q)) * size
            qi = int(q)
            qu = q - qi
        for dz in (0, 1):
            for db in (0, 1):
                w = (zu if dz else 1 - zu) * (bu if db else 1 - bu)
                r = tab[zi + dz, bi + db]
                y += w * (r[xi] + xu * (r[xi + 1] - r[xi]))
                if comb > 0:
                    y -= comb * w * (r[qi] + qu * (r[qi + 1] - r[qi]))
        h = hiss[k] + u * (hiss[k + 1] - hiss[k])
        if h > 0:
            v = np.random.normal()
            nz += 0.33 * (v - nz)
            nl += 0.03 * (nz - nl)
            y += h * (nz - nl) * (0.45 + 1.3 * np.exp(-ph / 0.10))
        out[i] = a * y
    return out


def _bowed(n, f, b):
    return 1 / n * np.exp(-(f / (620, 2000, 4000)[b]) ** 0.9) * (1 + 0.25 * np.cos(np.pi * n * 0.11))


def _reed(n, f, b):
    return n ** -(0.95, 0.7, 0.5)[b] * np.exp(-f / (900, 1500, 2300)[b]) * (0.55 + 0.45 * np.abs(np.sin(np.pi * n * 0.28)))


def _stopped(n, f, b):
    pipe = {1: 1.0, 2: 0.03, 3: 0.20, 4: 0.012, 5: 0.045, 7: 0.012}
    octave = {2: 0.20, 4: 0.06, 6: 0.03, 8: 0.012}
    return np.array([pipe.get(int(k), 0) + (0.4, 1.0, 1.5)[b] * octave.get(int(k), 0) for k in n])


def _lips(n, f, b):
    return n ** -(1.25, 0.65, 0.45)[b] * np.exp(-f / (1500, 2600, 3600)[b])


# name: (the period's partials, lowest hertz, attack s, release s, dip between joined notes, noise, wander in cents)
VOICES = {"bass": (_bowed, 32, 0.085, 0.13, 0.42, 0.110, 6.0), "tenor": (_bowed, 60, 0.075, 0.12, 0.42, 0.105, 6.0), "treble": (_bowed, 100, 0.065, 0.11, 0.42, 0.095, 5.5),
          "regal": (_reed, 60, 0.018, 0.05, 0.06, 0.012, 0.5), "flue": (_stopped, 60, 0.035, 0.09, 0.05, 0.030, 0.4), "cornett": (_lips, 120, 0.038, 0.09, 0.22, 0.075, 5.0)}


@lru_cache(maxsize=None)
def _tables(name: str) -> np.ndarray:
    make, low = VOICES[name][0], VOICES[name][1]
    tab = np.zeros((6, 3, 4097))
    for z in range(6):
        f0 = low * 2.0 ** z
        n = np.arange(1, max(2, int(9000 / (2 * f0))) + 1)
        for b in range(3):
            spec = np.zeros(2049, complex)
            spec[n] = -0.5j * 4096 * make(n, n * f0, b)
            y = np.fft.irfft(spec, 4096)
            tab[z, b, :4096] = y / np.sqrt((y ** 2).mean())
        tab[z, :, 4096] = tab[z, :, 0]
    return tab


def _even(name: str, m: float) -> float:
    """What a player does to keep a note in line with its neighbours: most of the body's unevenness is taken back."""
    n = np.arange(1, 24)
    a = VOICES[name][0](n, n * hz(m), 1)
    f = np.minimum((n * hz(m)).astype(int), SR // 2)
    return ((a * _shape(name)[f]) ** 2).sum() ** 0.5 / (a ** 2).sum() ** 0.5


def _drift(n: int, rate: float, rng) -> np.ndarray:
    """A slow wander, mostly within ±1, with about ``rate`` turns a second, at control points."""
    k = max(4, int(n / CTRL * rate) + 4)
    x = np.linspace(0, k - 3, n)
    p = rng.uniform(-1, 1, k)
    i, u = x.astype(int), x % 1
    u = u * u * (3 - 2 * u)
    return p[i] * (1 - u) + p[i + 1] * u


def _bow(n: int, rng) -> np.ndarray:
    """Where the bow meets the string, wandering between a ninth and a sixth of its length."""
    return 0.136 + 0.020 * _drift(n, 0.8, rng) + 0.008 * _drift(n, 4.5, rng)


def _line(notes, name: str, sec: float, seed: int = 0, vib: float = 0.0, bright: float = 0.5, swell: float = 0.22, stroke: float = 4.6) -> np.ndarray:
    """One player's line, mono and without the body: ``notes`` are (start, length, midi, force).  Each is a bow stroke (or a key, or a breath): it
    starts, swells a little and eases; ``vib`` cents of vibrato come only late in a long note.
    A viol's note longer than ``stroke`` seconds takes another bow."""
    _, low, up, down, dip, noise, wander = VOICES[name]
    n, rng = int((sec + 3) * CTRL) + 2, np.random.default_rng(seed)
    t = np.arange(n) / CTRL
    midi, amp, br, hs, scoop = np.zeros(n), np.zeros(n), np.full(n, bright), np.zeros(n), np.zeros(n)
    bowed, wind, notes = name in ("bass", "tenor", "treble"), name == "cornett", sorted(notes)
    if bowed:
        cut = [(note, max(1, int(np.ceil(note[1] / stroke)))) for note in notes]
        notes = [(a + d * i / c + (0.06 * (d / c) * np.sin(7.0 * a + 2.3 * i) if i else 0), d / c, m, v) for (a, d, m, v), c in cut for i in range(c)]
        notes = [(a, notes[i + 1][0] - a if i + 1 < len(notes) and abs(notes[i + 1][0] - a - d) < 0.07 * d and notes[i + 1][2] == m else d, m, v) for i, (a, d, m, v) in enumerate(notes)]
    midi[:] = notes[0][2] if notes else 60
    for k, (a, d, m, v) in enumerate(notes):
        gap = notes[k + 1][0] - (a + d) if k + 1 < len(notes) else 9.0
        before = a - (notes[k - 1][0] + notes[k - 1][1]) if k else 9.0
        i0, i1 = np.searchsorted(t, a), np.searchsorted(t, a + d + (0.0 if gap < 0.06 else down))
        u = t[i0:i1] - a
        if not len(u):
            continue
        midi[i0:] = m
        rise = np.sin(np.clip(u / min(up, d / 2.5), 0, 1) * np.pi / 2) ** 2
        rise = rise if before > 0.06 else dip + (1 - dip) * rise
        fall = np.clip((u[-1] + 1e-3 - u) / (down if gap >= 0.06 else min(0.035, d / 4)), 0, 1)
        fall = np.sin(fall * np.pi / 2) ** 2
        fall = fall if gap >= 0.06 else dip + (1 - dip) * fall
        arch = 1.0 if name in ("regal", "flue") else 1 + swell * (np.sin(np.pi * np.clip(u / max(d, 0.01), 0, 1) ** 0.8) - 0.6) * min(1.0, d / 1.2)
        amp[i0:i1] = v / _even(name, m) ** 0.75 * rise * fall * arch
        br[i0:i1] = bright + 0.22 * (v - 0.7) + 0.35 * (arch - 1) - 0.25 * np.exp(-u / 0.05)
        hs[i0:i1] = noise * (1 + 3.2 * np.exp(-u / 0.035))
        if bowed or wind:                                                        # the string is dragged flat before it speaks; a cornett finds its note from below
            scoop[i0:i1] -= rng.uniform(4, 14) * np.exp(-u / 0.045) * (0.5 if before < 0.06 else 1.0)
        if vib and d > 1.1:
            late = np.clip((u - 0.55) / 0.5, 0, 1) * np.clip((d - u) / 0.25, 0, 1)
            midi[i0:i1] += vib / 100 * late * np.sin(2 * np.pi * (4.9 + rng.uniform(-0.3, 0.3)) * u + rng.uniform(0, 0.8))
    glide = np.hanning(9 if name not in ("regal", "flue") else 3)
    midi = np.convolve(np.pad(midi, 8, mode="edge"), glide / glide.sum(), "same")[8:-8]
    midi += scoop / 100 + wander / 100 * (0.6 * _drift(n, 5.0, rng) + 0.7 * _drift(n, 0.7, rng) + 0.35 * _drift(n, 23.0, rng) * (bowed or wind))
    if bowed or wind:                                                            # weight and speed of the arm, or the breath: never quite even
        press = 0.6 * _drift(n, 2.2, rng) + 0.45 * _drift(n, 7.5, rng) + 0.25 * _drift(n, 19.0, rng)
        amp *= 1 + 0.13 * press
        br += 0.16 * press
        hs *= 1 + 0.5 * _drift(n, 4.0, rng)
    return _osc(midi, amp, br, hs, _tables(name), float(low), int((sec + 3) * SR) - 200, seed + 1, _bow(n, rng), 0.62 if bowed else 0.0)


# ----------------------------------------------------------------------------------------------------------------- drums
@lru_cache(maxsize=64)
def _drum(v: float = 1.0, take: int = 0, snare: float = 1.0) -> np.ndarray:
    """A field drum of the time: two feet across and deep, calf skin, gut snares that rattle against the lower skin."""
    t, rng = _t(0.9), np.random.default_rng(300 + take)
    base = 96 * (1 + 0.02 * rng.uniform(-1, 1))
    y = np.zeros(len(t))
    for r, a, q in ((1.0, 1.0, 9), (1.47, 0.7, 12), (1.93, 0.42, 16), (2.09, 0.40, 18), (2.44, 0.28, 22), (2.88, 0.2, 27), (3.4, 0.14, 33)):
        bend = 1 + 0.05 * v * np.exp(-t * 28)
        y += a * rng.uniform(0.75, 1.2) * np.sin(2 * np.pi * np.cumsum(base * r * bend) / SR + rng.uniform(0, 0.5)) * np.exp(-t * q)
    stick = _band(rng.standard_normal(len(t)), 250, 2400) * np.exp(-t * 170) * 0.9
    rattle = _band(rng.standard_normal(len(t)), 900, 4200) * np.exp(-t * 19) * np.clip(t / 0.004, 0, 1)
    rattle *= 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * base * t)) ** 0.5
    return _fade(v * (y + stick + 0.42 * snare * v * rattle), 0.0012, 0.25)


def _drums(strokes, sec: float, snare: float = 1.0) -> np.ndarray:
    """Strokes ``(time, force, place 0..1)``."""
    out = np.zeros((int((sec + 3) * SR), 2))
    for k, (t, v, p) in enumerate(strokes):
        _add(out, _drum(round(float(v), 1), k % 5, snare), max(0.0, t), 1.0, p)
    return out


# ------------------------------------------------------------------------------------------------------------- the tune
# Written for this film: four strains of four bars in D dorian, a leap of a fifth like a hull on the slip and a way down again, over the plain
# chords of the 1620s.  A dance of the time came as a pair, the pavane in two and the same tune again as a galliard in three.
PAVANE = {
    "A": ("D4:2 A4:1.5 G4:.5 F4:1 G4:1 E4:2 F4:1.5 G4:.5 A4:1 C5:1 B4:1 G4:1 A4:2", "Dm:2 Dm/F:2 F:1 C/E:1 Am:2 Dm:2 F:2 G:2 A:2"),
    "a": ("D5:2 C5:1 A4:1 B4:1.5 A4:.5 G4:2 A4:1.5 G4:.5 F4:1 E4:1 D4:1 C#4:1 D4:2", "Bb:2 F:2 G:2 C:2 F:2 Dm:1 C:1 G/B:1 A:1 D5:2"),
    "B": ("A4:3 B4:1 C5:3 D5:1 E5:1.5 D5:.5 C5:1 B4:1 A4:1 G#4:1 A4:2", "F:3 G:1 C:3 G/B:1 C:2 Am:1 G:1 F:1 E:1 A:2"),
    "b": ("A4:1 D5:2 C5:1 B4:1 A4:1 G4:2 F4:1.5 G4:.5 A4:1 E4:1 F4:1 E4:1 D4:2", "Dm:1 Bb:2 F/A:1 G:1 Dm/F:1 C/E:2 Dm:2 F:1 A:1 Dm:1 A:1 D5:2"),
    "M": ("A4:1 D5:2 C#5:1 B4:1 A4:1 G4:2 F#4:1.5 G4:.5 A4:1 E4:1 F#4:1 E4:1 D4:2", "D:1 Bm:2 A:1 G:1 D/F#:1 Em:2 D:2 D/F#:1 A:1 D:1 A:1 D:2"),
    "i": ("R:8", "Dm:2 C/E:2 Dm/F:2 A:2")}
GALLIARD = {
    "A": ("D4:1 D4:1 A4:1 A4:1.5 G4:.5 F4:1 F4:1 G4:1 F4:1 E4:3 F4:1 F4:1 G4:1 A4:1.5 B4:.5 C5:1 B4:1 A4:1 G4:1 A4:3", "Dm:3 Dm/F:3 F:3 Am:3 Dm:2 C/E:1 F:3 G:3 A:3"),
    "a": ("D5:1 D5:1 C5:1 A4:1.5 B4:.5 C5:1 B4:1 A4:1 B4:1 G4:3 A4:1 A4:1 G4:1 F4:1.5 E4:.5 D4:1 E4:1 D4:1 C#4:1 D4:3", "Bb:2 F/A:1 F:3 G:3 C:3 F:2 C/E:1 Dm:3 A:3 D5:3"),
    "B": ("A4:1 A4:1 B4:1 C5:1.5 B4:.5 A4:1 C5:1 D5:1 E5:1 D5:3 E5:1 D5:1 C5:1 B4:1.5 A4:.5 B4:1 A4:1 A4:1 G#4:1 A4:3", "F:2 G:1 Am:3 C:3 G:3 C:3 G:3 F:1 Dm:1 E:1 A:3"),
    "b": ("A4:1 D5:1 D5:1 C5:1.5 B4:.5 A4:1 B4:1 A4:1 G4:1 E4:3 F4:1 G4:1 A4:1 G4:1.5 F4:.5 E4:1 F4:1 E4:1 E4:1 D4:3", "Dm:1 Bb:2 F/A:3 G:3 C:3 F:3 C:3 Dm:1 A:2 D5:3"),
    "i": ("R:12", "Dm:3 C:3 Dm/F:3 A:3")}
CHORDS = {"Dm": (2, 5, 9), "D": (2, 6, 9), "D5": (2, 9), "F": (5, 9, 0), "C": (0, 4, 7), "Am": (9, 0, 4), "A": (9, 1, 4), "G": (7, 11, 2), "Gm": (7, 10, 2), "E": (4, 8, 11), "Em": (4, 7, 11),
          "Bm": (11, 2, 6), "Bb": (10, 2, 5)}
STEP = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def _pc(s: str) -> int:
    return STEP[s[0]] + s.count("#") - s[1:].count("b")


def _form(units: int, major: bool = False) -> str:
    """The strains for a length given in half strains, always closing on D; an odd half is two bars of introduction."""
    p = units // 2
    body = {0: "", 1: "a", 2: "Aa", 3: "Aab"}.get(p) if p < 4 else "AaBb" * (p // 4) + {0: "", 1: "b", 2: "Bb", 3: "aBb"}[p % 4]
    if major and body:
        body = body[:-1] + "M" if p < 5 else body[:-2] + "bM"
    return "i" * (units % 2) + body


@lru_cache(maxsize=64)
def _plan(form: str, dance: str = "pavane") -> dict:
    """The strains as notes and chords in beats, with a tenor and an alto led between tune and bass: every chord keeps its third, no voice moves
    in fifths or octaves with another, and each goes as short a way as it can."""
    book = PAVANE if dance == "pavane" else GALLIARD
    mel, ch, starts, b = [], [], [], 0.0
    for k, s in enumerate(form):
        starts.append(b)
        at = b
        for w in book[s][0].split():
            p, d = w.split(":")
            if p != "R":
                mel.append((at, float(d), _pc(p[:-1]) + 12 * (int(p[-1]) + 1), k))
            at += float(d)
        for w in book[s][1].split():
            c, d = w.split(":")
            c, _, low = c.partition("/")
            ch.append((b, float(d), CHORDS[c], _pc(low) if low else CHORDS[c][0], k))
            b += float(d)
    bass, prev = [], 45
    for i, (_, _, _, pc, _) in enumerate(ch):
        opts = [m for m in range(38, 54) if m % 12 == pc]
        prev = min(opts, key=lambda m: abs(m - prev) + 0.35 * abs(m - 45)) if i < len(ch) - 1 else min(opts)
        bass.append(prev)
    tops = [next((m for a, d, m, _ in mel if a <= c[0] < a + d), 72) for c in ch]
    paths = {None: (0.0, [])}
    for i, (_, _, tones, _, _) in enumerate(ch):
        new = {}
        for ten in range(49, 63):
            if ten % 12 not in tones or ten - bass[i] < 3:
                continue
            for alt in range(max(ten + 2, 55), min(tops[i], 70) + 1):
                if alt % 12 not in tones:
                    continue
                have = [x % 12 for x in (bass[i], ten, alt, tops[i])]
                cost = 7.0 * (len(tones) > 2 and tones[1] not in have) + 2.5 * (len(tones) > 2 and have.count(tones[1]) > 1) + 0.6 * sum(x not in have for x in tones)
                cost += 2.0 * (alt == tops[i]) + 0.15 * abs(ten - 55) + 0.15 * abs(alt - 63) + 0.8 * max(0, alt - ten - 9)
                best = None
                for was, (c0, trail) in paths.items():
                    c = c0 + cost
                    if was is not None:
                        old, now = (bass[i - 1], was[0], was[1], tops[i - 1]), (bass[i], ten, alt, tops[i])
                        c += 0.5 * (abs(ten - was[0]) + abs(alt - was[1]))
                        c += sum(9.0 for x in range(4) for y in range(x) if old[x] != now[x] and (now[x] - now[y]) % 12 in (0, 7) and (now[x] - now[y]) % 12 == (old[x] - old[y]) % 12)
                    if best is None or c < best[0]:
                        best = (c, trail + [(ten, alt)])
                new[(ten, alt)] = best
        paths = new
    inner = min(paths.values(), key=lambda x: x[0])[1]
    return {"mel": mel, "ch": [(a, d, bass[i], *inner[i], k) for i, (a, d, _, _, k) in enumerate(ch)], "beats": b, "starts": starts, "form": form}


def _clock(plan, sec: float, slow: float = 0.55, breath: float = 0.22, first: float = 0.12):
    """Beats to seconds: a small breath before each strain, a broadening at the end, and the last beat falling where the piece must stop."""
    g = np.arange(0, plan["beats"] + 1e-9, 1 / 16)
    pace = 1 + slow * np.clip((g - (plan["beats"] - 5)) / 5, 0, 1) ** 1.5
    for s in plan["starts"][1:]:
        pace += breath * np.exp(-((g - s + 0.4) / 0.5) ** 2)
    at = np.r_[0, np.cumsum(pace[:-1])]
    at = first + at / at[-1] * (sec - first)
    return lambda b: float(np.interp(b, g, at))


def _tied(notes):
    """Repeated notes of an inner part held over."""
    out = []
    for a, d, m, *k in notes:
        if out and out[-1][2] == m and abs(out[-1][0] + out[-1][1] - a) < 1e-6 and out[-1][1] < 4:
            out[-1] = (out[-1][0], out[-1][1] + d, m, *out[-1][3:])
        else:
            out.append((a, d, m, *k))
    return out


def _part(plan, which: str, clock, rng, force: float = 0.7, strains=None, up: int = 0, tail: float = 1.2):
    """A voice of the plan ("mel", "alto", "tenor", "bass") as notes in seconds, with a player's small unevenness in time and weight."""
    notes = plan["mel"] if which == "mel" else _tied([(a, d, {"bass": x[0], "tenor": x[1], "alto": x[2]}[which], x[3]) for a, d, *x in plan["ch"]])
    out = []
    for a, d, m, k in notes:
        if strains is not None and k not in strains:
            continue
        last = a + d >= plan["beats"] - 1e-6
        s, e = clock(a) + rng.uniform(0, 0.014), clock(a + d) + (tail if last else 0)
        arch = np.sin(np.pi * np.clip((a - plan["starts"][k]) / 16, 0, 1))
        out.append((s, e - s - (0.0 if d < 1.5 or last else 0.05), m + up, force * (0.86 + 0.20 * arch + rng.uniform(-0.04, 0.04))))
    return [(s, (out[i + 1][0] - s) if i + 1 < len(out) and 0 < out[i + 1][0] - s - d < 0.05 else d, m, v) for i, (s, d, m, v) in enumerate(out)]


def _divide(mel, rng, share: float = 0.7):
    """Divisions, as a player would put them in the second time round: thirds filled in, long notes turned about their neighbour."""
    scale, out = (0, 2, 4, 5, 7, 9, 11), []
    near = lambda m, s: next(m + s * j for j in range(1, 4) if (m + s * j) % 12 in scale)
    for i, (a, d, m, k) in enumerate(mel):
        nxt = mel[i + 1][2] if i + 1 < len(mel) else m
        if d >= 2 and rng.uniform() < share and i + 1 < len(mel):
            run = [m, near(m, -1), m, near(m, 1 if nxt >= m else -1)]
            out += [(a, d / 2, m, k)] + [(a + d / 2 + j * d / 8, d / 8, x, k) for j, x in enumerate(run)]
        elif d in (1, 1.5) and abs(nxt - m) in (3, 4) and rng.uniform() < share:
            out += [(a, d / 2, m, k), (a + d / 2, d / 2, near(m, 1 if nxt > m else -1), k)]
        elif d == 1 and abs(nxt - m) <= 2 and rng.uniform() < share * 0.6:
            out += [(a, 0.5, m, k), (a + 0.5, 0.25, near(m, 1), k), (a + 0.75, 0.25, m, k)]
        else:
            out.append((a, d, m, k))
    return out


def _lute_part(plan, clock, rng, style: str = "chords", force: float = 0.7, tune: bool = True, strains=None, low: int = 0):
    """The plan under two hands: ``chords`` rolled from the bass up, ``broken`` one string after another, or ``sparse``, bass and tune almost alone.
    A strain heard before comes back with divisions."""
    out, seen, again = [], set(), set()
    for k, s in enumerate(plan["form"]):
        (again if s in seen else seen).add(k if s in seen else s)
    ok = lambda k: strains is None or k in strains
    end = clock(plan["beats"]) + 4.0
    for a, d, bass, ten, alt, k in plan["ch"]:
        if not ok(k):
            continue
        last = a + d >= plan["beats"] - 1e-6
        t0, t1 = clock(a), end if last else clock(a + d)
        weight = force * (1.0 if a % 4 == 0 else 0.88) * (0.9 + 0.18 * np.sin(np.pi * np.clip((a - plan["starts"][k]) / 16, 0, 1)))
        w = lambda x: weight * x * rng.uniform(0.92, 1.06)
        j = lambda: rng.uniform(-0.006, 0.010)
        out.append((t0 + j(), t1 - t0, bass - (12 if low and bass >= 50 else 0), w(0.95)))
        if last and low:
            out.append((t0 + 0.05, t1 - t0, 38 if bass % 12 == 2 else bass, w(0.7)))
        if style == "chords" or last:
            roll = 0.075 if last else 0.026
            out += [(t0 + roll * (1 + i) + j(), t1 - t0 - roll, m, w(0.60)) for i, m in enumerate((ten, alt))]
            if d >= 2 and not last:
                tm = clock(a + d / 2)
                out += [(tm + j(), t1 - tm, ten if rng.uniform() < 0.5 else alt, w(0.42))]
        elif style == "broken":
            seq = [ten, alt, ten, bass + 12 if bass + 12 < alt + 5 else alt]
            for i in range(1, int(d * 2)):
                tm = clock(a + i / 2)
                out.append((tm + j(), min(t1 - tm, 0.9), seq[(i - 1) % 4], w(0.46)))
        elif d >= 2:
            tm = clock(a + d / 2)
            out.append((tm + j(), t1 - tm, alt if int(a) % 4 else ten, w(0.42)))
    if tune:
        mel = []
        for k in range(len(plan["form"])):
            part = [n for n in plan["mel"] if n[3] == k]
            mel += _divide(part, rng) if k in again else part
        for a, d, m, k in mel:
            if ok(k):
                last = a + d >= plan["beats"] - 1e-6
                t0, t1 = clock(a), end if last else clock(a + d)
                out.append((t0 + (0.17 if last else 0.045 if style == "chords" else 0.012) + rng.uniform(-0.005, 0.007), t1 - t0 + (0 if last else 0.05), m,
                            force * (1.18 if a % 2 == 0 else 1.04) * rng.uniform(0.94, 1.05)))
    return sorted(out)


def _loud(y: np.ndarray, db: float) -> np.ndarray:
    """A track set to a level measured only where it sounds."""
    z = y if y.ndim == 2 else np.stack([y, y], 1)
    n = len(z) // 9600 * 9600
    if not n:                                                                               # a player with nothing to play
        return z * 0
    p = (_band(z[:n], 80) ** 2).sum(1).reshape(-1, 9600).mean(1)
    on = p[p > 0.03 * p.max()] if p.max() > 0 else np.ones(1)
    return z * 10 ** (db / 20) / np.sqrt(on.mean() + 1e-20) * 0.1


def _set(sec: float, tracks, wet: float = 0.3, shape=()) -> np.ndarray:
    """Tracks ``(sound, dB, place)`` into one room; the last chord rings past the end of the piece and is let go.  ``shape``: how loud the players
    are as the piece goes on, as (seconds, dB)."""
    n = int((sec + 2.5) * SR)
    out = np.zeros((n, 2))
    for y, db, p in tracks:
        y = _loud(y, db)[:n]
        out[: len(y)] += y * np.array([np.cos(p * np.pi / 2), np.sin(p * np.pi / 2)]) * 1.41
    if shape:
        out *= 10 ** (np.interp(np.arange(n) / SR, [s for s, _ in shape], [d for _, d in shape]) / 20)[:, None]
    return _fade(_band(_hall(out, wet)[:n], 32), 0.004, 2.2)


def _terraces(plan, clock, levels, end: float = 0.0):
    """A loudness for each strain (given round and round), taken up over a second or so, and ``end`` dB at the last."""
    out, n = [], len(plan["starts"])
    for k, s in enumerate(plan["starts"]):
        db = levels[k % len(levels)] if k < n - 1 else end
        e = clock(plan["starts"][k + 1]) if k < n - 1 else clock(plan["beats"])
        mid = (clock(s) + e) / 2
        out += [(clock(s) + (0.5 if k else 0), db - 0.8), (mid, db + 1.2), (e - 0.4, db - 1.0)]
    return out


def _viols(plan, clock, seed, force=0.7, strains=None, voices="STAB", vib=5.0, tail=1.2, bright=0.5):
    """The consort, each to a chair: (sound, dB, place) for treble, two tenors and bass."""
    out = []
    for v, (name, which, db, place) in {"S": ("treble", "mel", 0.0, 0.36), "A": ("tenor", "alto", -4.5, 0.60), "T": ("tenor", "tenor", -4.0, 0.46), "B": ("bass", "bass", -1.0, 0.68)}.items():
        if v in voices:
            notes = _part(plan, which, clock, np.random.default_rng(seed + ord(v)), force, strains, tail=tail)
            out.append((_through(_line(notes, name, clock(plan["beats"]), seed + ord(v), vib if v in "SB" else 0, bright), name), db, place))
    return out


# ------------------------------------------------------------------------------------------------ the pieces of the film
def _units(sec: float, beat: float, per: int = 8, least: int = 2) -> int:
    """How many half strains fit, at the tempo nearest the one wanted."""
    return max(least, int(round(sec / (beat * per))))


def harbour(sec):
    """A fair afternoon: the tune as a pavane, first on the lute, then with the viols round it."""
    plan = _plan(_form(_units(sec, 0.60)))
    clock, rng, n = _clock(plan, sec), np.random.default_rng(1628), len(plan["form"])
    theirs = {k for k in range(n - 1) if k % 6 in (4, 5)}                        # the viols take the tune, and the lute only goes round it
    late = {k for k in range(n) if k >= (1 if n < 4 else 2)} - theirs
    lute = _lute(sorted(_lute_part(plan, clock, rng, "chords", 0.78, strains=set(range(n)) - theirs) + (_lute_part(plan, clock, rng, "broken", 0.60, False, theirs) if theirs else [])), sec)
    lead = [(y, d - 1.5, p) for y, d, p in _viols(plan, clock, 12, 0.70, theirs, "SAT", 6.0)] if theirs else []
    return _set(sec, [(lute, 0.0, 0.42), *lead, *[(y, d - 5.0, p) for y, d, p in _viols(plan, clock, 10, 0.62, late, "SAT")],
                      *[(y, d - 5.0, p) for y, d, p in _viols(plan, clock, 11, 0.62, None, "B")]], 0.24, _terraces(plan, clock, (-1.0, -2.5, 0.0, 0.5, -3.0, -0.5), 0.0))


def yard(sec):
    """Building: the same tune as a galliard, in three, with a light drum and a mallet's knock somewhere behind."""
    plan = _plan(_form(_units(sec, 0.285, 12)), "galliard")
    clock, rng, n = _clock(plan, sec, 0.4, 0.12), np.random.default_rng(1626), len(plan["form"])
    theirs = {k for k in range(n - 1) if k % 6 in (4, 5)}
    lute = _lute(sorted(_lute_part(plan, clock, rng, "chords", 0.85, strains=set(range(n)) - theirs) + (_lute_part(plan, clock, rng, "broken", 0.70, False, theirs) if theirs else [])), sec)
    hands = (((0, 0.62), (2, 0.25), (3, 0.42), (4.5, 0.22), (5, 0.34)), ((0, 0.58), (2, 0.28), (3, 0.40), (5, 0.30)), ((0, 0.62), (1.5, 0.18), (2, 0.28), (3, 0.42), (5, 0.36)),
             ((0, 0.60), (2, 0.30), (3, 0.44), (4, 0.20), (4.5, 0.24), (5, 0.32), (5.5, 0.40)))      # two bars at a time; the fourth leads on to the next strain
    of = lambda b: next(k for k in range(n - 1, -1, -1) if b >= plan["starts"][k])
    beats = [(b + o, v) for b in range(0, int(plan["beats"]) - 6, 6) for o, v in (((0, 0.5), (3, 0.24)) if of(b) in theirs else hands[(b // 6) % 4]) if b >= 12 * (n > 2) or o == 0]
    drum = _drums([(clock(b) + rng.uniform(0, 0.006), v * rng.uniform(0.9, 1.1), 0.60 + 0.06 * (i % 2)) for i, (b, v) in enumerate(beats)] + [(clock(plan["beats"] - 3), 0.6, 0.6)], sec, 0.7)
    knock = np.zeros((int((sec + 3) * SR), 2))
    for b in range(9, int(plan["beats"]) - 9, 6):
        if (b // 6) % 4 in (1, 2):
            _add(knock, _knock(int(b) % 5), clock(b), rng.uniform(0.6, 1.0), 0.86)
    late = {k for k in range(n) if k >= 1} - theirs
    lead = [(y, d - 2.0, p) for y, d, p in _viols(plan, clock, 22, 0.72, theirs, "SAB", 0, 0.6, 0.6)] if theirs else []
    return _set(sec, [(lute, 0.0, 0.40), *lead, (drum, -4.5, 0.5), (_band(knock, None, 1800), -17.0, 0.5), *[(y, d - 6.0, p) for y, d, p in _viols(plan, clock, 20, 0.62, late, "TB", 0, 0.6)],
                      *[(y, d - 8.0, p) for y, d, p in _viols(plan, clock, 21, 0.62, {k for k in late if plan["form"][k] in "Bb"}, "S", 0, 0.6)]], 0.20, _terraces(plan, clock, (-3.0, -1.5, 0.0, -3.0, 0.5), 0.5))


def letters(sec):
    """The king writes: the tune's head in long notes on a bass viol, and a regal that answers with too few notes and one that does not belong."""
    cell = [([(0, 3, 50), (3, 3, 57), (6, 1, 55), (7, 3, 53)], (38, 53, 57)), ([(0, 2, 52), (2, 1, 53), (3, 4, 52)], (46, 53, 58)),
            ([(0, 3, 53), (3, 1, 55), (4, 2, 57), (6, 4, 58)], (43, 55, 58)), ([(0, 1, 57), (1, 2, 55), (3, 2, 53), (5, 5, 52)], (45, 52, 57))]
    k = max(2, int(round(sec / 9.5)))
    span, rng = sec / k, np.random.default_rng(1625)
    beat, viol, keys, deep = span / 11.5, [], [[], [], []], []
    for i in range(k):
        mel, chord = cell[i % 4] if i < k - 1 else ([(0, 2, 53), (2, 2, 52), (4, 7, 50)], (45, 52, 57))
        a = i * span + 0.12
        viol += [(a + b * beat + rng.uniform(0, 0.02), d * beat - 0.02, m, 0.66 + 0.08 * (b == 0)) for b, d, m in mel]
        c = a + (5.0 if i % 2 else 4.0) * beat
        for v, m in enumerate(chord if i < k - 1 else (38, 50, 57)):
            keys[v].append((c + (0 if i < k - 1 else 2 * beat), (4.6 if i % 2 else 5.4) * beat, m, 0.7))
        deep.append((a, span * (0.60 if i % 2 else 0.74), (38, 34, 43, 33)[i % 4] if i < k - 1 else 38, 0.62))
    return _set(sec, [(_through(_line(viol, "bass", sec, 41, 6.0, 0.45), "bass"), 0.0, 0.40), (_through(sum(_line(p, "regal", sec, 50 + v, 0, 0.15) for v, p in enumerate(keys)), "regal"), -9.0, 0.62),
                      (_through(sum(_line(p, "flue", sec, 55 + v, 0, 0.3) for v, p in enumerate(keys)), "flue"), -7.5, 0.60), (_through(_line(deep, "bass", sec, 47, 0, 0.12, 0.5), "bass"), -6.5, 0.55)], 0.42)


def reckoning(sec):
    """Rules of proportion: the lute alone, dividing each half bar by two, by three and by four over the tune in long notes."""
    plan = _plan(_form(_units(sec, 0.70)))
    clock, rng, end = _clock(plan, sec, 0.5, 0.1), np.random.default_rng(1627), sec + 3
    ev, turn = [], {k: (2, 3, 4, 3)[i % 4] for i, k in enumerate(range(len(plan["form"])))}
    for a, d, bass, ten, alt, k in plan["ch"]:
        last = a + d >= plan["beats"] - 1e-6
        t0, t1 = clock(a), end if last else clock(a + d)
        ev.append((t0, t1 - t0, bass, 0.66))
        if last:
            ev += [(t0 + 0.09 * (i + 1), t1 - t0, m, 0.5) for i, m in enumerate((ten, alt, 62))]
            continue
        seq = {2: (ten, alt), 3: (ten, alt, ten + 12 if ten + 12 < alt + 8 else ten), 4: (ten, alt, bass + 12, alt)}[turn[k]]
        m = int(round(d * turn[k]))
        for i in range(1, m):
            t = clock(a + i / turn[k])
            ev.append((t + rng.uniform(-0.004, 0.006), min(t1 - t, 1.1), seq[(i - 1) % len(seq)], 0.40 + 0.10 * (i % turn[k] == 0) + rng.uniform(-0.03, 0.03)))
    mel = [n for n in plan["mel"] if n[1] >= 1 or n[0] % 1 == 0]
    ev += [(clock(a) + 0.010, clock(a + d) - clock(a) + 0.1, m, 0.74 + 0.08 * (a % 4 == 0)) for a, d, m, _ in mel if a + d < plan["beats"] - 1e-6]
    return _set(sec, [(_lute(sorted(ev), sec), 0.0, 0.47)], 0.22, _terraces(plan, clock, (-2.0, 0.0, 1.0, -1.0), -2.5))


def running(sec):
    """Thirty men from one side to the other: a drum and low viols that sway left and right, each crossing shorter than the last."""
    n = max(6, 2 * int(round(sec / 2.5 / 2)))                                    # crossings
    ratio = 0.42 ** (1 / (n - 1))                                                # the last takes 0.42 of the first
    span = ratio ** np.arange(n)
    at = np.r_[0, np.cumsum(span)] * (sec - 0.6) / span.sum() + 0.1
    rng, strokes, left, right, ground = np.random.default_rng(30), [], [], [], []
    head = [(38, 45, 41, 43), (45, 50, 48, 47), (38, 45, 53, 52), (45, 50, 49, 52)]
    for k in range(n):
        a, d, u = at[k], at[k + 1] - at[k], k / (n - 1)
        steps = 8 if d > 1.7 else 6 if d > 1.2 else 4
        for i in range(steps):
            x = (i + 0.5) / steps
            strokes.append((a + d * i / steps + rng.uniform(0, 0.008), (0.85 if i == 0 else 0.30 + 0.22 * (i % 2 == 0)) * (0.62 + 0.38 * u), 0.5 + (0.40 if k % 2 else -0.40) * np.cos(np.pi * (1 - x))))
        line, m = (left, right)[k % 2], head[k % 4]
        for i in range(4):
            line.append((a + d * i / 4, d / 4 * (0.92 if i < 3 else 0.75), m[i] + (0 if u < 0.7 else (0, 0, 1, 0)[i]), 0.62 + 0.2 * u + 0.12 * (i == 0)))
        ground.append((a, d * 0.97, 38 if k % 4 < 2 or u > 0.8 else 41, 0.55 + 0.25 * u))
    strokes += [(sec - 0.45, 0.95, 0.5)]
    ground.append((sec - 0.45, 1.3, 38, 0.8))
    t = _t(sec + 3)[: int((sec + 3) * SR) - 200]
    grow = 10 ** ((-5 + 5 * np.clip(t / sec, 0, 1)) / 20)
    go = lambda y: _through(y[: len(grow)] * grow[: len(y)], "bass")
    return _set(sec, [(_drums(strokes, sec, 0.45), 0.0, 0.5), (go(_line(left, "bass", sec, 61, 0, 0.55)), -2.0, 0.20), (go(_line(right, "bass", sec, 62, 0, 0.55)), -2.0, 0.80),
                      (go(_line(ground, "bass", sec, 63, 0, 0.25)), -4.0, 0.5)], 0.22)


def voyage(sec):
    """She leaves: the tune broad, a cornett and a treble viol on top, and under it a low D that will not move with the chords."""
    plan = _plan(_form(_units(sec, 0.68)))
    clock, rng, n = _clock(plan, sec, 0.6, 0.3), np.random.default_rng(810), len(plan["form"])
    first = 1 if n > 1 else 0
    low = _lute(_lute_part(plan, clock, rng, "chords", 0.66, tune=False, low=1), sec)
    horn = _part(plan, "mel", clock, np.random.default_rng(81), 0.62, {k for k in range(n) if k >= first and (n < 4 or plan["form"][k] in "abB")})
    swell = []
    for i, s in enumerate(plan["starts"]):                                       # the undertow: D under everything, and once a strain the note beside it
        e = plan["starts"][i + 1] if i + 1 < n else plan["beats"]
        a, b, c = clock(s), clock(e - 5), clock(e - 2)
        swell += [(a + 0.02, b - a, 38, 0.55), (b, c - b, 39, 0.72), (c, clock(e) - c - 0.05 + (1.5 if i == n - 1 else 0), 38, 0.6)]
    wash = _drums([(clock(s) + 0.01, 0.5, 0.5) for s in plan["starts"]] + [(clock(b), 0.16 + 0.03 * (b % 8 == 0), 0.44) for b in range(4, int(plan["beats"]) - 1, 4)], sec, 0.15)
    return _set(sec, [(low, -3.0, 0.45), *_viols(plan, clock, 30, 0.72, None, "STAB", 6.0, 1.4, 0.55), (_through(_line(horn, "cornett", sec, 71, 7.0, 0.42, 0.3), "cornett"), -5.0, 0.52),
                      (_through(_line(swell, "bass", sec, 72, 0, 0.10, 0.4), "bass"), -3.0, 0.5), (_band(wash, None, 500), -9.0, 0.5)], 0.34, _terraces(plan, clock, (-4.0, -2.0, -0.5, 1.0, -1.5, 0.5), -1.0))


def heel(sec):
    """She leans, comes back less far each time, and leans further: strings that only slide, and a drone going down under them."""
    m = max(2, int(round(sec / 8.0)))                                            # gusts
    n = int((sec + 3) * CTRL) + 2
    t, u = np.arange(n) / CTRL, np.clip(np.arange(n) / CTRL / sec, 0, 1)
    lean, blow = 0.25 * u + 0.55 * u ** 2, 0 * u
    for k in range(m):
        x = t / sec * m - k
        push = np.where(x < 0.42, (0.5 - 0.5 * np.cos(np.pi * np.clip(x, 0, 1) / 0.42)) ** 1.4, np.exp(-np.clip(x - 0.42, 0, 9) * 3.6))
        blow = np.maximum(blow, np.where(x > 0, push, 0) * (0.5 + 0.5 * (k + 1) / m))
        lean = lean + np.where(x > 0, push, 0) * 0.62 * (0.6 + 0.4 * (k + 1) / m)
    fade = np.clip(t / 1.6, 0, 1) ** 1.2 * np.clip((sec + 2.2 - t) / 2.4, 0, 1)
    tracks = []
    for i, (name, start, slide, db, place) in enumerate((("bass", 45, 2.2, -3.0, 0.62), ("tenor", 57, 3.6, -3.0, 0.42), ("tenor", 62, 2.3, -4.0, 0.58), ("treble", 65, 4.6, -5.5, 0.30), ("treble", 69, 3.0, -7.5, 0.72))):
        rng = np.random.default_rng(90 + i)
        midi = start - slide * lean + 0.03 * _drift(n, 0.7, rng) + 0.015 * _drift(n, 5, rng)
        shake = 1 + 0.16 * np.clip(2 * lean - 0.8, 0, 1) * np.sin(2 * np.pi * np.cumsum(5 + 3 * u) / CTRL + i)
        amp = fade * (0.10 + 0.16 * u + 1.05 * blow ** 1.3) * shake * (1 + 0.15 * _drift(n, 0.5, rng))
        y = _osc(midi, amp, 0.08 + 0.28 * lean + 0.35 * blow, 0.09 * (1 + lean + 1.5 * blow), _tables(name), float(VOICES[name][1]), int((sec + 3) * SR) - 200, 95 + i, _bow(n, rng), 0.55)
        tracks.append((_through(y, name), db, place - 0.10))
    for i, (start, slide) in enumerate(((38, 0.0), (38, 1.9), (26, 1.9))):       # two low strings that begin as one note
        rng = np.random.default_rng(190 + i)
        midi = start - slide * lean ** 1.3 + 0.01 * _drift(n, 0.7, rng)
        amp = fade * (0.22 + 0.16 * u + 0.70 * blow) * (1 + 0.1 * _drift(n, 0.4, rng))
        y = _osc(midi, amp, 0.06 + 0.25 * lean, np.full(n, 0.05), _tables("bass"), 32.0, int((sec + 3) * SR) - 200, 195 + i, _bow(n, rng), 0.45)
        tracks.append((_through(y, "bass"), (-3.0, -3.5, -5.0)[i], (0.6, 0.4, 0.45)[i]))
    return _set(sec, tracks, 0.38)


def inquest(sec):
    """Question and answer: a bass viol asks, each time a little higher; the regal answers with the same three chords, and at the last with a bare fifth."""
    ask = ([(0, 1.5, 50), (1.5, 0.5, 52), (2, 1, 53), (3, 1, 55), (4, 2.6, 57)], [(0, 1.5, 53), (1.5, 0.5, 55), (2, 1, 57), (3, 1, 59), (4, 2.6, 57)],
           [(0, 1, 57), (1, 1, 60), (2, 1.5, 59), (3.5, 0.5, 57), (4, 2.6, 59)], [(0, 1, 62), (1, 1, 60), (2, 1, 57), (3, 1, 56), (4, 2.6, 57)])
    say = [(0, 1.5, (50, 57, 62, 65)), (1.5, 1.5, (48, 55, 60, 64)), (3, 3.2, (45, 57, 61, 64))]
    k = max(2, int(round(sec / 9.6)))
    span, rng = sec / k, np.random.default_rng(1629)
    beat, viol, keys, plucks, floor = span / 14.0, [], [[] for _ in range(4)], [], []
    for i in range(k):
        a, last = i * span + 0.12, i == k - 1
        viol += [(a + b * beat + rng.uniform(0, 0.02), d * beat - 0.015, m, 0.70 + 0.10 * np.sin(np.pi * b / 5)) for b, d, m in ask[i % 4 if not last else 3 if k > 3 else 1]]
        floor.append((a, 6.4 * beat, 38, 0.5))
        for b, d, chord in say if not last else [(0.4, 6.4, (38, 50, 57, 62))]:
            for v, m in enumerate(chord):
                keys[v].append((a + (7.3 + b) * beat + 0.006 * v, d * beat - 0.05, m, 0.7))
        plucks.append((a, 5.0, 38 if i % 2 == 0 else 45, 0.42))
    return _set(sec, [(_through(_line(viol, "bass", sec, 121, 6.0, 0.55), "bass"), 0.0, 0.32), (_through(sum(_line(p, "regal", sec, 130 + v, 0, 0.22) for v, p in enumerate(keys)), "regal"), -5.5, 0.66),
                      (_through(sum(_line(p, "flue", sec, 135 + v, 0, 0.5) for v, p in enumerate(keys)), "flue"), -7.5, 0.64), (_lute(plucks, sec), -9.0, 0.45),
                      (_through(_line(floor, "bass", sec, 128, 0, 0.08, 0.5), "bass"), -9.0, 0.5)], 0.36)


def _glass(m: float, sec: float, seed: int) -> np.ndarray:
    """A rubbed glass a long way down: near-pure, a slow swell, two rims that beat together."""
    t, rng = _t(sec), np.random.default_rng(seed)
    y = sum(a * np.sin(2 * np.pi * hz(m) * r * (1 + c) * t + rng.uniform(0, 6.28)) for r, a, c in ((1, 1, 0), (1, 0.55, 0.0009), (2.0, 0.10, 0.0004), (2.32, 0.05, 0), (4.25, 0.012, 0)))
    return y * np.sin(np.pi * np.clip(t / sec, 0, 1) ** 0.75) ** 2


def deep(sec):
    """Three hundred years under water: the tune at a quarter of its pace, in glass and in viols without an edge."""
    order = [(62, 38, 57), (69, 38, 53), (65, 41, 57), (64, 45, 57), (65, 38, 53), (72, 41, 57), (71, 43, 55), (69, 45, 52), (74, 38, 57), (69, 41, 60), (67, 36, 55), (62, 38, 57)]
    k = max(3, int(round(sec / 6.4)))
    span = sec / k
    seq = [order[i % 12] for i in range(k - 1)] + [order[-1]]
    n = int((sec + 3) * SR)
    glass, floor, mid = np.zeros((n, 2)), [], []
    for i, (hi, lo, inner) in enumerate(seq):
        a, long = max(0.0, i * span - 0.8), min(span * 1.75, sec + 2.2 - max(0.0, i * span - 0.8))
        _add(glass, _glass(hi, long, 200 + i), a, 0.8, 0.30 + 0.4 * ((i * 5) % 7) / 6)
        _add(glass, _glass(inner + 12 * (i % 3 == 2), long, 300 + i), a + 0.35 * span, 0.35, 0.7 - 0.4 * ((i * 3) % 5) / 4)
        floor.append((i * span + 0.05, span * 1.0, lo, 0.7))
        mid.append((i * span + 0.4 * span, span * 0.8, inner, 0.45))
    swell = (0.8 + 0.2 * np.sin(2 * np.pi * _t(sec + 3)[:n] / 11.0 - 1.2))[:, None]
    dim = _band(_noise(sec + 3, 210)[:n], 60, 220) * swell
    return _set(sec, [(_band(glass, None, 1500), 0.0, 0.5), (_band(_through(_line(floor, "bass", sec, 211, 0, 0.02, 0.5, 99), "bass"), None, 420), 0.0, 0.5),
                      (_band(_through(_line(mid, "tenor", sec, 212, 0, 0.0, 0.7, 99), "tenor"), None, 700), -8.0, 0.40), (dim, -12.0, 0.5)], 0.55)


def raised(sec):
    """She comes up: the tune once more, the lute first, then everyone, and the last strain in the major."""
    plan = _plan(_form(_units(sec, 0.66), major=True))
    clock, rng, n = _clock(plan, sec, 0.7, 0.3), np.random.default_rng(1961), len(plan["form"])
    late = {k for k in range(n) if k >= min(1, n - 1)}
    top = {k for k in range(n) if k >= max(n - (2 if n > 3 else 1), 0)}
    keys = [_line(_part(plan, w, clock, np.random.default_rng(170 + i), 0.7, top), "flue", sec, 171 + i, 0, 0.6) for i, w in enumerate(("bass", "tenor", "alto", "mel"))]
    horn = _line(_part(plan, "mel", clock, np.random.default_rng(175), 0.68, {n - 1}), "cornett", sec, 176, 7.0, 0.42, 0.3)
    low = _viols(plan, clock, 180, 0.72, None, "B", 6.0, 1.6)
    return _set(sec, [(_lute(_lute_part(plan, clock, rng, "chords", 0.80, low=1), sec), 0.0, 0.40), *[(y, d - 1.0, p) for y, d, p in _viols(plan, clock, 181, 0.74, late, "STA", 7.0, 1.6, 0.55)],
                      *[(y, d - 1.5, p) for y, d, p in low], (_through(sum(keys), "flue"), -7.0, 0.56), (_through(horn, "cornett"), -7.0, 0.50)], 0.34,
                _terraces(plan, clock, np.linspace(-6.0, -0.5, n), 1.5))


def names(sec):
    """The end card: the lute alone, hardly more than the tune and its bass."""
    plan = _plan(_form(_units(sec, 0.78)))
    clock = _clock(plan, sec, 0.8, 0.5)
    return _set(sec, [(_lute(_lute_part(plan, clock, np.random.default_rng(1), "sparse", 0.42), sec), 0.0, 0.47)], 0.32, _terraces(plan, clock, (0.0, -1.5, 0.5, -1.0), -3.0))


NEW_PIECES = {"harbour": (harbour, -30.5), "yard": (yard, -30.5), "letters": (letters, -31.0), "reckoning": (reckoning, -31.5), "running": (running, -29.5), "voyage": (voyage, -30.0),
              "heel": (heel, -29.5), "inquest": (inquest, -31.0), "deep": (deep, -32.0), "raised": (raised, -29.5), "names": (names, -33.0)}
PIECES.update(NEW_PIECES)


# ------------------------------------------------------------------------------------------------- the noises of the film
def _swells(t, seed, rates, deep=0.5):
    """A slow, never repeating rise and fall round 1."""
    rng = np.random.default_rng(seed)
    y = sum(np.sin(2 * np.pi * f * t + p) for f, p in zip(rates, rng.uniform(0, 6.28, len(rates)))) / len(rates) ** 0.5
    return np.clip(1 + deep * y, 0.05, None)


@njit(cache=True, fastmath=True)
def _drops(at, f0, amp, rise, left, right, n):
    """Bubbles: each a sine that rings, rises and dies (Minnaert's note, damped as air in water is)."""
    out = np.zeros((n, 2))
    for k in range(len(at)):
        i0, ph = int(at[k] * 48000), 0.0
        s = np.pi * f0[k] * (0.014 + 1.1e-5 * f0[k])
        for i in range(int(min(6.0 / s, 0.6) * 48000)):
            if i0 + i >= n:
                break
            u = i / 48000.0
            ph += 2 * np.pi * f0[k] * (1 + rise[k] * (1 - np.exp(-0.7 * s * u))) / 48000.0
            y = amp[k] * np.exp(-s * u) * min(1.0, i / 60.0) * np.sin(ph)
            out[i0 + i, 0] += y * left[k]
            out[i0 + i, 1] += y * right[k]
    return out


def _bubbles(sec, at, lo, hi, seed, rise=0.12):
    """Bubbles at the times given, of every size from ``lo`` to ``hi`` hertz, the small ones quieter."""
    rng, at = np.random.default_rng(seed), np.asarray(at, float)
    f = lo * (hi / lo) ** rng.uniform(0, 1, len(at)) ** 1.3
    p = rng.uniform(0.15, 0.85, len(at)) * np.pi / 2
    return _drops(at, f, (lo / f) ** 0.7 * rng.uniform(0.3, 1, len(at)), rise * rng.uniform(0.3, 1.6, len(at)), np.cos(p), np.sin(p), int(sec * SR))


@lru_cache(maxsize=16)
def _knock(take: int = 0, low: float = 1.0) -> np.ndarray:
    """Wood on wood."""
    rng, t = np.random.default_rng(400 + take), _t(0.32)
    y = sum(a * np.sin(2 * np.pi * f * low * rng.uniform(0.92, 1.08) * t) * np.exp(-t * d) for f, a, d in ((196, 1.0, 26), (418, 0.8, 34), (735, 0.55, 46), (1190, 0.28, 70), (1810, 0.12, 95)))
    y += _band(rng.standard_normal(len(t)), 300, 2500) * np.exp(-t * 220) * 0.8
    return _fade(y, 0.0008, 0.08)


def _ringing(y, f, q):
    """What a single mode at ``f`` hertz adds, at the height of the sound that wakes it."""
    t = np.arange(int(min(0.25, 3 * q / f) * SR)) / SR
    return oaconvolve(y, 2 * np.pi * f / q / SR * np.sin(2 * np.pi * f * t) * np.exp(-np.pi * f / q * t))[: len(y)]


def _creak(sec: float, seed: int, slow: float = 9.0, fast: float = 55.0, body: str = "oak", low: float = 130.0) -> np.ndarray:
    """Timber or rope giving way a hair at a time: it sticks and slips, never evenly, and the plank it is fixed to rings.  Some start fast and
    drag to a stop, some gather speed and break off, some do both."""
    rng = np.random.default_rng(seed)
    size, last = 2 ** rng.uniform(-0.75, 0.45), int(sec * SR)                    # no two planks ring alike: worked out at another size, then brought back
    n = int(last * size) + 2
    u = np.linspace(0, 1, 200)
    way = (lambda x: (1 - x) ** 1.4, lambda x: x ** 1.6, lambda x: np.sin(np.pi * x ** 0.7) ** 1.2)[seed % 3](u)
    rate = np.maximum(slow + (fast - slow) * way * (1 + 0.5 * _drift(200, 2.5 * sec * CTRL / 200, rng)), 0.6 * slow)
    y, a, held = np.zeros(n), 0.01, 1.0
    while a < sec - 0.03:
        x = a / sec
        wait = max(0.25, 1 + 0.24 * rng.standard_normal()) / np.interp(x, u, rate)
        held = 0.6 * held + 0.4 * wait * np.interp(x, u, rate)                   # the longer it stuck, the harder it lets go
        y[min(n - 1, int(a * size * SR))] = held ** 1.5 * rng.uniform(0.35, 1.0) * np.sin(np.pi * np.clip(x, 0.02, 0.98)) ** 0.7
        a += wait
    y = oaconvolve(y, np.exp(-np.arange(400) / 17) - np.exp(-np.arange(400) / 5))[:n]
    y = _through(_band(y, low / size) + rng.uniform(1.0, 2.6) * _ringing(y, rng.uniform(420, 1700), 14), body)
    at = np.arange(last) * size
    y = np.stack([np.interp(at, np.arange(n), y[:, c]) for c in (0, 1)], 1)
    return _fade(y * 0.015 / np.sqrt((y ** 2).mean() + 1e-12), 0.01, min(0.12, sec / 4))


def water(sec: float) -> np.ndarray:
    """Small harbour waves on stone and planks: every couple of seconds one laps along the quay, and water runs back and gulps in the gaps."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(500)
    out = 0.30 * _band(_noise(sec, 501)[:n], 150, 520) * np.stack([_swells(t, 502, (0.11, 0.19, 0.31, 0.47)), _swells(t, 503, (0.09, 0.21, 0.29, 0.43))], 1)
    out += 0.05 * _band(_noise(sec, 504)[:n], 500, 1500) * np.stack([_swells(t, 505, (0.23, 0.37, 0.61), 0.8) ** 2, _swells(t, 506, (0.19, 0.41, 0.57), 0.8) ** 2], 1)
    wash, slap = _band(_noise(8.0, 507), 140, 700), _band(_noise(8.0, 509), 450, 1900, 1)
    a, small, gulps = rng.uniform(0.1, 0.6), [], []
    while a < sec:
        big, place, side = rng.uniform(0.25, 1.0) ** 1.3, rng.uniform(0.1, 0.9), rng.choice((-1, 1))
        for j in range(rng.integers(2, 6)):                                      # it touches here, then a little further along
            d = rng.uniform(0.12, 0.45) * (0.6 + 0.6 * big)
            k, i = int(rng.uniform(0, 6.5) * SR), np.arange(int(d * SR)) / SR
            env = np.clip(i / rng.uniform(0.012, 0.05), 0, 1) ** 1.5 * np.exp(-i / d * 5.0) * (d - i).clip(0, 0.03) / 0.03
            at, p = a + 0.17 * j * rng.uniform(0.6, 1.4), np.clip(place + 0.09 * side * j, 0, 1)
            _add(out, (wash[k: k + len(i)].mean(1) + 0.40 * slap[k: k + len(i)].mean(1)) * env, at, 2.4 * big * 0.82 ** j, p)
            small += list(at + 0.02 + rng.exponential(0.10, rng.poisson(9 * big)))
            if rng.uniform() < 0.45:
                gulps += list(at + 0.10 + np.cumsum(rng.uniform(0.05, 0.14, rng.integers(1, 4))))
        a += rng.gamma(9.0, 0.24)
    run = np.sort(rng.uniform(0, sec, int(sec * 7)))                             # what drips and trickles between
    out += 0.75 * _bubbles(sec, sorted(small), 420, 2300, 508, 0.16) + 0.85 * _bubbles(sec, sorted(gulps), 170, 460, 510, 0.3) + 0.22 * _bubbles(sec, run, 700, 2600, 511)
    return _space(out, "open", 0.22)[:n]


@njit(cache=True, fastmath=True)
def _talk(n, people, seed):
    """A crowd's voices at 16 kHz: every one a buzz with its own pitch through a mouth that keeps changing shape.  No words."""
    np.random.seed(seed)
    out, sr = np.zeros((n, 2)), 16000.0
    shapes = np.array([[700, 1150, 2500], [480, 1750, 2500], [320, 2100, 2800], [500, 900, 2400], [340, 800, 2300], [590, 1450, 2450]], np.float64)
    for p in range(people):
        man = np.random.random() < 0.72
        base, size = (np.random.uniform(95, 150), 1.0) if man else (np.random.uniform(180, 260), 1.15)
        far = np.random.uniform(0.15, 1.0) ** 2.5
        pan = np.random.uniform(0.05, 0.95) * np.pi / 2
        gl, gr = far * np.cos(pan), far * np.sin(pan)
        f, goal = shapes[0] * size, shapes[0] * size
        y1, y2 = np.zeros(3), np.zeros(3)
        b1, b2, g = np.zeros(3), np.zeros(3), np.zeros(3)
        ph, i, amp, want, pitch, lp = np.random.random(), 0, 0.0, 0.0, base, 0.0
        left, words, tilt, full, shut, accent, hold, air = 0, 0, 1.0, 1, 0, 1.0, 1.0, 0.0
        while i < n:
            if left <= 0:                                                        # the next syllable, or a pause to listen
                if words <= 0:
                    words = np.random.randint(4, 16)
                    left, want = int(sr * np.random.uniform(0.5, 4.5)), 0.0
                    tilt, hold = np.random.uniform(1.0, 1.35), np.random.uniform(0.35, 1.0)
                else:
                    words -= 1
                    left, want = int(sr * np.random.uniform(0.11, 0.24)), hold * np.random.uniform(0.35, 1.0)
                    full, shut, accent = left, int(sr * np.random.uniform(0.02, 0.055)), np.random.uniform(0.88, 1.16)
                    goal = shapes[np.random.randint(0, 6)] * size * np.random.uniform(0.92, 1.08)
                    tilt = max(0.85, tilt * np.random.uniform(0.93, 1.03))
            for j in range(3):
                f[j] += 0.12 * (goal[j] - f[j])
                r = np.exp(-np.pi * (70 + 45 * j) / sr)
                b1[j], b2[j] = 2 * r * np.cos(2 * np.pi * f[j] / sr), -r * r
                g[j] = (1 - r) * (1.0, 0.9, 0.55)[j]
            pitch += 0.12 * (base * tilt * accent - pitch)
            block = min(80, n - i, max(left, 1))
            closed = want > 0 and full - left < shut                             # lips or tongue in the way: a breath of noise, no voice
            beat = want * (0.10 if closed else 0.30 + 0.70 * min(1.0, left / 1100.0))
            for q in range(block):
                amp += 0.005 * (beat - amp)
                ph += pitch / sr
                if ph >= 1:
                    ph -= 1
                lp += 0.45 * ((1.0 - ph) ** 2 - 0.333 + 0.10 * np.random.normal() - lp)
                air += 0.006 * ((hold if closed else 0.0) - air)
                s = 0.035 * air * np.random.normal()
                for j in range(3):
                    v = g[j] * lp * amp + b1[j] * y1[j] + b2[j] * y2[j]
                    y2[j], y1[j] = y1[j], v
                    s += v
                out[i + q, 0] += gl * s
                out[i + q, 1] += gr * s
            i += block
            left -= block
    return out


@njit(cache=True, fastmath=True)
def _throat(f0, amp, breath, shape, seed):
    """One throat, sample by sample: pulses at ``f0``, some breath, and three resonances ``shape`` (hertz, one row each)."""
    np.random.seed(seed)
    n, ph, wob, lp = len(f0), 0.0, 1.0, 0.0
    out, y1, y2 = np.zeros(n), np.zeros(3), np.zeros(3)
    for i in range(n):
        ph += f0[i] * wob / 48000.0
        if ph >= 1:
            ph -= 1
            wob = 1 + 0.012 * np.random.normal()
        lp += 0.30 * ((1.0 - ph) ** 2 - 0.333 + breath[i] * np.random.normal() - lp)
        for j in range(3):
            r = np.exp(-np.pi * (80 + 50 * j) / 48000.0)
            v = (1 - r) * (1.0, 0.8, 0.45)[j] * lp * amp[i] + 2 * r * np.cos(2 * np.pi * shape[j, i] / 48000.0) * y1[j] - r * r * y2[j]
            y2[j], y1[j] = y1[j], v
            out[i] += v
    return out


def _laugh(seed: int) -> np.ndarray:
    """Somebody laughing: short open breaths, five or so a second, lower and weaker as they go."""
    rng = np.random.default_rng(seed)
    k, rate, size = rng.integers(4, 10), rng.uniform(4.4, 5.8), rng.uniform(1.0, 1.2)
    t = _t(k / rate + 0.25)
    x = np.clip(t * rate, 0, k - 1e-6)
    i, u = x.astype(int), x % 1
    each = rng.uniform(0.6, 1.0, k + 1) * np.linspace(1, 0.45, k + 1)
    f0 = rng.uniform(170, 330) * (1.18 - 0.40 * x / k) * (1 + 0.10 * np.sin(np.pi * u)) * (1 + rng.uniform(-0.05, 0.05, k + 1))[i]
    amp = each[i] * np.clip(u / 0.12, 0, 1) * np.clip((0.62 - u) / 0.35, 0, 1) * (t * rate < k)
    return _fade(_throat(f0, amp, 0.10 + 0.5 * np.exp(-u / 0.12), np.stack([720 * size + 0 * t, 1250 * size + 0 * t, 2550 * size + 0 * t]), seed), 0.01, 0.08)


def _call(seed: int) -> np.ndarray:
    """A shout across the quay: one long open vowel, or two."""
    rng = np.random.default_rng(seed)
    high = rng.uniform() < 0.4                                                   # a child or a woman
    d, top, size = rng.uniform(0.35, 0.75), rng.uniform(390, 560) if high else rng.uniform(210, 330), 1.18 if high else 1.0
    t = _t(d + 0.1)
    u = np.clip(t / d, 0, 1)
    f0 = top * (0.80 + 0.22 * np.sin(np.pi * u ** 0.6) - 0.16 * u ** 3)
    amp = np.clip(u / 0.10, 0, 1) * np.clip((1 - u) / 0.35, 0, 1) * (1 - 0.75 * np.exp(-((u - 0.45) / 0.06) ** 2) * (rng.uniform() < 0.5))
    a, b = np.array([(520, 850, 2450), (480, 1700, 2500), (720, 1200, 2600)])[rng.permutation(3)[:2]] * size
    return _fade(_throat(f0, amp, np.full(len(t), 0.08), a[:, None] + (b - a)[:, None] * np.clip(2.5 * u - 0.7, 0, 1), seed), 0.01, 0.08)


def _gull(seed: int) -> np.ndarray:
    """A herring gull, a good way off: a long cry, then a run of short ones.  Each jumps up, breaks and falls away, and is rough at its top."""
    rng = np.random.default_rng(seed)
    out, a = np.zeros(int(5.0 * SR)), 0.0
    k, top = rng.integers(3, 9), rng.uniform(720, 900)
    for i in range(k):
        d = rng.uniform(0.42, 0.62) if i == 0 else rng.uniform(0.17, 0.25)
        t = _t(d)
        u = t / d
        f = top * (0.62 + 0.50 * np.clip(u / 0.13, 0, 1) ** 0.6 - 0.42 * np.clip((u - 0.16) / 0.84, 0, 1) ** 1.25) * (1 + rng.uniform(-0.03, 0.03) - 0.012 * i)
        f = f * (1 + 0.012 * _drift(len(t), 60 * CTRL / SR, rng))
        ph = 2 * np.pi * np.cumsum(f) / SR
        rough = 1 + 0.55 * np.sin(ph / 2 + 1.0) * np.exp(-((u - 0.22) / 0.16) ** 2)  # the voice splits for a moment
        y = rough * sum(g * np.sin(h * ph + p) for h, g, p in ((1, 0.45, 0), (2, 1.0, 0.7), (3, 0.75, 1.9), (4, 0.42, 0.4), (5, 0.18, 2.2), (6, 0.08, 1.0)))
        y = (y + 0.18 * _band(rng.standard_normal(len(t)), 1200, 3200)) * np.clip(u / 0.06, 0, 1) * (1 - u) ** 0.8
        n0 = int(a * SR)
        out[n0: n0 + len(t)] += _fade(y, 0.012, 0.03)[: max(0, len(out) - n0)] * (1 - 0.6 * i / k)
        a += d + rng.uniform(0.03, 0.09) + (0.12 if i == 0 else 0)
    return _band(out, 700, 2300, 1)


def crowd(sec: float) -> np.ndarray:
    """A few hundred people out of doors, some way off: talk that swells here and there, laughter, a shout now and then, and gulls over them."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(520)
    out = np.zeros((n, 2))
    for k in range(4):                                                           # four knots of people, each with its own ups and downs
        some = resample_poly(_talk(int(sec * 16000) + 80400, 13, 521 + 31 * k)[80000:], 3, 1, axis=0)[:n]     # they were talking before we came
        some = _band(some + 2.6 * _band(some, 900, None, 1), 240, (1500, 2600, 1900, 1300)[k], 1)
        p = (0.15, 0.42, 0.62, 0.88)[k] * np.pi / 2
        out += some / np.sqrt((some ** 2).mean()) * [np.cos(p) + 0.25, np.sin(p) + 0.25] * (_swells(t, 525 + k, (0.06, 0.13, 0.23, 0.41), 0.55) ** 1.4 * (0.9, 1.0, 0.8, 0.7)[k])[:, None]
    far = _band(_band(_noise(sec, 522)[:n], 240, 700, 1), None, 1300, 1) * np.stack([_swells(t, 523, (0.13, 0.27, 0.9, 2.1), 0.35), _swells(t, 524, (0.11, 0.31, 0.8, 2.6), 0.35)], 1)
    out += 0.42 * far / np.sqrt((far ** 2).mean())
    one = lambda y: _band(y, 200, 2200, 1) / (np.abs(y).max() + 1e-9)
    a = rng.uniform(0.8, 2.5)
    while a < sec - 1.5:
        where, how = rng.uniform(0.1, 0.9), rng.uniform()
        if how < 0.55:                                                           # a laugh is seldom alone
            for j in range(rng.integers(1, 4)):
                _add(out, one(_laugh(700 + int(a * 13) + j)), a + j * rng.uniform(0.1, 0.45), rng.uniform(1.8, 4.2), np.clip(where + rng.uniform(-0.08, 0.08), 0, 1))
        else:
            _add(out, one(_call(800 + int(a * 13))), a, rng.uniform(2.2, 4.4), where)
            if rng.uniform() < 0.4:                                              # and is answered
                _add(out, one(_call(900 + int(a * 13))), a + rng.uniform(0.9, 1.6), rng.uniform(1.5, 3.0), 1 - where)
        a += rng.gamma(2.5, 1.3)
    a = rng.uniform(1.5, 4.0)
    while a < sec - 3:
        _add(out, _gull(530 + int(a * 7)), a, rng.uniform(0.5, 1.3), rng.uniform(0.1, 0.9))
        a += rng.uniform(5, 15)
    return _space(out, "open", 0.55)[:n]


def rig(sec: float) -> np.ndarray:
    """A wooden ship moving a little: long creaks as she rolls, rope, a block knocking, and canvas now and then."""
    n = int(sec * SR)
    rng, out = np.random.default_rng(540), np.zeros((n, 2))
    a, k = rng.uniform(0.2, 1.0), 0
    while a < sec:                                                               # she rolls once in about seven seconds; both ends of a roll creak
        d = rng.uniform(0.6, 2.2)
        _add(out, _creak(d, 541 + k, rng.uniform(6, 12), rng.uniform(26, 60)) * [1.3 - rng.uniform(0.2, 1.1), rng.uniform(0.2, 1.1)], a, 9 * rng.uniform(0.35, 1.0))
        if rng.uniform() < 0.5:
            _add(out, _band(_creak(d * 0.6, 641 + k, 45, rng.uniform(80, 130)), 500, 2600), a + rng.uniform(0.3, 1.5), 7 * rng.uniform(0.3, 0.9), rng.uniform(0.2, 0.8))
        if rng.uniform() < 0.55:
            for j in range(rng.integers(1, 4)):
                _add(out, _band(_knock(int(rng.integers(0, 8)), 1.25), 150, 2400), a + rng.uniform(0.6, 2.4) + 0.23 * j, 0.10 * rng.uniform(0.3, 1.0), rng.uniform(0.15, 0.85))
        if k % 3 == 1:                                                           # a sail fills and flaps
            f = rng.uniform(1.6, 3.0)
            t = _t(f)
            turn = np.cumsum(rng.uniform(3.4, 5.0) + 2.4 * _drift(len(t), 3 * CTRL / SR, rng)) / SR
            beat = np.clip(np.sin(2 * np.pi * turn), 0, 1) ** rng.uniform(2, 6) * rng.uniform(0.15, 1.0, int(turn.max()) + 2)[np.maximum(turn, 0).astype(int)]
            cloth = _band(rng.standard_normal(len(t)), 60, 480) * (0.25 + beat) + 0.26 * _band(rng.standard_normal(len(t)), 500, 1900) * beat ** 2
            _add(out, _fade(cloth, 0.4, 0.9), a + rng.uniform(0.5, 2.0), 0.32 * rng.uniform(0.5, 1.0), rng.uniform(0.3, 0.7))
        a += rng.uniform(2.0, 4.2)
        k += 1
    t = np.arange(n) / SR
    return _space(out, "planks", 0.40)[:n] + 0.045 * _band(_noise(sec, 542)[:n], 80, 420, 1) * _swells(t, 543, (0.14, 0.22, 0.37), 0.32)[:, None]


def rush(sec: float) -> np.ndarray:
    """Water coming in through the ports: a heavy pour that finds its full weight in three seconds, and gulps as the air goes out."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(560)
    grow = (0.35 + 0.65 * np.clip(t / 3.0, 0, 1) ** 1.3)[:, None]
    pour = _band(_noise(sec, 561)[:n], 45, 360) * np.stack([_swells(t, 562, (0.31, 0.77, 1.9, 3.1), 0.5), _swells(t, 563, (0.27, 0.83, 1.7, 3.7), 0.5)], 1)
    spray = _band(_noise(sec, 564)[:n], 420, 1900) * np.stack([_swells(t, 565, (0.7, 2.3, 5.1, 7.9), 0.45), _swells(t, 566, (0.9, 2.9, 4.3, 8.7), 0.45)], 1)
    thud = _band(_noise(sec, 567)[:n], 28, 90) * _swells(t, 568, (0.6, 1.3, 2.2), 0.8)[:, None] ** 2
    at = np.sort(rng.uniform(0, sec, int(sec * 55)))
    gulp = np.sort(rng.uniform(0.5, max(sec, 0.6), int(sec * 5)))
    return (pour + 0.36 * spray + 1.2 * thud) * grow + 0.16 * _bubbles(sec, at, 240, 1300, 569) * grow + 0.55 * _bubbles(sec, gulp, 90, 260, 570, 0.2)


def under(sec: float) -> np.ndarray:
    """Inside the water: a dull hush with no top to it, and air going up, slowly."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(580)
    out = _band(_noise(sec, 581)[:n], 38, 170) * np.stack([_swells(t, 582, (0.05, 0.083, 0.14), 0.35), _swells(t, 583, (0.047, 0.09, 0.13), 0.35)], 1)
    out += 0.05 * _band(_noise(sec, 584)[:n], 170, 520, 1) * _swells(t, 585, (0.07, 0.17, 0.26), 0.6)[:, None]
    at, a = [], rng.uniform(0.8, 2.5)
    while a < sec:
        at += list(a + np.cumsum(rng.uniform(0.04, 0.22, rng.integers(2, 9))))
        a += rng.uniform(2.5, 6.5)
    return out + _band(0.55 * _bubbles(sec, at, 150, 620, 586, 0.18), None, 750)


NEW_NOISES = (("water", water, -39.0), ("crowd", crowd, -39.0), ("rig", rig, -37.0), ("rush", rush, -31.0), ("under", under, -36.0))
NEW_MAKERS = {make for _, make, _ in NEW_NOISES}


# ------------------------------------------------------------------------------------------------- the sounds of the film
def _press(y, much):
    """What the ear and the air do to a very loud sound: its top is rounded off, so that the rest can be heard."""
    top = np.abs(y).max()
    return np.tanh(much * y / top) * top / np.tanh(much)


def _boom(sec, seed, edge, body, weight):
    """The blast itself: a wall of pressure, then hot gas and the low note of the air put back."""
    t, rng = _t(sec), np.random.default_rng(seed)
    y = weight * np.sin(2 * np.pi * np.cumsum(38 + 55 * np.exp(-t * 7)) / SR) * np.exp(-t * 6.0)
    y += _band(rng.standard_normal(len(t)), 40, body) * np.exp(-t * 6.5) * 2.6 + _band(rng.standard_normal(len(t)), 200, edge) * np.exp(-t * 38) * 1.3
    y[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    return y


def gun():
    """A bronze gun fired across the water: the report, and the cliffs and the town giving it back, each time duller and wider, until it only rolls."""
    out = np.zeros((int(6.5 * SR), 2))
    _add(out, _boom(1.8, 600, 2600, 420, 1.1), 0.0, 1.0, 0.47)
    for k, (a, g, p, top, wide) in enumerate(((0.92, 0.55, 0.80, 900, 0.30), (1.50, 0.42, 0.22, 650, 0.55), (2.35, 0.30, 0.62, 450, 0.90), (3.2, 0.16, 0.35, 330, 1.2))):
        rng = np.random.default_rng(601 + k)                                     # a cliff is not a wall: its faces answer one after another
        for side in (0, 1):
            smear = np.zeros(int(wide * SR))
            at = (rng.beta(1.9, 3.2, 160) * (len(smear) - 1)).astype(int)
            np.add.at(smear, at, rng.uniform(-0.5, 1, 160) / 10)
            back = _band(fftconvolve(_boom(1.8, 600, 2600, 420, 0.7), smear), 42, top)
            i = int(a * SR)
            out[i: i + len(back), side] += g * (np.cos, np.sin)[side](p * np.pi / 2) * 1.3 * back[: len(out) - i]
    t = _t(6.5)
    out += 0.045 * _band(_noise(6.5, 605), 40, 240) * (np.clip(t / 0.6, 0, 1) * np.exp(-t * 0.8) * _swells(t, 606, (1.7, 2.9, 4.6), 0.5))[:, None]
    return _fade(_press(_space(out, "open", 0.18)[: int(6.5 * SR)], 2.4), 0, 1.6)


def gust():
    """A squall: it comes over the water, leans on everything, and goes by."""
    t = _t(6.0)
    push = np.exp(-((t - 2.5) / np.where(t < 2.5, 1.05, 1.35)) ** 2)
    top = _band(_noise(6.0, 610), 500, 1500) * (push ** 1.8)[:, None]
    y = _band(_noise(6.0, 611), 70, 480) * push[:, None] + 0.42 * top
    ph = 2 * np.pi * np.cumsum(330 + 260 * push + 25 * _drift(len(t), 2.0 * CTRL / SR, np.random.default_rng(612))) / SR       # it sings a little in the ropes
    y += 0.05 * (np.sin(ph) * push ** 3 * _swells(t, 613, (1.3, 2.1, 3.7), 0.5))[:, None] * [0.8, 1.0]
    p = np.clip(t / 6, 0, 1) * 0.5 + 0.25
    return _fade(y * np.stack([np.cos(p * np.pi / 2), np.sin(p * np.pi / 2)], 1) * 1.4 * _swells(t, 614, (1.1, 2.7, 4.3), 0.16)[:, None], 0.5, 1.2)


def bell():
    """A church bell in D some way off, three strokes: hum, prime, a minor third, fifth, octave, and the few above that carry."""
    t, rng = _t(5.8), np.random.default_rng(620)
    one = np.zeros(len(t))
    for r, a, d in ((0.5, 0.55, 0.55), (1.0, 0.55, 1.0), (1.19, 0.80, 1.15), (1.5, 0.22, 1.9), (2.0, 1.0, 1.6), (2.51, 0.28, 2.8), (3.0, 0.36, 2.9), (4.02, 0.24, 4.2), (5.2, 0.10, 6.5)):
        f = hz(62) * r
        one += a * (np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) + 0.5 * np.sin(2 * np.pi * (f + rng.uniform(0.25, 0.7)) * t + rng.uniform(0, 6.28))) * np.exp(-t * d) * np.clip(t / 0.004, 0, 1)
    one = _fade(one + 0.9 * _band(rng.standard_normal(len(t)), 500, 1500) * np.exp(-t * 60), 0.0008, 3.0)
    out = np.zeros((int(11.0 * SR), 2))
    for a, g in ((0.0, 0.9), (2.35, 1.0), (4.75, 0.82)):
        _add(out, one, a, g, 0.64)
        _add(out, _band(one, None, 700), a + 0.41, 0.16 * g, 0.25)
    return _fade(_room(_band(out, 90, 1900, 1), 0.42), 0.002, 3.0)


def feet():
    """Thirty people running over a wooden deck, from the left side to the right: heels that boom in the planks, soles that slap and scuff."""
    rng, boom, slap = np.random.default_rng(630), np.zeros((int(4.4 * SR), 2)), np.zeros((int(4.4 * SR), 2))
    t = _t(0.11)
    for p in range(30):
        start, speed, rate = 0.05 + 1.35 * rng.beta(1.3, 1.9), rng.uniform(3.6, 4.6), rng.uniform(3.0, 3.9)
        a, weight, near = start, rng.uniform(0.6, 1.1), 0.14 + rng.uniform(0, 1) ** 4             # a few run past close by, the rest are a drumming behind them
        sole = _band(rng.standard_normal((6, len(t))).T, rng.uniform(260, 600), rng.uniform(1300, 2800)).T  # everyone has shoes of their own, or none
        plank = rng.uniform(170, 480)
        k = 0
        while a < 4.0 and (a - start) * speed < 10.5:
            x, f = (a - start) * speed / 10.5, rng.uniform(80, 140)
            force = weight * near * rng.uniform(0.5, 1.15)
            _add(boom, force * (np.sin(2 * np.pi * f * t + 0.4) * np.exp(-t * 90) + 0.8 * np.sin(2 * np.pi * plank * rng.uniform(0.9, 1.1) * t) * np.exp(-t * 70)) * np.clip(t / 0.0015, 0, 1), a, 1.0, 0.08 + 0.84 * x)
            toe = int(rng.uniform(0.035, 0.065) * SR)                            # heel, then the ball of the foot
            hit = sole[k % 6] * np.exp(-t * 130)
            hit[toe:] += 0.6 * sole[(k + 1) % 6][toe:] * np.exp(-(t[toe:] - t[toe]) * rng.uniform(50, 110))
            _add(slap, _fade(hit * np.clip(t / 0.0008, 0, 1), 0, 0.02), a, force, 0.08 + 0.84 * x)
            a += 1 / rate * rng.uniform(0.92, 1.08)
            k += 1
    return _fade(_band(_space(1.3 * _through(boom, "deck") + 0.25 * boom + 1.5 * _through(slap, "oak") + 0.9 * slap, "planks", 0.45), 62)[: int(4.8 * SR)], 0.002, 0.6)


def timber():
    """A great timber taking a load it was not cut for."""
    out = np.zeros((int(4.6 * SR), 2))
    _add(out, _creak(3.6, 641, 4.5, 26, low=60.0), 0.0, 1.0)
    _add(out, _creak(1.7, 648, 30, 105, low=90.0), 1.05, 0.55)
    t = _t(3.4)
    f = 62 + 26 * np.sin(np.pi * t / 3.4) ** 2 + 3 * _drift(len(t), 6 * CTRL / SR, np.random.default_rng(643))
    ph = np.cumsum(f) / SR
    moan = _through((2 * (ph % 1) - 1) * np.sin(np.pi * t / 3.4) ** 1.5, "oak")
    _add(out, _band(moan, 50, 520), 0.5, 0.09)
    for a, g, k in ((1.62, 0.5, 3), (2.71, 0.8, 5), (2.80, 0.4, 6)):
        _add(out, _through(np.pad(_knock(k, 0.55), (0, 9000)), "oak"), a, 0.30 * g, 0.55)
    return _fade(_space(out, "planks", 0.6), 0.02, 0.4)


def loose():
    """What was not tied down: a gun's carriage, casks and shot sliding down the deck and fetching up on the low side."""
    rng, out = np.random.default_rng(650), np.zeros((int(4.8 * SR), 2))
    t = _t(3.4)
    go = np.clip(t / 2.3, 0, 1) ** 1.6 * (t < 2.35) + np.exp(-(t - 2.35).clip(0) * 7) * (t >= 2.35)
    rough = 0.45 + 0.55 * np.abs(np.sin(np.pi * np.cumsum(5 + 24 * go) / SR))
    drag = _through(_band(rng.standard_normal(len(t)), 60, 1300, 1) * go * rough, "deck")
    p = 0.72 - 0.5 * np.clip(t / 2.4, 0, 1)
    _add(out, drag * np.stack([np.cos(p * np.pi / 2), np.sin(p * np.pi / 2)], 1), 0.0, 3.2)
    for a, g, low, place in ((0.35, 0.25, 0.8, 0.7), (0.95, 0.30, 0.7, 0.6), (1.5, 0.35, 0.9, 0.5), (2.02, 0.5, 0.6, 0.35), (2.34, 1.0, 0.40, 0.25),
                             (2.47, 0.8, 0.55, 0.30), (2.72, 0.6, 0.65, 0.2), (3.05, 0.4, 0.8, 0.28), (3.5, 0.25, 0.9, 0.22)):
        _add(out, _through(np.pad(_knock(int(a * 10) % 8, low), (0, 9600)), "deck"), a, 1.6 * g, place)
        _add(out, _pulse(29 + 8 * low, 0.6), a, 0.75 * g, place)
    at = np.cumsum(np.r_[0.5, rng.uniform(0.05, 0.22, 26)])                       # shot rolling after it
    for a in at[at < 4.2]:
        _add(out, _band(_knock(int(a * 100) % 8, 1.5), 300, 2600), a, 0.10 * rng.uniform(0.3, 1), 0.7 - 0.12 * a)
    return _fade(_press(_space(out, "planks", 0.6), 2.2), 0.02, 0.4)


@njit(cache=True, fastmath=True)
def _grit(dense, height, tone, seed):
    """A hard point over rough paper: ``dense`` tiny catches a second, each a click that rings at ``tone`` hertz for well under a thousandth of a second."""
    np.random.seed(seed)
    n, y1, y2 = len(dense), 0.0, 0.0
    out = np.zeros(n)
    for i in range(n):
        x = height[i] * np.random.normal() * (0.4 + np.random.random() ** 6 * 3) if np.random.random() < dense[i] / 48000.0 else 0.0
        r = np.exp(-np.pi * 1500 / 48000.0)
        y = x + 2 * r * np.cos(2 * np.pi * tone[i] / 48000.0) * y1 - r * r * y2
        y2, y1 = y1, y
        out[i] = y - 0.6 * y2
    return out


def quill():
    """A quill writing a line: words of joined strokes, the nib spreading and scratching on the way down and barely touching on the way up."""
    t, rng = _t(3.5), np.random.default_rng(660)
    dense, height, tone, a = np.zeros(len(t)), np.zeros(len(t)), np.full(len(t), 2400.0), 0.05
    word = 0
    while a < 3.1:
        for j in range(rng.integers(5, 12)):
            down, d = j % 2 == 0, rng.uniform(0.05, 0.16) if j % 2 == 0 else rng.uniform(0.04, 0.10)
            i0, i1 = int(a * SR), min(len(t), int((a + d) * SR))
            if a > 3.2 or i1 - i0 < 100:
                break
            u = np.linspace(0, 1, i1 - i0)
            speed = np.sin(np.pi * u ** rng.uniform(0.6, 1.5)) ** 0.8
            dense[i0:i1] = (rng.uniform(2200, 4200) if down else rng.uniform(500, 1300)) * (0.15 + speed)
            height[i0:i1] = (rng.uniform(0.55, 1.0) if down else rng.uniform(0.25, 0.5)) * speed ** 0.6 * (1 + 0.5 * _drift(i1 - i0, 40 * CTRL / SR, rng))
            tone[i0:i1] = (1500 + 1900 * speed) * rng.uniform(0.85, 1.25) * (1.0 if down else 1.25)
            a += d + rng.uniform(0.0, 0.018)
        word += 1
        a += rng.uniform(0.10, 0.22) + (0.30 if word == 3 else 0)                # the hand moves on; once it goes to the ink
    y = _grit(dense, height, tone, 661)
    table = _through(y, "oak").mean(1)                                           # the desk hears it too
    return _fade(_space(_band(y + 0.5 * table, 260, 6500, 1), "study", 0.35)[: int(3.9 * SR)], 0.004, 0.4)


def axe():
    """Three strokes of an axe on oak, and a mallet after them."""
    out = np.zeros((int(3.6 * SR), 2))
    for k, (a, g) in enumerate(((0.0, 0.9), (0.78, 1.0), (1.58, 0.85))):
        t, rng = _t(0.35), np.random.default_rng(670 + k)
        bite = _band(rng.standard_normal(len(t)), 600, 3400) * (np.exp(-t * 150) + 0.10 * np.exp(-t * 22)) + 0.12 * np.sin(2 * np.pi * 2350 * t) * np.exp(-t * 60)
        _add(out, _knock(k, 0.62), a, g, 0.45)
        _add(out, _through(np.pad(bite, (0, 9600)), "oak"), a, 1.5 * g, 0.45)
        _add(out, _fade(bite, 0.0006, 0.05), a, 0.30 * g, 0.45)
    for a, g in ((2.38, 0.8), (2.74, 0.7)):
        _add(out, _knock(5, 0.85), a, 0.7 * g, 0.62)
    return _fade(_press(_space(out, "open", 0.20), 1.8), 0.0008, 0.4)


def bubbles():
    """A last lot of air on its way up."""
    rng = np.random.default_rng(680)
    at = np.sort(np.r_[rng.gamma(2.0, 0.42, 58), rng.uniform(0.6, 3.6, 16)])
    big = _bubbles(4.4, at[::5], 130, 320, 681, 0.25)
    return _fade(_band(_room(_bubbles(4.4, at, 280, 1250, 682, 0.2) + 1.2 * big, 0.2), 90, 1900, 1), 0.01, 0.9)


def hammer():
    """The court's hammer, twice, in a room with a high ceiling."""
    out = np.zeros((int(1.2 * SR), 2))
    for a, g in ((0.0, 1.0), (0.46, 0.8)):
        _add(out, _knock(2, 0.95) + 0.35 * np.pad(_pulse(43, 0.3), (0, len(_knock(2)) - int(0.3 * SR))), a, g, 0.5)
    return _fade(_press(_space(out, "court", 0.36), 1.8), 0.0008, 0.8)


def _salute() -> np.ndarray:
    """The gun with its first crack rounded off: two of them are fired while the narrator speaks."""
    y = gun()
    return np.tanh(3.2 * y / np.abs(y).max())


def thud() -> np.ndarray:
    """The keel coming to rest: the pilot film's clunk without its spike, which stood alone above everything else in this film."""
    y = _two(clunk())
    return np.tanh(2.6 * y / np.abs(y).max())


NEW_HITS = {"gun": (_salute, -30.0), "thud": (thud, -28.0), "gust": (gust, -27.0), "bell": (bell, -31.0), "feet": (feet, -26.0), "timber": (timber, -27.0), "loose": (loose, -24.0), "quill": (quill, -36.0), "axe": (axe, -31.0),
            "bubbles": (bubbles, -33.0), "hammer": (hammer, -30.0)}
HITS.update(NEW_HITS)


# --------------------------------------------------------------------------------------------------- the third film's sounds
MADE_TO_TIME, VERSIONS, LATER_NOISES = set(NEW_PIECES), {}, []       # VERSIONS: under which version a later film's sounds are kept, by name


def _take_in(film, version: str):
    """Add a later film's own tables of pieces, noises and single sounds."""
    PIECES.update(film.PIECES)
    HITS.update(film.HITS)
    MADE_TO_TIME.update(film.PIECES)
    LATER_NOISES.extend(film.NOISES)
    VERSIONS.update({f"music:{n}": version for n in film.PIECES} | {n: version for n, _, _ in film.NOISES} | {f"hit:{n}": version for n in film.HITS})


# --------------------------------------------------------------------------------------------------------------- cues
def cues(timeline, cache: Path) -> list[dict]:
    """The whole film's sound as music-stem cues, from the marks its scenes left."""
    cache = Path(cache) / VERSION
    out: list[dict] = []

    def cue(key: str, make, start: float, version: str = VERSION):
        name = hashlib.sha1((version + key).encode()).hexdigest()[:14]
        path = cache / f"{name}.wav"
        y = None if path.exists() else make()
        if y is not None:
            _write(y, path)
        import soundfile
        out.append({"path": str(path), "start": max(0.0, float(start)), "gain_db": 0.0, "duration": soundfile.info(str(path)).duration,
                    "underscore": True, "label": f"score: {key}"})

    marks = sorted(((s["start"] + m["time"], m["name"]) for s in timeline for m in s.get("marks", [])), key=lambda x: x[0])
    end = max((s["start"] + s["duration"] for s in timeline), default=0.0)

    music = [(t, n.split(":")[1]) for t, n in marks if n.startswith("music:")]
    for (t, n), (u, _) in zip(music, music[1:] + [(end, "")]):
        if n in PIECES and u - t > 1:
            make, level = PIECES[n]
            sec = round(u - t, 1)
            if n in MADE_TO_TIME:
                cue(f"{n} {sec}", lambda: _at(make(sec), level), t, VERSIONS.get(f"music:{n}", VASA))
                continue
            cue(f"{n} {sec}", lambda: _at(_fade(_room(make(sec + 1.5)[: int((sec + 1.5) * SR)], 0.30)[: int((sec + 2.5) * SR)], 1.2, 3.0), level), t)

    for kind, make, level in (("engine", engine, ENGINE_LUFS), ("wind", wind, WIND_LUFS), ("crickets", crickets, FIELD_LUFS), *NEW_NOISES, *LATER_NOISES):
        on = None
        for t, n in marks + [(end, f"{kind}:off")]:
            if n == f"{kind}:on" and on is None:
                on = t
            elif n in (f"{kind}:off", f"{kind}:one") and on is not None:
                sec = round(t - on, 1)
                half = kind == "engine" and any(m == "engine:one" and abs(u - on) < 0.01 for u, m in marks)
                if sec > 0.5:
                    lv = level - (3.0 if half else 0.0)
                    cue(f"{kind} {sec} {half}", lambda: _at(_fade(make(sec), 0.12 if half else 1.0, 0.12 if kind == "engine" else 1.5), lv), on, VERSIONS.get(kind, VASA if make in NEW_MAKERS else VERSION))
                if kind == "engine" and t < end:
                    cue(f"spin {n[-3:]}", lambda: _at(spin_down(), level + 1.0), t - 0.1)
                on = t if n == "engine:one" else None

    for t, n in marks:
        what = "low" if n == "card" else n.split(":")[1] if n.startswith("hit:") else None
        if what in HITS:
            make, level = HITS[what]
            cue(f"hit {what}", lambda: _at(_two(make()), level, 0.6), t, VERSIONS.get(f"hit:{what}", VASA if what in NEW_HITS else VERSION))
    return out


def _two(y):
    return y if y.ndim == 2 else np.stack([y, y], 1)


# ------------------------------------------------------------------------------------------------------------ to look at
def finished(name: str, sec: float) -> np.ndarray:
    """A piece of the second film as the film gets it."""
    make, level = PIECES[name]
    return _at(make(sec), level)


def _picture(y: np.ndarray, w: int = 620, h: int = 220) -> np.ndarray:
    """A spectrogram as grey bytes: 40 Hz to 12 kHz up, on a logarithmic scale, 75 dB from white to black, with the level as a line under it."""
    m, size = y.mean(1), 8192
    at = np.linspace(0, max(1, len(m) - 1), w).astype(int)
    pad = np.pad(m, size // 2)
    spec = np.abs(np.fft.rfft(np.stack([pad[a: a + size] for a in at]) * np.hanning(size), axis=1)) / (size / 4)
    f = np.geomspace(40, 12000, h)[::-1]
    db = 20 * np.log10(np.maximum(spec[:, np.minimum((f / SR * size).astype(int), size // 2)].T, 1e-9)) + 6 * np.log2(f / 1000)[:, None] * 0.5
    img = np.clip((db + 118) / 75, 0, 1)
    rms = np.array([np.sqrt((y[max(0, a - 2400): a + 2400] ** 2).mean() + 1e-12) for a in at])
    line, low = np.clip((20 * np.log10(rms) + 70) / 60, 0, 1), np.zeros((50, w))
    for x in range(w):
        low[50 - int(line[x] * 49) - 1:, x] = 0.75
    return (255 * (1 - np.vstack([img, np.zeros((2, w)), low]))).astype(np.uint8)


def show(folder="renders/score_vasa", sec: float = 20.0, pieces=NEW_PIECES, noises=NEW_NOISES, hits=NEW_HITS) -> Path:
    """Twenty seconds of every piece and noise of a film and each of its sounds as WAV files, and one sheet of their spectrograms."""
    from PIL import Image, ImageDraw, ImageFont
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    clips = [(n, finished(n, sec)) for n in pieces] + [(n, _at(_fade(make(sec), 1.0, 1.5), lv)) for n, make, lv in noises] + [(n, _at(_two(make()), lv, 0.6)) for n, (make, lv) in hits.items()]
    import soundfile
    tiles, font = [], ImageFont.load_default(17)
    for n, y in clips:
        soundfile.write(folder / f"{n}.wav", y, SR, subtype="PCM_24")
        tile = Image.new("L", (640, 312), 255)
        tile.paste(Image.fromarray(_picture(y)), (10, 30))
        ImageDraw.Draw(tile).text((12, 6), f"{n}   {len(y) / SR:.1f} s   {_lufs(y):.1f} LUFS   peak {np.abs(y).max():.2f}", fill=0, font=font)
        tiles.append(tile)
    sheet = Image.new("L", (640 * 4, 312 * -(-len(tiles) // 4)), 255)
    for i, tile in enumerate(tiles):
        sheet.paste(tile, (640 * (i % 4), 312 * (i // 4)))
    sheet.save(folder / "sheet.png")
    return folder / "sheet.png"


if __name__ != "__main__":
    from explainer.lastten import score_lake, score_molasses, score_citicorp, score_tacoma, score_apollo, score_units  # noqa: F401  (they hand their tables to _take_in)
else:
    import importlib
    import sys

    from explainer.lastten import score
    name = next((n for n in ("units", "apollo", "tacoma", "citicorp", "molasses", "lake") if n in sys.argv), None)
    m = name and importlib.import_module(f"explainer.lastten.score_{name}")
    print(score.show(f"renders/score_{name}", 20.0, m.PIECES, m.NOISES, m.HITS) if m else score.show())

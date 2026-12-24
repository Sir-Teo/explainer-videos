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
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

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


def cues(timeline, cache: Path) -> list[dict]:
    """The whole film's sound as music-stem cues, from the marks its scenes left."""
    cache = Path(cache) / VERSION
    out: list[dict] = []

    def cue(key: str, make, start: float):
        name = hashlib.sha1((VERSION + key).encode()).hexdigest()[:14]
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
            cue(f"{n} {sec}", lambda: _at(_fade(_room(make(sec + 1.5)[: int((sec + 1.5) * SR)], 0.30)[: int((sec + 2.5) * SR)], 1.2, 3.0), level), t)

    for kind, make, level in (("engine", engine, ENGINE_LUFS), ("wind", wind, WIND_LUFS), ("crickets", crickets, FIELD_LUFS)):
        on = None
        for t, n in marks + [(end, f"{kind}:off")]:
            if n == f"{kind}:on" and on is None:
                on = t
            elif n in (f"{kind}:off", f"{kind}:one") and on is not None:
                sec = round(t - on, 1)
                half = kind == "engine" and any(m == "engine:one" and abs(u - on) < 0.01 for u, m in marks)
                if sec > 0.5:
                    lv = level - (3.0 if half else 0.0)
                    cue(f"{kind} {sec} {half}", lambda: _at(_fade(make(sec), 0.12 if half else 1.0, 0.12 if kind == "engine" else 1.5), lv), on)
                if kind == "engine" and t < end:
                    cue(f"spin {n[-3:]}", lambda: _at(spin_down(), level + 1.0), t - 0.1)
                on = t if n == "engine:one" else None

    for t, n in marks:
        what = "low" if n == "card" else n.split(":")[1] if n.startswith("hit:") else None
        if what in HITS:
            make, level = HITS[what]
            cue(f"hit {what}", lambda: _at(_two(make()), level, 0.6), t)
    return out


def _two(y):
    return y if y.ndim == 2 else np.stack([y, y], 1)

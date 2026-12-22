"""The light music between a series' set pieces (its theme, stings and close are ``explainer/<series>/score.py``):

* **the opening**: a quiet figure under the first half minute, while the film is still telling its story, gone before the title;
* **a picture's note**: each storyboard picture lands on one soft note, a step above the one before it, so an argument can be
  heard to build;
* **the recap's tune**: the pictures of a recap play a melody, one note each, and the last one lands on the chord.

Music under an explanation makes it harder to learn from (Moreno and Mayer 2000; single sounds that belonged to the picture did
harm in one of their two experiments and none in the other).  So nothing here plays on under teaching: the opening ends, and a
picture's note is under a second long, some 20 dB below the voice, and never comes twice within :data:`APART` seconds.  The
films about suffering (``explainer.alive.GRAVE``) have none of it.

Everything is computed in the series' own instrument and key, and each part has its own turn of the chords, tempo and tune.
``cues(timeline, cache, series, video, scored)`` returns music-stem cues for ``tools/build.py``; ``--no-accents`` leaves them out.
"""

from __future__ import annotations

import importlib
import re
from pathlib import Path

import numpy as np

from .alive import GRAVE
from .stats.score import SR, _env, _place, _write
from .stats.score import _at as _loud

VERSION = "accents_v2"
OPENING_LUFS = -35.0     # 19 dB under the voice
OPENING_MAX = 38.0       # seconds
NOTE_LUFS = -34.0
TUNE_LUFS = -30.0
APART = 2.4              # seconds between picture notes

PENT = {"major": (0, 2, 4, 7, 9), "minor": (0, 3, 5, 7, 10)}
# series: (tonic as MIDI, scale, four chords as semitones above the tonic)
KEYS = {
    "stats": (60, "major", ((0, 4, 7), (-3, 0, 4), (-7, -3, 0), (-5, -1, 2))),
    "cs": (57, "minor", ((0, 3, 7), (-4, 0, 3), (-9, -5, -2), (-2, 2, 5))),
    "economics": (62, "minor", ((0, 3, 7), (-7, -3, 0), (-5, -2, 2), (-2, 2, 5))),
    "psychology": (62, "major", ((0, 4, 7), (-3, 0, 4), (-7, -3, 0), (-5, -1, 2))),
}
FIGURES = ((0, 2, 1, 2, 3, 2, 1, 2), (0, 1, 2, 3, 2, 1, 2, 1), (0, 2, 3, 2, 1, 2, 3, 1), (0, 1, 3, 1, 2, 1, 3, 2))
TUNES = ((0, 2, 4, 5, 4, 2, 3, 4, 6, 5, 7, 6, 4, 3, 2, 4), (4, 3, 2, 3, 4, 5, 7, 5, 4, 2, 3, 5, 4, 3, 2, 1),
         (0, 1, 2, 4, 3, 5, 4, 7, 6, 5, 4, 5, 3, 4, 2, 3), (2, 4, 5, 4, 7, 5, 6, 4, 2, 3, 4, 2, 5, 4, 3, 1))


PEAK = 0.05              # the voice peaks at -1.5 dBTP and the build stops at -1.0: this much fits on top of its loudest syllable,
                         # and so only one accent sounds at a time


def _at(y: np.ndarray, lufs: float) -> np.ndarray:
    y = _loud(y, lufs)
    return y * min(1.0, PEAK / max(float(np.abs(y).max()), 1e-9))


def hz(midi: float) -> float:
    return 440.0 * 2 ** ((midi - 69) / 12)


def step(series: str, n: int) -> float:
    """The frequency ``n`` pentatonic steps above the series' tonic."""
    tonic, scale, _ = KEYS[series]
    octave, k = divmod(n, 5)
    return hz(tonic + 12 * octave + PENT[scale][k])


def struck(series: str, f: float, dur: float, part: int = 1) -> np.ndarray:
    """One note of the series' own instrument."""
    score = importlib.import_module(f"explainer.{series}.score")
    if series == "stats":
        return score.note(f, dur, score.stage(part))
    if series == "economics":
        return score.pluck(f, dur, bright=0.8)
    return score._note(f, dur) if series == "psychology" else score._pluck(f, dur)


def _pad(fs, dur: float) -> np.ndarray:
    t = np.arange(int(dur * SR)) / SR
    y = sum(np.sin(2 * np.pi * f * 2 ** (c / 1200) * t + i) for i, f in enumerate(fs) for c in (-4, 4))
    return y * _env(len(t), 0.35 * dur, 0.45 * dur)


def opening(series: str, part: int, seconds: float) -> np.ndarray:
    """A figure over four slow chords: chords alone first, then the notes come in, then a last chord left to ring."""
    tonic, _, chords = KEYS[series]
    beat = 60.0 / (84 + 3 * (part * 7 % 9))
    bar, turn = 4 * beat, part % 4
    out = np.zeros((int(seconds * SR), 2))
    bars = max(1, int((seconds - 2.0) // bar))
    for b in range(bars):
        ch = [tonic + s for s in chords[(b + (turn if b else 0)) % 4]] if b < bars - 1 else [tonic + s for s in chords[0]]
        at, last = b * bar, b == bars - 1
        _place(out, _pad([hz(m - 12) for m in ch], bar * 1.5), at, gain=0.09)
        _place(out, struck(series, hz(ch[0] - 12), 2.4, part), at, pan=-0.1, gain=0.35)
        if b == 0 or last:
            continue
        notes = [*ch, ch[0] + 12]
        for k, i in enumerate(FIGURES[(part + b // 4) % 4]):
            loud = (0.42 if k % 4 == 0 else 0.28) * min(1.0, 0.5 + 0.25 * b)
            _place(out, struck(series, hz(notes[i]), 1.2, part), at + k * beat / 2, pan=0.35 * (-1) ** k, gain=loud)
    n = len(out)
    fade = np.minimum(1, (n - np.arange(n)) / (2.0 * SR))[:, None]
    y = out * fade
    y = np.tanh(1.6 * y / np.abs(y).max())      # round off the strokes, so that quiet is not the same as inaudible
    return _at(y, OPENING_LUFS)


def picture_note(series: str, n: int, part: int = 1) -> np.ndarray:
    out = np.zeros((int(0.9 * SR), 2))
    _place(out, struck(series, step(series, 2 + n % 8), 0.9, part), 0.0)
    return _at(out, NOTE_LUFS)


def tune_note(series: str, k: int, of: int, part: int = 1) -> np.ndarray:
    """Note ``k`` of the recap's tune; the last is home, with the chord."""
    out = np.zeros((int((3.4 if k == of - 1 else 1.7) * SR), 2))
    if k == of - 1:
        for j, s in enumerate((0, 2, 3, 5)):
            _place(out, struck(series, step(series, s), 3.2, part), 0.09 * j, pan=-0.3 + 0.2 * j, gain=0.8)
    else:
        n = TUNES[part % 4][k % 16]
        _place(out, struck(series, step(series, n), 1.6, part), 0.0, pan=0.1)
        _place(out, struck(series, step(series, n) / 2, 1.6, part), 0.0, pan=-0.1, gain=0.35)
    return _at(out, TUNE_LUFS)


def cues(timeline, cache: Path, series: str, video: str, scored=()) -> list[dict]:
    """``timeline`` as ``explainer/<series>/score.py`` takes it; ``scored`` are that score's cues, which these keep clear of."""
    if series not in KEYS or video in GRAVE or not timeline:
        return []
    cache, part, out = Path(cache) / VERSION, int(re.search(r"\d+", video).group()), []

    def cue(name, y, start):
        p = _write(y, cache / f"{series}_{name}.wav")
        out.append({"path": str(p), "start": float(start), "gain_db": 0.0, "duration": len(y) / SR, "underscore": True,
                    "label": f"accent: {name}"})

    loud = [(c["start"], c["start"] + c["duration"]) for c in scored if "bed" not in c.get("label", "")]
    first = timeline[0]
    busy = []                   # when the accents themselves are sounding
    a = max([0.0, *[e - 1.2 for s, e in loud if s < 3.0]])
    title = [m["time"] for m in first.get("marks", []) if m["name"] == "title"]
    b = min(a + OPENING_MAX, (title[0] if title else first["duration"]) - 0.6, *[s - 0.4 for s, _ in loud if s > a + 1.3])
    if b - a >= 9.0:
        secs = round(b - a, 1)
        cue(f"opening_{part}_{secs:.1f}", opening(series, part, secs), first["start"] + a)
        busy.append((first["start"] + a, first["start"] + b))

    last = -1e9
    voice = f"v{part}" if series == "stats" else "v"        # a stage of Statistics has its own instrument
    tiles = [s["start"] + float(m["time"]) for s in timeline for m in s.get("marks", []) if str(m["name"]).startswith("tile:")]
    for s in timeline:
        for m in s.get("marks", []):
            got = re.fullmatch(r"(panel|tile):(\d+)/(\d+)", str(m["name"]))
            if not got:
                continue
            kind, k, of, at = got[1], int(got[2]), int(got[3]), s["start"] + float(m["time"])
            if any(x - 0.2 < at < y - 0.8 for x, y in loud) or any(x - 1.0 < at < y for x, y in busy):
                continue
            if kind == "tile":
                y = tune_note(series, k, of, part)
                nxt = min([t for t in tiles if t > at + 0.05], default=1e9)
                if nxt - at < len(y) / SR:              # damped as the next one is struck
                    n = int(max(nxt - at, 0.3) * SR)
                    y = y[:n] * np.minimum(1, (n - np.arange(n)) / (0.12 * SR))[:, None]
                cue(f"tune_{voice}_{part % 4}_{k}_{of}_{len(y) * 100 // SR}", y, at)
            elif at - last >= APART:
                cue(f"note_{voice}_{k % 8}", picture_note(series, k, part), at)
            else:
                continue
            last = at
    return out

"""The score of *Industry, Built*: a little computed music under the films, so a fifty-minute lecture has a shape you
can hear.

Nothing is recorded and nothing is third-party: every note is synthesized here, deterministically, from sines, and
mixed into the master by ``tools/build.py`` through the music-stem path (the narration is mastered to -16 LUFS; these
clips sit 8 to 18 LU below it).  The synthesis helpers, the loudness meter and the gap finder are *Psychology,
Built*'s (``explainer/psychology/score.py``); the music is this series' own.

The series is about how things are made and how money moves through the making, so its sound is a line: a soft,
steady pulse, like a well-run plant heard through a wall, under a figure that climbs in A mixolydian (a major scale
with a flattened seventh, the sound of work songs):

* **the theme** under the opening of the hook: the pulse starts, and the figure climbs over it, a step at a time,
  like a product moving down a line;
* **a sting** at each chapter card: the pulse twice and three notes of the figure, a different three for each
  chapter;
* **Called it?**: the sting for the chapter that scores the series' forecasts ends on an open fifth, neither
  triumph nor regret, since the answer may not be known yet;
* **the bed** in dead air (a pause the camera fills with a slow push-in): a quiet open chord over a slower pulse,
  fading in and out before the voice returns;
* **the close** under the end of the outro: the figure coming back down, and the pulse slowing to a stop.

``cues(timeline, cache)`` returns cue dicts (``path``, ``start``, ``gain_db``, ``duration``, ``underscore``) that
``tools/build.py`` mixes into the music stem; ``python tools/build.py industryN --no-score`` leaves the score out.
"""

from __future__ import annotations

import re
from pathlib import Path

import numpy as np

from explainer.psychology.score import _at, _env, _lufs, _place, _stereo, _write, gaps  # noqa: F401

SR = 48_000
GAP_MIN = 2.6          # seconds of silence before the bed comes in
BED_EDGE = 0.35        # the bed starts this long after the voice stops, and ends this long before it returns
THEME_LUFS = -24.0     # the theme and the close, under the hook's and the outro's narration
STING_LUFS = -26.0     # the chapter stings, under "Chapter six. The merit order."
BED_LUFS = -34.0       # the bed, alone in the room: present, never in the way

# A mixolydian from A2: A B C# D E F# G, three octaves
_STEPS = [0, 2, 4, 5, 7, 9, 10]
_SCALE = [110.0 * 2 ** ((12 * o + s) / 12) for o in range(3) for s in _STEPS]
MOTIF = [7, 9, 11, 13, 14, 16, 17]   # A3 C#4 E4 G4 A4 C#5 D5: up the line, with the flattened seventh on the way
CHORD = [0, 4, 7]                    # A2 E3 A3: an open fifth, the floor everything stands on
BED_CHORD = [0, 4, 8, 10]            # A2 E3 B3 D4: open, unresolved, for waiting
PULSE_HZ = 2.0                       # the line's pace under the theme and the stings; the bed's is half of it


def _note(hz: float, dur: float, decay: float = 1.4) -> np.ndarray:
    """A soft mallet tone (a marimba seen from a distance): a fundamental and a fourth harmonic that dies fast."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.sin(2 * np.pi * hz * t) * np.exp(-t / decay)
    y += 0.22 * np.sin(2 * np.pi * hz * 4 * t) * np.exp(-t * 6 / decay)
    y += 0.08 * np.sin(2 * np.pi * hz * 3 * t) * np.exp(-t * 3 / decay)
    return y * _env(n, 0.004, 0.2)


def _tick(hz: float = 110.0) -> np.ndarray:
    """One beat of the pulse: a short, low, muted thump with a breath of noise, like a press heard through a wall."""
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * hz * t * (1 + 0.6 * np.exp(-t * 40))) * np.exp(-t * 22)
    rng = np.random.default_rng(7)
    air = rng.standard_normal(n) * np.exp(-t * 80) * 0.05
    return (body + air) * _env(n, 0.002, 0.05)


def _pulse(dur: float, rate: float, start: float = 0.0, fade_out: float = 0.0, slow_to: float | None = None) -> np.ndarray:
    """The pulse for ``dur`` seconds at ``rate`` beats a second (slowing to ``slow_to`` if given), mono."""
    out = np.zeros(int(dur * SR))
    t, k = start, 0
    tick = _tick()
    while t < dur - 0.25:
        frac = t / max(dur, 1e-6)
        r = rate if slow_to is None else rate + (slow_to - rate) * frac
        gain = 1.0 if not fade_out or t < dur - fade_out else max(0.0, (dur - t) / fade_out)
        accent = 1.0 if k % 4 == 0 else 0.7
        a = int(t * SR)
        b = min(a + len(tick), len(out))
        out[a:b] += gain * accent * tick[: b - a]
        t += 1 / r
        k += 1
    return out


def _pad(hzs, dur: float, attack: float = 0.9, release: float = 1.2, breathe: float = 0.0) -> np.ndarray:
    """A sustained chord: each note two slightly detuned sines, with a slow swell (``breathe`` Hz) if asked."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for i, hz in enumerate(hzs):
        for cents in (-3.0, 3.0):
            f = hz * 2 ** (cents / 1200)
            y += np.sin(2 * np.pi * f * t + 0.9 * i) / (1 + 0.5 * i)
    if breathe:
        y *= 0.75 + 0.25 * np.sin(2 * np.pi * breathe * t - np.pi / 2)
    return y * _env(n, attack, release)


def theme() -> np.ndarray:
    """The opening: the pulse, then the figure climbing over the open fifth, about eight seconds."""
    dur = 8.0
    out = np.zeros((int(dur * SR), 2))
    _place(out, 0.5 * _pad([_SCALE[i] for i in CHORD], dur, attack=1.4, release=2.2), 0.0)
    _place(out, 0.55 * _pulse(dur, PULSE_HZ, fade_out=2.5), 0.0, pan=0.0)
    for k, i in enumerate(MOTIF):
        _place(out, _note(_SCALE[i], 2.4 if k < len(MOTIF) - 1 else 3.8), 1.0 + 0.5 * k, pan=-0.4 + 0.13 * k)
    return _at(out, THEME_LUFS)


def close() -> np.ndarray:
    """The ending: the figure coming back down while the pulse slows to a stop, about nine seconds."""
    dur = 9.0
    out = np.zeros((int(dur * SR), 2))
    _place(out, 0.5 * _pad([_SCALE[i] for i in CHORD], dur, attack=1.0, release=3.2), 0.0)
    _place(out, 0.5 * _pulse(dur - 1.5, PULSE_HZ, slow_to=0.6, fade_out=3.0), 0.0)
    for k, i in enumerate(reversed(MOTIF)):
        _place(out, _note(_SCALE[i], 3.0 if k < len(MOTIF) - 1 else 4.8, decay=1.9), 0.3 + 0.55 * k,
               pan=0.4 - 0.13 * k)
    return _at(out, THEME_LUFS)


def sting(chapter: int, called: bool = False) -> np.ndarray:
    """A chapter card: two beats of the pulse and three notes of the figure, a different three for each chapter.
    ``called``: Called it?, whose last note is the open fifth's top, not the figure's."""
    start = [0, 2, 1, 3, 4][chapter % 5]
    notes = MOTIF[start:start + 3]
    if called:
        notes = [7, 11, 15]                      # A3 E4 B4: stacked fifths, open, undecided
    dur = 3.4
    out = np.zeros((int(dur * SR), 2))
    _place(out, 0.4 * _pad([_SCALE[i] for i in CHORD], dur, attack=0.5, release=1.6), 0.0)
    _place(out, 0.5 * _pulse(1.2, PULSE_HZ), 0.0)
    for k, i in enumerate(notes):
        _place(out, _note(_SCALE[i], 2.4), 0.2 + 0.25 * k, pan=-0.2 + 0.2 * k)
    return _at(out, STING_LUFS)


def bed(seconds: float) -> np.ndarray:
    """Dead air: the open chord breathing over a slow pulse, fading in and out within ``seconds``."""
    fade = min(1.0, seconds / 3)
    y = _pad([_SCALE[i] for i in BED_CHORD], seconds, attack=fade, release=fade, breathe=0.2)
    p = _pulse(seconds, PULSE_HZ / 2, start=min(0.6, seconds / 4), fade_out=min(1.5, seconds / 3))
    y = y + 0.35 * p * _env(len(p), fade, fade)
    return _at(_stereo(y), BED_LUFS)


def cues(timeline, cache: Path) -> list[dict]:
    """The score for one film.  ``timeline``: the scenes in order, each ``{"cls", "chapter", "start", "duration",
    "lines"}`` (``start`` in film time; the lines' times within the scene).  Returns the music-stem cues."""
    cache = Path(cache) / "industry_score_v1"
    out = []

    def cue(name, y, start):
        p = _write(y, cache / f"{name}.wav")
        out.append({"path": str(p), "start": float(start), "gain_db": 0.0, "duration": len(y) / SR,
                    "underscore": True, "label": f"score: {name}"})

    if not timeline:
        return out
    cue("theme", theme(), timeline[0]["start"])
    for k, s in enumerate(timeline):
        title = s.get("chapter") or ""
        m = re.match(r"\s*(\d+)\.", title)
        head = 0.0
        if k == 0:
            head = 8.0
        elif m:
            called = "called it" in title.lower()
            n = int(m.group(1))
            name = "sting_called" if called else f"sting{n % 5}"
            cue(name, sting(n, called=called), s["start"] + 0.05)
            head = 3.4
        tail = 9.0 if k == len(timeline) - 1 else 0.0
        for a, b in gaps(s.get("lines", []), s["duration"], skip_head=head, skip_tail=tail):
            secs = round(b - a - 2 * BED_EDGE, 1)
            cue(f"bed{secs:.1f}", bed(secs), s["start"] + a + BED_EDGE)
    last = timeline[-1]
    cue("close", close(), max(last["start"], last["start"] + last["duration"] - 9.0))
    return out

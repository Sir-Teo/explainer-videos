"""The sound of the eighth film, *Mars Climate Orbiter* (1999): wooden mallets, a piano, a clarinet, strings, rubbed glass and a plucked bass; the tone of a far
transmitter, small thrusters, and the noises that ``score_apollo`` made (a room of fans, a rocket, the fire of the air).  Everything is computed here.

One figure runs through the film, on two instruments.  Each keeps its own measure, and one of them is a very little longer than the other: they set out together,
and drift apart, and nobody stops to listen.  When the mistake is found, they are given the same measure, and it turns out to have been one tune all along.

* ``music:arrive`` ``weather`` ``onewing`` ``filebox`` ``buried`` ``apart`` ``sidelong`` ``trouble`` ``ladder`` ``lastnight`` ``waiting`` ``thinair`` ``together`` ``chances`` ``report`` ``sundown``.
* ``carrier:on`` … ``carrier:off``: the spacecraft's own signal, a thin note in a great deal of hiss.
* ``hit:puff`` ``arrived`` ``gone`` ``wrong``.
"""

from __future__ import annotations

import sys

import numpy as np

from explainer.lastten import score as S
from explainer.lastten.score import SR, _band, _fade, _glass, _noise, _press, _ringing, _set, _space, _swells, _t, hz
from explainer.lastten.score_apollo import _glow
from explainer.lastten.score_lake import _bars, _low
from explainer.lastten.score_tacoma import _bowed, _clarinet, _grand, _or

UNITS = "units_v1"

# G minor and B flat major share their notes: the same figure is anxious over the one and at ease over the other.
FIGURE = (62, 67, 70, 69, 74, 70, 67, 69)
ROOTS, CHORDS = (43, 39, 34, 41), ((58, 62, 67), (58, 63, 67), (58, 62, 65), (57, 60, 65))                    # Gm, Eb, Bb, F
LROOTS, LCHORDS = (34, 39, 43, 41), ((58, 62, 65), (58, 63, 67), (58, 62, 67), (57, 60, 65))                  # Bb, Eb, Gm, F
AIR = (((0, 3, 74), (3, 1, 72), (4, 4, 70)), ((0, 3, 75), (3, 1, 74), (4, 4, 67)), ((0, 2, 70), (2, 2, 74), (4, 4, 77)), ((0, 3, 76), (3, 1, 74), (4, 4, 72)))
LAG = 0.0225                                          # how much longer the second measure is


def _mallet(notes, sec: float, seed: int = 0, dry: float = 1.0) -> np.ndarray:
    """A marimba: a bar of rosewood tuned so that its second note is two octaves up, over a pipe."""
    n, rng = int((sec + 2.5) * SR), np.random.default_rng(seed)
    out = np.zeros(n)
    for a, d, m, v in notes:
        t, f = _t(1.5), hz(m)
        fall = (3.2 + (f / 260) ** 0.9) * dry
        y = np.sin(2 * np.pi * f * t) * np.exp(-t * fall) + .20 * v * np.sin(2 * np.pi * 3.98 * f * t + 1) * np.exp(-t * fall * 3.4) + .06 * v * np.sin(2 * np.pi * 9.4 * f * t) * np.exp(-t * fall * 8)
        y += 0.05 * v * _band(rng.standard_normal(len(t)), 300, 2400) * np.exp(-t * 140)
        i = int(max(0.0, a + rng.uniform(-0.004, 0.004)) * SR)
        y = v * _fade(y, .0015, .3)[: max(0, n - i)]
        out[i: i + len(y)] += y
    return out


def _round(first: float, last: float, e: float, up: int = 0, v: float = .45, soft: float = .7, notes=FIGURE, late: float = 0.0):
    """The figure over and over from ``first`` to ``last``, ``e`` seconds to a note."""
    out, k, a = [], 0, first + late
    while a < last - .3 * e:
        out.append((a, e, notes[k % len(notes)] + up, v if k % len(notes) in (0, 4) else soft * v))
        a, k = a + e, k + 1
    return out


def _under(k, span, roots, chords, v=.75):
    """Bass and one held inner line for ``k`` bars."""
    bass = [(i * span, .6 * span, roots[i % 4], v) for i in range(k)] + [(i * span + .625 * span, .3 * span, roots[i % 4] + 12, .5 * v) for i in range(k - 1)]
    hold = [(i * span, span, chords[i % 4][i % 2], .42) for i in range(k)]
    return bass, hold


def _say(i, a, e, v=.5, up=0):
    return [(a + s * e, d * e, m + up, v) for s, d, m in AIR[i % 4]]


END = [(0, 4, m, .42) for m in (43, 55, 62, 67)]
LIGHT = [(0, 4, m, .42) for m in (34, 46, 58, 62, 65)]


def _close(k, span, notes):
    return [((k - 1) * span, d, m, v) for _, d, m, v in notes]


def arrive(sec):
    """The engine is lit: a pulse under it, everything held a little too tight."""
    k, span = _bars(sec, 3.0, 2)
    e = span / 8
    bass, hold = _under(k, span, ROOTS, CHORDS, .85)
    m = _round(0, (k - 1) * span, e)
    st = [(i * span, span, (67, 67, 70, 69)[i % 4], .3 + .45 * i / k) for i in range(k)]
    return _set(sec, [(_mallet(m, sec, 4001), -2, .4), (_low(bass, sec, 4002), 0, .5), (_bowed(hold, "bass", sec, 4003, 2, .2), -7, .42), (_bowed(st, "tenor", sec, 4004, 3, .2), -7, .6), (_grand(_close(k, span, END), sec, 4005), -5, .5)], .36)


def weather(sec):
    """What it was for: the figure at ease, and the air over it, on the clarinet."""
    k, span = _bars(sec, 3.6, 2)
    e = span / 8
    bass, hold = _under(k, span, LROOTS, LCHORDS)
    m = _round(0, (k - 1) * span, e, 0, .38)
    cl = [n for i in range(1, k - 1) for n in _say(i - 1, i * span, e)]
    return _set(sec, [(_mallet(m, sec, 4011), -4, .36), (_low(bass, sec, 4012), -1, .5), (_bowed(hold, "tenor", sec, 4013, 3, .25), -10, .42), _or(cl, lambda x: _clarinet(x, sec, 4014), -4, .62), (_grand(_close(k, span, LIGHT), sec, 4015), -4, .5)], .38)


def onewing(sec):
    """Seven quavers to the bar: there is always one missing on the same side."""
    k, span = _bars(sec, 2.9, 2)
    e = span / 7
    fig = (62, 67, 70, 69, 74, 70, 67)
    m = _round(0, (k - 1) * span, e, 0, .42, .65, fig)
    bass = [(i * span, 2 * e, LROOTS[(i // 2) % 4], .8) for i in range(k)] + [(i * span + 4 * e, 1.5 * e, LROOTS[(i // 2) % 4] + 7, .5) for i in range(k - 1)]
    pn = [(i * span + s * e, e, q, .3) for i in range(k - 1) for s, q in ((2, LCHORDS[(i // 2) % 4][1]), (3, LCHORDS[(i // 2) % 4][2]), (6, LCHORDS[(i // 2) % 4][0]))]
    cl = [(i * span + s * e, d * e, q, .42) for i in range(2, k - 1) if i % 4 < 2 for s, d, q in (((0, 4, 77), (4, 3, 74)) if i % 2 == 0 else ((0, 4, 75), (4, 3, 70)))]
    return _set(sec, [(_mallet(m, sec, 4021), -2, .36), (_low(bass, sec, 4022), 0, .5), (_grand(pn + _close(k, span, LIGHT), sec, 4023), -5, .6), _or(cl, lambda x: _clarinet(x, sec, 4024), -7, .62)], .32)


def filebox(sec):
    """One hands it over, the other takes it: the figure on the mallets, and a beat later, exactly the same, on the piano."""
    k, span = _bars(sec, 3.2, 2)
    e = span / 8
    m, pn = [], []
    for i in range(k - 1):
        for s, q in enumerate(FIGURE[:4] if i % 2 == 0 else FIGURE[4:]):
            m.append((i * span + s * e, e, q, .45))
            pn.append((i * span + (s + 4) * e, e, q, .40))
    bass, _ = _under(k, span, ROOTS, CHORDS, .7)
    return _set(sec, [(_mallet(m, sec, 4031), -1, .24), (_grand(pn + _close(k, span, END), sec, 4032), -3, .78), (_low(bass, sec, 4033), -1, .5)], .28)


def buried(sec):
    """Looking through somebody else's work: low, patient, one note in it that is not like the rest."""
    k, span = _bars(sec, 3.8, 2)
    e = span / 8
    pn, m = [], []
    for i in range(k - 1):
        lo, mid, hi = CHORDS[i % 4]
        pn += [(i * span + s * e, 1.2 * e, q - 12, .42 if s % 4 == 0 else .28) for s, q in enumerate((lo, hi, mid, hi, lo + 12, hi, mid, hi))]
        if i % 3 == 1:
            m.append((i * span + 6 * e, 1, 80, .5))
    bass, hold = _under(k, span, ROOTS, CHORDS, .7)
    return _set(sec, [(_grand(pn + _close(k, span, END), sec, 4041), -1, .42), _or(m, lambda x: _mallet(x, sec, 4042), -9, .7), (_low(bass, sec, 4043), -1, .5), (_bowed(hold, "bass", sec, 4044, 2, .2), -10, .4)], .34)


def apart(sec):
    """The same figure on two instruments, one measure a little longer than the other."""
    k, span = _bars(sec, 3.0, 2)
    e = span / 8
    last = (k - 1) * span
    a, b = _round(0, last, e, 0, .44), _round(0, last, e * (1 + LAG), 0, .42)
    bass, hold = _under(k, span, ROOTS, CHORDS, .8)
    return _set(sec, [(_mallet(a, sec, 4051), -1, .20), (_grand(b + _close(k, span, END), sec, 4052), -2, .80), (_low(bass, sec, 4053), -1, .5), (_bowed(hold, "tenor", sec, 4054, 3, .25), -10, .5)], .30)


def sidelong(sec):
    """A push that nobody can hear: a held note, and under it another that slides away by quarter tones."""
    k, span = _bars(sec, 4.6, 2)
    gl = [(i * span, span + 1.2, 74, .7) for i in range(k)] + [(i * span + .4 * span, span, 62 + 12 - .22 * (i % 6) - .12, .5) for i in range(k)]
    st = [(i * span, span, 55 - .25 * (i % 5), .42) for i in range(k)]
    bass = [(i * span, 2.6, ROOTS[i % 4], .8) for i in range(k)]
    m = [(i * span + s * span / 8, .4, q, .30) for i in range(k - 1) for s, q in ((0, 67), (3, 70), (6, 69))]
    return _set(sec, [(_glow(gl, sec, 4061), -4, .6), (_bowed(st, "bass", sec, 4062, 1, .2), -5, .42), (_low(bass, sec, 4063), -1, .5), (_mallet(m, sec, 4064), -8, .3)], .5)


def trouble(sec):
    """Everybody busy with something else: quick, a little too loud, and the drifting figure behind it where it can hardly be heard."""
    k, span = _bars(sec, 2.6, 2)
    e = span / 8
    pn, last = [], (k - 1) * span
    for i in range(k - 1):
        lo, mid, hi = CHORDS[i % 4]
        pn += [(i * span + s * e, .6 * e, q, .46 if s in (0, 3, 6) else .28) for s, q in enumerate((lo, mid, hi, mid + 12, hi, mid, lo + 12, hi))]
    bass = [(i * span + s * e, .9 * e, ROOTS[i % 4] + u, v) for i in range(k - 1) for s, u, v in ((0, 0, .85), (3, 0, .55), (6, 7, .5))]
    m = _round(0, last, e, 12, .40), _round(0, last, e * (1 + LAG), 12, .40)
    return _set(sec, [(_grand(pn + _close(k, span, END), sec, 4071), 0, .44), (_low(bass, sec, 4072), 0, .5), (_mallet(m[0], sec, 4073), -13, .15), (_mallet(m[1], sec, 4074), -13, .85)], .26)


def ladder(sec):
    """Numbers that ought to stand still: a line that comes down a step, thinks better of it, and comes down again."""
    k, span = _bars(sec, 3.4, 2)
    walk = (74, 72, 73, 70, 71, 69, 67, 66)
    st = [(i * span, span, walk[i % 8], .45 + .2 * i / k) for i in range(k)]
    lo = [(i * span, span, walk[i % 8] - 15, .4) for i in range(k)]
    bass = [(i * span, 1.8, (43, 42, 41, 39)[(i // 2) % 4], .85) for i in range(k)] + [(i * span + .5 * span, 1, (43, 42, 41, 39)[(i // 2) % 4], .4) for i in range(k)]
    m = [(i * span + s * span / 8, .4, q, .34) for i in range(k - 1) for s, q in ((1, 67), (2, 70), (3, 69), (5, 67), (6, 70), (7, 69))]
    return _set(sec, [(_bowed(st, "treble", sec, 4081, 4, .28), -4, .62), (_bowed(lo, "bass", sec, 4082, 2, .2), -6, .4), (_low(bass, sec, 4083), 0, .5), (_mallet(m, sec, 4084), -7, .3)], .38)


def lastnight(sec):
    """A clock, a bass that will not move, and strings that come nearer."""
    k = max(3, round(sec / 2.4))
    span = sec / k
    m, bass, st = [], [], []
    for i in range(k):
        x = i / max(1, k - 1)
        m += [(i * span + s * span / 8, .3, (67, 67, 70, 67, 67, 69, 67, 70)[s], (.40 if s == 0 else .24) + .15 * x) for s in range(8)]
        bass += [(i * span, 1.2, 31 + 12, .75 + .25 * x), (i * span + .375 * span, .6, 43, .4 + .2 * x)]
        st.append((i * span, span, (55, 55, 56, 55)[i % 4], .22 + .6 * x))
    return _set(sec, [(_mallet(m, sec, 4091, 1.5), -4, .4), (_low(bass, sec, 4092), 0, .5), (_bowed(st, "tenor", sec, 4093, 3, .15), -5, .6)], .30)


def waiting(sec):
    """As little as there can be: half of the figure, and room for the rest of it."""
    k, span = _bars(sec, 5.6, 2)
    e = span / 8
    pn = [(i * span + s * e, 2.5, q, .32) for i in range(k) for s, q in (((0, 62), (1, 67), (2, 70)) if i % 2 == 0 else ((0, 63), (1, 67)))]
    gl = [(i * span, span + 1.5, (74, 73)[i % 2], .55) for i in range(k)]
    st = [(i * span, span, (43, 39)[i % 2] + 12, .3) for i in range(k)]
    return _set(sec, [(_grand(pn, sec, 4101), -2, .45), (_glow(gl, sec, 4102), -9, .6), (_bowed(st, "bass", sec, 4103, 0, .2), -8, .42)], .52)


def thinair(sec):
    """What it may have been like: strings that climb over each other, over a drum of low notes."""
    k, span = _bars(sec, 3.2, 2)
    a = [(i * span, span, 55 + 2 * i % 14, .4 + .35 * i / k) for i in range(k)]
    b = [(i * span + span / 2, span, 62 + 2 * i % 13, .4 + .35 * i / k) for i in range(k)]
    c = [(i * span, span, 43 - i % 4, .6) for i in range(k)]
    bass = [(i * span + s * span / 8, .5, 31 + 7 - i % 4, .9 if s == 0 else .5) for i in range(k) for s in (0, 3, 5)]
    return _set(sec, [(_bowed(a, "tenor", sec, 4111, 4, .3), -3, .35), (_bowed(b, "treble", sec, 4112, 5, .3), -5, .65), (_bowed(c, "bass", sec, 4113, 2, .2), -3, .5), (_low(bass, sec, 4114), -1, .5)], .42)


def together(sec):
    """Both instruments, one measure: note on note, and it is a tune."""
    k, span = _bars(sec, 3.2, 3)
    e = span / 8
    m = _round(0, (k - 1) * span, e, 0, .42)
    pn = _round(0, (k - 1) * span, e, 0, .38)
    bass, hold = _under(k, span, LROOTS, LCHORDS, .8)
    cl = [n for i in range(2, k - 1) for n in _say(i - 2, i * span, e, .5)]
    return _set(sec, [(_mallet(m, sec, 4121), -2, .34), (_grand(pn + _close(k, span, LIGHT), sec, 4122), -4, .64), (_low(bass, sec, 4123), -1, .5), (_bowed(hold, "tenor", sec, 4124, 3, .25), -9, .45), _or(cl, lambda x: _clarinet(x, sec, 4125), -5, .6)], .36)


def chances(sec):
    """One after another: a chord, a rest, a chord."""
    k, span = _bars(sec, 3.0, 2)
    pn = [(i * span + d, 1.6, q, .42 - .1 * (d > 0)) for i in range(k - 1) for d in (0, .375 * span) for q in CHORDS[i % 4]]
    m = [(i * span + (4 + s) * span / 8, .4, q, .4) for i in range(k - 1) for s, q in enumerate((74, 70, 67, 69))]
    bass, hold = _under(k, span, ROOTS, CHORDS, .75)
    return _set(sec, [(_grand(pn + _close(k, span, END), sec, 4131), -1, .45), (_mallet(m, sec, 4132), -4, .7), (_low(bass, sec, 4133), -1, .5), (_bowed(hold, "tenor", sec, 4134, 2, .2), -10, .5)], .34)


def report(sec):
    """There is a weather report from Mars: everything, in the open, in one measure."""
    k, span = _bars(sec, 3.8, 2)
    e = span / 8
    bass, hold = _under(k, span, LROOTS, LCHORDS, .8)
    m = _round(0, (k - 1) * span, e, 0, .36)
    v1 = [n for i in range(k - 1) for n in _say(i, i * span, e, .52)] + [((k - 1) * span, span, 74, .5)]
    v2 = [(i * span, span, LCHORDS[i % 4][2], .42) for i in range(k)]
    gl = [(i * span, span + 1, LCHORDS[i % 4][2] + 12, .5) for i in range(k)]
    return _set(sec, [(_mallet(m, sec, 4141), -6, .35), (_low(bass, sec, 4142), -1, .5), (_bowed(hold, "bass", sec, 4143, 3, .25), -7, .42), (_bowed(v1, "treble", sec, 4144, 5, .32), -3, .62), (_bowed(v2, "tenor", sec, 4145, 4, .28), -7, .4), (_glow(gl, sec, 4146), -13, .55), (_grand(_close(k, span, LIGHT), sec, 4147), -5, .5)], .46)


def sundown(sec):
    """The figure for the last time, on the piano alone, each note given all the time it wants."""
    k, span = _bars(sec, 5.6, 2)
    e = span / 8
    pn = [(i * span + s * e, 2.4 * e, q, .40 if s in (0, 4) else .30) for i in range(k - 1) for s, q in enumerate(FIGURE)] + [(i * span, 3, LROOTS[i % 4] + 12, .34) for i in range(k - 1)] + _close(k, span, LIGHT)
    gl = [(i * span, span + 1, LCHORDS[i % 4][1] + 12, .5) for i in range(k)]
    return _set(sec, [(_grand(pn, sec, 4151), 0, .45), (_glow(gl, sec, 4152), -11, .55)], .5)


PIECES = {"arrive": (arrive, -30.0), "weather": (weather, -30.5), "onewing": (onewing, -31.0), "filebox": (filebox, -31.5), "buried": (buried, -31.0), "apart": (apart, -31.0), "sidelong": (sidelong, -31.0), "trouble": (trouble, -30.5),
          "ladder": (ladder, -30.5), "lastnight": (lastnight, -30.5), "waiting": (waiting, -32.0), "thinair": (thinair, -29.5), "together": (together, -30.5), "chances": (chances, -31.0), "report": (report, -29.5), "sundown": (sundown, -31.0)}


# ------------------------------------------------------------------------------------------------------------------ noises
def carrier(sec: float) -> np.ndarray:
    """A signal from a hundred and ninety-six million kilometres away, made audible: one thin note that wavers, almost lost in hiss."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    hiss = _band(_noise(sec, 4201)[:n], 500, 5200, 1)
    ph = 2 * np.pi * np.cumsum(620 + 1.1 * np.sin(2 * np.pi * .13 * t) - .25 * t) / SR
    tone = (np.sin(ph) + .12 * np.sin(2 * ph)) * _swells(t, 4202, (.31, .83, 2.3), .16)
    return hiss / hiss.std() * .55 + 1.25 * tone[:, None]


NOISES = (("carrier", carrier, -44.0),)


# ------------------------------------------------------------------------------------------------------------ single sounds
def puff():
    """A thruster as the ship itself would hear it: a valve, a breath of gas, a valve."""
    sec = .6
    t, rng = _t(sec), np.random.default_rng(4211)
    env = np.clip(t / .006, 0, 1) * np.where(t < .16, 1, np.exp(-(t - .16) * 28))
    y = .8 * _band(rng.standard_normal(len(t)), 260, 3000) * env
    x = _band(rng.standard_normal(len(t)), 400, 5000) * (np.exp(-t * 300) + .7 * np.exp(-np.clip(t - .16, 0, None) * 300) * (t > .16))
    for f, a, q in ((840, .5, 20), (1510, .3, 26)):
        r = _ringing(x, f, q)
        y += a * r / np.abs(r).max()
    return _fade(_space(y, "study", .25), .001, .2)


def arrived():
    """A file has come: two small notes of a computer that means well."""
    t = _t(.9)
    y = sum(a * np.sin(2 * np.pi * f * np.clip(t - d, 0, None)) * np.exp(-np.clip(t - d, 0, None) * 9) * (t >= d) for d, f, a in ((0, 784, .6), (.11, 1046.5, .7), (.11, 2093, .10)))
    return _fade(_space(y, "study", .3), .002, .3)


def gone():
    """The note stops: the click of nothing being there."""
    t = _t(1.4)
    y = _band(np.random.default_rng(4231).standard_normal(len(t)), 200, 2600) * np.exp(-t * 170) + .55 * np.sin(2 * np.pi * 92 * t) * np.exp(-t * 7)
    return _fade(_space(y, "court", .4), .001, .5)


def wrong():
    """A low wooden note, damped by hand."""
    t = _t(1.6)
    y = np.sin(2 * np.pi * 98 * t) * np.exp(-t * 6) + .4 * np.sin(2 * np.pi * 103.8 * t) * np.exp(-t * 5) + .3 * _band(np.random.default_rng(4241).standard_normal(len(t)), 100, 900) * np.exp(-t * 70)
    return _fade(_press(_space(y, "study", .35), 1.2), .001, .5)


HITS = {"puff": (puff, -35.0), "arrived": (arrived, -35.0), "gone": (gone, -31.0), "wrong": (wrong, -31.0)}

S._take_in(sys.modules[__name__], UNITS)

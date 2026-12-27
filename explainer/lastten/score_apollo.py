"""The sound of the seventh film, *Apollo 13* (1970): a piano, a clarinet, strings, rubbed glass and a plucked bass, and the few noises there are: the hum of a
cabin, a rocket heard from the shore, the fire of the air, a bang felt through a wall.  Everything is computed here; ``score`` takes these tables in and lays
them on the marks.  Nothing sounds in the pictures taken from outside, except what those inside would hear.

The tune goes out and comes home by the same notes: every phrase of it reads the same backwards, as the way round the Moon does.

* ``music:lost`` ``orbit`` ``bench`` ``pad`` ``fuse`` ``gauges`` ``leak`` ``crossing`` ``round`` ``home`` ``cold`` ``peg`` ``side`` ``wake`` ``down`` ``board`` ``planet`` ``rest``.
* ``hum``, ``rocket`` and ``fire``, each ``:on`` … ``:off``.
* ``hit:bang`` ``shelf`` ``spark`` ``sea`` ``beep`` (the tone by which Houston keyed its transmitters: 2,525 cycles a second, a quarter of a second long).
"""

from __future__ import annotations

import sys

import numpy as np

from explainer.lastten import score as S
from explainer.lastten.score import SR, _add, _band, _fade, _glass, _noise, _press, _ringing, _set, _space, _swells, _t
from explainer.lastten.score_lake import _bars, _low
from explainer.lastten.score_tacoma import _bowed, _clarinet, _grand, _or

APOLLO = "apollo_v1"

# D, in bars of eight quavers.  Four chords, there and back: D, G/D, Bm, G, then the same the other way.
ROOTS = (38, 43, 35, 43)
CHORDS = ((57, 62, 66), (59, 62, 67), (59, 62, 66), (59, 62, 67))
OUT = ((0, 2, 62), (2, 2, 69), (4, 1.5, 74), (5.5, 2.5, 76))               # out, and
BACK = ((0, 2.5, 76), (2.5, 1.5, 74), (4, 2, 69), (6, 2, 62))              # back by the same notes
FAR = ((0, 2, 69), (2, 2, 74), (4, 1.5, 78), (5.5, 2.5, 81))
NEAR = ((0, 2.5, 81), (2.5, 1.5, 78), (4, 2, 74), (6, 2, 69))
TUNE = (OUT, BACK, FAR, NEAR)
MROOTS, MCHORDS = (38, 34, 41, 33), ((57, 62, 65), (58, 62, 65), (57, 60, 65), (57, 61, 64))    # and in the minor
MINOR = (((0, 2, 62), (2, 2, 69), (4, 1.5, 74), (5.5, 2.5, 77)), ((0, 2.5, 77), (2.5, 1.5, 74), (4, 2, 70), (6, 2, 62)), ((0, 2, 65), (2, 2, 72), (4, 1.5, 77), (5.5, 2.5, 81)), ((0, 2.5, 81), (2.5, 1.5, 76), (4, 2, 73), (6, 2, 69)))


def _sing(tune, a, e, v=.5, up=0):
    return [(a + s * e, d * e, m + up, v) for s, d, m in tune]


def _glow(notes, sec, seed):
    """Rubbed glasses, long notes that overlap."""
    out = np.zeros(int((sec + 6) * SR))
    for k, (a, d, m, v) in enumerate(notes):
        y = v * _glass(m, d + 2.5, seed + k)
        i = int(max(0, a - .6) * SR)
        y = y[: max(0, len(out) - i)]
        out[i: i + len(y)] += y
    return out


def lost(sec):
    """After the bang: two glasses a semitone from agreeing, and the bass alone."""
    k, span = _bars(sec, 4.6, 2)
    g = [(i * span, span + 1, (74, 73, 74, 69)[i % 4], .8) for i in range(k)] + [(i * span + span / 2, span, (62, 61)[i % 2], .6) for i in range(k)]
    bass = [(i * span, 2.4, (26 + 12, 34, 38, 33)[i % 4], .8) for i in range(k)]
    st = [(i * span, span, (50, 49, 50, 45)[i % 4], .35 + .3 * i / k) for i in range(k)]
    return _set(sec, [(_glow(g, sec, 3001), -5, .6), (_low(bass, sec, 3002), 0, .5), (_bowed(st, "bass", sec, 3003, 2, .2), -5, .4)], .5)


def orbit(sec):
    """The tune, as it is: nothing to do but coast."""
    k, span = _bars(sec, 5.0, 2)
    e = span / 8
    pn, cl, bass, gl = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        lo, mid, hi = CHORDS[q]
        pn += [(a + s * e, 2 * e, m, .42 if s else .5) for s, m in enumerate((lo, mid, hi, mid + 12, hi, mid + 12, hi, mid))] if not last else [(a, 4, m, .4) for m in (50, 57, 62, 66)]
        bass += [(a, 3 * e, ROOTS[q], .7), (a + 5 * e, 2 * e, ROOTS[q] + 7, .3)][: 1 if last else 2]
        if i >= 1:
            cl += _sing(TUNE[(i - 1) % 4], a, e, .5) if not last else [(a, 5 * e, 74, .45)]
        gl.append((a, span, (74, 71, 74, 71)[q], .6))
    return _set(sec, [(_grand(pn, sec, 3011), -2, .4), _or(cl, lambda x: _clarinet(x, sec, 3012), -6, .62), (_low(bass, sec, 3013), -3, .5), (_glow(gl, sec, 3014), -14, .55)], .42)


def bench(sec):
    """A workshop: a small patient figure on the piano, plucked bass on the beat, and one note in it that is a little out."""
    k, span = _bars(sec, 3.6, 2)
    e = span / 8
    pn, bass, cl = [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        lo, mid, hi = MCHORDS[q]
        fig = (lo, hi, mid, hi, lo + 12, hi, mid, hi)
        pn += [(a + s * e, .8 * e, m, .5 if s % 4 == 0 else .34) for s, m in enumerate(fig)] if not last else [(a, 3, m, .4) for m in (50, 57, 62)]
        bass += [(a, 1.5 * e, MROOTS[q], .8), (a + 4 * e, 1.2 * e, MROOTS[q] + 7, .5)][: 1 if last else 2]
        if i % 4 == 3 and not last:
            pn.append((a + 6 * e, 1.5, 75, .34))
        if i % 8 in (4, 5):
            cl += _sing(MINOR[i % 2], a, e, .4)
    return _set(sec, [(_grand(pn, sec, 3021), 0, .42), (_low(bass, sec, 3022), -1, .5), _or(cl, lambda x: _clarinet(x, sec, 3023), -9, .62)], .30)


def pad(sec):
    """Something that ought to have been noticed: the workshop's figure over a bass that creeps up by half steps, and strings that will not come in."""
    k, span = _bars(sec, 4.2, 2)
    e = span / 8
    pn, bass, st, gl = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        up = min(5, i // 4) if not last else 0
        lo, mid, hi = MCHORDS[q]
        pn += [(a + s * e, 1.2 * e, m, .42) for s, m in ((0, lo), (2, hi), (3, mid), (5, hi), (6, mid + 12))] if not last else [(a, 4, m, .4) for m in (50, 57, 65)]
        bass += [(a, 2.6 * e, 38 + up, .75), (a + 4 * e, 1.6 * e, 38 + up, .38)][: 1 if last else 2]
        if i % 4 >= 2:
            st.append((a, span, (62, 61)[i % 2], .3 + .35 * i / k))
        if i % 8 == 5:
            gl.append((a, span + 2, 81, .6))
    return _set(sec, [(_grand(pn, sec, 3031), -1, .42), (_low(bass, sec, 3032), 0, .5), _or(st, lambda x: _bowed(x, "tenor", sec, 3033, 2, .2), -9, .62), _or(gl, lambda x: _glow(x, sec, 3034), -13, .6)], .36)


def fuse(sec):
    """A clock that goes faster without changing its step: twos, threes, fours, over one held note that climbs."""
    k = max(3, round(sec / 2.0))
    span = sec / k
    pn, bass, hold = [], [], []
    for i in range(k):
        a, x = i * span, i / max(1, k - 1)
        n = (2, 3, 4, 6, 8)[min(4, int(5 * x))]
        pn += [(a + j * span / n, span / n, (74, 77, 74, 81, 74, 77, 74, 82)[j % 8], .26 + .28 * x) for j in range(n)]
        bass += [(a, 1.1, 38, .7 + .3 * x), (a + span * .3, .6, 38, .35 + .25 * x)]
        hold.append((a, span, 57 + int(7 * x), .3 + .5 * x))
    return _set(sec, [(_grand(pn, sec, 3041), -4, .6), (_low(bass, sec, 3042), 0, .5), (_bowed(hold, "tenor", sec, 3043, 2, .15), -5, .4)], .34)


def gauges(sec):
    """Numbers that do not agree: the same small figure on two instruments, never quite together."""
    k, span = _bars(sec, 3.0, 2)
    pn, cl, bass, st = [], [], [], []
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        lo, mid, hi = MCHORDS[q]
        pn += [(a + j * span / 6, span / 6, m + 12, .38) for j, m in enumerate((lo, hi, mid, hi, lo, mid))]
        cl += [(a + (j + .5) * span / 4, span / 6, m, .38) for j, m in enumerate((hi, mid, hi)) if i % 2]
        bass += [(a, 1.6, MROOTS[q], .8), (a + span * .625, .8, MROOTS[q] + 1, .4)]
        st.append((a, span, (50, 50, 53, 49)[q], .35 + .3 * i / k))
    return _set(sec, [(_grand(pn, sec, 3051), -2, .4), _or(cl, lambda x: _clarinet(x, sec, 3052), -8, .64), (_low(bass, sec, 3053), 0, .5), (_bowed(st, "bass", sec, 3054, 2, .2), -6, .42)], .34)


def leak(sec):
    """What is left, going: a line of strings that sinks a step at a time, and does not stop."""
    k, span = _bars(sec, 4.4, 2)
    lo, hi, bass, gl = [], [], [], []
    walk = (62, 60, 58, 57, 55, 53, 52, 50)
    for i in range(k):
        a = i * span
        m = walk[i % 8]
        hi.append((a, span, m + 7 if i % 2 else m + 12, .45))
        lo.append((a, span, m - 12, .55))
        bass += [(a, 2.2, m - 24 if m - 24 > 28 else m - 12, .8)]
        gl.append((a + span / 2, span, m + 19, .5))
    return _set(sec, [(_bowed(lo, "bass", sec, 3061, 3, .25), -2, .4), (_bowed(hi, "treble", sec, 3062, 4, .3), -7, .62), (_low(bass, sec, 3063), -1, .5), (_glow(gl, sec, 3064), -13, .5)], .46)


def crossing(sec):
    """Getting on with it: a walking bass, the piano's hands one after the other, and the tune in the minor when there is time for it."""
    k, span = _bars(sec, 3.5, 2)
    e = span / 8
    pn, bass, cl, st = [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        lo, mid, hi = MCHORDS[q]
        r = MROOTS[q]
        bass += [(a + 2 * s * e, 1.7 * e, m, v) for s, m, v in ((0, r, .8), (1, r + 7, .5), (2, r + 12, .55), (3, r + 7, .45))] if not last else [(a, 3, 38, .8)]
        pn += [(a + (2 * s + 1) * e, .8 * e, m + 12, .4) for s, m in enumerate((lo, mid, hi, mid))] if not last else [(a, 3.5, m, .42) for m in (50, 57, 65)]
        if i % 8 in (2, 3, 6, 7) and not last:
            cl += _sing(MINOR[q], a, e, .48)
        st.append((a, span, (57, 58, 57, 57)[q], .35 + .25 * i / k))
    return _set(sec, [(_low(bass, sec, 3071), 0, .5), (_grand(pn, sec, 3072), -3, .4), _or(cl, lambda x: _clarinet(x, sec, 3073), -6, .62), (_bowed(st, "tenor", sec, 3074, 2, .2), -10, .4)], .34)


def round_(sec):
    """The road bends: the minor turns to the major on the way, and the strings take the tune out and back."""
    k, span = _bars(sec, 4.2, 3)
    e = span / 8
    pn, bass, st, lo_ = [], [], [], []
    for i in range(k):
        a, last, bent = i * span, i == k - 1, i >= k * .55
        q = 0 if last else i % 4
        lo, mid, hi = (CHORDS if bent else MCHORDS)[q]
        r = (ROOTS if bent else MROOTS)[q]
        pn += [(a + s * e, 1.5 * e, m, .42) for s, m in enumerate((lo, mid, hi, mid + 12, hi, mid + 12, hi, mid))] if not last else [(a, 4, m, .44) for m in (50, 57, 62, 66)]
        bass += [(a, 3 * e, r, .75), (a + 4 * e, 2 * e, r + 7, .4)][: 1 if last else 2]
        st += _sing((TUNE if bent else MINOR)[q], a, e, .5) if not last else [(a, span, 74, .5)]
        lo_.append((a, span, r + 12, .4))
    return _set(sec, [(_grand(pn, sec, 3081), -2, .4), (_low(bass, sec, 3082), -1, .5), (_bowed(st, "treble", sec, 3083, 4, .3), -6, .62), (_bowed(lo_, "bass", sec, 3084, 2, .2), -9, .42)], .42)


def home(sec):
    """There it is: the tune once, high up, on glass and strings, and a great deal of room round it."""
    k, span = _bars(sec, 5.4, 2)
    e = span / 8
    gl, st, v, bass, pn = [], [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        lo, mid, hi = CHORDS[q]
        st += _sing(TUNE[q], a, e, .5) if not last else [(a, span, 74, .5)]
        v += [(a, span, mid, .4)]
        gl += [(a, span, hi + 12, .7)]
        bass.append((a, 3, ROOTS[q], .75))
        pn += [(a + (1 + 2 * s) * e, 3 * e, m + 12, .3) for s, m in enumerate((lo, mid, hi))]
    return _set(sec, [(_bowed(st, "treble", sec, 3091, 5, .32), -3, .6), (_bowed(v, "tenor", sec, 3092, 3, .25), -7, .4), (_glow(gl, sec, 3093), -9, .55), (_low(bass, sec, 3094), -2, .5), (_grand(pn, sec, 3095), -6, .4)], .52)


def cold(sec):
    """As little as will do: a note, a rest, a drop of water."""
    k, span = _bars(sec, 5.2, 2)
    e = span / 8
    pn, gl, st = [], [], []
    rng = np.random.default_rng(3100)
    for i in range(k):
        a, q = i * span, i % 4 if i < k - 1 else 0
        lo, mid, hi = MCHORDS[q]
        pn += [(a, 3, lo, .36), (a + 3 * e, 2.5, hi, .28)]
        pn += [(a + rng.uniform(4, 7.5) * e, 1.2, int(rng.choice((86, 89, 93, 81))), .16) for _ in range(2)]
        gl.append((a, span + 1, (69, 70, 69, 69)[q], .7))
        st.append((a, span, (50, 46, 53, 45)[q], .28))
    return _set(sec, [(_grand(pn, sec, 3101), -1, .45), (_glow(gl, sec, 3102), -8, .6), (_bowed(st, "bass", sec, 3103, 0, .2), -7, .42)], .5)


def peg(sec):
    """Making something out of nothing: light, quick, everybody handing round one short figure."""
    k, span = _bars(sec, 2.7, 3)
    e = span / 8
    pn, bass, cl = [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        x = i / k
        ch, r = (CHORDS, ROOTS[q]) if x > .6 else (MCHORDS, MROOTS[q])
        lo, mid, hi = ch[q]
        bass += [(a, 1.3 * e, r, .85), (a + 3 * e, .9 * e, r + 7, .5), (a + 6 * e, .9 * e, r + 12, .45)][: 1 if last else 3]
        fig = ((0, lo), (1, mid), (2, hi), (4, mid + 12), (5, hi), (7, mid))
        pn += [(a + s * e, .7 * e, m + 12 * (i % 4 == 3), .42) for s, m in fig] if not last else [(a, 3, m, .42) for m in (50, 57, 62, 66)]
        if i % 4 in (1, 2) and i > 2 and not last:
            cl += [(a + s * e, d * e * .8, m, .46) for s, d, m in ((0, 1, hi + 12), (1, 1, mid + 12), (2, 2, hi + 12), (5, 2, lo + 12))]
    return _set(sec, [(_low(bass, sec, 3111), 0, .5), (_grand(pn, sec, 3112), -2, .4), _or(cl, lambda x: _clarinet(x, sec, 3113), -6, .62)], .28)


def side(sec):
    """What they saw: three chords, a long way apart, that sink."""
    k, span = _bars(sec, 4.8, 2)
    v = ([], [], [])
    bass, gl = [], []
    for i in range(k):
        a, q = i * span, i % 4
        ch = ((62, 65, 69), (61, 64, 69), (60, 65, 68), (58, 62, 65))[q]
        for x, m in zip(v, ch):
            x.append((a, span, m, .5))
        bass.append((a, 3, (38, 37, 41, 34)[q], .9))
        gl.append((a + span / 2, span, ch[2] + 12, .5))
    return _set(sec, [*[(_bowed(x, n, sec, 3121 + j, 3, .3), -4, .3 + .2 * j) for j, (x, n) in enumerate(zip(v, ("tenor", "tenor", "treble")))], (_low(bass, sec, 3125), -1, .5), (_glow(gl, sec, 3126), -12, .6)], .48)


def wake(sec):
    """One lamp after another: a scale of small notes that gets where it is going, and then the tune."""
    k, span = _bars(sec, 3.6, 3)
    e = span / 8
    pn, bass, cl, st = [], [], [], []
    scale = (50, 52, 54, 57, 59, 62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 86)
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        at = min(8, 2 * i)
        pn += [(a + s * e, 1.4 * e, scale[(at + s) % 16], .30 + .02 * s) for s in range(8)] if not last else [(a, 4, m, .42) for m in (50, 57, 62, 66)]
        bass.append((a, 3 * e, ROOTS[q], .75))
        if i >= 2:
            cl += _sing(TUNE[q], a, e, .48) if not last else [(a, 6 * e, 74, .48)]
        st.append((a, span, CHORDS[q][1], .35 + .3 * i / k))
    return _set(sec, [(_grand(pn, sec, 3131), -1, .42), (_low(bass, sec, 3132), -1, .5), _or(cl, lambda x: _clarinet(x, sec, 3133), -6, .62), (_bowed(st, "tenor", sec, 3134, 3, .25), -8, .4)], .42)


def down(sec):
    """They are heard: everything that has been held back, and the tune with all its harmony."""
    k, span = _bars(sec, 5.0, 2)
    e = span / 8
    pn, bass, v1, v2, cl, lo_ = [], [], [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        lo, mid, hi = CHORDS[q]
        pn += [(a + s * e, 2 * e, m, .46) for s, m in enumerate((lo - 12, lo, mid, hi, mid + 12, hi, mid, lo))] if not last else [(a, 5, m, .5) for m in (38, 50, 57, 62, 66)]
        bass += [(a, 3 * e, ROOTS[q], .85), (a + 4 * e, 2 * e, ROOTS[q] + 7, .45)][: 1 if last else 2]
        v1 += _sing(TUNE[q], a, e, .55) if not last else [(a, span, 78, .5)]
        v2 += [(a, span, hi, .45)]
        lo_.append((a, span, ROOTS[q] + 12, .5))
        if i >= 2:
            cl += [(a, span * .5, mid + 12, .4), (a + span * .5, span * .5, lo + 12, .4)]
    return _set(sec, [(_grand(pn, sec, 3141), -3, .4), (_low(bass, sec, 3142), -2, .5), (_bowed(v1, "treble", sec, 3143, 5, .32), -3, .62), (_bowed(v2, "tenor", sec, 3144, 4, .28), -7, .38), (_bowed(lo_, "bass", sec, 3145, 3, .2), -7, .44), _or(cl, lambda x: _clarinet(x, sec, 3146), -11, .58)], .46)


def board(sec):
    """The sum of it: the workshop's figure again, slower, with nothing out of place."""
    k, span = _bars(sec, 4.0, 2)
    e = span / 8
    pn, bass, st = [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        lo, mid, hi = MCHORDS[q] if i < k * .7 else CHORDS[q]
        r = MROOTS[q] if i < k * .7 else ROOTS[q]
        pn += [(a + s * e, .95 * e, m, .46 if s % 4 == 0 else .32) for s, m in enumerate((lo, hi, mid, hi, lo + 12, hi, mid, hi))] if not last else [(a, 4, m, .42) for m in (50, 57, 62, 66)]
        bass += [(a, 2 * e, r, .75), (a + 4 * e, 1.5 * e, r + 7, .4)][: 1 if last else 2]
        st.append((a, span, mid, .32 + .2 * i / k))
    return _set(sec, [(_grand(pn, sec, 3151), 0, .42), (_low(bass, sec, 3152), -1, .5), (_bowed(st, "tenor", sec, 3153, 2, .2), -9, .6)], .36)


def planet(sec):
    """The tune for the last time, slow, out and home."""
    k, span = _bars(sec, 6.0, 2)
    e = span / 8
    pn, v1, v2, gl, bass = [], [], [], [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else (0, 3, 2, 1)[i % 4]
        lo, mid, hi = CHORDS[q]
        pn += [(a + 2 * s * e, 3.5 * e, m, .4) for s, m in enumerate((lo, mid, hi, mid + 12))] if not last else [(a, 6, m, .44) for m in (38, 50, 57, 66, 74)]
        v1 += _sing(TUNE[i % 4], a, e, .5) if not last else [(a, span, 74, .5)]
        v2.append((a, span, mid, .42))
        gl.append((a, span + 1, hi + 12, .6))
        bass.append((a, 3, ROOTS[q], .75))
    return _set(sec, [(_grand(pn, sec, 3161), -2, .4), (_bowed(v1, "treble", sec, 3162, 5, .3), -4, .62), (_bowed(v2, "tenor", sec, 3163, 4, .28), -7, .38), (_glow(gl, sec, 3164), -11, .55), (_low(bass, sec, 3165), -3, .5)], .52)


def rest(sec):
    """The piano by itself: out, and back."""
    k, span = _bars(sec, 4.6, 2)
    e = span / 8
    pn, gl = [], []
    for i in range(k):
        a, last = i * span, i == k - 1
        q = 0 if last else i % 4
        pn += (_sing(TUNE[i % 2], a, e, .42) + [(a, 3, ROOTS[q] + 12, .36), (a + 4 * e, 2.5, CHORDS[q][0], .28)]) if not last else [(a, 5, m, .4) for m in (38, 50, 57, 66)]
        gl.append((a, span + 1, 74, .5))
    return _set(sec, [(_grand(pn, sec, 3171), 0, .45), (_glow(gl, sec, 3172), -12, .55)], .5)


PIECES = {"lost": (lost, -31.0), "orbit": (orbit, -30.5), "bench": (bench, -31.0), "pad": (pad, -31.0), "fuse": (fuse, -30.5), "gauges": (gauges, -31.0), "leak": (leak, -30.5), "crossing": (crossing, -30.5),
          "round": (round_, -30.5), "home": (home, -29.5), "cold": (cold, -32.0), "peg": (peg, -30.5), "side": (side, -30.5), "wake": (wake, -30.5), "down": (down, -29.5), "board": (board, -31.0),
          "planet": (planet, -29.5), "rest": (rest, -31.0)}


# ------------------------------------------------------------------------------------------------------------------ noises
def hum(sec: float) -> np.ndarray:
    """A small cabin: fans, a pump, and nothing outside."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    air = _band(_noise(sec, 3201)[:n], 120, 900, 1) * _swells(t, 3202, (.07, .19), .15)[:, None]
    tone = sum(a * np.sin(2 * np.pi * f * t + p) for f, a, p in ((400, .30, 0), (800, .10, 1), (118, .5, 2), (236, .25, .5), (59, .4, 1.5))) * _swells(t, 3203, (.11, .23), .12)
    return air / air.std() + .55 * tone[:, None]


def rocket(sec: float) -> np.ndarray:
    """Five engines from three miles away: a roar that crackles."""
    n = int(sec * SR)
    t, rng = np.arange(n) / SR, np.random.default_rng(3211)
    env = np.interp(t, (0, 1.2, 4, max(4.1, sec)), (0, .5, 1, .8))
    low = _band(_noise(sec, 3212)[:n], 25, 220, 1)
    crack = np.zeros(n)
    at = (rng.uniform(0.5, max(.6, sec - .2), int(sec * 38)) * SR).astype(int)
    for a in at:
        y = rng.uniform(.3, 1) * np.exp(-_t(.02) * 260)
        crack[a: a + len(y)] += y[: max(0, n - a)]
    mid = _band(_noise(sec, 3213)[:n], 220, 1800, 1)
    out = (low / low.std() + .30 * mid / mid.std()) * (1 + .3 * _swells(t, 3214, (.9, 2.3, 4.1), .6))[:, None]
    c = _band(crack, 80, 2600)
    return (out + .5 * (c / c.std())[:, None]) * env[:, None]


def fire(sec: float) -> np.ndarray:
    """The air burning round a cabin, from inside: a deep rush that grows, and a shudder in it."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    env = np.interp(t, (0, 7, max(7.1, sec)), (.25, 1, 1))
    y = _band(_noise(sec, 3221)[:n], 30, 340, 1)
    z = _band(_noise(sec, 3222)[:n], 340, 1500, 1)
    shake = 1 + .35 * np.sin(2 * np.pi * 7.3 * t + 2 * np.sin(2 * np.pi * .7 * t))
    return (y / y.std() * shake[:, None] + .22 * z / z.std()) * env[:, None]


NOISES = (("hum", hum, -43.0), ("rocket", rocket, -33.5), ("fire", fire, -35.5))


# ------------------------------------------------------------------------------------------------------------ single sounds
def bang():
    """Through the wall and the seats: a blow, the whole ship ringing, and things that rattle."""
    sec = 4.6
    t, rng = _t(sec), np.random.default_rng(3231)
    n = len(t)
    y = 1.5 * np.sin(2 * np.pi * (38 + 34 * np.exp(-t * 18)) * t) * np.exp(-t * 4.5) + 1.1 * _band(rng.standard_normal(n), 40, 700) * np.exp(-t * 13)
    x = _band(rng.standard_normal(n), 60, 3000) * np.exp(-t * 40)
    for f, a, q in ((92, 1.0, 26), (147, .8, 34), (221, .55, 40), (389, .30, 50), (618, .16, 55)):
        r = _ringing(x, f, q)
        y += .55 * a * r / np.abs(r).max()
    rat = np.zeros(n)
    for a in np.cumsum(np.linspace(.03, .12, 22)):
        k = _t(.05)
        w = sum(np.sin(2 * np.pi * f * k) for f in rng.uniform(700, 2600, 3)) * np.exp(-k * 90)
        i = int((.12 + a) * SR)
        if i + len(w) < n:
            rat[i: i + len(w)] += .10 * np.exp(-a * 1.6) * w
    return _fade(_press(_space(y + rat, "study", .35), 1.8), .001, 1.4)


def shelf():
    """Forty stone of steel and glass wool falling two inches."""
    sec = 2.4
    t, rng = _t(sec), np.random.default_rng(3241)
    y = .8 * _band(rng.standard_normal(len(t)), 50, 1200) * np.exp(-t * 32) + np.sin(2 * np.pi * 66 * t) * np.exp(-t * 14)
    x = _band(rng.standard_normal(len(t)), 100, 5000) * np.exp(-t * 90)
    for f, a, q in ((311, .9, 30), (523, .8, 38), (887, .55, 45), (1430, .35, 50)):
        r = _ringing(x, f, q)
        y += .5 * a * r / np.abs(r).max()
    i = int(.21 * SR)
    z = y.copy()
    z[i:] += .35 * y[:-i]
    return _fade(_press(_space(z, "court", .35), 1.4), .001, .6)


def spark():
    """An arc between two contacts, and its end."""
    sec = 1.5
    t, rng = _t(sec), np.random.default_rng(3251)
    buzz = np.sign(np.sin(2 * np.pi * 120 * t)) * _band(rng.standard_normal(len(t)), 900, 7000)
    env = np.clip(t / .004, 0, 1) * np.where(t < .7, .6 + .4 * np.interp(t, np.linspace(0, sec, 60), rng.random(60)), 0)
    y = _band(buzz * env, 300, 7000) + 1.4 * _band(rng.standard_normal(len(t)), 500, 8000) * np.exp(-t * 120) + .8 * _band(rng.standard_normal(len(t)), 300, 5000) * np.exp(-np.clip(t - .7, 0, None) * 90) * (t > .7)
    return _fade(_press(_space(y, "study", .2), 1.4), .0005, .3)


def sea():
    """A cabin of five tons meeting the Pacific at twenty miles an hour, and the water falling back."""
    sec = 5.0
    t = _t(sec)
    n = len(t)
    hit = _band(_noise(sec, 3261)[:n], 45, 320) * (np.clip(t / .015, 0, 1) * np.exp(-t * 4.5))[:, None] * 1.6
    up = _band(_noise(sec, 3262)[:n], 350, 3400, 1) * (np.clip(t / .06, 0, 1) * np.exp(-t * 1.9))[:, None] * .7
    rain = _band(_noise(sec, 3263)[:n], 1800, 6500, 1) * (np.clip((t - .4) / .7, 0, 1) * np.exp(-np.clip(t - 1.1, 0, None) * 1.4))[:, None] * .25
    return _fade(_press(_space(hit + up + rain, "open", .2), 1.5), .003, 1.3)


def beep():
    """The tone that opened Houston's microphone."""
    t = _t(.25)
    return _fade(np.stack([np.sin(2 * np.pi * 2525 * t)] * 2, 1) * .5, .004, .004)


HITS = {"bang": (bang, -29.5), "shelf": (shelf, -31.0), "spark": (spark, -34.0), "sea": (sea, -31.0), "beep": (beep, -44.0)}

S._take_in(sys.modules[__name__], APOLLO)

"""Say it large, then file it: what the director does with a line of text that is too small to read and that no
closer shot can enlarge (a sentence as wide as the frame, a card with a picture beside it).

A slide written for a desk holds four sentences of size 20 in half of an empty frame.  On a phone nobody reads them.
So while a sentence is being said it is set again at :data:`READ` or more in the largest empty part of the frame, and
just before the next thing happens it goes to its own place in the layout, at its own size.  The scene ends exactly as
it was written; only the seconds in between differ.

This module is the typesetting and the geometry; ``explainer/director.py`` decides when.  It works on text that knows
what it says (``label`` and ``wrapped_label`` keep their source in ``.prose``).
"""

from __future__ import annotations

import re

import numpy as np
from manim import DOWN, LEFT, RIGHT, WHITE, ManimColor, RoundedRectangle, VGroup

READ = 28.0             # the smallest size a viewer can be asked to read, on manim's scale, as filmed
LARGE = 38.0            # no larger than this: a heading is 36
MOST = 330              # characters of TeX: more than this is a page, not a line
CELL = 0.16
LINE = 0.0128           # height of a line of text per unit of font size
FRAME_W, FRAME_H = 128 / 9, 8.0


def _grey(c) -> bool:
    r, g, b = ManimColor(c).to_rgb()
    return max(r, g, b) - min(r, g, b) < 0.12


def _plain(text: str) -> str:
    """Roughly the characters a reader sees."""
    text = re.sub(r"\\(?:text\w\w|mathrm|emph)\{([^}]*)\}", r"\1", text)
    return re.sub(r"\\[a-zA-Z]+|[{}$\\~]", "", text).strip()


def read(m, box, is_text):
    """``[(text, colour, size, box), ...]`` if ``m`` is words and at most their card, chip or marker; else None (it
    holds a picture, a formula on its own, or text that does not know what it says)."""
    out, marks = [], []

    def walk(x) -> bool:
        if getattr(x, "wide_shot", False):
            return False
        src = getattr(x, "prose", None)
        if is_text(x):
            b = box(x)
            if b is None:
                return True
            if not isinstance(src, str):
                return False
            leaf = next((g for g in x.family_members_with_points() if g.get_fill_opacity() > 0), None)
            if leaf is None:
                return True
            out.append((src, leaf.get_fill_color(), float(x.font_size), b))
            return True
        if len(getattr(x, "points", ())):
            marks.append(x)
        return all([walk(s) for s in x.submobjects])

    if not walk(m) or not out:
        return None
    b = box(m)
    for x in marks:         # a frame round the words, a chip, a bullet; not a drawing
        w, h = x.width, x.height
        rect = any(c.__name__ == "Rectangle" for c in type(x).__mro__)
        holds = rect and any(x.get_left()[0] <= t[3][0] + 0.02 and x.get_right()[0] >= t[3][1] - 0.02
                             and x.get_bottom()[1] <= t[3][2] + 0.02 and x.get_top()[1] >= t[3][3] - 0.02 for t in out)
        bar = rect and min(w, h) < 0.12
        if not (holds or bar or max(w, h) < 0.3):
            return None
    spoken = [t for t in out if set(_plain(t[0])) - set("`'\"“”?")      # not a quotation card's ornamental mark, nor
              and max(ManimColor(t[1]).to_rgb()) >= 0.3]                # a "?" that is a picture, nor dark words on a chip
    return (spoken or out) if b else None


def points_at(m, box, is_text) -> bool:
    """Whether a small mark in ``m`` stands away from its words: a dot on a chart, not a bullet or a chip."""
    words, marks = [], []

    def walk(x):
        if is_text(x):
            words.append(box(x))
            return
        if len(getattr(x, "points", ())) and max(x.width, x.height) < 0.3:
            marks.append(box(x))
        for s in x.submobjects:
            walk(s)

    walk(m)
    words = [w for w in words if w and w[1] - w[0] > 0.8]
    if not words:
        return False
    return any(max(w[0] - k[1], k[0] - w[1], w[2] - k[3], k[2] - w[3]) > 0.7
               for k in marks if k for w in [min(words, key=lambda w: max(w[0] - k[1], k[0] - w[1], w[2] - k[3],
                                                                         k[2] - w[3]))])


def says_something(items) -> bool:
    """A sentence, not a name, a number, a source or a row of a table."""
    said = [_plain(t[0]) for t in items]
    text = " ".join(said)
    cjk = sum("\u4e00" <= c <= "\u9fff" for c in text)
    level = [round((t[3][2] + t[3][3]) / 2, 1) for t in items]
    if any(level.count(y) > 2 for y in level) or not (cjk >= 8 or max(map(len, said), default=0) >= 12):
        return False
    return (len(text) >= 18 or cjk >= 8) and sum(len(t[0]) for t in items) <= MOST and len(items) <= 6


def size(items) -> float:
    """The size of the smallest line of any length among them."""
    return min([t[2] for t in items if len(t[0]) >= 12] or [t[2] for t in items])


def loose(said, marks, touch=0.15, chain=0.45):
    """``said`` (``[(mobject, its box), ...]``) split into the words that can make way and the boxes of those that
    belong to a drawing: words that touch one of ``marks``, and their neighbours along the drawing."""
    def near(a, b, d):
        return a[0] - d < b[1] and b[0] - d < a[1] and a[2] - d < b[3] and b[2] - d < a[3]

    held = [x for x in said if any(near(x[1], m, touch) for m in marks)]
    free = [x for x in said if x not in held]
    grown = bool(held)
    while grown:
        more = [x for x in free if any(near(x[1], h[1], chain) for h in held)]
        held, free, grown = held + more, [x for x in free if x not in more], bool(more)
    return free, [b for _, b in held]


def rooms(obstacles, least_w=4.6, least_h=0.9, top=3.85, foot=-3.85):
    """The empty rectangles of the wide frame ``(x0, x1, y0, y1)``, none of which could be wider, for each span of
    rows; ``obstacles`` are boxes."""
    nx, ny = int(round((FRAME_W - 0.5) / CELL)), int(round((top - foot) / CELL))
    x0 = -FRAME_W / 2 + 0.25
    full = np.zeros((ny, nx), bool)
    for a, b, c, d in obstacles:
        i0, i1 = int(np.floor((a - 0.1 - x0) / CELL)), int(np.ceil((b + 0.1 - x0) / CELL))
        j0, j1 = int(np.floor((c - 0.12 - foot) / CELL)), int(np.ceil((d + 0.12 - foot) / CELL))
        if i1 > 0 and j1 > 0:
            full[max(j0, 0):j1, max(i0, 0):i1] = True
    out = []
    rows, cols = int(np.ceil(least_h / CELL)), int(np.ceil(least_w / CELL))
    for j0 in range(ny):
        col = np.zeros(nx, bool)
        for j1 in range(j0, ny):
            col |= full[j1]
            if col.all():
                break
            if j1 - j0 + 1 < rows:
                continue
            edge = np.flatnonzero(np.diff(np.r_[1, col.astype(int), 1]))
            for a, b in zip(edge[::2], edge[1::2]):
                if b - a >= cols:
                    out.append((x0 + a * CELL, x0 + b * CELL, foot + j0 * CELL, foot + (j1 + 1) * CELL))
    return out


def _fits(items, w, h):
    """The largest size at which the items, one under another, should fit ``w`` by ``h``."""
    em = [sum(len(_plain(ln)) for ln in re.split(r"\\\\", t[0])) for t in items]
    wide = []
    for (_, _, fs, b), n in zip(items, em):
        lines = max(1, round((b[3] - b[2]) / (LINE * fs)))
        wide.append(max((b[1] - b[0]) * (lines - 0.35 if lines > 1 else 1) / fs, 0.002 * n))   # its length per size
    for fs in np.arange(LARGE, READ - 0.1, -1.0):
        rows = sum(np.ceil(u * fs / (0.93 * w)) for u in wide)
        if rows * LINE * fs + 0.18 * (len(items) - 1) <= h:
            return float(fs)
    return None


def place(items, obstacles, near):
    """``(size, room)`` for the items, or None: as large as they can be set, in the room nearest to ``near``."""
    best, value = None, -1e9
    for r in rooms(obstacles):
        w, h = min(r[1] - r[0], 12.4) - 0.9, r[3] - r[2] - 0.5
        if w * h < 0.6:
            continue
        fs = _fits(items, w, h)
        if fs is None:
            continue
        cx, cy = np.clip(near[0], r[0], r[1]), np.clip(near[1], r[2], r[3])
        v = fs + 0.12 * min(w * h, 30.0) - 0.8 * (abs(cx - near[0]) + abs(cy - near[1])) - 0.5 * abs((r[0] + r[1]) / 2 - near[0])
        if v > value:
            best, value = (fs, r), v
    return best


def quoted(items):
    """``items`` with the lines of one quotation joined, so that it breaks where the large words need it to."""
    out, open_ = [], False
    for t, *rest in items:
        if open_:
            out[-1] = (f"{out[-1][0]} {t}", *out[-1][1:])
        else:
            out.append((t, *rest))
        open_ = out[-1][0].count("``") > out[-1][0].count("''")
    return out if not open_ else list(items)


def set_large(items, fs, room, wrapped, fill="#101820"):
    """The words set at about ``fs`` in ``room``: a bar in their colour, and the lines."""
    W = min(room[1] - room[0], 12.4) - 0.9
    H = room[3] - room[2] - 0.5
    items = quoted(items)
    accent = next((c for _, c, _, _ in items if not _grey(c)), ManimColor(WHITE))
    while True:         # a dark ink was for the chip it stood on
        words = VGroup(*[wrapped(t, W, fs, WHITE if max(ManimColor(c).to_rgb()) < 0.3 else c) for t, c, _, _ in items]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        if words.height <= H or fs <= READ:
            break
        fs = max(READ, fs - 2.0)
    if words.height > H + 0.25 or words.width > W + 0.05:
        return None
    bar = RoundedRectangle(width=0.09, height=words.height + 0.16, corner_radius=0.04, stroke_width=0,
                           fill_color=accent, fill_opacity=1).next_to(words, LEFT, buff=0.28)
    g = VGroup(bar, words)
    g.move_to([(room[0] + room[1]) / 2, (room[2] + room[3]) / 2, 0])
    g.words, g.spotlight = words, True
    return g

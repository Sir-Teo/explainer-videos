"""A beat told in pictures: one large picture and one short phrase for each thing the narrator says.

A beat that lists its points as five lines of text asks the viewer to read and listen at once. A storyboard shows each point
as a drawing filling the frame, with a few words under it at a size a phone can show; the narration, unchanged, says the rest.
A picture that has been talked about shrinks into a strip along the top, so the argument so far stays in sight.

    with self.voiceover("Banks borrow short. <bookmark mark='a'/> The loans take years. ...") as vo:
        B.storyboard(self, vo, "a", [                         # from explainer import storyboard as B
            B.Panel(coin_stack(5), r"borrow short", DEPOSIT),                              # up when the beat starts
            B.Panel(B.row(house(2), clock(2)), r"the loan takes years", LOAN, act=lambda s, m: [Indicate(m[1])]),
        ], tag=tag)
    self.clear_scene()

The panels come up on the bookmarks named; the first is up from the start unless there is a bookmark for every panel. ``act``
returns the animations to play once the picture is in. ``keep=True`` leaves the picture before it on screen and only changes
the words (for something that happens to the same picture; do it in ``act``)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np
from manim.constants import LineJointType
from manim import (DOWN, LEFT, ORIGIN, PI, RIGHT, UP, WHITE, AnimationGroup, Arc, Arrow, Create, Dot, FadeIn, FadeOut, Group, LaggedStart,
                   Line, Rectangle, ManimColor, RoundedRectangle, VGroup, VMobject, interpolate_color, Polygon, Circle)

from explainer.alive import Life, enter
from explainer.analysis import label

WORDS = 44                      # the phrase under a picture
ROOM = (12.2, 4.1)              # the picture's room, and its centre
CENTRE = UP * 0.2
STRIP_Y, STRIP_H = 3.35, 0.7
HUES = ("#FFD166", "#5AC8FA", "#FF7A7A", "#4CD98A", "#B79CFF", "#FF9F43", "#48D6C8", "#FF7AC6")


@dataclass
class Panel:
    picture: VMobject | None
    words: str
    color: str | None = None        # none: the next of HUES
    act: Callable | None = None
    keep: bool = False


def phrase_of(words: str, color=WHITE, size: float = WORDS, width: float = 12.8):
    """The words under a picture: one line, or two balanced ones."""
    one = label(words, font_size=size, color=color)
    if one.width <= width:
        return one
    parts = words.split(" ")
    cuts = [k for k in range(1, len(parts)) if " ".join(parts[:k]).replace(r"\$", "").count("$") % 2 == 0
            and " ".join(parts[:k]).count("{") == " ".join(parts[:k]).count("}")]
    k = min(cuts, key=lambda k: abs(len(" ".join(parts[:k])) - len(" ".join(parts[k:]))))
    lines = [parts[:k], parts[k:]]
    while lines[0][-1:] in (["\\"], [""]):         # the wide space of "a: \ b" has no place at a break, and alone it is no TeX
        lines[0].pop()
    while lines[1][:1] in (["\\"], [""]):
        lines[1].pop(0)
    two = VGroup(*[label(" ".join(p), font_size=size, color=color) for p in lines]).arrange(DOWN, buff=0.16)
    if two.width > width:
        two.scale(width / two.width)
    return two


def resize(m, k: float):
    """Scale a picture, its lines too when it shrinks: manim keeps a line as thick as it was, and a small tick or cross
    fills up into a blob."""
    m.scale(k)
    if k < 1:
        for s in m.family_members_with_points():
            w = s.get_stroke_width()
            if w > 2.5:
                s.set_stroke(width=max(2.5, w * k), family=False)
    return m


def fit(m, room=ROOM, at=CENTRE, grow=1.35):
    if getattr(m, "what", None):        # one drawing alone: a wrench on an empty stage is drawn large
        grow = max(grow, 3.0 / max(m.height, 1e-6))
    resize(m, min(room[0] / max(m.width, 1e-6), room[1] / max(m.height, 1e-6), grow))
    return m.move_to(at)


LEAD = 1.8      # seconds of narration before the first bookmark that an empty stage may last


def _bare(scene, tag=None) -> bool:
    """Whether the middle of the stage has nothing on it."""
    for m in scene.mobjects:
        if m is tag or not len(m.get_all_points()) or m.get_bottom()[1] > 2.4 or m.get_top()[1] < -2.3:
            continue
        if any(x.get_fill_opacity() > 0.02 or x.get_stroke_opacity() > 0.02 for x in m.get_family()
               if isinstance(x, VMobject) and len(x.points)):
            return False
    return True


def storyboard(scene, vo, marks, panels: list[Panel], tag=None, strip: bool = True):
    """Film ``panels`` one after another; ``marks`` are bookmarks ("abc"), or a list of them or of the words each panel
    comes in on (["In 1890", "but nobody"]), which leaves the narration, and its translation, as they are.
    When the narration takes a while to reach the first mark and the stage is empty, the first picture is up from the
    start and its words come in on the mark."""
    if len(marks) not in (len(panels), len(panels) - 1):
        raise ValueError(f"{len(panels)} panels, bookmarks {marks!r}: one for each panel, or for each but the first")
    marks = [*([None] * (len(panels) - len(marks))), *marks]
    shown = sum(1 for p in panels if not p.keep)
    pitch = min(1.9, 12.4 / max(shown - 1, 1))
    slot = [np.array([(k - (shown - 2) / 2) * pitch, STRIP_Y, 0]) for k in range(shown)]
    now, words, filed, life = None, None, 0, None
    hue = {id(p): p.color or HUES[k % len(HUES)] for k, p in enumerate(panels)}
    with scene.wide():
        if tag is not None:
            if tag.width > 12.8:
                tag.scale(12.8 / tag.width).to_edge(DOWN, buff=0.12)
            scene.play(FadeIn(tag), run_time=0.4)
        for n, (p, mk) in enumerate(zip(panels, marks)):
            early = n == 0 and not p.keep and mk and vo.mark_time(mk) - vo.elapsed() > LEAD and _bare(scene, tag)
            if mk and not early:
                vo.wait_until(mk)
            if life is not None:
                life.stop(back=p.keep)
            scene.mark(f"panel:{n}/{len(panels)}")
            text = phrase_of(p.words, hue[id(p)]).move_to(DOWN * 2.72)
            out = [FadeOut(words, shift=DOWN * 0.15)] if words is not None else []
            if p.keep:
                scene.play(*out, FadeIn(text, shift=UP * 0.15), run_time=0.7)
            else:
                pic = fit(p.picture)
                if now is not None and strip:
                    k = min(STRIP_H / max(now.height, 1e-6), (pitch - 0.3) / max(now.width, 1e-6))
                    out.append(now.animate.scale(k).move_to(slot[filed]).fade(0.35))
                    filed += 1
                elif now is not None:
                    out.append(FadeOut(now))
                words_in = () if early else (FadeIn(text, shift=UP * 0.15),)
                new = AnimationGroup(enter(scene, pic, 0.8), *words_in, run_time=0.8)
                if out:         # the last picture makes room before the next one lands
                    scene.play(LaggedStart(AnimationGroup(*out, run_time=0.6), new, lag_ratio=0.5))
                else:
                    scene.play(new)
                scene.add(pic, *([] if early else [text]))        # whole again: it came on part by part
                now, life = pic, Life(scene, pic)
                if early:       # a long way in: the picture is up from the start, its words come in on theirs
                    life.start()
                    vo.wait_until(mk)
                    life.stop()
                    scene.play(FadeIn(text, shift=UP * 0.15), run_time=0.5)
            words = text
            for a in (p.act(scene, now) if p.act else ()):
                scene.play(a)
            life.start()
        # (the last picture lives on until the beat ends: clear_scene drops what drives it)


def meanwhile(scene, vo, mark, picture, words: str = "", color=None, also=()):
    """A large picture for what is said before the beat's own drawing has anything to show: up at once, with ``also``
    (the heading, a timeline), and gone when ``mark`` is reached.  A film's first ten seconds are where most viewers
    decide, so they never pass over a title on black."""
    pic = fit(picture)
    text = phrase_of(words, color or HUES[0]).move_to(DOWN * 2.72) if words else VGroup()
    with scene.wide():
        scene.play(enter(scene, pic, 0.8), FadeIn(text, shift=UP * 0.15), *also, run_time=0.8)
        scene.add(pic, text)
        life = Life(scene, pic)
        life.start()
        vo.wait_until(mark)
        life.stop()
        scene.play(FadeOut(pic), FadeOut(text), run_time=0.35)


def under(scene, vo, card, marks, items, until: str, floor: float = -3.0):
    """Pictures in the empty room under ``card`` (already up, near the top) while what it says is being told: ``items`` are
    (picture, a few words, colour), one for each of ``marks``, each in the last one's place, all gone when ``until`` is
    reached, for the beat's own next drawing.  For a page that would hold one card for twenty seconds."""
    beside(scene, vo, (-5.75, 5.75, floor, card.get_bottom()[1] - 0.35), marks, items, until)


def beside(scene, vo, place, marks, items, until: str):
    """:func:`under`, in any empty part of the frame: ``place`` is its ``(left, right, bottom, top)``."""
    from explainer.boards import picture as read

    left, right, floor, top = place
    x, wide, room, now, life = (left + right) / 2, right - left, top - floor, None, None
    with scene.wide():
        for k, (mk, (pic, words, *c)) in enumerate(zip(marks, items, strict=True)):
            text = phrase_of(words, c[0] if c else HUES[k % len(HUES)], 38, wide)
            text.move_to([x, floor + text.height / 2, 0])
            pic = fit(read(pic) if isinstance(pic, str) else pic, (wide, room - text.height - 0.35),
                      [x, (top + text.get_top()[1] + 0.35) / 2, 0])
            if mk:
                vo.wait_until(mk)
            if now is not None:
                life.stop()
                scene.play(FadeOut(now), run_time=0.3)
            scene.play(enter(scene, pic, 0.7), FadeIn(text, shift=UP * 0.12), run_time=0.7)
            scene.add(pic, text)
            now, life = VGroup(pic, text), Life(scene, pic)
            life.start()
        vo.wait_until(until)
        life.stop()
        scene.play(FadeOut(now), run_time=0.35)


# ------------------------------------------------------------------------------------------------- small compositions
def row(*parts, buff=0.7, edge=ORIGIN):
    return VGroup(*parts).arrange(RIGHT, buff=buff, aligned_edge=edge)


def pair(*parts, h=2.0, w=2.8, buff=0.45):
    """Pictures side by side at one size, whatever size each was drawn at; a minus sign stays the size of a sign."""
    def size(m):
        wide = w * 0.32 if hasattr(m, "tex_string") and m.width > 6 * m.height else w
        return min(h / max(m.height, 1e-6), wide / max(m.width, 1e-6))

    return VGroup(*[resize(m, size(m)) for m in parts]).arrange(RIGHT, buff=buff)


def people(n=5, color="#C9D3E0", h=1.4, cols=None, lit=(), other="#3A4454", buff=0.22):
    """A crowd; with ``lit``, those members in the colour and the rest in ``other``."""
    from .industry.draw import person

    return many(lambda k: person(h, color=color if not lit or k in lit else other), n, cols or n, buff)


def note_(words, color=WHITE, size=40, w=None):
    """A slip of paper with a few words on it: a bid, an offer, a rule."""
    t = label(words, font_size=size, color="#0B1014")
    b = RoundedRectangle(corner_radius=0.12, width=max(w or 0, t.width + 0.7), height=t.height + 0.8, stroke_width=0, fill_color=color, fill_opacity=1)
    return VGroup(b, t.move_to(b))


def arrow(w=1.4, color=WHITE):
    return Arrow(LEFT * w / 2, RIGHT * w / 2, buff=0, stroke_width=9, color=color, max_tip_length_to_length_ratio=0.35)


def plot(*curves, w=6.6, h=3.5, names=()):
    """Schematic curves on bare axes: each is (f on 0..1, colour), its values between 0 and 1; ``names`` puts words at
    a place in the same units, ((words, x, y, colour), ...), where x above 1 is beside the axes."""
    g = VGroup(frame_(w, h), *[curve(lambda x, f=f: h * f(x / w), 0.02 * w, w, col, 9) for f, col in curves])
    for words, x, y, col in names:
        t = label(words, font_size=40, color=col).move_to([x * w, y * h, 0])
        g.add(t.shift(RIGHT * (t.width / 2 + 0.15)) if x >= 1 else t)
    return g


def stack(parts, height=3.2, width=2.2, size=36):
    """One bar cut into parts, from the bottom up: each is (words, share, colour), named on the right."""
    total, g, y = sum(v for _, v, _ in parts), VGroup(), 0.0
    for words, v, col in parts:
        h = height * v / total
        b = Rectangle(width=width, height=max(h - 0.05, 0.04), stroke_width=0, fill_color=col, fill_opacity=0.9)
        b.move_to([0, y + h / 2, 0])
        g.add(VGroup(b, label(words, font_size=size, color=col).next_to(b, RIGHT, buff=0.3)) if words else b)
        y += h
    return g


def coins(n=5, h=2.2, color="#F6C453"):
    """A stack of coins you can count."""
    g, each = VGroup(), h / (n + 0.6)
    for k in range(n):
        g.add(RoundedRectangle(corner_radius=min(0.45 * each, 0.2), width=1.5, height=0.86 * each, stroke_width=0,
                               fill_color=interpolate_color(ManimColor(color), ManimColor("#000000"), 0.0 if k % 2 else 0.14), fill_opacity=1)
              .move_to([0.05 * (-1) ** k, k * each, 0]))
    return g


def then(*parts, color=WHITE, buff=0.35):
    """Pictures joined by arrows: this, then that."""
    g = VGroup(parts[0])
    for p in parts[1:]:
        g.add(Arrow(LEFT * 0.6, RIGHT * 0.6, buff=0, stroke_width=8, color=color, max_tip_length_to_length_ratio=0.35), p)
    return g.arrange(RIGHT, buff=buff)


def named(m, words, color=WHITE, size=34, buff=0.25, where=DOWN):
    return VGroup(m, label(words, font_size=size, color=color).next_to(m, where, buff=buff))


def say_(words, color=WHITE, size=90):
    """A number, a word or a formula big enough to be the picture."""
    return label(words, font_size=size, color=color)


def crossed(m, color="#F25F5C", width=12):
    c = m.get_center()
    arrow = m.width > 3 * m.height and not any(hasattr(x, "tex_string") for x in m.get_family())
    if m.width > 3 * m.height and not arrow:       # words: one line through them, not a cross on the middle letters
        d = 0.5 * m.width * RIGHT + 0.3 * m.height * UP
        return VGroup(m, Line(c - 1.06 * d, c + 1.06 * d, stroke_width=width, color=color))
    r = 0.5 * max(min(m.width, m.height), 1.0 if arrow else 0.8)
    return VGroup(m, Line(c + r * (LEFT + UP), c + r * (RIGHT + DOWN), stroke_width=width, color=color),
                  Line(c + r * (LEFT + DOWN), c + r * (RIGHT + UP), stroke_width=width, color=color))


def table_(w=3.0, h=2.0, cols=5, rows=6, head="#5BC98C"):
    """A spreadsheet on light paper (the drawing library's is as dark as the films' background)."""
    from .industry import draw as D

    g = D.spreadsheet(cols, rows, w, h, head=head, fill="#E9EDF3", line="#A9B4C4")
    rng = np.random.default_rng(3)
    cw, rh = w / cols, h / rows
    g.add(*[Line(ORIGIN, RIGHT * cw * rng.uniform(0.3, 0.65), stroke_width=5, color="#7C8AA0")
            .move_to([-w / 2 + cw * (c + 0.5), h / 2 - rh * (r + 0.5), 0]) for r in range(1, rows) for c in range(1, cols)])
    return g


def city(w=4.4, seed=4, lit=0.45):
    """A skyline at dusk, light enough to see on the films' background."""
    from .industry import draw as D

    g = D.skyline(w, seed)
    g[0].set_fill("#52658A", 1)
    g.windows.set_fill("#38476A", 1)
    D.light(g.windows, lit, off="#38476A")
    return g


def tower(w=1.4, lit=0.6, **kw):
    """An office tower, light enough to see on the films' background."""
    from .industry import draw as D

    g = D.office_tower(w, **kw)
    seen = set(map(id, g.windows.get_family()))
    for m in g.get_family():
        if id(m) not in seen and m.fill_opacity and m.fill_color.to_hex() in ("#1E2633", "#2A3446", "#232C3B", "#1A2130"):
            m.set_fill("#52658A", 1)
    g.windows.set_fill("#38476A", 1)
    D.light(g.windows, lit, off="#38476A")
    return g


def door(h=2.8, color="#C98A4B"):
    """A plain door, ajar on a lit room."""
    w = 0.52 * h
    frame = Rectangle(width=w, height=h, stroke_width=10, stroke_color="#8A5A2B", fill_color="#FFE9A8", fill_opacity=1)
    leaf = Polygon([-w / 2, -h / 2, 0], [-w / 2, h / 2, 0], [0.12 * w, 0.42 * h, 0], [0.12 * w, -0.58 * h, 0], stroke_width=0,
                   fill_color=color, fill_opacity=1)
    return VGroup(frame, leaf, Circle(radius=0.028 * h, stroke_width=0, fill_color="#F6C453", fill_opacity=1).move_to([0.0, -0.06 * h, 0]))


def many(make, n, cols, buff=0.2):
    g = VGroup(*[make(k) for k in range(n)])
    return g.arrange_in_grid(rows=-(-n // cols), cols=cols, buff=buff)


def bars(items, height=3.0, width=1.1, buff=0.9, top=None, size=34):
    """Labelled bars to one scale: items are (value, what it says above, what it is, colour)."""
    top = top or max(abs(v) for v, *_ in items)
    g = VGroup()
    for v, says, name, col in items:
        b = Rectangle(width=width, height=max(height * abs(v) / top, 0.04), stroke_width=0, fill_color=col, fill_opacity=0.95)
        g.add(b)
    g.arrange(RIGHT, buff=buff, aligned_edge=DOWN)
    out = VGroup()
    for b, (v, says, name, col) in zip(g, items):
        one = VGroup(b)
        if says:
            one.add(label(says, font_size=size + 4, color=col).next_to(b, UP, buff=0.15))
        if name:
            one.add(label(name, font_size=size - 4, color="#C9D3E0").next_to(b, DOWN, buff=0.2))
        out.add(one)
    return out


def donut(p, color, r=1.35, says=None, width=34):
    g = VGroup(Arc(radius=r, start_angle=PI / 2, angle=-2 * PI * 0.9999, stroke_width=width, color="#2E3645"),
               Arc(radius=r, start_angle=PI / 2, angle=-2 * PI * min(p, 0.9999), stroke_width=width, color=color))
    return VGroup(g, label(says or rf"{100 * p:.0f}\%", font_size=52, color=color))


def sheet(assets, liabilities, unit=0.036, width=2.5, size=30):
    """A balance sheet to scale: what is owned on the left, what is owed on the right; each part is (name, amount, colour);
    an empty name draws the block alone.
    A negative last amount (equity) is drawn as the hole it is, below the line."""
    def column(parts, x):
        g, y = VGroup(), 0.0
        for name, v, col in parts:
            h = max(abs(v) * unit, 0.05)
            b = Rectangle(width=width, height=h, stroke_width=0 if v >= 0 else 3, stroke_color=col, fill_color=col,
                          fill_opacity=0.9 if v >= 0 else 0.15)
            b.move_to([x, (y + h / 2) if v >= 0 else -h / 2, 0])
            one = VGroup(b)
            if name:
                t = label(rf"{name} {abs(v):g}" if v >= 0 else rf"{name} $-${abs(v):g}", font_size=size, color=col)
                one.add(t.next_to(b, LEFT if x < 0 else RIGHT, buff=0.25))
            g.add(one)
            if v >= 0:
                y += h + 0.03
        return g
    base = Line([-width - 0.25, -0.03, 0], [width + 0.25, -0.03, 0], stroke_width=4, color="#C9D3E0")
    return VGroup(column(assets, -width / 2 - 0.08), column(liabilities, width / 2 + 0.08), base)


def curve(f, x0, x1, color=WHITE, width=8, n=200):
    m = VMobject(stroke_color=color, stroke_width=width, joint_type=LineJointType.ROUND)
    return m.set_points_as_corners([np.array([x, f(x), 0]) for x in np.linspace(x0, x1, n)])


def fitted(misses: str = "v"):
    """A cloud with a line through it and its misses drawn: up and down ("v"), side to side ("h") or straight across ("p").
    The line is the one that makes those misses' squares smallest."""
    x = np.array([-2.6, -1.9, -1.5, -0.8, -0.3, 0.3, 0.7, 1.4, 2.0, 2.7])
    y = np.array([-0.4, -1.5, -0.2, -1.0, 0.6, -0.5, 0.9, 0.0, 1.5, 0.6])
    x, y = x - x.mean(), y - y.mean()
    sxx, syy, sxy = x @ x, y @ y, x @ y
    m = {"v": sxy / sxx, "h": syy / sxy, "p": (syy - sxx + np.hypot(syy - sxx, 2 * sxy)) / (2 * sxy)}[misses]
    foot = {"v": (x, m * x), "h": (y / m, y), "p": ((x + m * y) / (1 + m * m), m * (x + m * y) / (1 + m * m))}[misses]
    end = min(3.1, 2.1 / abs(m))
    return VGroup(Line([-3.4, -2.1, 0], [3.4, -2.1, 0], color="#4A5568", stroke_width=6),
                  Line([-3.4, -2.1, 0], [-3.4, 2.1, 0], color="#4A5568", stroke_width=6),
                  *[Line([a, b, 0], [c, d, 0], color="#FF7A7A", stroke_width=7) for a, b, c, d in zip(x, y, *foot)],
                  Line([-end, -end * m, 0], [end, end * m, 0], color="#FFD166", stroke_width=10),
                  *[Dot([a, b, 0], radius=0.13, color="#5AC8FA") for a, b in zip(x, y)])


def frame_(w, h, color="#4A5568"):
    """A bare pair of axes for a schematic curve, its corner at the origin."""
    return VGroup(Line([0, 0, 0], [w, 0, 0], stroke_width=5, color=color), Line([0, 0, 0], [0, h, 0], stroke_width=5, color=color))


def bubble(words, color=WHITE, size=36):
    t = label(words, font_size=size, color=color)
    b = RoundedRectangle(corner_radius=0.25, width=t.width + 0.7, height=t.height + 0.55, stroke_color=color, stroke_width=4)
    return VGroup(b, t.move_to(b), Dot(b.get_corner(DOWN + LEFT) + RIGHT * 0.35 + DOWN * 0.18, radius=0.09, color=color))


def draw_in(*ms, run_time=1.2):
    """An ``act``: draw these after the picture is up."""
    return lambda scene, pic: [Create(m, run_time=run_time) for m in ms]


def pic(name, h=3.4):
    """One of the bold flat pictures the thumbnails use (``explainer/thumbs.py``)."""
    from . import thumbs

    m = thumbs.PICTURES[name]()
    m.what = name
    return m.scale(h / max(m.height, 1e-6))


def numbers(scene, vo, items, marks, closing: str = "", at=None):
    """A few numbers side by side, each arriving on its own words: items are (picture, the number, a few words). ``closing``
    is what they add up to, said at the bookmark ``at``."""
    w = 13.4 / len(items)
    cards = VGroup()
    for k, (m, big, words) in enumerate(items):
        x, col = (k - (len(items) - 1) / 2) * w, HUES[k % len(HUES)]
        n = label(big, font_size=88, color=col)
        n.scale(min(1, (w - 0.4) / n.width)).move_to([x, 0.05, 0])
        t = phrase_of(words, WHITE, 34, w - 0.35)
        cards.add(VGroup(fit(m, (w - 0.9, 1.9), np.array([x, 1.95, 0])), n, t.move_to([x, -0.75 - t.height / 2, 0])))
    with scene.wide():
        for k, c in enumerate(cards):
            vo.wait_until(marks[k])
            scene.mark(f"tile:{k}/{len(cards)}")
            scene.play(enter(scene, c[0], 0.7), FadeIn(c[2]), run_time=0.7)
            scene.play(FadeIn(c[1], scale=1.6), run_time=0.5)
            scene.add(c)
            Life(scene, c[0]).start()
        if closing:
            vo.wait_until(at)
            scene.play(FadeIn(phrase_of(closing, HUES[0]).move_to(DOWN * 2.9), shift=UP * 0.15), run_time=0.8)


def mosaic(scene, items, cols: int = 4, run_time: float = 46.0, top: float = 2.65, size: int = 28,
           vo=None, marks=()):
    """The recap as a wall of pictures, one arriving for each thing the narrator lists: items are (picture, words, colour).

    With `vo` and `marks` (a bookmark, or the first words of its line, for each item) a picture waits for its own words;
    else they share `run_time`."""
    rows = -(-len(items) // cols)
    w, h = 13.4 / cols, (top + 3.75) / rows
    tiles = []
    for k, (m, words, col) in enumerate(items):
        here = min(cols, len(items) - k // cols * cols)      # a short last row stands in the middle
        at = np.array([(k % cols - (here - 1) / 2) * w, top - h * (k // cols + 0.5), 0])
        t = phrase_of(words, col, size, w - 0.3)
        t.move_to(at + DOWN * (h / 2 - 0.12 - t.height / 2))
        fit(m, (w - 0.7, h - t.height - 0.5), at + UP * (t.height / 2 + 0.05))
        drawn = all(isinstance(x, VMobject) for x in m.get_family())        # a bitmap is neither dimmed nor moved
        tiles.append(VGroup(m, t) if drawn else Group(m, t))
    each = 0.8 if marks else run_time / len(items)
    with scene.wide():
        life = None
        for k, tile in enumerate(tiles):
            if marks:
                vo.wait_until(marks[k])
            if life is not None:
                life.stop(back=False)
            dim = [tiles[k - 1][0].animate.fade(0.45)] if k and isinstance(tiles[k - 1], VGroup) else []     # as it stands now, not as it was before the wait
            scene.mark(f"tile:{k}/{len(tiles)}")
            come = enter(scene, tile[0], min(0.8, each)) if isinstance(tile, VGroup) else FadeIn(tile[0])
            scene.play(come, FadeIn(tile[1], shift=UP * 0.1), *dim, run_time=min(0.8, each))
            scene.add(tile)
            life = Life(scene, tile[0] if isinstance(tile, VGroup) else VGroup()).start()
            if each > 0.85 and not marks:
                scene.wait(each - 0.8)
        life.stop(back=False)
        scene.mark("recap")
        drawn = [t for t in tiles if isinstance(t, VGroup)]
        if up := [t[0].animate.fade(-0.8) for t in drawn if t is not tiles[-1]]:
            scene.play(*up, run_time=0.6)
        for t in drawn:         # and the whole wall comes to life
            Life(scene, t[0]).start()

"""What every *Industry, Built* scene shares: text in the series' face, the cards, the stamps, money formatting.

    from explainer.industry.kit import *

* :func:`T` is all on-screen text (Inter, the series' face); :func:`money` and :func:`say_money` give the same amount
  for the screen and for the narrator;
* :func:`part_title` opens a film; :func:`chapter` is the narrated chapter card, with the five questions along its
  foot and the ones this chapter answers lit;
* :func:`source` and :func:`as_of` stamp a frame with where its figures come from and the date they describe; every
  frame with a market figure carries both (SYLLABUS §1, item 7).
"""

from __future__ import annotations

from contextlib import contextmanager

from manim import (DL, DOWN, DR, LEFT, ORIGIN, RIGHT, UL, UP, UR, BOLD, NORMAL, Circle, FadeIn, Line,
                   RoundedRectangle, Text, VGroup, config)

from explainer.industry import PARTS, QUESTION_SHORT, QUESTIONS, SERIES_EN, act_of
from explainer.industry.style import BACKGROUND, FONT, FONT_DISPLAY, I, REGION, REGION_NAME

config.background_color = BACKGROUND

__all__ = ["T", "TB", "money", "money_short", "say_money", "say_bn", "pct", "say_pct", "part_title", "chapter",
           "source", "as_of", "estimate_tag", "pill", "I", "REGION", "REGION_NAME", "FONT", "question_strip",
           "big_number", "caption", "PARTS", "BACKGROUND"]


def T(text: str, size: float = 28, color: str = I.TEXT, weight=NORMAL, font: str = FONT, **kw):
    """On-screen text in the repo's LaTeX face (escaped, so plain strings with $ and % are safe).  ``size`` is a font
    size in manim's units (body text 24-32); ``slant="ITALIC"`` sets it in italics."""
    from explainer.industry.draw import tx
    return tx(text, size, color, bold=(weight == BOLD), italic=(kw.get("slant") == "ITALIC"))


def TB(text: str, size: float = 28, color: str = I.TEXT, **kw):
    return T(text, size, color, weight=BOLD, **kw)


def money(x: float, digits: int = 0) -> str:
    """$1,099 / $0.11 / -$600 for the screen."""
    s = f"${abs(x):,.{digits}f}"
    return ("-" if x < 0 else "") + s


def money_short(x_bn: float, digits: int = 1) -> str:
    """$254.1bn for amounts given in billions."""
    return f"${x_bn:,.{digits}f}bn"


def say_money(x: float) -> str:
    """For the narrator: 1099 -> '1,099 dollars'; 0.11 -> '11 cents'; 3.70 -> '3 dollars 70'."""
    if abs(x) < 1:
        return f"{round(abs(x) * 100):d} cents"
    d = int(round(abs(x) * 100)) // 100
    c = int(round(abs(x) * 100)) % 100
    words = f"{d:,} dollar{'s' if d != 1 else ''}" + (f" {c:02d}" if c else "")
    return ("minus " if x < 0 else "") + words


def say_bn(x_bn: float, digits: int = 1) -> str:
    """For the narrator: 254.098 -> '254.1 billion dollars'."""
    v = f"{x_bn:,.{digits}f}".rstrip("0").rstrip(".") if digits else f"{x_bn:,.0f}"
    return f"{v} billion dollars"


def pct(x: float, digits: int = 0, sign: bool = False) -> str:
    s = f"{100 * x:+.{digits}f}" if sign else f"{100 * x:.{digits}f}"
    return s + "%"


def say_pct(x: float, digits: int = 0) -> str:
    v = round(100 * x, digits)
    s = f"{abs(v):.{digits}f}" if digits else f"{abs(v):.0f}"
    return ("minus " if v < 0 else "") + f"{s} percent"


def caption(text: str, size: float = 22, color: str = I.DIM) -> Text:
    return T(text, size, color)


def big_number(text: str, size: float = 96, color: str = I.MONEY):
    return T(text, size, color, weight=BOLD)


def pill(text: str, color: str = I.TEXT, region: str | None = None, size: float = 20, fill: str = I.PANEL,
         pad=(0.22, 0.12), stroke: str | None = None) -> VGroup:
    """A company's name in a rounded tag, with a dot in its region's colour when ``region`` is given."""
    t = T(text, size, color)
    parts = [t]
    if region:
        d = Circle(radius=0.07 * size / 20, fill_color=REGION[region], fill_opacity=1, stroke_width=0)
        d.next_to(t, LEFT, buff=0.1)
        parts.insert(0, d)
    g = VGroup(*parts)
    box = RoundedRectangle(corner_radius=0.12, width=g.width + 2 * pad[0], height=g.height + 2 * pad[1],
                           fill_color=fill, fill_opacity=1, stroke_color=stroke or I.EDGE, stroke_width=1.2)
    box.move_to(g)
    return VGroup(box, g)


# older spellings of the five keys used by some chapter cards
LIT_ALIAS = {"sold": "unit", "made": "make", "cost": "make", "cycle": "change", "state": "change", "next": "change",
             "who": "moat", "map": "moat"}


def question_strip(lit=(), size: float = 17, width: float = 12.6) -> VGroup:
    """The five questions in a row; those in ``lit`` (keys of :data:`QUESTIONS`) are lit gold."""
    lit = {LIT_ALIAS.get(k, k) for k in lit}
    cells = VGroup()
    for k, _ in QUESTIONS:
        on = k in lit
        dot = Circle(radius=0.07, fill_color=I.ACCENT if on else I.FAINT, fill_opacity=1, stroke_width=0)
        t = T(QUESTION_SHORT[k], size, I.TEXT if on else I.FAINT)
        cells.add(VGroup(dot, t).arrange(RIGHT, buff=0.12))
    cells.arrange(RIGHT, buff=0.55)
    if cells.width > width:
        cells.scale_to_fit_width(width)
    return cells


def part_title(part: int, question: str, subtitle: str = "") -> VGroup:
    """The film's title card: series, act, part number and name, and the question the part answers."""
    act = act_of(part)
    series = T(SERIES_EN.upper(), 22, I.DIM).set_opacity(0.9)
    actl = T(f"Act {act[0]} · {act[1]}", 22, I.DIM)
    top = VGroup(series, actl).arrange(RIGHT, buff=0.5)
    num = T(f"Part {part}", 34, I.ACCENT, weight=BOLD)
    name = T(PARTS[part], 86, I.TEXT, weight=BOLD)
    if name.width > 12.5:
        name.scale_to_fit_width(12.5)
    rule = Line(LEFT * 3.2, RIGHT * 3.2, color=I.ACCENT, stroke_width=2)
    q = T(question, 30, I.TEXT, slant="ITALIC")
    if q.width > 12.2:
        q.scale_to_fit_width(12.2)
    g = VGroup(top, num, name, rule, q).arrange(DOWN, buff=0.36)
    if subtitle:
        g.add(T(subtitle, 22, I.DIM).next_to(g, DOWN, buff=0.3))
    return g.move_to(ORIGIN)


def _caller_part_info(depth: int = 2):
    """The calling part's question (its ``ASK``) and how many numbered chapters its manifest has."""
    import importlib
    import inspect
    import re
    ask, total = None, None
    try:
        fr = inspect.stack()[depth].frame
        g = fr.f_globals
        ask = g.get("ASK")
        pkg = g.get("__name__", "").rsplit(".", 1)[0]
        man = importlib.import_module(pkg + ".manifest")
        total = sum(1 for sc in man.SCENES if len(sc) > 2 and re.match(r"\s*\d+\.", str(sc[2])))
    except Exception:
        pass
    return ask, (total or None)


def progress_row(n: int, total: int, width: float = 5.6) -> VGroup:
    """The film's chapters as pips on a line: those done filled, this one ringed in gold; ``.marker`` sits on the last
    chapter done and ``.here`` is where it travels to."""
    total = max(total, n)
    step = min(0.62, width / max(total - 1, 1))
    xs = [(-(total - 1) / 2 + i) * step for i in range(total)]
    line = Line([xs[0], 0, 0], [xs[-1], 0, 0], stroke_color=I.EDGE, stroke_width=2)
    done = Line([xs[0], 0, 0], [xs[n - 1], 0, 0], stroke_color=I.ACCENT, stroke_width=2.5, stroke_opacity=0.6)
    pips = VGroup()
    for i, x in enumerate(xs):
        k = i + 1
        on = k < n
        pips.add(Circle(radius=0.075 if k != n else 0.11, fill_color=I.ACCENT if on else I.PANEL,
                        fill_opacity=0.9 if on else 1, stroke_color=I.ACCENT if k <= n else I.FAINT,
                        stroke_width=2).move_to([x, 0, 0]))
    nums = VGroup(*[T(str(i + 1), 13, I.ACCENT if i + 1 == n else I.FAINT).next_to(p, DOWN, buff=0.1)
                    for i, p in enumerate(pips)])
    marker = Circle(radius=0.055, fill_color=I.TEXT, fill_opacity=1, stroke_width=0).move_to([xs[max(n - 2, 0)], 0, 0])
    g = VGroup(line, done if n > 1 else VGroup(), pips, nums)
    g.marker, g.here = marker, pips[n - 1]
    return g


def chapter(scene, part: int, n: int, title: str, question: str, say: str, lit=(), hold: float = 0.0, ask=None,
            total=None):
    """The narrated chapter card: number, title, the chapter's own question, the five questions with ``lit`` lit; above
    them the part's own question (the film's running mystery) and below them the chapters as a progress row, a marker
    travelling from the last chapter to this one."""
    from manim import Create, LaggedStart, Write
    a, t = _caller_part_info()
    ask = ask if ask is not None else a
    total = total if total is not None else t
    corner = T(f"Part {part} · {PARTS[part]}", 18, I.FAINT).to_corner(UL, buff=0.35)
    num = T(f"Chapter {n}" if isinstance(n, int) else str(n), 28, I.ACCENT, weight=BOLD)
    ttl = T(title, 66, I.TEXT, weight=BOLD)
    if ttl.width > 12.4:
        ttl.scale_to_fit_width(12.4)
    q = T(question, 28, I.DIM, slant="ITALIC")
    if q.width > 12.0:
        q.scale_to_fit_width(12.0)
    body = VGroup(num, ttl, q).arrange(DOWN, buff=0.38).move_to(UP * 0.35)
    strip = question_strip(lit).to_edge(DOWN, buff=0.55)
    top = VGroup()
    if ask:
        lab = T("THE QUESTION", 14, I.ACCENT, weight=BOLD)
        aq = T(ask, 19, I.DIM, slant="ITALIC")
        if aq.width > 10.5:
            aq.scale_to_fit_width(10.5)
        top = VGroup(lab, aq).arrange(RIGHT, buff=0.3).to_edge(UP, buff=0.75)
        body.shift(DOWN * 0.15)
    prog = VGroup()
    if isinstance(n, int) and total and total >= 2 and n <= total:
        prog = progress_row(n, total).next_to(strip, UP, buff=0.42)
        if prog.get_top()[1] > body.get_bottom()[1] - 0.25:
            prog.shift(DOWN * (prog.get_top()[1] - body.get_bottom()[1] + 0.25))
    with scene.voiceover(say) as vo:
        scene.play(FadeIn(corner), FadeIn(top, shift=DOWN * 0.12), FadeIn(strip, shift=UP * 0.1), run_time=0.6)
        scene.play(FadeIn(num, scale=0.6), Write(ttl), FadeIn(q, shift=UP * 0.15), run_time=1.3)
        if len(prog):
            scene.play(LaggedStart(Create(prog[0]), FadeIn(prog[2]), FadeIn(prog[3]), lag_ratio=0.25),
                       FadeIn(prog.marker), run_time=0.8)
            done = prog[1]
            anims = [prog.marker.animate.move_to(prog.here)]
            if len(done.get_points()):
                anims.append(Create(done))
            scene.play(*anims, run_time=0.8)
            scene.play(prog.here.animate.set_fill(I.ACCENT, opacity=1), run_time=0.4)
    if hold:
        scene.wait(hold)
    scene.clear_scene(shift=LEFT * 0.6, run_time=0.7)


def source(text: str, corner=DL, size: float = 15) -> Text:
    """Where the figures on screen come from, small and grey, in a corner."""
    t = T("Source: " + text if not text.lower().startswith(("source", "computed", "estimate", "illustrative"))
          else text, size, I.FAINT)
    if t.width > 9.0:
        t.scale_to_fit_width(9.0)
    return t.to_corner(corner, buff=0.28)


def as_of(text: str, corner=UR, size: float = 16) -> VGroup:
    """The date the figures describe, as a small boxed stamp."""
    t = T(text, size, I.ACCENT)
    box = RoundedRectangle(corner_radius=0.08, width=t.width + 0.3, height=t.height + 0.18, stroke_color=I.ACCENT,
                           stroke_width=1, fill_opacity=0)
    box.move_to(t)
    return VGroup(box, t).to_corner(corner, buff=0.28)


def estimate_tag(text: str = "estimate: this film's model, with its range", corner=DR, size: float = 15) -> Text:
    return T(text, size, I.CHANNEL).to_corner(corner, buff=0.28)


# --------------------------------------------------------------------------------------------------------- the scene
from manim import MovingCameraScene as _MovingCameraScene  # noqa: E402

from explainer.voiceover import VoiceoverScene as _VoiceoverScene  # noqa: E402


class IndustryScene(_VoiceoverScene, _MovingCameraScene):
    """Every *Industry, Built* scene.  It films through a moving camera so that narration is never spoken over a frozen
    frame: a wait of more than a moment becomes a slow push-in (the camera closes in by a few per cent, the
    documentary's slow zoom, and on a long beat eases back out and in again), which leaves every object where the scene put it, so hand-placed arrows and labels stay
    aligned.  Between beats the frame slides away to the left, and the camera returns to its place."""

    DRIFT_RATE = 0.0035      # share of the frame closed in per second of narration
    DRIFT_MAX = 0.025        # at most this much per beat, so nothing near the edge leaves the frame

    def __init__(self, **kw):
        # A MovingCameraScene, not only a scene with a MovingCamera: manim redraws the still objects while the frame
        # moves only for the former, and without it the push-in renders as a frozen picture.
        super().__init__(**kw)
        self._drift = 0.0
        self._dir = 1

    PACE = 2.5           # a reveal inside narration may run up to this many times its written length,
    PACE_SHARE = 0.5     # using at most this share of the time left before the next bookmark,
    PACE_EXTRA = 3.0     # and at most this many seconds longer
    QUICK = frozenset({"FadeIn", "FadeOut", "Flash", "Indicate", "Circumscribe", "Wiggle", "Wait", "FocusOn",
                       "ApplyWave", "Blink"})

    def _frame(self):
        return getattr(self.camera, "frame", None)

    @contextmanager
    def voiceover(self, *a, **k):
        with super().voiceover(*a, **k) as tr:
            prev, self._vo = getattr(self, "_vo", None), tr
            try:
                yield tr
            finally:
                self._vo = prev

    def play(self, *anims, **kw):
        """Inside narration, a reveal is paced to the narration: one written to take a second, followed by six seconds
        of talk before the next bookmark, is given up to two and a half times as long, so the drawing goes on while it is explained.
        It always ends before the next bookmark (it takes at most ``PACE_SHARE`` of the time left), so the bookmarks
        that time a scene keep their sync.  Plain fades and quick emphases keep their own speed."""
        tr = getattr(self, "_vo", None)
        fr = self._frame()
        if tr is None or not anims or (fr is not None and all(getattr(a, "mobject", None) is fr for a in anims)):
            return super().play(*anims, **kw)
        from manim.animation.animation import Animation, prepare_animation
        try:
            anims = tuple(prepare_animation(a) for a in anims)
        except Exception:
            return super().play(*anims, **kw)
        if all(type(a).__name__ in self.QUICK for a in anims):
            return super().play(*anims, **kw)
        rt = kw.get("run_time") or max((a.run_time for a in anims if isinstance(a, Animation)), default=1.0)
        if not rt or rt < 0.3:
            return super().play(*anims, **kw)
        el = tr.elapsed()
        ahead = [t for t in (tr.mark_time(m) for m in tr.marks) if t > el + 0.05]
        gap = (min(ahead) if ahead else tr.duration) - el
        new = min(rt * self.PACE, rt + self.PACE_EXTRA, max(rt, self.PACE_SHARE * gap))
        if new > rt + 0.05:
            f = new / rt
            if kw.get("run_time"):
                kw["run_time"] = new
            else:
                for a in anims:
                    if isinstance(a, Animation):
                        a.run_time *= f
        return super().play(*anims, **kw)

    def wait(self, duration: float = 1.0, stop_condition=None, frozen_frame=None):
        from manim import rate_functions
        fr = self._frame()
        if fr is not None and duration >= 0.7 and stop_condition is None and any(m is not fr for m in self.mobjects):
            # the camera breathes: in to DRIFT_MAX, then slowly back out to where it started, and in again, so a long
            # beat never comes to rest on a frozen frame
            if self._dir > 0 and self.DRIFT_MAX - self._drift <= 0.002:
                self._dir = -1
            elif self._dir < 0 and self._drift <= 0.002:
                self._dir = 1
            left = self.DRIFT_MAX - self._drift if self._dir > 0 else self._drift
            f = min(self.DRIFT_RATE * duration, left)
            self._drift += self._dir * f
            k = 1 - f if self._dir > 0 else 1 / (1 - f)
            self.play(fr.animate(rate_func=rate_functions.linear).scale(k), run_time=duration)
            if fr in self.mobjects:
                self.mobjects.remove(fr)
            return
        super().wait(duration, stop_condition=stop_condition, frozen_frame=frozen_frame)

    def clear_scene(self, *keep, extra=(), run_time: float = 1.0, shift=None):
        fr = self._frame()
        if fr is not None and fr in self.mobjects:
            self.mobjects.remove(fr)
        super().clear_scene(*keep, extra=extra, run_time=run_time, shift=LEFT * 0.6 if shift is None else shift)
        if fr is not None:
            from manim import config
            fr.set(width=config.frame_width).move_to(ORIGIN)
            self._drift = 0.0
        self._dir = 1

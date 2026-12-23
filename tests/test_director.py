"""The camera director (explainer/director.py): its shots are clean, and it stands back when it should."""

from __future__ import annotations

import ast
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("manim")
from manim import (DOWN, LEFT, RIGHT, UP, Circle, Create, FadeIn, FadeOut, MovingCameraScene, Rectangle, RoundedRectangle, Text,  # noqa: E402
                   ValueTracker, VGroup, tempconfig)

from explainer import director as d  # noqa: E402

NONE = np.zeros((0, 4))
ROOT = Path(__file__).resolve().parents[1]


def inside(b, shot, pad=0.0):
    cx, cy, w = shot
    h = w * 9 / 16
    return b[0] >= cx - w / 2 + pad and b[1] <= cx + w / 2 - pad and b[2] >= cy - h / 2 + pad and b[3] <= cy + h / 2 - pad


def cut(b, shot):
    cx, cy, w = shot
    h = w * 9 / 16
    out = b[1] <= cx - w / 2 or b[0] >= cx + w / 2 or b[3] <= cy - h / 2 or b[2] >= cy + h / 2
    return not out and not inside(b, shot, -1e-6)


def test_goes_in_on_a_small_thing_and_stays_in_the_picture():
    t = (4.0, 6.0, 2.0, 2.4)
    shot = d.best_shot(t, np.array([t]), NONE)
    assert shot is not None and inside(t, shot, 0.1)
    cx, cy, w = shot
    assert w == pytest.approx(d.FRAME_W / 1.6)
    assert abs(cx) + w / 2 <= d.FRAME_W / 2 + 1e-6 and abs(cy) + w * 9 / 32 <= 4 + 1e-6


def test_never_cuts_a_line_of_text_or_a_card():
    rng = np.random.default_rng(5)
    taken = 0
    for _ in range(300):
        c = np.c_[rng.uniform(-5, 5, 6), rng.uniform(-3, 3, 6)]
        half = np.c_[rng.uniform(0.3, 2, 6), np.full(6, 0.15)]
        text = np.c_[c[:, 0] - half[:, 0], c[:, 0] + half[:, 0], c[:, 1] - 0.15, c[:, 1] + 0.15]
        cards = np.array([[-6.8, -2.6, -2.2, 1.2], [2.6, 6.8, -2.2, 1.2]])
        shot = d.best_shot(tuple(text[0]), text, cards, cards=cards)
        if shot is None:
            continue
        taken += 1
        assert not any(cut(b, shot) for b in text)
        for k in cards:
            holds = not (k[1] <= text[0][0] or k[0] >= text[0][1] or k[3] <= text[0][2] or k[2] >= text[0][3])
            assert holds or not cut(k, shot)
    assert taken > 60


def test_a_shot_does_not_run_through_a_person():
    from manim import Circle as C

    person = VGroup(C(0.2, fill_opacity=1), Rectangle(width=0.7, height=0.4, fill_opacity=1)).arrange(DOWN, buff=0.04)
    people = VGroup(*[person.copy().move_to(RIGHT * x + UP * 1.5) for x in (-6, -4, -2, 2, 4, 6)])
    solid = d.solids([people])
    assert len(solid) == 6      # a head and its shoulders are one drawing
    for x in np.linspace(-3, 3, 13):
        t = (x - 1.5, x + 1.5, -0.2, 0.1)
        shot = d.best_shot(t, np.array([t]), d.units([people])[1], solid=solid)
        assert shot is None or not any(cut(b, shot) for b in solid)


def test_a_field_of_dots_is_not_a_set_of_drawings():
    from manim import Dot

    assert not len(d.solids([VGroup(*[Dot([x, y, 0]) for x in np.linspace(-6, 6, 25) for y in np.linspace(-3, 3, 20)])]))


def test_a_picture_is_not_left_for_words():
    chart, words = (-6.0, 1.0, -3.0, 3.0), (3.5, 6.5, 2.0, 2.4)
    wide = d.best_shot(words, np.array([words]), np.array([chart]), wordy=True)
    assert wide is None or not cut(chart, wide)


def test_a_tag_that_travels_never_covers_anything():
    t, tag = (-3.0, 3.0, -2.9, -2.5), (-6.8, -3.0, -3.8, -3.55)
    shot = d.best_shot(t, np.array([t]), NONE, pins=[tag])
    if shot:
        k = shot[2] / d.FRAME_W
        x0, x1, y0, y1 = shot[0] + tag[0] * k, shot[0] + tag[1] * k, shot[1] + tag[2] * k, shot[1] + tag[3] * k
        assert x1 < t[0] or x0 > t[1] or y1 < t[2] or y0 > t[3]


def test_units_tells_words_marks_and_cards_apart():
    text, marks, cards = d.units([VGroup(Text("a line of words"), Circle(), Rectangle(width=4, height=2)),
                                  RoundedRectangle(width=0.5, height=0.5, corner_radius=0.1)])
    assert (len(text), len(marks), len(cards)) == (1, 3, 1)


class Line:
    """A line of narration with bookmarks, spoken on the scene's own clock."""

    def __init__(self, scene, duration, marks):
        self.scene, self.duration, self.marks, self.t0 = scene, duration, marks, scene.renderer.time

    def elapsed(self):
        return self.scene.renderer.time - self.t0

    def mark_time(self, m):
        return self.marks[m]


def film(body, monkeypatch=None):
    class S(d.Directed, d.VoiceoverScene, MovingCameraScene):
        def construct(self):
            body(self)

    with tempconfig({"dry_run": True, "quality": "low_quality", "disable_caching": True, "verbosity": "ERROR"}):
        s = S()
        s.render()
    return s


def test_a_group_of_entrances_is_seen_whole():
    """manim leaves introducers out of a LaggedStart's own mobject; the shot must still hold what they bring on."""
    from manim import LaggedStart

    def body(self):
        cards = [RoundedRectangle(width=4.3, height=3.4, corner_radius=0.1).move_to(RIGHT * x) for x in (-4.6, 0, 4.6)]
        self._vo = Line(self, 14.0, {"a": 5.0, "b": 11.0})
        self.play(LaggedStart(FadeIn(cards[0])))
        self.wait(4)
        self.play(LaggedStart(FadeIn(cards[1])))
        self.wait(5)
        self.play(LaggedStart(FadeIn(cards[2])))
        self.seen = [self._in_frame([d.box(c)], margin=0.0) for c in cards]

    assert all(film(body).seen)


def words(at):
    return Text("some small words", font_size=20).move_to(at)


def reveal(self, *mobs, hold=6.0):
    self._vo = Line(self, 100.0, {})
    for m in mobs:
        self.play(FadeIn(m))
        self.wait(hold)
    self._vo = None


def test_first_reveal_is_wide_then_it_goes_in():
    def body(self):
        reveal(self, words(LEFT * 4 + UP * 2), words(RIGHT * 4 + DOWN * 2))
        self.end = self._frame().width
        self.clear_scene()

    s = film(body)
    assert s.end < d.FRAME_W - 1 and [x["zoom"] for x in s.shots][0] > 1.1
    assert s._is_home()


def test_the_wide_shot_is_wide_even_after_a_close_beat():
    def body(self):
        reveal(self, words(LEFT * 4 + UP * 2), words(RIGHT * 4 + DOWN * 2))
        self.close = not self._is_home()
        with self.wide():
            self.play(FadeIn(Circle()))
            self.back = self._is_home()

    s = film(body)
    assert s.close and s.back


@pytest.mark.parametrize("why", ["wide_shot", "tracker", "held", "switched off", "environment"])
def test_it_stands_back(why, monkeypatch):
    if why == "environment":
        monkeypatch.setenv("EXPLAINER_DIRECTOR", "0")

    def body(self):
        a, b = words(LEFT * 4 + UP * 2), words(RIGHT * 4 + DOWN * 2)
        self.DIRECT = why != "switched off"
        if why == "wide_shot":
            a.wide_shot = True
        if why == "held":
            with self.wide():
                reveal(self, a, b)
        elif why == "tracker":
            t = ValueTracker(0)
            self.add(a)
            self._vo = Line(self, 100.0, {})
            self.play(t.animate.set_value(1))
        else:
            reveal(self, a, b)

    s = film(body)
    assert not s.shots and s._is_home()


def test_a_shot_of_a_table_keeps_the_heads_of_its_columns():
    def body(self):
        rows = VGroup(*[VGroup(*[Text(f"{10 * i + j}", font_size=22).move_to([j - 5, 2.6 - 0.7 * i, 0]) for j in range(3)])
                        for i in range(6)])
        table = d.headed(rows, rows[0])
        reveal(self, table[0], *table[1:])
        f = self._frame()
        self.top, self.left = f.get_top()[1], f.get_left()[0]
        self.heads = d.box(table[0])
        self.close = not self._is_home()

    s = film(body)
    assert s.close and s.top >= s.heads[3] and s.left <= s.heads[0]


@pytest.mark.parametrize("words, found", [("price sold left", 1), ("10 20 30", 0)])
def test_a_table_nobody_marked_is_known_by_its_columns(words, found):
    """Words over aligned rows are column heads; numbers over numbers are the ticks of charts side by side."""
    head = [Text(w, font_size=22).move_to([3 * j - 4, 2.6, 0]) for j, w in enumerate(words.split())]
    rows = [Text(f"{10 * i + j}", font_size=22).move_to([3 * j - 4, 1.9 - 0.7 * i, 0]) for i in range(3) for j in range(3)]
    got = d.built_by_hand([VGroup(*head), VGroup(*rows)])
    assert len(got) == found
    if found:
        assert got[0][1] == d.union([d.box(m) for m in head])
        assert d.built_by_hand([VGroup(*head), VGroup(*rows)], known=got) == []


def test_a_close_up_in_a_panel_does_not_lose_one_side_of_it():
    """Two short lines on a wide card: the card whole, or a close-up well inside it, never its left edge alone."""
    words = (-2.4, 2.4, 0.0, 1.6)
    for half in np.arange(4.6, 6.6, 0.2):
        card = np.array([[-half, half, -1.2, 2.2]])
        shot = d.best_shot(words, np.array([words]), card, cards=card)
        if shot:
            cx, cy, w = shot
            assert (cx - w / 2 <= -half) == (cx + w / 2 >= half), (half, shot)


def test_what_a_scene_takes_away_does_not_come_back():
    """Lines that fade out as the next is said large in their place are gone for good."""
    from explainer.analysis import label, wrapped_label

    def body(self):
        old = VGroup(*[wrapped_label("what was said here first, and what followed from it, has had its time on screen",
                                     12.0, 22).move_to([0, y, 0]) for y in (-1.5, -2.3, -3.1)])
        new = label("the next thing said is a sentence too, and it needs the room", font_size=16).move_to(DOWN * 2.3)
        self._vo = Line(self, 100.0, {})
        self.add(*[Rectangle(width=4.4, height=4.6).move_to([x, 1.6, 0]) for x in (-4.7, 0, 4.7)], *old)
        self._opened = True
        self.play(FadeOut(old), FadeIn(new))
        assert self._big, "said large, where the old lines were"
        self._file()
        on = {id(x) for m in self.mobjects for x in m.get_family()}
        self.back = [x for x in old.get_family() if id(x) in on]

    assert not film(body).back


def test_a_source_line_keeps_its_place_in_the_frame():
    def body(self):
        tag = Text("source: a survey", font_size=16).move_to(LEFT * 5.5 + DOWN * 3.7)
        self.add(tag)
        reveal(self, words(LEFT * 4 + UP * 2), words(RIGHT * 3 + UP * 1))
        f = self._frame()
        self.at = (tag.get_center() - f.get_center()) * d.FRAME_W / f.width
        self.zoomed = f.width < d.FRAME_W - 1

    s = film(body)
    assert s.zoomed and s.at[:2] == pytest.approx([-5.5, -3.7], abs=0.05)


def test_the_scene_may_move_its_own_camera():
    def body(self):
        self.add(words(LEFT * 4))
        self._vo = Line(self, 100.0, {})
        self.play(self.camera.frame.animate.set(width=8))
        self.play(Create(Circle()))
        self.kept = self._frame().width

    s = film(body)
    assert s.kept == pytest.approx(8) and not s.shots


def test_every_unpublished_series_is_directed():
    from explainer.cs.watch import WatchScene
    from explainer.economics import VoiceoverScene as Econ
    from explainer.industry.kit import IndustryScene
    from explainer.psychology import VoiceoverScene as Psych
    from explainer.stats.watch import StatsScene

    for c in (WatchScene, StatsScene, Econ, Psych):
        assert issubclass(c, d.Directed) and issubclass(c, MovingCameraScene)
    assert issubclass(IndustryScene, MovingCameraScene)     # or its push-in is filmed as a frozen frame


def test_a_group_brought_on_part_by_part_is_still_that_group():
    """The viewer's stage keeps the camera still, and drawing attention to it does not put it over what it holds."""
    from manim import Indicate, Square

    from explainer.cs.watch import WatchScene
    from explainer.stats.watch import StatsScene

    for cls in (d.DirectedScene, StatsScene, WatchScene):
        class Film(cls):
            def construct(self):
                self._vo = Line(self, 100.0, {})
                box = Rectangle(width=9, height=5, fill_opacity=1)
                stage, thing = VGroup(box, Square(0.3).move_to(box.get_corner(UP + LEFT))), VGroup(Circle(0.4), Square())
                stage.wide_shot = True
                self.play(FadeIn(stage))
                self.play(FadeIn(thing))
                self.kept = stage in self.mobjects and thing in self.mobjects
                self.play(Indicate(stage))
                self.on = [m for m in self.mobjects if m in (stage, thing)]
                self.want = [stage, thing]

        with tempconfig({"quality": "low_quality", "frame_rate": 5, "dry_run": True, "verbosity": "ERROR",
                         "progress_bar": "none"}):
            s = Film()
            s.render()
        assert s.kept and s.on == s.want and s._is_home(), cls.__name__


def test_a_listing_is_gone_in_for():
    """Code cannot be said large, so the camera has to go close enough to read it."""
    from manim import Dot

    from explainer.ai.viz import code_block

    small = code_block(["class Square(Rectangle):", "    def set_width(self, w):"], font_size=16)
    assert d.listing_size(small) == pytest.approx(16, abs=0.5)
    assert d.listing_size(VGroup(small.copy(), Dot())) is None      # a drawing with words on it
    assert d.listing_size(Text("k = 1", font_size=16)) is None


def _methods(cls):
    return {n.name for n in cls.body if isinstance(n, ast.FunctionDef)}


def _class(path, name):
    return next(n for n in ast.parse((ROOT / path).read_text()).body if isinstance(n, ast.ClassDef) and n.name == name)


def test_no_scene_overrides_what_its_kit_calls():
    """A section named like a method the camera director or the watch kit calls (``_frame``, ``predict``) breaks the
    scene when it is filmed, and one named ``answer`` plays twice and leaves its quiz unanswered."""
    kits = {"cs": ("explainer/cs/watch.py", "WatchScene"), "stats": ("explainer/stats/watch.py", "StatsScene")}
    director = _class("explainer/director.py", "Directed")
    bad = []
    for series in ("cs", "stats", "economics", "psychology"):
        parts = [director] + ([_class(*kits[series])] if series in kits else [])
        called = {n.func.attr for p in parts for n in ast.walk(p) if isinstance(n, ast.Call)
                  and isinstance(n.func, ast.Attribute) and getattr(n.func.value, "id", "") == "self"} | {"answer"}
        kept = set().union(*map(_methods, parts)) & called
        for f in sorted((ROOT / "videos" / series).glob("*/s[0-9]*.py")):
            for c in ast.parse(f.read_text()).body:
                if isinstance(c, ast.ClassDef) and any("Scene" in ast.unparse(b) for b in c.bases):
                    bad += [f"{f.relative_to(ROOT)}: {c.name}.{m}" for m in sorted(_methods(c) & kept)]
    assert not bad


def test_a_mobject_with_its_own_heads_is_not_a_table():
    """The MaskGrid of Statistics 41 keeps its column heads in ``.heads``: the director must not call them."""
    from explainer.stats.viz import MaskGrid

    g = MaskGrid(4, ["age", "income"])
    assert isinstance(d.tables([g]), (dict, list))


def test_a_picture_can_still_be_seen_behind_a_sentence_and_cards_do_not_make_way():
    from manim import RoundedRectangle, VGroup

    from explainer.analysis import label
    from explainer.director import Directed

    assert 0.4 < Directed.VEIL < 0.75
    words = label("a small chance of a gain", font_size=24)
    assert Directed._is_card(VGroup(RoundedRectangle(width=5.6, height=2.0), words))
    assert not Directed._is_card(words)

"""Words are redrawn so that they can be read where they land (explainer/legible.py)."""

from __future__ import annotations

import pytest

pytest.importorskip("manim")
from manim import BLUE_B, RED_E, RIGHT, UP, WHITE, FadeIn, Line, Polygon, Rectangle, VGroup, tempconfig  # noqa: E402

from explainer import legible as L  # noqa: E402
from explainer.analysis import label  # noqa: E402
from explainer.director import DirectedScene  # noqa: E402


def shown(tmp_path, monkeypatch, *groups):
    monkeypatch.setenv("EXPLAINER_TTS", "silent")

    class S(DirectedScene):
        def construct(self):
            for g in groups:
                self.play(FadeIn(g), run_time=0.2)

    with tempconfig({"dry_run": True, "quality": "low_quality", "frame_rate": 5, "media_dir": str(tmp_path),
                     "disable_caching": True}):
        S().render()


def ink(m):
    return m.family_members_with_points()[0]


def bar(colour, x):
    b = Rectangle(width=3, height=1, stroke_width=0, fill_color=colour, fill_opacity=0.9).move_to(RIGHT * x)
    return b, label("201", font_size=30, color=WHITE).move_to(b)


def test_dark_ink_on_a_pale_bar_only(tmp_path, monkeypatch):
    (pale, a), (deep, b) = bar(BLUE_B, -3), bar(RED_E, 3)
    away = label("201", font_size=30, color=WHITE).move_to(UP * 3)
    shown(tmp_path, monkeypatch, VGroup(pale, a), VGroup(deep, b), away)
    assert ink(a).get_fill_color() == L.DARK
    assert ink(b).get_fill_color() == ink(away).get_fill_color() == WHITE


def test_a_shape_on_its_way_out_is_not_the_ground(tmp_path, monkeypatch):
    monkeypatch.setenv("EXPLAINER_TTS", "silent")
    pale, _ = bar(BLUE_B, 0)
    words = label("how hard is it", font_size=30, color=WHITE)

    class S(DirectedScene):
        def construct(self):
            self.play(FadeIn(pale), run_time=0.2)
            self.play(pale.animate.scale(0.2).move_to(UP * 3), FadeIn(words), run_time=0.2)

    with tempconfig({"dry_run": True, "quality": "low_quality", "frame_rate": 5, "media_dir": str(tmp_path),
                     "disable_caching": True}):
        S().render()
    assert ink(words).get_fill_color() == WHITE


def test_beside_a_slanted_shape_is_not_on_it(tmp_path, monkeypatch):
    slant = Polygon([-4, -2, 0], [4, 2, 0], [4, 2.4, 0], [-4, -1.6, 0], stroke_width=0, fill_color=BLUE_B, fill_opacity=1)
    word = label("340,000", font_size=30, color=WHITE).move_to([-2, 1.5, 0])
    shown(tmp_path, monkeypatch, slant, word)
    assert ink(word).get_fill_color() == WHITE


def test_a_halo_where_a_line_runs_behind_and_none_under_a_crossing_out(tmp_path, monkeypatch):
    road, town = Line([-4, 0, 0], [4, 0, 0]), label("a town", font_size=30)
    wrong, strike = label("a mistake", font_size=30).move_to(UP * 2), Line([-2, 2, 0], [2, 2, 0], color=RED_E)
    shown(tmp_path, monkeypatch, road, town, wrong, strike)
    assert ink(town).get_stroke_width(background=True) > 1
    assert ink(wrong).get_stroke_width(background=True) == 0


def test_words_that_bring_their_own_ground(tmp_path, monkeypatch):
    pale, words = bar(BLUE_B, 0)
    words.add_background_rectangle(opacity=0.9)
    shown(tmp_path, monkeypatch, pale, words)
    assert words.family_members_with_points()[-1].get_fill_color() == WHITE


def test_dimming_keeps_an_outline_an_outline():
    from manim import BLUE, Rectangle, VGroup

    import explainer.legible  # noqa: F401

    box, slab = Rectangle(stroke_width=2), Rectangle(fill_color=BLUE, fill_opacity=0.8, stroke_width=2)
    g = VGroup(box, slab)
    g.set_opacity(0.35)
    assert box.get_fill_opacity() == 0 and box.get_stroke_opacity() == 0.35 and abs(slab.get_fill_opacity() - 0.28) < 1e-6
    g.set_opacity(0)
    g.set_opacity(1)
    assert box.get_fill_opacity() == 0 and box.get_stroke_opacity() == 1 and slab.get_fill_opacity() == 1
    tinted = Rectangle(fill_color=BLUE, fill_opacity=0.2, stroke_width=2)
    assert abs(tinted.set_opacity(0.5).get_fill_opacity() - 0.1) < 1e-6
    assert abs(tinted.set_opacity(1).get_fill_opacity() - 0.2) < 1e-6
    assert tinted.set_opacity(1).get_fill_opacity() == 1        # lit on purpose


def test_a_thin_arrow_has_a_small_head():
    from manim import LEFT, RIGHT, Arrow, CurvedArrow

    import explainer.legible  # noqa: F401

    heads = [Arrow(LEFT * 3, RIGHT * 3, stroke_width=w).tip.length for w in (2, 4, 9)]
    assert heads == sorted(heads) and heads[0] < 0.2 and abs(heads[2] - 0.35) < 1e-3
    assert CurvedArrow(LEFT * 3, RIGHT * 3, stroke_width=2).tip.length < 0.2
    assert abs(Arrow(LEFT * 3, RIGHT * 3, stroke_width=2, tip_length=0.3).tip.length - 0.3) < 1e-3

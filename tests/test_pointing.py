"""The director points at what is being said (explainer/pointing.py), and leaves everything as it was."""

from __future__ import annotations

import numpy as np
import pytest

pytest.importorskip("manim")
from manim import BLUE, DOWN, UP, FunctionGraph, FadeIn, tempconfig  # noqa: E402

from explainer import pointing as p  # noqa: E402
from explainer.analysis import label  # noqa: E402
from explainer.director import DirectedScene  # noqa: E402


def w(s):
    return p.words_of(p.plain(s))


def test_a_short_name_must_be_said_whole_and_a_sentence_in_part():
    assert p.named(w("deposits 90"), w("it holds deposits of 90 coconuts")) is not None
    assert p.named(w("deposits 90"), w("it holds deposits")) is None
    assert p.named(w("sequential service: paid in order of arrival"), w("they are paid in the order of arrival")) is not None
    assert p.named(w("the supply curve"), w("supply rises")) is None
    assert p.named(w(r"$x$ and $y$"), w("x and y")) is None
    assert w(r"340{,}000 people") == ["340000", "people"]


def test_one_at_a_time_once_each_and_never_what_has_just_appeared():
    spoken = [(x, 1.0 * k) for k, x in enumerate("supply demand price then supply again quantity end".split())]
    found = [(name, [name]) for name in ("supply", "demand", "price", "quantity")]
    got = p.plan(found, spoken, 0.0, 9.0, lambda m: -10.0, {})
    times = [t for t, _ in got]
    assert all(b - a >= p.APART - 1e-9 for a, b in zip(times, times[1:]))
    assert len({m for _, m in got}) == len(got) >= 2
    assert not p.plan(found, spoken, 0.0, 9.0, lambda m: 8.0, {})
    assert p.plan(found, spoken, 0.0, 9.0, lambda m: -10.0, {id("supply"): 1})[0][1] != "supply"


def film(tmp_path, monkeypatch, still):
    monkeypatch.setenv("EXPLAINER_TTS", "silent")
    monkeypatch.delenv("EXPLAINER_STILL", raising=False)
    if still:
        monkeypatch.setenv("EXPLAINER_STILL", "1")
    seen = []

    class S(DirectedScene):
        def play(self, *a, **k):
            if self._pointing:
                seen.append(type(a[0]).__name__)
            return super().play(*a, **k)

        def construct(self):
            self.name = label("the tangent line", font_size=40).move_to(DOWN * 2)
            self.line = FunctionGraph(np.sin, color=BLUE).shift(UP)
            with self.voiceover("Here is a wave, going up and down for ever, as waves do on a quiet day at sea. Nothing on this "
                                "picture is hard to draw, and it takes a while to say so. Now look at the tangent line, "
                                "which touches the wave at one point and leaves it again without crossing over."):
                self.play(FadeIn(self.name), FadeIn(self.line))
                self.was = [m.points.copy() for m in (*self.name.family_members_with_points(), self.line)]

    with tempconfig({"dry_run": True, "quality": "low_quality", "frame_rate": 10, "media_dir": str(tmp_path),
                     "disable_caching": True}):
        s = S()
        s.render()
    return s, seen


def test_a_line_over_a_finished_picture_is_pointed_through(tmp_path, monkeypatch):
    s, seen = film(tmp_path, monkeypatch, False)
    assert "Transform" in seen and "ShowPassingFlash" in seen
    now = [m.points for m in (*s.name.family_members_with_points(), s.line)]
    assert all(np.allclose(a, b, atol=1e-6) for a, b in zip(s.was, now))
    assert s._is_home()
    t, none = film(tmp_path, monkeypatch, True)
    assert not none and abs(t.renderer.time - s.renderer.time) < 0.6     # the line takes as long as it took

"""A chart does not stand empty while its story is told (explainer/waiting.py)."""

from __future__ import annotations

import pytest

pytest.importorskip("manim")
from manim import (DOWN, LEFT, RIGHT, UP, Axes, Circle, Create, FadeIn, RoundedRectangle, VGroup,  # noqa: E402
                   tempconfig)  # noqa: E402

from explainer import chapter_art, waiting  # noqa: E402
from explainer.analysis import label  # noqa: E402
from explainer.director import DirectedScene  # noqa: E402

SAID = ("In 1949 a man went down to the harbour with a notebook, and asked every fisherman the same two questions about "
        "his catch and his price. <bookmark mark='a'/> Here is what they told him, plotted one point for each of them.")


def film(construct):
    with tempconfig({"dry_run": True, "disable_caching": True, "frame_rate": 10}):
        S = type("S", (DirectedScene,), {"construct": construct, "__module__": __name__})
        s = S(skip_animations=True)
        s.setup()
        s.construct()
        return s


@pytest.fixture(autouse=True)
def silent(monkeypatch):
    monkeypatch.setenv("EXPLAINER_TTS", "silent")
    monkeypatch.delenv("EXPLAINER_STILL", raising=False)
    monkeypatch.setattr(waiting, "_film_of", lambda scene: "econ5")
    monkeypatch.setattr(waiting, "_chapters", lambda scene, film: "plug")


def axes():
    return Axes([0, 4], [0, 4], x_length=6, y_length=4)


def guests(s):
    return [x["guest"] for x in s.shots if "guest" in x]


def test_a_picture_stands_in_an_empty_chart_until_the_curve_comes():
    seen = {}

    def construct(self):
        ax = axes()
        curve = ax.plot(lambda x: x)
        with self.voiceover(SAID) as vo:
            self.play(FadeIn(ax))
            vo.wait_until("a")
            seen["late"], seen["up"] = vo.elapsed() - vo.mark_time("a"), self._guest[0]
            self.play(Create(curve))
            seen["after"] = list(self.mobjects)

    s = film(construct)
    assert guests(s) == ["fish"]
    assert abs(seen["late"]) < 0.25
    assert seen["up"] not in seen["after"] and s._guest is None


@pytest.mark.parametrize("beside", [lambda: Circle(1).shift(4 * RIGHT), lambda: axes().plot(lambda x: x)])
def test_not_beside_a_drawing_nor_in_a_chart_that_has_a_curve(beside):
    def construct(self):
        ax = axes()
        with self.voiceover(SAID) as vo:
            self.play(FadeIn(ax.shift(2 * LEFT)), FadeIn(beside()))
            vo.wait_until("a")

    assert guests(film(construct)) == []


def test_words_beside_the_chart_do_not_send_it_away():
    seen = {}

    def construct(self):
        ax = axes().shift(3 * LEFT)
        with self.voiceover(SAID) as vo:
            self.play(FadeIn(ax))
            self.wait(4)
            self.play(FadeIn(label("the harbour", font_size=34).move_to(4 * RIGHT)))
            seen["up"] = self._guest is not None
            vo.wait_until("a")

    film(construct)
    assert seen["up"]


def test_it_goes_with_the_frame():
    def construct(self):
        with self.voiceover(SAID):
            self.play(FadeIn(axes()))
        assert self._guest is not None
        self.clear_scene()
        assert self._guest is None and not [m for m in self.mobjects if getattr(m, "guest", False)]

    film(construct)


def test_what_is_said_is_named_in_order_and_surnames_are_not():
    assert waiting.named("econ5", "Miss Baker asked each household what the fish cost it in dollars.") == ["D.house", "fish", "wallet"]
    assert waiting.named("psych25", "Jan Drugowitsch showed that it falls.") == []
    assert waiting.named("econ60", "An airline books more seats than it has.") == ["D.plane"]


def test_every_picture_named_exists():
    lines = [ln.rsplit(" = ", 1)[1].strip() for ln in waiting.THINGS.strip().splitlines()]
    assert [v for v in lines if not chapter_art._exists(v.removeprefix("D."))] == []
    assert not [v for v in lines if v.startswith("D.") and not hasattr(__import__("explainer.industry.draw", fromlist=["x"]), v[2:])]


def test_no_graph_stands_in_a_graph():
    """Coins piling up year by year, between a chart's own axes, would be read as its data."""
    from explainer import thumbs
    from explainer.industry import draw

    for name in waiting.PLOTTED:
        assert name in thumbs.PICTURES or hasattr(draw, name.removeprefix("D.")), name
    assert not {v for _, v in waiting._things()} & waiting.PLOTTED


def card(at=2.6, h=1.4):
    return VGroup(RoundedRectangle(width=7, height=h), label("a note on the catch of the day", font_size=30)).move_to(at * UP)


def test_a_page_of_one_card_gets_a_picture_in_its_empty_part_for_the_wait():
    seen = {}

    def construct(self):
        c = card()
        with self.voiceover(SAID) as vo:
            self.play(FadeIn(c))
            stand = waiting._stand

            def look(scene, name, room, alone):
                took = stand(scene, name, room, alone)
                seen["pic"], seen["alone"] = scene._guest[0].copy(), alone
                return took

            waiting._stand = look
            try:
                vo.wait_until("a")
            finally:
                waiting._stand = stand
            seen["late"], seen["left"] = vo.elapsed() - vo.mark_time("a"), [m for m in self.mobjects if getattr(m, "guest", False)]
        seen["card"] = c

    s = film(construct)
    assert guests(s)[0] == "fish" and seen["alone"]
    assert abs(seen["late"]) < 0.25 and seen["left"] == [] and s._guest is None
    assert seen["pic"].get_top()[1] < seen["card"].get_bottom()[1] and seen["pic"].height > 1.5


@pytest.mark.parametrize("page", [lambda: VGroup(card(), Circle(1).shift(2 * DOWN)), lambda: VGroup(*[card(y) for y in (2.9, 1.3, -0.3, -1.9)])])
def test_a_page_with_a_drawing_or_little_room_is_left_alone(page):
    def construct(self):
        with self.voiceover(SAID) as vo:
            self.play(FadeIn(page()))
            vo.wait_until("a")

    assert guests(film(construct)) == []


def test_a_name_with_a_special_letter_is_one_word():
    from explainer.analysis import _tex_words
    assert [w for _, w in _tex_words(r"Hexel and Midtb\o en, \ then H\aa stad \\ one")] == [
        "Hexel", "and", r"Midtb{\o}en,", "then", r"H{\aa}stad", r"\\", "one"]


def test_a_long_look_stirs_even_when_the_camera_has_to_stay():
    from manim import Rectangle

    from explainer import pointing

    s = film(lambda self: self.add(Rectangle(width=14.1, height=7.95), Rectangle(width=0.5, height=0.5).shift(9 * RIGHT), Rectangle(width=5, height=2)))
    s._by_hand, s._lit = False, {}
    assert pointing.outline(s, {}).width == pytest.approx(5)       # never the frame's own edge
    assert s._murmur(12.0) is not None and s._murmur(12.0, trace=False) is None

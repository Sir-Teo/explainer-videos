"""A heading alone on the frame stands large in the middle, over a picture (explainer/headline.py)."""

from __future__ import annotations

import pytest

pytest.importorskip("manim")
from manim import UP, FadeIn, Line, tempconfig  # noqa: E402

from explainer import chapter_art, headline  # noqa: E402
from explainer.analysis import label  # noqa: E402
from explainer.director import DirectedScene  # noqa: E402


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
    monkeypatch.setattr(headline, "picture", lambda scene: chapter_art.draw("plug", headline.PICTURE))


SAID = ("There are two limits on what a wire can carry, and it took two people, twenty years apart, to find them, each asking "
        "a question the other had not thought of. <bookmark mark='a'/> Here is the first of the two.")


def test_a_lone_heading_is_shown_large_and_everything_is_back_in_time():
    seen = {}

    def construct(self):
        head = label("Two limits", font_size=34).to_edge(UP)
        with self.voiceover(SAID) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            seen["late"], seen["home"], seen["left"] = vo.elapsed() - vo.mark_time("a"), self._is_home(), list(self.mobjects)
            self.play(FadeIn(Line()))
        seen["head"] = head

    s = film(construct)
    shots = [x for x in s.shots if "headline" in x]
    assert len(shots) == 1 and shots[0]["zoom"] > 1.2
    assert abs(seen["late"]) < 0.25 and seen["home"]
    assert [m for m in seen["left"] if m is not s.camera.frame and len(m.get_all_points())] == [seen["head"]]        # the picture is gone


def test_a_heading_with_a_drawing_under_it_is_left_alone():
    def construct(self):
        with self.voiceover(SAID) as vo:
            self.play(FadeIn(label("Two limits", font_size=34).to_edge(UP)), FadeIn(Line()))
            vo.wait_until("a")

    assert not [x for x in film(construct).shots if "headline" in x]


def test_a_heading_gets_what_its_words_name_and_nothing_misleading():
    assert chapter_art.named("cs34", "Statistical error") == []
    assert "qubit" not in chapter_art.named("cs31", "How long a quantum?")
    assert "qubit" in chapter_art.named("cs53", "Shor's nine qubits")


def test_no_heading_is_judged_by_its_picture():
    """A cross under "But nobody ever sees a true score" said that the heading was wrong."""
    from explainer.waiting import JUDGES

    assert not JUDGES & set(headline.BY_HAND.values())
    for name in headline.BY_HAND.values():
        assert chapter_art.draw(name, headline.PICTURE) is not None

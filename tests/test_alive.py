"""Pictures that move (explainer/alive.py), the pictures on chapter cards (explainer/chapter_art.py) and the light music
between the score's set pieces (explainer/accents.py)."""

from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pytest

pytest.importorskip("manim")
from manim import VGroup  # noqa: E402

from explainer import accents, alive, chapter_art, thumbs  # noqa: E402
from explainer import storyboard as B  # noqa: E402
from explainer.industry import draw as D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


class Stage:
    def __init__(self):
        self.mobjects = []

    def add(self, *m):
        self.mobjects += [x for x in m if x not in self.mobjects]


def points(m):
    return np.concatenate([x.points for x in m.get_family() if len(x.points)])


def test_a_picture_moves_a_little_and_goes_back_exactly():
    for name in ("heart", "bell_ring", "dice", "robot_head", "speech"):
        m, stage = B.pic(name), Stage()
        before, size = points(m).copy(), max(m.height, m.width)
        life = alive.Life(stage, m).start()
        moved = 0.0
        for _ in range(60):
            m.update(1 / 15)
            moved = max(moved, float(np.abs(points(m) - before).max()))
        assert 0 < moved < 0.4 * size, name
        life.stop()
        assert np.array_equal(points(m), before), name


def test_a_clock_put_away_keeps_its_time():
    m = B.pic("clock")
    life = alive.Life(Stage(), m).start()
    for _ in range(30):
        m.update(0.1)
    then = points(m).copy()
    life.stop()
    assert np.array_equal(points(m), then)


def test_a_chart_holds_still_and_a_person_gets_one_pair_of_eyes():
    m = B.pic("two_humps")
    assert not alive.Life(Stage(), m).start().jobs
    stage, who = Stage(), VGroup(D.person(2.0), D.person(2.0), D.person(0.4))
    stage.add(who)
    alive.Life(stage, who).start().stop()
    alive.Life(stage, who).start()
    eyes = [x for x in stage.mobjects if hasattr(x, "faces")]
    assert len(eyes) == 1 and len(eyes[0]) == 4


def test_every_motion_is_for_a_picture_that_exists():
    for name in (*alive.MOVES, *alive.DRIVES, *alive.FLIES, *alive.DROPS):
        assert name in thumbs.PICTURES or hasattr(D, name), name


def test_the_grave_films_hold_still(monkeypatch):
    scene = type("Hook", (Stage,), {"__module__": "videos.psychology.psych40.s01_hook"})()
    assert alive.still(scene) and not alive.still(Stage())
    assert not alive.Life(scene, B.pic("heart")).start().jobs
    assert accents.cues([{"start": 0.0, "duration": 60.0, "marks": []}], Path("/nowhere"), "psychology", "psych40") == []


def test_every_chapter_has_a_picture_that_can_be_drawn():
    names = {v for s in chapter_art.OWN for _, v in chapter_art._words(s)}
    names |= {chapter_art.own_picture(f"{p}{n}") for p, last in (("cs", 61), ("stats", 65), ("econ", 68), ("psych", 62))
              for n in range(1, last + 1)}
    for name in names:
        bare = name.removeprefix("D.")
        assert hasattr(D, bare) if bare != name else bare in thumbs.PICTURES or hasattr(D, bare), name
    assert chapter_art.picture_for("psych19", "Forgetting in eighteen seconds") == "brain"
    assert chapter_art.picture_for("cs32", r"Memory, \ shared") == "D.chip"


def test_no_film_shows_a_chapter_picture_twice():
    for film in [f"{p}{n}" for p, last in (("cs", 61), ("stats", 65), ("econ", 68), ("psych", 62)) for n in range(1, last + 1)]:
        pictures = [v.removeprefix("D.") for v in chapter_art.plan(film).values()]
        assert len(pictures) >= 6 and len(set(pictures)) == len(pictures), film
        titles = [t for t, _, _ in chapter_art.chapters(film)]
        for words, name in chapter_art._picked().get(film, []):
            assert chapter_art._exists(name), f"{film}: no drawing called {name}"
            assert any(t.startswith(words) for t in titles), f"{film}: no chapter starts with {words!r}"


def test_a_card_has_room_for_its_picture():
    from explainer.economics import chapter_card as econ
    from explainer.stats import chapter_card as stats

    long = "How much more probable does the data make one story than the other, and does it matter which prior you chose?"
    for card in (stats(6, "Hypotheses", long, part=15), econ(4, "Runs", "Were they panics?", part=26, ask="Why do banks fail?")):
        assert card.art.get_top()[1] < 3.8 and card.art.get_bottom()[1] > card[0].get_top()[1]
        assert card[0].get_bottom()[1] > card[1].get_top()[1]


# ------------------------------------------------------------------------------------------------------------- music
TIMELINE = [
    {"video": "stats9", "cls": "Hook", "chapter": "Hook", "start": 0.0, "duration": 80.0, "lines": [],
     "marks": [{"name": "panel:0/3", "time": 1.0}, {"name": "panel:1/3", "time": 2.0}, {"name": "panel:2/3", "time": 9.0},
               {"name": "title", "time": 40.0}]},
    {"video": "stats9", "cls": "Outro", "chapter": "Recap", "start": 80.0, "duration": 60.0, "lines": [],
     "marks": [{"name": f"tile:{k}/4", "time": 5.0 * k + 1} for k in range(4)]},
]


@pytest.mark.parametrize("series,video", [("stats", "stats9"), ("cs", "cs9"), ("economics", "econ9"), ("psychology", "psych9")])
def test_the_accents(series, video, tmp_path):
    theme = {"start": 40.0, "duration": 9.0, "label": "theme"}
    cues = accents.cues(TIMELINE, tmp_path, series, video, [theme])
    names = [c["label"].split()[1] for c in cues]
    assert sum(n.startswith("opening") for n in names) == 1
    assert not any(n.startswith("note") for n in names)         # the opening's music is sounding
    quiet = accents.cues([{**TIMELINE[0], "marks": TIMELINE[0]["marks"][:3], "duration": 9.5}], tmp_path, series, video, [theme])
    assert len(quiet) == 2                                      # one second after another is too soon
    spans = sorted((c["start"], c["start"] + c["duration"]) for c in cues)
    assert all(b <= c + 0.02 for (_, b), (c, _) in zip(spans, spans[1:]))    # one at a time: the peaks never add up
    assert sum(n.startswith("tune") for n in names) == 4
    opening = next(c for c in cues if "opening" in c["label"])
    assert opening["start"] + opening["duration"] < 40.0        # gone before the title
    assert all(c["underscore"] and Path(c["path"]).exists() for c in cues)


def test_accents_stay_far_below_the_voice():
    for s in accents.KEYS:
        for y in (accents.opening(s, 5, 20.0), accents.picture_note(s, 7, 5), accents.tune_note(s, 3, 4, 5)):
            assert np.abs(y).max() <= accents.PEAK + 1e-6


def test_the_opening_keeps_clear_of_a_theme_at_the_start(tmp_path):
    theme = {"start": 0.0, "duration": 8.0, "label": "theme"}
    (o,) = [c for c in accents.cues(TIMELINE, tmp_path, "economics", "econ9", [theme]) if "opening" in c["label"]]
    assert o["start"] == pytest.approx(6.8)


def test_scenes_that_unpack_a_card_leave_room_for_its_picture():
    bad = [f for s in ("cs", "stats", "economics", "psychology") for f in (ROOT / "videos" / s).glob("*/*.py")
           if re.search(r"^\s*\w+(, \w+)+ = (chapter_card\(|card$)", f.read_text(), re.M)]
    assert not bad

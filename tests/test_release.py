"""How the unreleased series are presented (videos/release/, tools/release_kit.py): every film has a title a phone shows
whole, words and a picture of its own, and a description YouTube accepts; the plan names films that exist."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

pytest.importorskip("manim")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import release_kit as kit  # noqa: E402

from videos.release import HERE, SERIES, rows  # noqa: E402


@pytest.mark.parametrize("series", SERIES)
def test_every_film_can_be_presented(series):
    assert kit.problems(series) == []


def test_every_drawing_is_a_picture():
    from explainer import thumbs

    for name, make in thumbs.PICTURES.items():
        m = make()
        assert m.width > 0.5 and m.height > 0.2, name


def test_the_plan_names_films_by_their_titles():
    named = re.findall(r"\b(econ|psych|stats|cs)(\d+) ([^|\n]+?) \|", (HERE / "PLAN.md").read_text())
    assert len(named) == 24 and len({(a, b) for a, b, _ in named}) == 24
    for prefix, n, said in named:
        series = next(s for s in SERIES if kit.PREFIX.get(s, s) == prefix)
        assert rows(series)[int(n)].title.startswith(said), f"{prefix}{n}: {said}"


@pytest.mark.parametrize("series", SERIES)
def test_every_film_ends_on_the_end_screen(series):
    """The last thing the last scene does is hold the frame YouTube's end screen is laid over (explainer/endscreen.py)."""
    import ast
    import re

    from explainer.paths import video_dir

    for n in rows(series):
        folder = video_dir(kit.film(series, n))
        module, scene = re.findall(r'\(\s*"(s\d\w+)",\s*"(\w+)"', (folder / "manifest.py").read_text())[-1]
        tree = ast.parse((folder / f"{module}.py").read_text())
        made = next(f for c in tree.body if isinstance(c, ast.ClassDef) and c.name == scene
                    for f in c.body if getattr(f, "name", "") == "construct")
        assert ast.unparse(made.body[-1]) == "end_screen(self)", f"{series} {n}"


def test_the_alternatives_and_the_cuts_can_be_presented():
    assert kit.extra_problems() == []


def test_chapters_are_as_youtube_takes_them():
    said = kit.chapter_list("0:02 Hook\n0:09 Too short\n1:40 1. One\n61:05 2. Two\n61:10 Too close\n")
    assert said == "Chapters\n0:00 Hook\n1:40 1. One\n1:01:05 2. Two"
    assert kit.chapter_list("0:00 Hook\n5:00 1. One\n") == ""


def test_the_end_screen_knows_its_film_however_manim_named_the_scene():
    from explainer.endscreen import film_of, module_of

    for name in ("videos.stats.stats10.s14_outro", "/.home.me.explainer-videos.videos.stats.stats10.s14_outro"):
        assert film_of(module_of(type("Outro", (), {"__module__": name}))) == ("stats", 10)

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

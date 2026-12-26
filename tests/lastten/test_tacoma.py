"""The Tacoma Narrows Bridge: its numbers, its motion, and a film that says the same in two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.tacoma import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s[01]*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_the_numbers_said():
    assert C.days() == 129                                                                  # "four months old"
    assert 1 / C.TWIST == pytest.approx(5) and C.tilt_most() == pytest.approx(45.9, abs=0.1)
    assert C.shed() == pytest.approx(1, abs=0.2)                                            # "about once a second"
    assert C.EDGE * C.FT == pytest.approx(8.5, abs=0.05) and C.BLEW * 1.609 == pytest.approx(68, abs=0.5)
    assert C.turning_point() < C.BLEW
    assert round(C.MAIN / C.WIDE) == 72 and round(C.RATIO["Golden Gate"]) == 47


def test_the_twist_leaves_the_middle_alone():
    x = np.linspace(-C.H, C.H, 201)
    a = C.twist(x, 1.25, 45)
    assert abs(a[100]) < 1e-9 and a[50] == pytest.approx(-a[150]) and np.abs(a).max() == pytest.approx(np.radians(45), abs=1e-3)


def test_the_bridge_is_to_scale():
    from videos.lastten.tacoma import world as W
    assert W.OLD.main / 0.3048 == pytest.approx(C.MAIN, abs=1) and W.OLD.side / 0.3048 == pytest.approx(C.SIDE, abs=1)


def test_every_line_has_its_chinese():
    table = json.loads((FILM / "narration_zh.json").read_text())
    said = list(narration())
    assert len(said) == 62
    keys = set()
    for name, en in said:
        k = lang.key(en)
        keys.add(k)
        zh = table["lines"].get(k, {}).get("zh")
        assert zh, (name, en[:60])
        assert BOOKMARK.findall(zh) == BOOKMARK.findall(en), en[:60]
        assert not re.search(r"[A-Za-z0-9]", BOOKMARK.sub("", zh)), zh[:60]
    assert keys == set(table["lines"]), "narration_zh.json holds lines the film no longer says"


def test_marks_are_known_to_the_score():
    from explainer.lastten import score
    noises = {"water", "rush"} | {n for n, _, _ in score.LATER_NOISES}
    for p in FILM.glob("s[01]*.py"):
        for m in re.findall(r'self\.mark\("([^"]+)"\)', p.read_text()):
            kind, _, what = m.partition(":")
            assert (kind == "music" and what in {*score.PIECES, "none"}) or (kind == "hit" and what in score.HITS) or (kind in noises and what in {"on", "off"}), (p.name, m)


def test_the_new_music_fits_the_time_it_is_given():
    from explainer.lastten import score, score_tacoma
    for name in score_tacoma.PIECES:
        y = score.finished(name, 9.0)
        assert y.shape[1] == 2 and 9.0 <= len(y) / score.SR <= 12.1 and np.isfinite(y).all() and np.abs(y).max() < 0.5, name

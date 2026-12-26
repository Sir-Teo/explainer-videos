"""The Tower at Citicorp Center: the bolts' sum, the storm's track, and a film that says the same in two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.citicorp import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s[01]*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_the_bolts():
    assert C.bolts() == 25 and C.bolts(C.MORE) == pytest.approx(65)
    assert C.worse() == pytest.approx(1.6)


def test_the_storm():
    la, lo, kn = C.at(1.5)
    assert C.miles(C.NYC, (la, lo)) == pytest.approx(700, abs=10)
    assert kn * 1.1508 == pytest.approx(125, abs=3) and kn * 1.852 == pytest.approx(200, abs=5)
    near, day = C.closest()
    assert 400 < near < 450 and near * 1.609 > 700
    assert 3 < day < 4.17                                                                   # still Sunday in New York
    still = C.miles(C.at(1.75)[:2], C.at(2.75)[:2])
    assert still < 80                                                                       # "for a day it hardly moved"


def test_the_drawing_is_to_scale():
    from videos.lastten.citicorp import world as W
    assert 2 * W.HALF / 0.3048 == pytest.approx(157, abs=0.5)
    assert W.TOP / 0.3048 == pytest.approx(915, abs=1)
    assert len(W.frame(6, floors=False)) >= 48


def test_every_line_has_its_chinese():
    table = json.loads((FILM / "narration_zh.json").read_text())
    said = list(narration())
    assert len(said) == 54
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
    from explainer.lastten import score, score_citicorp
    for name in score_citicorp.PIECES:
        y = score.finished(name, 9.0)
        assert y.shape[1] == 2 and 9.0 <= len(y) / score.SR <= 12.1 and np.isfinite(y).all() and np.abs(y).max() < 0.5, name

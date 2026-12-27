"""Apollo 13: its numbers, the road round the Moon, and a film that says the same in two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.apollo13 import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s[01]*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_the_numbers_said():
    assert C.fuse() == pytest.approx(93.2, abs=0.1)                                         # "ninety-three seconds"
    assert C.late() == pytest.approx(105, abs=2)                                            # "a minute and three quarters late"
    assert (C.SEEN - C.SAID) * 60 == pytest.approx(14, abs=0.5)                             # "fourteen minutes later"
    assert C.AWAY_NM * 1.1508 == pytest.approx(200_000, rel=0.05)
    assert C.DOWN / 24 == pytest.approx(5.95, abs=0.02)                                     # "not quite six days"
    assert (C.FAREWELL - C.LIFEBOAT) / 24 == pytest.approx(3.5, abs=0.05)                   # "three days and a half"
    assert round(C.celsius(C.COLD_F)) == 6 and round(C.celsius(C.OPENS_F)) == 27 and round(C.celsius(C.HOT_F), -1) == 540


def test_the_road_round_the_moon_comes_home_by_itself():
    t, p = C.path()
    far = np.hypot(p[:, 0], p[:, 1])
    assert far[0] == pytest.approx(6500, abs=60) and far[-1] == pytest.approx(6500, abs=60)
    moon = np.hypot(p[:, 0] - C.APARTNESS, p[:, 1]).min()
    assert (moon - 1737.4) / 1.852 == pytest.approx(C.LOWEST_NM, abs=2)
    assert np.hypot(*C.place(C.BANG - 77.15)) == pytest.approx(C.AWAY_NM * 1.852, rel=0.05)  # near where it was at the bang; the Moon stood a little farther off that week


def test_every_line_has_its_chinese():
    table = json.loads((FILM / "narration_zh.json").read_text())
    said = list(narration())
    assert len(said) == 74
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


def test_the_tune_comes_back_by_the_same_notes():
    from explainer.lastten import score_apollo as A
    assert [m for *_, m in A.OUT] == [m for *_, m in A.BACK][::-1] and [m for *_, m in A.FAR] == [m for *_, m in A.NEAR][::-1]


def test_the_new_music_fits_the_time_it_is_given():
    from explainer.lastten import score, score_apollo
    for name in score_apollo.PIECES:
        y = score.finished(name, 9.0)
        assert y.shape[1] == 2 and 9.0 <= len(y) / score.SR <= 12.1 and np.isfinite(y).all() and np.abs(y).max() < 0.5, name

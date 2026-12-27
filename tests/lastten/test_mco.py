"""Mars Climate Orbiter: its numbers, the ladder of heights, and a film that says the same in two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.mco import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s[01]*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_the_numbers_said():
    assert C.POUND == pytest.approx(4.45, abs=0.005) and 1 / C.POUND < 0.25                  # "four and a half"; in Chinese, "not quite a quarter"
    assert C.apple() == pytest.approx(102, abs=1)                                            # an apple weighs a newton
    assert 4 < C.spoon() < 6                                                                 # a teaspoonful of fuel, five grams
    assert C.throw() == pytest.approx(3.4, abs=0.1)                                          # "three centimetres above the grass"
    assert C.SPEED * 3600 == pytest.approx(19_800)                                           # "nearly twenty thousand kilometres an hour"
    assert C.LOST - C.IGNITION == 4 * 60 + 6 and C.EARLY == 49                               # "four minutes later"; due 49 s after that, "nearly five minutes"
    assert C.LOST + C.EARLY - C.IGNITION == 4 * 60 + 55
    assert (C.LOST + C.BEHIND) // 60 - 9 * 60 in (25, 26)                                     # 21 minutes from the silence; 2:27 from the planned hour
    assert C.TRUE < C.SURVIVES < C.WAITING < C.HOUR_BEFORE < C.WORST_SAID < min(C.AFTER_FOURTH) < C.AIM


def test_the_heights_stand_in_order_on_the_ladder():
    from videos.lastten.mco import art as A
    y = [A.level(a) for a in (0, C.TRUE, C.SURVIVES, C.WAITING, C.HOUR_BEFORE, C.WORST_SAID, *sorted(C.AFTER_FOURTH), C.AIM)]
    assert y == sorted(y) and -4 < y[0] and y[-1] < 4
    assert A.level(C.AIM) - A.level(0) == pytest.approx(C.AIM / A.TOP_KM * 8)
    assert A.level(C.AIM, 7) < A.level(C.AIM)                                                # Mars is round


def test_a_lower_way_goes_behind_the_planet_sooner():
    def behind(low):
        x, y = C.path(low, n=4000)
        return x[np.argmax((x > 0) & (np.abs(y) < C.R))]
    assert behind(C.TRUE) < behind(C.AIM)


def test_every_line_has_its_chinese():
    table = json.loads((FILM / "narration_zh.json").read_text())
    said = list(narration())
    assert len(said) == 64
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


def test_two_measures_drift_and_then_agree():
    from explainer.lastten import score_units as U
    a, b = U._round(0, 20, 0.4), U._round(0, 20, 0.4 * (1 + U.LAG))
    assert a[0][0] == b[0][0] and [m for _, _, m, _ in a[:len(b)]] == [m for _, _, m, _ in b]
    gap = [y[0] - x[0] for x, y in zip(a, b)]
    assert gap == sorted(gap) and gap[-1] > 0.4                                              # more than a whole note out by the end


def test_the_new_music_fits_the_time_it_is_given():
    from explainer.lastten import score, score_units
    for name in score_units.PIECES:
        y = score.finished(name, 9.0)
        assert y.shape[1] == 2 and 9.0 <= len(y) / score.SR <= 12.1 and np.isfinite(y).all() and np.abs(y).max() < 0.5, name

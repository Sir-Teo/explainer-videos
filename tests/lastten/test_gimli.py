"""The Gimli Glider: its arithmetic against the inquiry's figures, its landing, and its two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.gimli import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s0*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_fuel_matches_the_report():
    f = C.fuel()
    assert f["on_board_l"] == 7682 and f["thought_kg"] == 13597 and f["to_add"] == 8703
    assert abs(f["add_l"] - 4916) <= 1
    assert f["true_on_board_kg"] == pytest.approx(C.SHOULD_HAVE_KG, rel=0.01)
    assert f["ottawa_thought"] > 20_000 and f["ottawa_true"] < 10_000
    # what the crew should have ordered: enough for the flight, less what was there, at 1.77 pounds to the litre
    assert (C.NEEDED_KG - f["true_on_board_kg"]) * C.LB_PER_KG / C.FACTOR == pytest.approx(C.SHOULD_ADD_L, rel=0.01)


def test_glide():
    assert 11.5 < C.glide_ratio() < 12.8                    # 5,000 feet in 10 nautical miles
    assert C.TO_WINNIPEG < C.reach_nm(C.START_FT) < 75      # "just enough", on paper
    elevation, azimuth = C.sun(*C.GIMLI, 20.63)
    assert 3 < elevation < 9 and 285 < azimuth < 305        # low in the west-north-west


def test_landing():
    S = pytest.importorskip("videos.lastten.gimli.shots")
    at = np.array([S.state(t)[0] for t in np.arange(-45, S.ROLL + 3, 0.1)])
    assert (np.diff(at[:, 0]) >= -0.05).all() and at[:, 2].min() > 0
    jumps = np.linalg.norm(np.diff(at, axis=0), axis=1)
    assert jumps.max() < 12                                 # no cut in the path: under 120 m/s
    assert at[-1, 0] < 1440                                 # it stops before the tents
    assert S.TOUCH == pytest.approx(800 * 0.3048)
    rot = S.state(-20)[1]
    nose, left_wing = rot @ [1, 0, 0], rot @ [0, 1, 0]
    assert nose[1] < -0.1 and left_wing[2] < -0.1           # a slip: nose to the right, left wing low


def test_every_line_has_its_chinese():
    table = json.loads((FILM / "narration_zh.json").read_text())
    lines = list(narration())
    assert len(lines) > 40
    keys = set()
    for name, en in lines:
        k = lang.key(en)
        keys.add(k)
        zh = table["lines"].get(k, {}).get("zh")
        assert zh, (name, en[:60])
        assert BOOKMARK.findall(zh) == BOOKMARK.findall(en), en[:60]
        assert not re.search(r"[A-Za-z0-9]", BOOKMARK.sub("", zh)), zh[:60]
    assert keys == set(table["lines"]), "narration_zh.json holds lines the film no longer says"


def test_marks_are_known_to_the_score():
    from explainer.lastten import score
    for p in FILM.glob("s0*.py"):
        for m in re.findall(r'self\.mark\("([^"]+)"\)', p.read_text()):
            kind, _, what = m.partition(":")
            assert (kind == "music" and what in {*score.PIECES, "none"}) or (kind == "hit" and what in score.HITS) or (kind, what) in {
                ("engine", "on"), ("engine", "one"), ("engine", "off"), ("wind", "on"), ("wind", "off"), ("crickets", "on"), ("crickets", "off")}, m


def test_score_covers_a_film(tmp_path):
    import soundfile

    from explainer.lastten import score
    marks = [("music:glide", 0), ("engine:on", 1), ("engine:one", 4), ("engine:off", 7), ("wind:on", 8), ("hit:bong", 9), ("music:none", 12)]
    cues = score.cues([{"start": 10.0, "duration": 16.0, "lines": [], "marks": [{"name": n, "time": t} for n, t in marks]}], tmp_path)
    labels = [c["label"] for c in cues]
    assert len(cues) == 7 and any("bong" in x for x in labels) and sum("spin" in x for x in labels) == 2
    for c in cues:
        y, sr = soundfile.read(c["path"])
        assert sr == 48_000 and y.shape[1] == 2 and np.isfinite(y).all() and np.abs(y).max() < 0.7

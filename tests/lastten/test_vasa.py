"""The Vasa: a hull that floats by the arithmetic, and a film that says the same in two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.vasa import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s0*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_the_numbers_said():
    assert C.years_down() == (332, 8)
    low, high = (C.port_heel(s) for s in C.PORT_SILL)
    assert 9.5 < low < high < 13.5
    assert C.GUNS_T / C.SHIP_T == pytest.approx(1 / 20)
    assert np.ptp(C.section()[:, 0]) == pytest.approx(C.BEAM, abs=0.02)


def test_the_hull_floats_as_a_hull_does():
    level, push = C.float_at(0.0)
    assert level == pytest.approx(C.DRAUGHT, abs=1e-6) and abs(push[0]) < 1e-6
    m = C.metacentre()
    assert C.arm(5, m - 0.5) > 0 > C.arm(5, m + 0.1)            # below that height she comes back, above it she does not
    small = np.array([C.arm(h, m - 0.1) for h in (5, 10, 15)])
    assert (small > 0).all() and small.max() < 0.05               # a high weight leaves next to nothing to bring her back
    assert C.port_heel(C.PORT_SILL[1]) < C.tipping(m - 0.1)       # and the ports meet the water before she would tip dry


def test_the_drawing_agrees_with_the_words():
    """What scene Shape shows: a low weight stays inside the push, a high one swings out past it."""
    assert C.arm(25, 2.5) > 0.4
    assert C.arm(25, 8.5) < -0.4


def test_every_line_has_its_chinese():
    table = json.loads((FILM / "narration_zh.json").read_text())
    said = list(narration())
    assert len(said) == 51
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
    noises = {"engine", "wind", "crickets", "water", "crowd", "rig", "rush", "under"}
    for p in FILM.glob("s0*.py"):
        for m in re.findall(r'self\.mark\("([^"]+)"\)', p.read_text()):
            kind, _, what = m.partition(":")
            assert (kind == "music" and what in {*score.PIECES, "none"}) or (kind == "hit" and what in score.HITS) or (kind in noises and what in {"on", "one", "off"}), (p.name, m)

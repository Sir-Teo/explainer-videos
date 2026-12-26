"""The Molasses Flood: a sum that comes out as the engineers' did, a flow that keeps its molasses, and a film that says the same in two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.molasses import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s0*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_the_sum_is_the_engineers():
    assert C.gallons() == pytest.approx(2_300_000, rel=0.02)
    assert C.pull() == pytest.approx(198_000, rel=0.002)
    assert 1 / C.tested() == pytest.approx(140, abs=2)
    assert C.tons(True) == pytest.approx(12_700, rel=0.005)
    assert C.HEAVY / C.WATER == pytest.approx(1.44, abs=0.005)
    assert C.stress(C.THIN, C.JOINT) == pytest.approx(50_000, rel=0.01)
    assert C.pull() * 0.45359 / 1000 == pytest.approx(90, abs=0.5)                          # what the Chinese film says in tonnes
    assert C.gallons() * 3.78541 / 1e6 == pytest.approx(8.7, abs=0.15)


def test_every_line_has_its_chinese():
    table = json.loads((FILM / "narration_zh.json").read_text())
    said = list(narration())
    assert len(said) == 48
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
    for p in FILM.glob("s0*.py"):
        for m in re.findall(r'self\.mark\("([^"]+)"\)', p.read_text()):
            kind, _, what = m.partition(":")
            assert (kind == "music" and what in {*score.PIECES, "none"}) or (kind == "hit" and what in score.HITS) or (kind in noises and what in {"on", "off"}), (p.name, m)


def test_the_new_music_fits_the_time_it_is_given():
    from explainer.lastten import score, score_molasses
    for name in score_molasses.PIECES:
        y = score.finished(name, 9.0)
        assert y.shape[1] == 2 and 9.0 <= len(y) / score.SR <= 12.1 and np.isfinite(y).all() and np.abs(y).max() < 0.5, name


def test_twenty_one_names():
    from videos.lastten.molasses import art
    assert len(art.NAMES) == len(set(art.NAMES)) == 21


def test_the_flow_keeps_what_the_tank_held_and_goes_as_fast_as_was_said():
    """A small copy of the flow: a round pool let go on level ground, nothing gained or lost, the front near what the sources say."""
    from explainer.lastten import syrup
    n, step = 120, 2.0
    x, y = np.meshgrid((np.arange(n) - n / 2 + 0.5) * step, (np.arange(n) - n / 2 + 0.5) * step)
    h0 = np.where(np.hypot(x, y) < 13.7, 14.9, 0.0)
    no = np.zeros((n, n), bool)
    h, s, _, _ = syrup.run(h0, np.zeros((n, n)), no, np.zeros((n, n), int), [0], no, step, 0.5, 4.0)
    held = h.astype(float).sum((1, 2))
    assert np.abs(held / held[0] - 1).max() < 0.01
    fast = [float(np.percentile(s[k][h[k] > 0.3], 99)) * 2.237 for k in (2, 4)]
    assert 20 < min(fast) and max(fast) < 45, fast                                           # miles an hour, one and two seconds in
    assert h[-1].max() < 6

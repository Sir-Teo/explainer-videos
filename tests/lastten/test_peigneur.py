"""Lake Peigneur: numbers that agree with each other, a lake that empties without tearing, and a film that says the same in two languages."""

import ast
import json
import re
from pathlib import Path

import numpy as np
import pytest

from explainer import lang
from videos.lastten.peigneur import compute as C

FILM = Path(C.__file__).parent
BOOKMARK = re.compile(r"<bookmark mark='(\w+)'/>")


def narration():
    for p in sorted(FILM.glob("s0*.py")):
        for n in ast.walk(ast.parse(p.read_text())):
            if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "voiceover":
                yield p.name, n.args[0].value


def test_the_numbers_said():
    assert C.UNDERGROUND == 51
    assert (C.DAY.strftime("%A"), C.MEETING.strftime("%A"), C.SPUD.strftime("%A")) == ("Thursday", "Monday", "Tuesday")
    assert (C.DAY - C.MEETING).days == 3
    assert [round(C.metres(f)) for f in C.LEVELS] == [305, 396, 457]                       # what the Chinese film says in metres
    assert C.metres(C.ROOM[0]) == pytest.approx(48.8, abs=0.1) and C.metres(C.ROOM[1]) == pytest.approx(22.9, abs=0.1)
    assert C.metres(C.RIG_DEPTH) < 3.4 and C.BIT * 2.54 < 40
    assert [round(C.tonnes(p)) for p in (C.STRING, 200_000, 400_000)] == [35, 91, 181]
    assert C.LAKE_ACRES * 4046.86 / 1e6 == pytest.approx(4, abs=0.1) and C.SHORE_ACRES * 0.404686 == pytest.approx(26, abs=0.5)


def test_the_lake_goes_down_and_never_leaves_its_bed_dry_too_soon():
    from videos.lastten.peigneur import shots
    from videos.lastten.peigneur import world as W
    at = [shots._phase(s)["level"] for s in np.linspace(0, 2, 21)]
    assert all(b <= a for a, b in zip(at, at[1:]))
    l = W.land(**shots._phase(0.95))
    for a in np.linspace(120, 230, 12):                                                      # out over the open lake, all round the whirlpool's lip
        for r in (120, 160, 200, 260):
            x, y = r * np.cos(np.radians(a)), r * np.sin(np.radians(a))
            assert W._on(l, x, y, "w") > W._on(l, x, y, "z"), (a, r)
    middle, lip = W._on(l, 0, 0, "w"), W._on(l, -250, 60, "w")
    assert -14 < middle - lip < -5                                                           # a wide shallow bowl, no funnel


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


def test_the_cause_is_left_open():
    """The report did not decide; the film may not either."""
    said = " ".join(en for name, en in narration() if name == "s07_cause.py")
    for words in ("could not rule out the mine", "could not ignore the drill", "It was not possible"):
        assert words in said


def test_marks_are_known_to_the_score():
    from explainer.lastten import score
    noises = {"water", "rush"} | {n for n, _, _ in score.LATER_NOISES}
    for p in FILM.glob("s0*.py"):
        for m in re.findall(r'self\.mark\("([^"]+)"\)', p.read_text()):
            kind, _, what = m.partition(":")
            assert (kind == "music" and what in {*score.PIECES, "none"}) or (kind == "hit" and what in score.HITS) or (kind in noises and what in {"on", "off"}), (p.name, m)


def test_the_new_music_fits_the_time_it_is_given():
    from explainer.lastten import score, score_lake
    for name in score_lake.PIECES:
        y = score.finished(name, 9.0)
        assert y.shape[1] == 2 and 9.0 <= len(y) / score.SR <= 12.1 and np.isfinite(y).all() and np.abs(y).max() < 0.5, name


def test_a_leap_never_goes_through_the_ground():
    from explainer.lastten import basin
    rng = np.random.default_rng(4)
    z = np.cumsum(rng.normal(0, 0.8, (90, 90)), 0) * 0.5
    w = np.full_like(z, 0.5)
    tops = basin._tops(z, w, 8, 0)
    g = basin.Grid(z, w, -100.0, -50.0, 2.0)
    for _ in range(300):
        x, y, h = rng.uniform(-95, 70), rng.uniform(-45, 120), rng.uniform(0, 25)
        d = rng.normal(size=3) * (1, 1, 0.4)
        d /= np.linalg.norm(d)
        far = min(basin._leap(tops, 16.0, g.x0, g.y0, x, y, h, *d), 60.0)
        s = np.linspace(0, far, 40)
        px, py = x + s * d[0], y + s * d[1]
        inside = (px > g.x0) & (px < g.x0 + 178) & (py > g.y0) & (py < g.y0 + 178)
        if far > 0:
            assert (h + s * d[2] - np.maximum(g.at(px, py), g.at(px, py, "w")))[inside].min() > -1e-6

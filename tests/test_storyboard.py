"""Beats told in pictures (explainer/storyboard.py): panels match the bookmarks, words stay readable, shapes are to scale."""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

pytest.importorskip("manim")
from explainer import storyboard as B  # noqa: E402
from explainer.voiceover import find_words  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def test_words_break_into_two_lines_rather_than_shrink():
    one, two = B.phrase_of("a short phrase"), B.phrase_of("a phrase long enough that one line of it cannot fit inside the frame we film")
    assert one.height < two.height and two.width <= 12.8


def test_a_hole_in_the_balance_sheet_hangs_below_the_line():
    s = B.sheet([("loans", 57, "#fff")], [("equity", -3, "#f00"), ("deposits", 60, "#00f")])
    equity, deposits = s[1][0][0], s[1][1][0]
    assert equity.get_top()[1] <= 0.001 < deposits.get_top()[1]
    assert deposits.height == pytest.approx(60 * 0.036)


def test_bars_share_one_scale():
    a, b = B.bars([(1, "1", "x", "#fff"), (4, "4", "", "#fff")])
    assert b[0].height == pytest.approx(4 * a[0].height)


def calls():
    for f in sorted(ROOT.glob("videos/*/*/s*.py")):
        text = f.read_text()
        if "import storyboard as B" in text:
            for w in (x for x in ast.walk(ast.parse(text)) if isinstance(x, ast.With)):
                said = "".join(str(x.value) for x in ast.walk(w.items[0].context_expr) if isinstance(x, ast.Constant))
                for c in (x for x in ast.walk(w) if isinstance(x, ast.Call) and getattr(x.func, "attr", "") == "storyboard"):
                    yield f"{f.parent.name}/{f.name}:{c.lineno}", said, c


def test_every_storyboard_has_a_picture_for_each_bookmark_it_names():
    for where, said, c in calls():
        marks, panels = ast.literal_eval(c.args[2]), c.args[3].elts
        assert len(marks) in (len(panels), len(panels) - 1), where
        named = [f"<bookmark mark='{m}'/>" in said for m in marks]
        if isinstance(marks, str) or all(named):
            assert all(named), where
        else:       # the words each panel comes in on, said in this order
            words = re.sub(r"<bookmark[^>]*/>", " ", said).split()
            at = [find_words(m, words) for m in marks]
            assert at == sorted(at), where


def test_every_recap_picture_comes_in_on_words_the_narrator_says():
    for f in sorted(ROOT.glob("videos/*/*/s*.py")):
        text = f.read_text()
        if "marks=CUES" not in text:
            continue
        tree = ast.parse(text)
        for fn in (x for x in ast.walk(tree) if isinstance(x, ast.FunctionDef) and "marks=CUES" in ast.unparse(x)):
            got = {t.id: a.value for a in ast.walk(fn) if isinstance(a, ast.Assign) for t in a.targets if isinstance(t, ast.Name)}
            cues, said = ast.literal_eval(got["CUES"]), "".join(
                str(x.value) for w in ast.walk(fn) if isinstance(w, ast.With)
                for x in ast.walk(w.items[0].context_expr) if isinstance(x, ast.Constant))
            at = [find_words(c, re.sub(r"<bookmark[^>]*/>", " ", said).split()) for c in cues]
            assert len(cues) == len(got["items"].elts) and at == sorted(at), f

"""The Board (SYLLABUS §2.6): every industry part's ten cells, from the Filing Room's frozen extracts."""

from __future__ import annotations

import re

import pytest

from explainer.industry import board as B


def test_every_cell_is_a_value_or_a_reasoned_gap():
    assert B.problems() == []
    for p, col in B.columns().items():
        assert list(col) == B.ROW_KEYS, p
        for k, c in col.items():
            assert (c.value is None) == (c.text == "gap"), (p, k)
            assert c.source, (p, k)


def test_columns_cover_the_industry_parts():
    parts = set(B.columns())
    assert parts == set(range(8, 57)) | {64}
    assert B.column(61) == B.column(11)          # steel's second film shares Part 11's column
    assert B.column(3) == {} and B.column(57) == {}


def test_money_businesses_have_no_return_on_capital():
    for p in (43, 44, 46, 47, 48):
        assert B.column(p)["roic"].value is None and "money" in B.column(p)["roic"].gap


def test_broad_lines_are_shown_but_never_ranked():
    c = B.column(15)
    assert c["va"].broad and c["va"].value is not None
    assert 15 not in B.values("va") and B.percentile(15, "va") is None
    assert 15 in B.values("gross")


def test_plausible_values():
    col = B.column(28)
    assert col["cycle"].value < -40           # airlines' value added collapsed in 2020
    assert 50 < B.column(17)["cr4"].value < 90  # four carmakers
    assert B.column(43)["va"].value > 500     # banks: over half a trillion dollars of value added
    assert B.column(15)["rnd"].value > 10     # chipmakers spend over a tenth of sales on research


def test_percentiles_and_ties():
    for k in B.ROW_KEYS:
        vals = B.values(k)
        ps = [B.percentile(p, k) for p in vals]
        assert all(0 <= x <= 1 for x in ps), k
        hi = max(vals, key=vals.get)
        assert B.percentile(hi, k) == pytest.approx(1.0) or list(vals.values()).count(vals[hi]) > 1


def test_standouts_skip_jobs_and_rank_by_extremity():
    for p in B.columns():
        s = B.standouts(p)
        assert all(k != "jobs" for k, _, _ in s)
        assert [d for _, _, d in s] == sorted((d for _, _, d in s), reverse=True)


def test_narration_has_three_bookmarks_and_no_symbols():
    pytest.importorskip("manim")
    from explainer.industry.board_scene import board_mobjects, board_say
    for p in B.columns():
        say = board_say(p)
        assert re.findall(r"mark='(.)'", say) == ["a", "b", "c"], p
        spoken = re.sub(r"<bookmark mark='.'/>", "", say)
        assert not re.search(r"[$%]", spoken), (p, spoken)
        assert "this series" not in spoken
    for p in (15, 43):                        # setting the type is slow: two parts, one with grey rows, one with gaps
        base, steps = board_mobjects(p)
        assert len(steps) == 3 and [len(s) for s in steps] == [3, 3, 4]


def test_read_across_capital_against_return():
    pytest.importorskip("manim")
    from explainer.industry.board_scene import across_numbers, across_say
    a = across_numbers()
    assert a["n"] >= 40 and a["rho"] < -0.4          # capital-hungry industries earn less on their capital
    assert a["light"] > a["heavy"]
    say = across_say()
    assert re.findall(r"mark='(.)'", say) == ["a", "b", "c"]
    assert f"{a['light']:.0f} per cent" in say

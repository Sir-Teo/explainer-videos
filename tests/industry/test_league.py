"""The Works' league: winning percentages from talent, the equilibrium under each set of rules (revenue sharing that
lowers payrolls but not imbalance, a cap that compresses it, owners who spend to win), the draft over many seasons, and
the stadium's promised and net spending."""

import math

import numpy as np

from explainer.industry.works import league


def test_win_percentages_average_one_half():
    w = league.win_pct(np.array([1.0, 2.0, 3.0, 4.0]))
    assert math.isclose(w.mean(), 0.5)
    assert all(a < b for a, b in zip(w, w[1:]))
    assert np.allclose(league.win_pct(np.ones(6)), 0.5)


def test_markets_are_ordered_and_centred():
    m = league.markets(30, median=160.0)
    assert len(m) == 30 and list(m) == sorted(m, reverse=True)
    assert abs(np.median(m) - 160.0) < 6


def test_equal_markets_give_a_balanced_league():
    r = league.League(markets=(150.0,) * 8, tv=800.0).report()
    assert np.allclose(r["w"], 0.5, atol=1e-3)


def test_big_markets_buy_more_talent_and_win_more():
    r = league.League.example().report()
    assert all(a >= b - 1e-6 for a, b in zip(r["talent"], r["talent"][1:]))
    assert r["big"]["w"] > 0.6 > 0.35 > r["small"]["w"]


def test_revenue_sharing_cuts_payroll_not_imbalance():
    lg = league.League.example()
    a, b = lg.report(), lg.with_(share=0.4).report()
    assert b["payroll"] < 0.7 * a["payroll"] and b["profit"] > a["profit"]
    assert abs(a["noll_scully"] - b["noll_scully"]) < 0.1


def test_a_cap_and_floor_compress_the_table():
    lg = league.League.example()
    a, c = lg.report(), lg.with_(cap=100.0, floor=70.0).report()
    assert c["noll_scully"] < 0.5 * a["noll_scully"]
    assert c["talent"].max() <= 100.0 + 1e-6 and c["talent"].min() >= 70.0 - 1e-6


def test_merit_money_and_win_maximizers_raise_payrolls():
    lg = league.League.example()
    a, m, w = lg.report(), lg.with_(tv_equal=0.5).report(), lg.with_(goal="wins").report()
    assert m["payroll"] > a["payroll"] and w["payroll"] > m["payroll"]
    assert abs(w["profit"]) < 1.0 and w["players_share"] > 0.4


def test_relegation_raises_spending_at_the_bottom():
    lg = league.League.example()
    a, r = lg.report(), lg.with_(relegation=150.0, drop=3).report()
    assert r["small"]["payroll"] > a["small"]["payroll"] and r["payroll"] > a["payroll"]


def test_the_draft_spreads_the_titles():
    lg = league.League.example()
    d, f = lg.seasons(40, draft=True), lg.seasons(40, draft=False)
    assert d["distinct"] > f["distinct"] and d["big5"] < f["big5"]
    assert len(d["champions"]) == 40


def test_stadium_net_is_a_fraction_of_the_claim():
    s = league.stadium(100.0, local_share=0.6, leak=0.5, multiplier=1.6)
    assert math.isclose(s["claim"], 160.0) and math.isclose(s["net"], 32.0) and math.isclose(s["ratio"], 0.2)
    assert math.isclose(league.annuity(100.0, 0.0001, 10), 10.0, rel_tol=1e-3)

"""The Works' life cycle: a new industry whose producers rush in and then shake out, Run it's fixed entrants, and the
arithmetic of a robotaxi's mile."""

import math
from dataclasses import replace

import numpy as np

from explainer.industry.works import lifecycle as L


def test_demand_follows_an_s_curve_and_the_price_clears_the_market():
    m = L.Market()
    assert math.isclose(L.demand_scale(m, m.t_mid), m.a_max / 2)
    assert L.demand_scale(m, 0) < L.demand_scale(m, 10) < L.demand_scale(m, 40) < m.a_max
    p = L.price(m, 20, 30.0)
    assert math.isclose(L.demand_scale(m, 20) * p ** -m.eps, 30.0, rel_tol=1e-9)
    assert L.price(m, 5, 0.0) == 5.0 * m.c0


def test_the_dealer_threshold_ramps_from_nothing_to_its_full_share():
    m = L.Market()
    assert L.threshold(m, 0) == 0.0
    assert L.threshold(m, int(m.t_mid - 2 * m.tau)) == 0.0
    assert math.isclose(L.threshold(m, int(m.t_mid)), m.min_share / 2)
    assert L.threshold(m, 59) == m.min_share


def test_producers_rise_then_shake_out_to_a_concentrated_few():
    peaks, left, top = [], [], []
    for s in range(20):
        r = L.industry(seed=s)
        peaks.append(r["peak"])
        left.append(r["survivors"])
        top.append(r["top4"])
        assert r["peak_year"] < 30
        assert r["firms"][-1] == r["survivors"]
        assert sum(r["entry"]) == r["entrants"]
        assert r["entrants"] - sum(r["exit"]) == r["survivors"]
    assert np.mean(peaks) > 4 * np.mean(left)
    assert np.mean(top) > 0.8


def test_early_entrants_survive_more_often_than_late_ones():
    tot, alive = np.zeros(4), np.zeros(4)
    for s in range(20):
        for t, (n, a) in L.industry(seed=s)["cohorts"].items():
            if t < 20:
                tot[t // 5] += n
                alive[t // 5] += a
    rate = alive / np.maximum(tot, 1)
    assert rate[0] > rate[2] and rate[1] > rate[3]


def test_costs_fall_to_the_floor_and_faster_for_bigger_producers():
    m = L.Market()
    big = [{"c": 1.0, "q": 10.0, "alive": True, "entry": 0, "exit": None, "bad": 0}]
    small = [{"c": 1.0, "q": 0.2, "alive": True, "entry": 0, "exit": None, "bad": 0}]
    L._step(m, 20, big)
    L._step(m, 20, small)
    assert big[0]["c"] < small[0]["c"] < 1.0
    patient = replace(m, exit_years=10 ** 6)   # a producer that never gives up
    f = [{"c": 1.0, "q": 50.0, "alive": True, "entry": 0, "exit": None, "bad": 0}]
    for t in range(600):
        L._step(patient, t, f)
        assert f[0]["c"] >= m.floor * m.c0
    assert f[0]["alive"] and f[0]["c"] < m.floor * m.c0 + 0.01


def test_a_producer_below_cost_leaves_after_its_grace_years():
    m = L.Market()
    firms = [{"c": 50.0, "q": 1.0, "alive": True, "entry": 0, "exit": None, "bad": 0}]
    for t in range(m.exit_years):
        L._step(m, t, firms)
    assert not firms[0]["alive"] and firms[0]["exit"] == m.exit_years - 1


def test_run_it_paths_and_timing():
    ent = [("A", 0, 1.0, 0.4), ("B", 0, 0.9, 0.4), ("C", 12, 0.7, 0.4)]
    fate = L.cohort(ent, years=40)
    names = [f["name"] for f in fate]
    assert names == ["A", "B", "C"]
    for f in fate:
        assert f["path"][0][0] == next(y for n, y, *_ in ent if n == f["name"])
        if f["alive"]:
            assert len(f["path"]) == 40 - f["path"][0][0]
    alive = [f for f in fate if f["alive"]]
    assert math.isclose(sum(f["share"] for f in alive), 1.0)


def test_no_process_improvement_means_costs_never_fall():
    m = replace(L.Market(), learn=0.0)
    f = [{"c": 0.8, "q": 5.0, "alive": True, "entry": 0, "exit": None, "bad": 0}]
    for t in range(30):
        L._step(m, t, f)
    assert f[0]["c"] == 0.8


def test_a_robotaxi_mile_adds_up():
    r = L.per_mile(150000, 300000, 40, 20, 12, 0.15, 0.05, 0.20, 0.10)
    assert math.isclose(r["parts"]["vehicle"], 0.5)
    assert math.isclose(r["parts"]["remote help"], 40 / 20 / 12)
    assert math.isclose(r["total"], sum(r["parts"].values()))
    cheaper = L.per_mile(80000, 400000, 40, 40, 12, 0.15, 0.05, 0.20, 0.10)["total"]
    assert cheaper < r["total"]

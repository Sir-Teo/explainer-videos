"""The Works' energy transition: learning curves and their buydown costs, a budget spent down a curve, the levelized cost
of electricity and its sensitivity to the cost of capital, and hydrogen's arithmetic."""

import math

from explainer.industry.works import transition as tr


def test_cost_falls_by_the_rate_each_doubling():
    t = tr.Tech("x", cost=1000.0, target=500.0, cumulative=10.0, rate=0.2)
    assert math.isclose(t.cost_at(20.0), 800.0) and math.isclose(t.cost_at(40.0), 640.0)
    assert math.isclose(t.cost_at(t.parity()), 500.0)


def test_buydown_matches_a_numerical_integral():
    t = tr.Tech("x", cost=2000.0, target=500.0, cumulative=3.0, rate=0.18)
    q0, q1, n = t.cumulative, t.parity(), 200000
    h = (q1 - q0) / n
    num = sum((t.cost_at(q0 + (i + 0.5) * h) - t.target) * h for i in range(n)) * t.scale
    assert math.isclose(t.buydown(), num, rel_tol=1e-4)


def test_no_learning_means_no_parity_and_parity_means_no_cost():
    assert math.isinf(tr.Tech("n", 10000.0, 6000.0, 0.5, 0.0).buydown())
    assert tr.Tech("s", 900.0, 1000.0, 2400.0, 0.2).buydown() == 0.0


def test_spending_reaches_parity_only_with_enough_money():
    t = tr.Tech("x", cost=2000.0, target=500.0, cumulative=3.0, rate=0.18)
    need = t.buydown()
    a, b = t.spend(need * 0.5), t.spend(need * 1.2)
    assert not a["parity"] and t.target < a["cost"] < t.cost and 0 < a["share"] < 1
    assert b["parity"] and math.isclose(b["left"], need * 0.2, rel_tol=1e-9)
    assert math.isclose(t._area(a["output"] + t.cumulative), need * 0.5, rel_tol=1e-6)


def test_learning_rate_fit_recovers_a_known_rate():
    xs = [2.0 ** k for k in range(10)]
    ys = [100.0 * 0.8 ** k for k in range(10)]
    lr, b, r2 = tr.learning_rate(xs, ys)
    assert math.isclose(lr, 0.2, rel_tol=1e-9) and math.isclose(r2, 1.0) and math.isclose(b, -math.log2(0.8))


def test_capital_heavy_plants_are_more_sensitive_to_rates():
    s4, s12 = tr.lcoe(1100, 20, 0.24, 30, 0.04), tr.lcoe(1100, 20, 0.24, 30, 0.12)
    g4, g12 = tr.lcoe(1100, 15, 0.55, 30, 0.04, fuel=22.75), tr.lcoe(1100, 15, 0.55, 30, 0.12, fuel=22.75)
    assert s12["total"] / s4["total"] > g12["total"] / g4["total"] > 1
    assert math.isclose(tr.crf(0.0, 20), 0.05) and s4["capital_share"] > g4["capital_share"]


def test_hydrogen_costs_split_into_power_and_machine():
    h = tr.hydrogen(40.0, kwh_per_kg=50.0, capex=2000.0, utilization=0.5)
    assert math.isclose(h["electricity"], 2.0)
    assert tr.hydrogen(40.0, utilization=0.9)["capital"] < h["capital"]
    assert tr.hydrogen(20.0)["total"] < tr.hydrogen(40.0)["total"]

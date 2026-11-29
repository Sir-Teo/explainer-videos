"""The Works' buyout: debt in calm and stormy years, the covenant cliff, the fund's waterfall, the power law, dilution."""

from explainer.industry.works import buyout


def test_debt_helps_in_calm_years_and_breaks_in_a_recession():
    d = buyout.Deal()
    calm = [d.run(x)["moic"] for x in (0, 2, 4, 6, 7)]
    assert calm == sorted(calm)
    assert d.run(7.0, recession=True)["default"] and not d.run(6.0, recession=True)["default"]
    s = d.sweep()
    best = max(s, key=lambda k: s[k]["expected"])
    assert 4.0 <= best < 6.5


def test_bridge_adds_up():
    d = buyout.Deal()
    b, r = d.bridge(4.0), d.run(4.0)
    assert abs(b["growth"] + b["multiple"] + b["paydown"] + b["fees"] - b["gain"]) < 1e-6
    assert abs(b["gain"] - (r["value"] - r["equity"])) < 1e-6


def test_fund_waterfall():
    f = buyout.Fund().run()
    assert f["net_irr"] < f["gross_irr"] and f["tvpi"] < f["gross"]
    profit = sum(f["to_lp"]) + sum(f["to_gp"]) - sum(f["contrib"])
    assert abs(sum(f["to_gp"]) - 0.2 * profit) < 1e-6
    assert f["trough"] < 0 and f["cum"][-1] > 0
    assert abs(buyout.irr([-100, 0, 0, 200]) - (2 ** (1 / 3) - 1)) < 1e-6


def test_power_law_and_terms():
    v = buyout.venture(n_funds=4000)
    assert v["mean"] > v["median"] and 0.2 < v["below_1"] < 0.6 and v["best_share"] > 0.2
    d = buyout.dilution()
    assert d[-1][1] < d[1][1] < 1.0 and abs(sum(d[-1][1:]) - 1.0) < 1e-9
    assert buyout.preference(150, 100, 0.2)["investor"] == 100 and buyout.preference(1000, 100, 0.2)["converts"]

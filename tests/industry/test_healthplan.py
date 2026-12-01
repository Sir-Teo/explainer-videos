"""The Works' health plan and drug channel: adverse selection under one premium, the levers that hold the healthy in, risk
adjustment and coding, and who gains from a high list price."""

from explainer.industry.works import healthplan, rx


def test_one_premium_attracts_the_sick():
    m = healthplan.Market()
    first = m.spiral(years=1)[0]
    assert first["avg_cost"] > first["premium"]
    cheap, dear = m.result(6_000.0), m.result(12_000.0)
    assert dear["share"] < cheap["share"] and dear["avg_claims"] > cheap["avg_claims"]
    path = m.spiral(years=12)
    assert all(b["premium"] >= a["premium"] for a, b in zip(path, path[1:]))
    assert path[-1]["share"] < path[0]["share"]


def test_subsidies_and_penalties_hold_the_healthy_in():
    m = healthplan.Market()
    plain = m.spiral(years=12)[-1]
    sub = m.spiral(years=12, subsidy=3000.0)[-1]
    pen = m.spiral(years=12, penalty=1000.0)[-1]
    assert sub["share"] > pen["share"] > plain["share"]
    assert sub["premium"] < plain["premium"]
    # take the subsidy away and the market returns to where it was
    after = m.spiral(start=sub["premium"], years=12)[-1]
    assert abs(after["share"] - plain["share"]) < 0.01


def test_costs_are_concentrated():
    c = healthplan.Market().concentration()
    assert c["top5"] > 0.2 and c["bottom50"] < 0.2 and c["top1"] < c["top5"]


def test_risk_adjustment_and_coding():
    plans = {"A": (60_000, 5_000.0), "B": (40_000, 9_000.0)}
    honest = healthplan.risk_adjust(plans)
    assert abs(sum(v["transfer"] for v in honest.values())) < 1e-3
    assert honest["A"]["transfer"] < 0 < honest["B"]["transfer"]
    coded = healthplan.risk_adjust(plans, {"A": 0.10})
    assert coded["A"]["transfer"] > honest["A"]["transfer"]


def test_who_gains_from_a_high_list_price():
    low, high = rx.same_net(100.0, 0.0), rx.same_net(100.0, 0.7)
    assert abs(low["maker_net"] - 100.0) < 1e-9 and abs(high["maker_net"] - 100.0) < 1e-9
    assert high["list"] > 3 * low["list"]
    assert high["patient"] > low["patient"] and high["pbm"] > low["pbm"] and high["pharmacy"] > low["pharmacy"]
    assert high["plan_net"] < low["plan_net"]
    p = rx.pack(300.0, 0.5)
    assert abs(p["patient"] + p["plan_gross"] - (p["pharmacy"] + p["wholesaler"] + p["maker_gross"])) < 1e-9
    assert rx.spread(40.0, 12.0, 8.0)["spread"] == 28.0

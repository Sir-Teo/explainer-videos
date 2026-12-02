"""The Works' decline: a shrinking business harvested, reinvested or sold; liabilities due at closure; and Ghemawat and
Nalebuff's exit order among rivals of different sizes."""

import math

from explainer.industry.works import decline as D


def test_profit_path_and_closing():
    b = D.Business()
    h = D.harvest(b)
    assert h["close"] == len(h["profit"])
    assert all(p >= 0 for p in h["profit"])
    t = h["close"]
    r = b.revenue * (1 - b.decline) ** t
    f = b.fixed * max(b.floor, (1 - b.cut) ** t)
    assert b.margin * r - f < 0                                   # closes in the first losing year
    for k, p in enumerate(h["profit"]):
        assert math.isclose(p, b.margin * b.revenue * (1 - b.decline) ** k - b.fixed * max(b.floor, (1 - b.cut) ** k))


def test_value_is_discounted_profit_less_the_bill():
    b = D.Business()
    h = D.harvest(b)
    pv = sum(p / (1 + b.rate) ** (k + 1) for k, p in enumerate(h["profit"]))
    bill = (b.liability - b.salvage) / (1 + b.rate) ** (h["close"] + 1)
    assert math.isclose(h["value"], pv - bill)


def test_harvesting_beats_running_as_usual_and_lasts_longer():
    b = D.Business()
    assert D.harvest(b)["value"] > D.as_usual(b)["value"]
    assert D.harvest(b)["close"] > D.as_usual(b)["close"]


def test_a_consolidator_pays_more_than_the_business_is_worth_to_its_owner():
    b = D.Business()
    s = D.sell(b, buyer_cut=0.25, share=0.5)
    own = D.harvest(b)["value"]
    assert s["synergy"] > 0 and s["buyer_value"] > s["price"] > own
    assert math.isclose(s["price"], own + 0.5 * s["synergy"])
    assert D.sell(b, buyer_cut=0.0)["synergy"] == 0.0


def test_the_successor_bet_is_a_weighted_average_and_rises_with_its_odds():
    b = D.Business()
    r = D.reinvest(b, p=0.35)
    assert math.isclose(r["value"], 0.35 * r["win"] + 0.65 * r["lose"])
    vals = [D.reinvest(b, p=p)["value"] for p in (0.1, 0.3, 0.5, 0.7)]
    assert vals == sorted(vals)
    assert math.isclose(D.reinvest(b, p=0.0)["value"], D.harvest(b)["value"] - r["pv_spend"])


def test_the_successor_bet_gains_on_harvesting_as_decline_steepens():
    gaps = []
    for d in (0.03, 0.08, 0.15):
        bb = D.replace(D.Business(), decline=d)
        gaps.append(D.reinvest(bb)["value"] - D.harvest(bb)["value"])
    assert gaps == sorted(gaps)


def test_liabilities_due_at_closure_lower_the_value_one_for_one_in_present_value():
    b = D.Business()
    v0 = D.harvest(D.replace(b, liability=0.0))
    v1 = D.harvest(D.replace(b, liability=1.0))
    assert v0["close"] == v1["close"]
    assert math.isclose(v0["value"] - v1["value"], 1.0 / (1 + b.rate) ** (v0["close"] + 1))


def test_the_largest_leaves_first_with_equal_costs():
    firms = [("big", 30.0, 1.0, 1.0), ("mid", 20.0, 1.0, 1.0), ("small", 10.0, 1.0, 1.0)]
    r = D.exit_order(firms, a0=80.0, decline=0.04)
    assert r["order"] == ["big", "mid", "small"]
    assert r["exit"]["big"] < r["exit"]["mid"] < r["exit"]["small"]
    assert r["alone"]["big"] < r["alone"]["mid"] < r["alone"]["small"]
    s = D.exit_order(firms, a0=80.0, decline=0.04, rule="small first")
    assert s["order"] == ["small", "mid", "big"]
    assert sum(r["pv"].values()) > sum(s["pv"].values())
    assert s["pv"]["big"] > r["pv"]["big"]


def test_a_large_enough_cost_advantage_reverses_the_order():
    firms = [("big", 30.0, 0.2, 0.2), ("small", 10.0, 1.0, 1.0)]
    r = D.exit_order(firms, a0=60.0, decline=0.05)
    assert r["alone"]["big"] > r["alone"]["small"]
    assert r["order"][0] == "small"


def test_years_of_cash():
    assert D.years_of_cash([2.0, 1.0], 5.0) == 2.5
    assert D.years_of_cash([], 5.0) == 0.0

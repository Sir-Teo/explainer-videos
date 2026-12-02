"""The Works' world: a supply web whose links can be pulled out.  Inputs are complements, stocks buy time, a second source
or a switch after a delay limits the damage, and a firm's private reason to buy resilience is smaller than society's."""

import math

from explainer.industry.works import world as w


def test_nothing_is_lost_without_a_shock_or_with_a_zero_day_outage():
    web = w.example_web()
    assert w.simulate(web, {}, 120)["total"] == 0.0
    assert w.simulate(web, {"PA12 plant": 0}, 120)["total"] == 0.0


def test_output_is_set_by_the_scarcest_input():
    web = w.example_web()
    r = w.simulate(web, {"PA12 plant": 90}, 200)
    lines, cars = r["output"]["nylon fuel lines"], r["output"]["cars"]
    assert math.isclose(min(cars), 0.6) and math.isclose(min(lines), 0.6)   # the plant's 40% share, once stocks run out
    first = lambda xs: next(i for i, x in enumerate(xs) if x < 0.999)       # noqa: E731
    assert first(cars) > first(lines) > 0                   # stocks buy time at each tier
    assert r["lost"]["phones"] == 0.0                       # a web: the resin plant does not touch phones


def test_more_stock_less_share_and_shorter_outages_all_help():
    base = w.simulate(w.example_web(), {"PA12 plant": 90}, 240)["total"]
    more = w.simulate(w.with_slot(w.example_web(), "nylon fuel lines", "PA12 plant", stock=40), {"PA12 plant": 90}, 240)["total"]
    less = w.simulate(w.example_web(**{"PA12 plant": 0.2}), {"PA12 plant": 90}, 240)["total"]
    short = w.simulate(w.example_web(), {"PA12 plant": 30}, 240)["total"]
    assert base > 50 and more < base and less < base and short < base


def test_the_loss_grows_with_the_outage():
    web = w.example_web()
    losses = [w.simulate(web, {"car-chip plant": d}, 400)["total"] for d in (30, 60, 90, 180)]
    assert losses == sorted(losses) and losses[-1] > losses[0]


def test_rank_stops_only_chokepoints_and_sorts_by_damage():
    r = w.rank(w.example_web(), days=90)
    assert len(r) == 8 and all(x["tier"] == 0 for x in r)
    assert [x["loss"] for x in r] == sorted((x["loss"] for x in r), reverse=True)
    assert r[0]["node"] == "PA12 plant" and r[-1]["loss"] == 0.0


def test_the_lost_value_is_the_shortfall_times_the_value_of_sales():
    web = w.example_web()
    r = w.simulate(web, {"car-chip plant": 90}, 300)
    assert math.isclose(r["lost"]["cars"], sum(8.0 * (1 - x) for x in r["output"]["cars"]))


def test_private_and_social_resilience():
    res = w.resilience(0.05, 90, 0.2, 3.2, 1.0)
    assert math.isclose(res["private"], 0.9) and math.isclose(res["social"], 15.3)
    assert not res["firm_buys"] and res["society_buys"] and math.isclose(res["gap"], 14.4)

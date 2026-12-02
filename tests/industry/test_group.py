"""The Works' group: a holding company allocating one pool of cash among five businesses, against the same businesses
standing alone; the value of a year's investment, the four rules, outside money's price, the head office's knowledge,
and the arithmetic of pyramids."""

import math

from explainer.industry.works import group as g


def test_value_of_a_year_peaks_at_the_best_investment():
    u = g.Unit("x", 10.0, 0.1, 0.3, 4.0)
    best = g.best(u, 0.08)
    assert math.isclose(g.marginal(u, best), 0.08)
    v = [g.created(u, best * k, 0.08) for k in (0.5, 1.0, 1.5)]
    assert v[1] > v[0] and v[1] > v[2]
    assert g.best(g.Unit("y", 10.0, 0.1, 0.07, 2.0), 0.08) == 0.0


def test_value_created_is_the_integral_of_the_excess_return():
    u, r, inv, n = g.Unit("x", 10.0, 0.1, 0.25, 2.0), 0.08, 3.0, 100000
    h = inv / n
    num = sum((g.marginal(u, (i + 0.5) * h) - r) * h for i in range(n)) / r
    assert math.isclose(g.created(u, inv, r), num, rel_tol=1e-6)


def test_picking_winners_beats_standing_alone_beats_socialism():
    G = g.example_group()
    v = g.compare(G, head=0.2)
    assert v["pick"] > v["empire"] > v["alone"] > v["socialist"]


def test_the_group_adds_nothing_when_outside_money_is_free():
    G = g.example_group()
    free = g.compare(G, wedge=0.0, head=0.2)
    dear = g.compare(G, wedge=0.10, head=0.2)
    assert free["alone"] > free["pick"]                  # the head office costs money and adds nothing
    assert dear["pick"] - dear["alone"] > 10.0


def test_a_badly_informed_head_office_does_worse_than_none():
    G = g.example_group()
    vals = [g.run(G, "pick", head=0.2, noise=n)["value"] for n in (0.0, 0.5, 1.0)]
    assert vals[0] > vals[1] > vals[2]
    assert vals[2] < g.run(G, "alone", head=0.2)["value"]


def test_standing_alone_pays_out_the_cash_cows_surplus():
    G = g.example_group()
    alone, pick = g.run(G, "alone"), g.run(G, "pick")
    assert alone["paid_out"] > pick["paid_out"] > 0 and alone["borrowed"] > 0 and pick["borrowed"] == 0


def test_pyramids_separate_control_from_cash_flow():
    p = g.pyramid([0.51, 0.51, 0.51])
    assert math.isclose(p["claim"], 0.51 ** 3) and p["controls"] and math.isclose(p["gain_per_dollar_moved"], 1 - 0.51 ** 3)
    assert not g.pyramid([0.5, 0.5])["controls"]          # half is not a majority

"""The Works' regimes: one steel industry, and one company in it, under five rule books."""

import math
from dataclasses import replace

from explainer.industry.works import regimes as G


def test_demand_booms_then_slumps():
    m = G.Market()
    d = [G.demand(m, t) for t in range(m.years)]
    assert math.isclose(d[1] / d[0], 1 + m.boom)
    assert math.isclose(d[m.boom_years] / d[m.boom_years - 1], 1 - m.slump)
    assert d[-1] > d[m.boom_years]


def test_price_clears_the_market_or_falls_to_cost():
    r = G.run(G.Rules("free"))
    m = G.Market()
    for t in range(m.years):
        A = G.demand(m, t)
        p, K, Q = r["price"][t], r["capacity"][t], r["output"][t]
        assert p >= m.c - 1e-12
        assert Q <= K + 1e-9
        if p > m.c + 1e-9:
            assert math.isclose(p * Q, A, rel_tol=1e-9)        # buyers spend A at the clearing price
        else:
            assert Q < K                                        # idle capacity at cost


def test_licences_make_steel_scarce_and_dear():
    free = G.run(G.Rules("free", entry="free"))
    lic = G.run(G.Rules("lic", entry="licensed", exit=False))
    assert lic["cap_end"] < free["cap_end"]
    assert lic["price_after"] > free["price_after"]
    assert lic["pv"] > free["pv"]


def test_subsidized_entry_builds_overcapacity_and_dilutes_the_incumbent():
    free = G.run(G.Rules("free", rate=0.08, entry="free"))
    sub = G.run(G.Rules("sub", rate=0.08, entry="subsidized", subsidy=0.25, exit=False, state_push=0.08))
    assert sub["overcapacity"] > free["overcapacity"]
    assert sub["price_after"] <= free["price_after"]
    assert sub["own_share_end"] < free["own_share_end"]


def test_coordinated_entry_keeps_the_incumbents_share():
    r = G.run(G.Rules("coord", entry="coordinated", exit=False))
    assert math.isclose(r["own_share_end"], G.Market().share0, rel_tol=1e-9)


def test_harder_layoffs_mean_smaller_cuts_in_the_slump():
    easy = G.run(G.Rules("easy", fire=0.0))
    hard = G.run(G.Rules("hard", fire=0.8))
    assert hard["slump_job_cut"] < easy["slump_job_cut"]
    assert max(hard["hoarded"]) > 0 and max(easy["hoarded"]) == 0


def test_cheaper_capital_builds_more():
    dear = G.run(G.Rules("dear", rate=0.12))
    cheap = G.run(G.Rules("cheap", rate=0.04))
    assert cheap["cap_end"] > dear["cap_end"]


def test_the_film_rule_books_order():
    r = G.compare()
    assert r["China"]["overcapacity"] > r["America"]["overcapacity"] > r["India (licences)"]["overcapacity"]
    assert r["India (licences)"]["price_after"] > max(v["price_after"] for k, v in r.items() if k != "India (licences)")
    assert r["Japan and Korea"]["slump_job_cut"] < r["America"]["slump_job_cut"]
    assert replace(G.RULEBOOKS[0], rate=0.2).rate == 0.2

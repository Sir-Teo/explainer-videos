"""The Works' partnership: the steady state, Maister's identity, promotion and hiring policies, the tournament, and who
keeps the saving when software does junior work."""

import math

from explainer.industry.works import partnership


def test_steady_state_is_steady():
    f = partnership.Firm(growth=0.0)
    path = f.simulate(6)
    assert all(abs(a["partners"] - path[0]["partners"]) < 1e-6 for a in path)
    assert all(abs(a["ppp"] - path[0]["ppp"]) < 1e-3 for a in path)
    assert abs(path[0]["associates"] - sum(f.cohorts())) < 1e-9


def test_maister_identity():
    f = partnership.Firm()
    a = f.simulate(0)[0]
    lv = f.levers(a)
    prod = lv["margin"] * lv["rate"] * lv["hours_per_lawyer"] * lv["lawyers_per_partner"]
    assert math.isclose(prod, a["ppp"], rel_tol=1e-9)
    assert math.isclose(partnership.maister(0.38, 626.0, 7.1), 0.38 * 626.0 * 7.1)


def test_promotion_dilutes_and_hiring_needs_work():
    f = partnership.Firm()
    base = f.simulate(5)[-1]
    gen, tight = f.simulate(5, promote=0.6)[-1], f.simulate(5, promote=0.1)[-1]
    assert gen["partners"] > base["partners"] > tight["partners"]
    assert gen["ppp"] < base["ppp"] < tight["ppp"]
    many = f.simulate(5, hires=120)[-1]
    assert many["util"] < base["util"] and many["ppp"] < base["ppp"] and many["leverage"] > base["leverage"]


def test_utilization_has_a_ceiling():
    f = partnership.Firm(growth=0.05)
    path = f.simulate(10)
    assert max(a["util"] for a in path) <= f.cap + 1e-12
    assert path[-1]["util"] == f.cap


def test_tournament():
    f = partnership.Firm()
    t, gen = f.tournament(), f.tournament(promote=0.6)
    assert math.isclose(t["reach"], f.stay ** (f.years - 1))
    assert math.isclose(t["odds"], t["reach"] * f.promote)
    assert gen["odds"] > t["odds"] and gen["ppp"] < t["ppp"] and t["prize"] > 0


def test_who_keeps_the_saving():
    f = partnership.Firm()
    base = f.simulate(5)[-1]
    hourly, fixed = partnership.automate(f, 0.3, 5)[-1], partnership.automate(f, 0.3, 5, keep_billing=True)[-1]
    assert hourly["associates"] < base["associates"] and fixed["associates"] == hourly["associates"]
    assert hourly["revenue"] < base["revenue"] and math.isclose(fixed["revenue"], base["revenue"])
    assert hourly["ppp"] < base["ppp"] < fixed["ppp"]

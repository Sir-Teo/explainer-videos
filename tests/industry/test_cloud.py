"""The Works' cloud region, pooling and a landlord's hall (Part 37)."""

import doctest

from explainer.industry.works import cloud as C


def test_doctest():
    assert doctest.testmod(C).failed == 0


def test_capacity_has_an_interior_best():
    s = C.Region().sweep(paths=150)
    best = max(s, key=lambda b: s[b]["profit"])
    assert -0.15 < best < 0.3
    assert s[-0.2]["lost"] > s[best]["lost"] and s[0.6]["utilization"] < s[best]["utilization"]


def test_server_life_and_dollar():
    r = C.Region()
    assert r.with_(server_life=6).simulate(0.05, 100)["margin"] > r.with_(server_life=5).simulate(0.05, 100)["margin"]
    d = r.dollar(0.75)
    assert abs(d["revenue"] - d["dep"] - d["energy"] - d["opex"] - d["profit"]) < 1


def test_pooling_and_colo():
    p1, p100 = C.pooling(1), C.pooling(100)
    assert p100["util_pooled"] > p1["util_pooled"] and p1["util_alone"] == p1["util_pooled"]
    c = C.colo()
    assert 0.05 < c["yield_"] < 0.2 and c["after_dep"] < c["yield_"]

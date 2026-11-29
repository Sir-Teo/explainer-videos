"""The Works' model lab: the best price of a model against a cheaper rival, the decaying lead, a GPU cluster's year and
the revenue a build-out needs."""

from explainer.industry.works import lab


def test_best_price_is_far_above_serving_cost_and_cost_plus_loses():
    m = lab.Model()
    p, r = m.best()
    assert p > 4 * m.serve and r["profit"] > 0 and r["payback"] is not None
    assert m.run(m.serve * 1.2)["profit"] < 0


def test_lead_fades_and_faster_catch_up_hurts():
    m = lab.Model()
    r = m.run(8.0)
    assert r["share"][0] > 3 * r["share"][-1]
    assert m.with_(half_life=3).best()[1]["profit"] < m.best()[1]["profit"] < m.with_(half_life=12).best()[1]["profit"]


def test_a_cheap_rival_caps_the_leader():
    m = lab.Model()
    assert m.with_(rival=0.1).best()[1]["profit"] < 0 < m.with_(rival=2.0).best()[1]["profit"]


def test_cluster_life_and_needed_revenue():
    short, long_ = lab.Cluster(life=3).year(), lab.Cluster(life=6).year()
    assert short["profit"] < 0 < long_["profit"]
    assert lab.needed_revenue(100e9, life=3) > lab.needed_revenue(100e9, life=5) > lab.needed_revenue(100e9, life=7)

"""The Works' toll collectors: a feed's price raised too fast, liquidity that protects an exchange, netting through a
clearing house and rating shopping."""

from explainer.industry.works import standard


def test_moderate_raises_beat_fast_ones():
    f = standard.Feed()
    s = f.sweep()
    best = max(s, key=lambda r: s[r]["pv"])
    assert 0.03 <= best <= 0.12
    assert s[best]["pv"] > s[0.0]["pv"] > s[0.25]["pv"]
    assert f.cliff(0.25) < f.cliff(0.15) < f.cliff(best)


def test_cascades_lower_the_best_raise():
    f = standard.Feed()
    assert f.with_(spillover=0.0).best() > f.best()


def test_liquidity_protects_the_incumbent_until_the_fee_gap_is_large():
    assert standard.venues(fee_a=0.30, fee_b=0.0)[-1] > 0.9
    assert standard.venues(fee_a=0.60, fee_b=0.0)[-1] < 0.1
    assert standard.venues(fee_a=0.30, fee_b=0.0, share_a=0.55)[-1] < 0.1


def test_netting_and_shopping():
    c = standard.clearing()
    assert c["ccp"] < c["bilateral"] < c["gross"]
    assert abs(standard.shopping(1, 1.0)) < 0.02
    assert standard.shopping(3, 2.0) > standard.shopping(3, 0.5) > standard.shopping(2, 0.5) > 0
    assert abs(standard.toll(1e6, 1.0) - 100.0) < 1e-9

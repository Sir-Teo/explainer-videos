"""The Works' dealer: a block bid against rivals, a seller who may know more, and the unwind."""

from explainer.industry.works import dealer


def test_a_keen_bid_wins_and_loses_money_a_mean_one_rarely_wins():
    b = dealer.Block()
    keen, best, mean = b.outcome(0.01), b.best(), b.outcome(0.06)
    assert keen["win"] > 0.95 and keen["expected"] < 0
    assert mean["win"] < 0.01
    assert 0.02 < best["discount"] < 0.04 and best["expected"] > 0


def test_informed_sellers_widen_the_best_discount():
    assert dealer.Block(informed=0.5).best()["discount"] > dealer.Block(informed=0.1).best()["discount"]


def test_selling_faster_costs_more_impact_and_less_risk():
    b = dealer.Block()
    fast, slow = b.outcome(0.03, 1.0), b.outcome(0.03, 0.05)
    assert fast["impact"] > slow["impact"] and fast["sd_mkt"] < slow["sd_mkt"]
    assert b.days(1.0) == 3 and b.days(0.05) == 60


def test_paths_include_informed_sellers():
    ps = dealer.Block().paths(n=10, seed=3)
    assert sum(p["informed"] for p in ps) == 3 and all(len(p["path"]) == 16 for p in ps)

"""The Works' insurer: the cycle, pooling, the chain ladder and a reinsurance layer."""

from explainer.industry.works import insurer


def test_following_a_soft_market_spends_capital_and_holding_pays():
    c = insurer.Cycle()
    follow, hold = c.run(0.0), c.run(1.0)
    assert min(follow["capital"]) < min(hold["capital"])
    assert sum(follow["constrained"]) > 0 and sum(hold["constrained"]) == 0
    assert hold["cum_profit"] > follow["cum_profit"]


def test_some_give_beats_none_and_all():
    c = insurer.Cycle()
    best = max((d / 20 for d in range(21)), key=lambda d: c.run(d)["cum_profit"])
    assert 0.0 < best < 1.0


def test_pooling_shrinks_the_swing_until_a_shared_loss_remains():
    assert insurer.pool(100)["cv"] > 9 * insurer.pool(10_000)["cv"]
    big = insurer.pool(1_000_000, shared=0.1)["cv"]
    assert 0.099 < big < 0.102


def test_chain_ladder_and_layer():
    cl = insurer.chain_ladder([[100, 180, 200], [110, 200], [120]])
    assert cl["reserve"][0] == 0 and cl["ultimate"][2] > 120 * 1.7
    assert insurer.layer(1200, 500, 500) == 500 and insurer.layer(700, 500, 500) == 200

"""The Works' console: tipping on price, the fee's limit, the split of a game's price and free to play."""

from explainer.industry.works import console


def test_best_price_is_below_launch_cost_and_profit_comes_from_games():
    g = console.Generation()
    runs = {p: g.run(p, 0.30) for p in range(299, 700, 25)}
    best = max(runs, key=lambda p: runs[p]["profit"])
    assert best < g.cost
    assert runs[best]["sw_total"] > runs[best]["hw_total"]
    assert runs[best]["hw"][0] < 0                      # the first year's boxes are sold at a loss


def test_matching_the_rival_splits_the_market_and_undercutting_tips_it():
    g = console.Generation()
    even, under = g.run(g.rival_price, g.rival_fee), g.run(g.rival_price - 50, g.rival_fee)
    assert abs(even["final_share"] - 0.5) < 0.01
    assert under["final_share"] > 0.65 and under["final_titles"] > 3 * under["rival_titles"]


def test_too_high_a_fee_drives_developers_to_the_rival():
    g = console.Generation()
    lo, hi = g.run(399, 0.3), g.run(399, 0.7)
    assert hi["final_titles"] < hi["rival_titles"] and lo["final_titles"] > lo["rival_titles"]


def test_store_split_and_free_to_play():
    s = console.store_split(70.0, 0.30, 0.0, 0.15)
    assert abs(sum(v for _, v in s) - 70.0) < 1e-9 and s[0][1] == 21.0
    f = console.f2p(138e6, 0.013, 9.98)
    assert abs(f["payers"] - 1.794e6) < 1 and abs(f["per_user"] - 0.13) < 0.001

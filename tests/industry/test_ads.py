"""The Works' advertising: the generalized second price, the publisher's ad load, the reserve and the chain."""

import numpy as np

from explainer.industry.works import ads


def test_gsp_prices_are_next_score_over_quality_and_respect_reserve():
    scores = np.array([3.0, 2.0, 1.0])
    q = np.array([1.0, 2.0, 0.5])
    wins, price = ads.gsp(scores, q, np.array([0.1, 0.05]), reserve=0.0)
    assert list(wins) == [0, 1]
    assert np.allclose(price, [2.0 / 1.0, 1.0 / 2.0])
    wins, price = ads.gsp(scores, q, np.array([0.1, 0.05]), reserve=1.5)
    assert list(wins) == [0, 2] and np.allclose(price, [1.5, 1.5])  # advertiser 1's score 2 < 1.5 x quality 2


def test_more_slots_raise_revenue_per_page_but_lower_the_price_of_each():
    m = ads.Market()
    p1, p3, p6 = m.page(1), m.page(3), m.page(6)
    assert p1["revenue"] < p3["revenue"] < p6["revenue"]
    assert p1["cpm"] > p3["cpm"] > p6["cpm"]


def test_competition_raises_revenue_and_a_reserve_helps_only_thin_markets():
    rev = [ads.Market(advertisers=n).page(3)["revenue"] for n in (2, 4, 10, 20)]
    assert rev == sorted(rev)
    thin = ads.Market(advertisers=3)
    assert thin.page(2, 0.6)["revenue"] > thin.page(2, 0.0)["revenue"]
    assert thin.page(2, 2.0)["revenue"] < thin.page(2, 0.0)["revenue"]


def test_targeting_creates_value_mostly_for_advertisers():
    a, b = ads.Market().page(3), ads.Market(targeted=False).page(3)
    assert b["value"] / a["value"] < b["revenue"] / a["revenue"] < 1


def test_publisher_long_run_load_is_lower_than_short_run():
    s = ads.Publisher().sweep()
    best_total = max(s, key=lambda k: s[k]["total"])
    best_first = max(s, key=lambda k: s[k]["first"])
    assert 2 <= best_total <= 5 and best_first > best_total


def test_chain_adds_up():
    c = ads.chain()
    assert abs(sum(v for _, v in c) - 1.0) < 1e-12 and c[-1][0] == "publisher" and 0.5 < c[-1][1] < 0.6

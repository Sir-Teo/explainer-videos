"""The Works' college: one price against a list price with aid, merit aid's price, a larger class, a cheap price that
needs a subsidy, and Baumol's rising relative price of teaching."""

from explainer.industry.works import university


def test_one_price_trades_revenue_for_ability():
    c = university.College()
    front = c.frontier([20_000.0, 35_000.0, 52_500.0])
    revs, abls = [r for _, _, r in front], [a for _, a, _ in front]
    assert revs == sorted(revs) and abls == sorted(abls, reverse=True)
    assert 40_000 <= c.best_flat() <= 60_000


def test_list_price_with_need_aid_beats_a_single_price():
    c = university.College()
    flat, aid = c.admit(35_000.0), c.admit(70_000.0, need=1.0)
    assert aid["revenue"] > flat["revenue"] and aid["ability"] >= flat["ability"] - 0.01
    assert aid["poor_share"] > flat["poor_share"]
    assert 0.3 < aid["discount"] < 0.6 and aid["paying_list"] < 0.5
    dear = c.admit(52_500.0)
    assert dear["poor_share"] < aid["poor_share"] and dear["ability"] < aid["ability"]


def test_merit_aid_buys_ability_with_revenue_and_places():
    c = university.College()
    a, b = c.admit(70_000.0, need=1.0), c.admit(70_000.0, need=1.0, merit=4_000.0)
    assert b["ability"] > a["ability"] and b["revenue"] < a["revenue"] and b["poor_share"] < a["poor_share"]
    assert b["paying_list"] <= a["paying_list"]


def test_a_larger_class_earns_more_and_ranks_lower():
    c = university.College()
    small = c.admit(70_000.0, need=1.0, merit=4_000.0)
    big = c.with_(seats=1500).admit(70_000.0, need=1.0, merit=4_000.0)
    assert big["revenue"] > small["revenue"] and big["ability"] < small["ability"]


def test_cheap_and_selective_needs_a_subsidy():
    c = university.College()
    cheap = c.admit(20_000.0)
    assert cheap["enrolled"] == c.seats and cheap["willing"] > 4 * c.seats
    assert cheap["surplus"] < 0 and cheap["ability"] > c.admit(52_500.0)["ability"]


def test_baumol():
    b = university.baumol(40, 0.02)
    assert b["relative"][0] == 1.0 and abs(b["relative"][-1] - 1.02 ** 40) < 1e-9
    assert all(y > x for x, y in zip(b["relative"], b["relative"][1:]))
    assert university.baumol(40, 0.0)["relative"][-1] == 1.0

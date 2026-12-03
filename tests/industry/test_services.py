"""The Works' services firms: the fixed-price bid and its winner's curse, the delivery model's margin drift, and the
staffing agency through a cycle."""

import math

from explainer.industry.works import services


def test_markup_trades_wins_for_margin():
    lo, hi = services.auction(markup=0.1), services.auction(markup=0.6)
    assert lo["win_rate"] > hi["win_rate"]
    assert lo["margin_on_wins"] < hi["margin_on_wins"] and lo["loss_share"] > hi["loss_share"]


def test_symmetric_bidders_split_the_wins():
    a = services.auction(markup=0.3, rivals=0.3, bidders=4)
    assert abs(a["win_rate"] - 0.25) < 0.02


def test_winners_curse_grows_with_bidders():
    m = [services.auction(markup=0.3, rivals=0.3, bidders=b) for b in (1, 2, 4, 8)]
    assert all(x["margin_on_wins"] > y["margin_on_wins"] for x, y in zip(m, m[1:]))
    assert all(x["winner_error"] > y["winner_error"] for x, y in zip(m, m[1:]))
    assert abs(m[0]["winner_error"]) < 0.02
    assert services.time_and_materials(0.3)["margin"] > m[2]["margin_on_wins"]


def test_vaguer_work_needs_a_bigger_markup():
    a, b = services.best_markup(sigma=0.1)[0], services.best_markup(sigma=0.3)[0]
    assert b > a


def test_delivery_margin_and_drift():
    d = services.Delivery()
    y = d.year()
    assert math.isclose(y["margin"], (y["revenue"] - y["cost"]) / y["revenue"])
    flat, rup = d.drift(10, wage=0.08, rates=0.02), d.drift(10, wage=0.08, rates=0.02, rupee=0.037)
    assert flat[-1]["margin"] < rup[-1]["margin"] < flat[0]["margin"]
    same = d.drift(5, wage=0.02, rates=0.02)
    assert abs(same[-1]["margin"] - same[0]["margin"]) < 1e-9
    assert services.arbitrage(135_980, 30_000)["saving"] > 0.5


def test_agency_through_a_cycle():
    a = services.Agency()
    up, down = a.year(60e6), a.year(44e6)
    assert math.isclose(up["gross_margin"], down["gross_margin"])
    assert up["op_margin"] > 0 > down["op_margin"]

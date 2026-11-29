"""The Works' card network: interchange too low and too high, where a purchase's money goes, and who pays for rewards."""

from explainer.industry.works import cards


def test_volume_peaks_between_the_extremes():
    n = cards.Network()
    best = n.best()
    assert 0.01 < best < 0.025
    assert n.volume(0.005) < n.volume(best) > n.volume(0.03)
    s = n.sweep()
    acc = [s[k]["acceptance"] for k in sorted(s)]
    use = [s[k]["usage"] for k in sorted(s)]
    assert acc == sorted(acc, reverse=True) and use == sorted(use)


def test_rewards_need_interchange_above_the_issuers_costs():
    n = cards.Network()
    assert n.rewards(0.005) == 0.0 and n.usage(0.005) == n.u0
    assert abs(n.rewards(0.016) - (0.016 - n.issuer_cost)) < 1e-12


def test_purchase_adds_up():
    n = cards.Network()
    p = n.purchase(n.best(), 100.0)
    assert abs(p["merchant"] + p["fee"] - 100.0) < 1e-9
    assert abs(p["interchange"] + p["acquirer"] + p["network"] - p["fee"]) < 1e-9
    assert abs(p["rewards"] + p["issuer_keeps"] - p["interchange"]) < 1e-9
    assert p["network"] < p["acquirer"] < p["interchange"]


def test_cash_payers_subsidize_card_rewards():
    n = cards.Network()
    w = n.who_pays(n.best())
    assert w["cash_user"] < w["card_user"] < 0
    c = n.who_pays(0.005)
    assert abs(c["cash_user"] - c["card_user"]) < 1e-9 and c["cash_user"] > w["cash_user"]


def test_a_tougher_merchant_side_lowers_the_best_fee():
    n = cards.Network()
    assert n.with_(m0=0.02).best() < n.best()

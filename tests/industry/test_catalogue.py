"""The Works' music business: the streaming pool under two rules, a subscription's split, recoupment, a catalogue's value,
a ticket and the long tail."""

from explainer.industry.works import catalogue


def test_both_rules_pay_out_the_same_pot():
    p = catalogue.Pool()
    a, b = p.payouts("pro_rata"), p.payouts("user_centric")
    pot = p.accounts * p.price * p.rights
    assert abs(sum(a.values()) - pot) < 1e-3 and abs(sum(b.values()) - pot) < 1e-3


def test_user_centric_moves_money_to_light_listeners_artists_and_away_from_loops():
    p = catalogue.Pool()
    a, b = p.payouts("pro_rata"), p.payouts("user_centric")
    assert b["jazz"] > 3 * a["jazz"]
    assert b["farm"] < 0.05 * a["farm"]
    assert b["sleep"] < a["sleep"]                      # playing all night no longer buys a bigger share


def test_more_listening_lowers_the_value_of_a_play():
    p = catalogue.Pool()
    g = dict(p.groups)
    h = g["heavy"]
    g["heavy"] = (h[0], 2 * h[1], h[2])
    assert p.with_(groups=g).per_stream() < p.per_stream()


def test_split_adds_up_and_deal_repays_the_label_first():
    s = catalogue.split(11.0)
    assert abs(sum(v for _, v in s) - 11.0) < 1e-9
    d = catalogue.Deal().path()
    assert not d["recouped"] and d["label_total"] > 0 and d["artist_total"] == 0
    assert catalogue.Deal(royalty=0.5).path()["recouped"]


def test_catalogue_value_falls_with_the_discount_rate():
    c = catalogue.Catalogue()
    assert c.multiple(0.05) > c.multiple(0.07) > c.multiple(0.11)


def test_ticket_and_long_tail():
    t = catalogue.ticket(face=120.0)
    assert abs(sum(v for _, v in t[1:]) - 120.0) < 1e-9
    lt = catalogue.long_tail()
    assert lt["top1"] > 0.5 and lt["over_1000000"] < lt["over_100000"] < lt["over_10000"]

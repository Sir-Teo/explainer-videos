"""The Works' diligence: an invented target, the deck generated from it, the checks, and the deal with its debt."""

import math
from dataclasses import replace

from explainer.industry.works import diligence as D


def test_the_book_adds_up():
    t = D.Truth()
    b = D.book(t)
    for k in range(len(t.years)):
        assert math.isclose(b["revenue"][k], sum(b["office_rev"][k]) + b["legacy_rev"][k] + t.dso[k])
        assert math.isclose(b["adjusted"][k] - b["reported"][k], t.one_offs[k])
        assert math.isclose(b["reported"][k] - b["cash_ebitda"][k], b["rd_cap"][k])


def test_the_deck_flatters_but_is_true_to_its_definitions():
    t = D.Truth()
    d = D.deck(t, 678288)
    b = D.book(t)
    assert math.isclose(d["revenue"], b["revenue"][-1])
    assert d["adjusted_ebitda"] > b["cash_ebitda"][-1]
    assert d["churn"] < 100 * (1 - t.first_retain[-1])        # pooled churn understates the newest cohort's
    assert d["nrr"] > 100                                     # the large customer's growth lifts pooled retention
    assert d["market"] > 5 * D.market(136140, 6.0)


def test_cohorts_and_concentration():
    t = D.Truth()
    c = D.cohorts(t)
    firsts = [c[y][1] for y in t.years[:-1]]
    assert firsts == sorted(firsts, reverse=True)
    conc = D.concentration(t)
    assert conc["top"] > 20 and conc["top"] > conc["top_then"]


def test_unit_economics_worsen_with_churn():
    t = D.Truth()
    assert D.unit(t, 0.07)["ratio"] > 3 * D.unit(t, 0.22)["ratio"]
    assert math.isclose(D.unit(t, 0.25)["life"], 4.0)


def test_the_downside_breaks_the_covenant_and_less_debt_fixes_it():
    t = D.Truth()
    ask = 16 * D.deck(t, 678288)["adjusted_ebitda"]
    down = D.Case("downside", new_offices=1400, first_retain=0.74, price_up=0.02, dso_after=0.0, days=80)
    r = D.lbo(t, down, ask)
    assert r["breach"] and r["irr"] < 0
    lev = D.safe_leverage(t, down, ask)
    assert lev < 6.0
    assert not D.lbo(t, down, ask, leverage=lev - 0.01)["breach"]


def test_a_lower_price_raises_the_return_and_max_price_hits_the_hurdle():
    t = D.Truth()
    base = D.Case()
    assert D.lbo(t, base, 400)["irr"] > D.lbo(t, base, 600)["irr"]
    p = D.max_price(t, base, 0.20)
    assert abs(D.lbo(t, base, p)["irr"] - 0.20) < 0.002


def test_renewing_the_large_customer_rescues_the_downside():
    t = D.Truth()
    ask = 16 * D.deck(t, 678288)["adjusted_ebitda"]
    down = D.Case("downside", new_offices=1400, first_retain=0.74, price_up=0.02, dso_after=0.0, days=80)
    assert D.lbo(t, replace(down, dso_after=20.0), ask)["irr"] > D.lbo(t, down, ask)["irr"]


def test_irr_and_implied_growth():
    assert abs(D.irr([-100, 0, 0, 0, 0, 100 * 1.2 ** 5]) - 0.2) < 1e-6
    t = D.Truth()
    adj = D.book(t)["adjusted"][-1]
    g = D.implied_growth(t, 14 * adj / 1.2 ** 5 * 1.0)
    assert abs(g) < 1e-9


def test_the_film_numbers():
    from videos.industry.industry63.compute import results
    R = results()
    assert R["market"]["dental"]["estab"] == 136140
    assert R["deal"]["runs"]["seller"]["irr"] > R["deal"]["runs"]["base"]["irr"] > R["deal"]["runs"]["downside"]["irr"]
    assert R["memo"]["bid"] < R["deal"]["ask"]
    assert not R["memo"]["at_safe"]["downside"]["breach"]

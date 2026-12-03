"""Every number in Part 63 of *Industry, Built* ("Due Diligence"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry63.compute        # prints the film's numbers

Items:
    target     the invented target, built from the Register's assumptions, and its ledger
    deck       the seller's presentation, generated from the truth
    market     America's dental offices and health offices (SUSB 2022), dentists' revenue (Census via FRED), the market
               bottom-up against the deck's
    checks     customers (concentration, cohorts), unit economics, quality of earnings, cash conversion
    deal       what must be true at the asking price; three cases; the debt; the highest price for the hurdle
    memo       the recommendation's numbers
    called     HP and Autonomy, Caterpillar and Siwei, Microsoft and aQuantive, and acquirers' returns
"""

from __future__ import annotations

import functools

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import diligence as D


def susb() -> dict:
    out = {}
    for r in read("census_dental"):
        out[(str(int(r["naics"])), r["size"][:2])] = dict(name=r["industry"], firms=int(r["firms"]), estab=int(r["establishments"]),
                                               emp=int(r["employment"]), receipts=int(r["receipts_k"]) / 1e6)
    return out


def truth() -> D.Truth:
    """The invented target, with its key facts taken from the Register's assumptions."""
    t = D.Truth()
    scale = get("wk63.dso") / t.dso[-1]
    old, new = get("wk63.retain_old") / 100, get("wk63.retain_new") / 100
    steps = len(t.years) - 1
    retain = tuple(old + (new - old) * k / steps for k in range(len(t.years)))
    return D.replace(t, dso=tuple(x * scale for x in t.dso), first_retain=retain,
                     rd_capitalized=get("wk63.capitalized") / 100, list_price=get("wk63.list"))


def cases() -> dict:
    return {"seller": D.Case("the seller's case", new_offices=1700, new_growth=0.08, first_retain=0.88, price_up=0.04,
                             dso_after=None, dso_growth=0.15, days=60),
            "base": D.Case("diligence base case", first_retain=get("wk63.retain_new") / 100),
            "downside": D.Case("downside: the DSO leaves", new_offices=1400, first_retain=0.74, price_up=0.02,
                               dso_after=0.0, days=80)}


def deal_kw() -> dict:
    return dict(leverage=get("wk63.leverage"), rate=get("wk63.rate") / 100, exit_multiple=get("wk63.exit"),
                covenant=get("wk63.covenant"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    t = truth()
    b = D.book(t)
    S = susb()
    all_offices = S[("621", "01")]["estab"]
    R["target"] = dict(truth=t, book=b)
    dk = D.deck(t, all_offices)
    R["deck"] = dk

    # the market
    dent = S[("621210", "01")]
    big = S[("621210", "09")]
    rev = {int(r["month"][:4]): float(r["value"]) / 1000 for r in read("fred_diligence") if r["series"] == "REVEF6212ALLEST"}
    spend = get("wk63.spend")
    mkt = D.market(dent["estab"], spend)
    R["market"] = dict(dental=dent, dso=big, all=S[("621", "01")], physicians=S[("6211", "01")], other=S[("6213", "01")],
                       revenue=rev, spend=spend, bottom_up=mkt, deck=dk["market"], share=100 * b["revenue"][-1] / 1000 / mkt,
                       deck_share=100 * b["revenue"][-1] / 1000 / dk["market"], it_share=100 * mkt / dent["receipts"],
                       growth=100 * ((rev[2022] / rev[2012]) ** 0.1 - 1), dso_share=100 * big["receipts"] / dent["receipts"],
                       dso_estab=100 * big["estab"] / dent["estab"])

    # the checks
    conc = D.concentration(t)
    coh = D.cohorts(t)
    q = D.qoe(t)
    c = D.cash(t)
    new_churn = 1 - t.first_retain[-1]
    R["checks"] = dict(concentration=conc, cohorts=coh, qoe=q, cash=c, unit_deck=D.unit(t, dk["churn"] / 100),
                       unit_new=D.unit(t, new_churn), new_churn=100 * new_churn,
                       dso_growth=100 * (t.dso[-1] - t.dso[0]) / (b["revenue"][-1] - b["revenue"][0]))

    # the deal
    ask = get("wk63.ask") * dk["adjusted_ebitda"]
    kw = deal_kw()
    hurdle = get("wk63.hurdle") / 100
    runs = {k: D.lbo(t, cs, ask, **kw) for k, cs in cases().items()}
    maxp = {k: D.max_price(t, cs, hurdle, **kw) for k, cs in cases().items()}
    R["deal"] = dict(ask=ask, implied=100 * D.implied_growth(t, ask, kw["exit_multiple"], hurdle),
                     past=100 * ((b["adjusted"][-1] / b["adjusted"][0]) ** (1 / (len(b["years"]) - 1)) - 1),
                     runs=runs, max_price=maxp, cases=cases(), hurdle=hurdle, kw=kw)

    # the memo
    bid = 10 * int(maxp["base"] // 10)
    at_bid = {k: D.lbo(t, cs, bid, **kw) for k, cs in cases().items()}
    kw_no_lev = {k: v for k, v in kw.items() if k != "leverage"}
    safe = D.safe_leverage(t, cases()["downside"], bid, **kw_no_lev)
    safe_lev = int(safe * 2) / 2                                   # rounded down to a half turn
    at_safe = {k: D.lbo(t, cs, bid, leverage=safe_lev, **kw_no_lev) for k, cs in cases().items()}
    R["memo"] = dict(bid=bid, multiple=bid / dk["adjusted_ebitda"], cash_multiple=bid / q["cash"], at_bid=at_bid,
                     ask_multiple=get("wk63.ask"), safe=safe, safe_lev=safe_lev, at_safe=at_safe)

    # looking back
    R["called"] = dict(hp=dict(offer=get("hp63.offer"), premium=get("hp63.premium"), consideration=get("hp63.consideration"),
                               impairment=get("hp63.impairment"), hardware=get("acl63.hardware"), share=get("acl63.share"),
                               quantum=get("hpe63.quantum"), sought=get("hpe63.sought")),
                       cat=get("cat63.impairment"), msft=(get("msft63.price"), get("msft63.impairment")),
                       mss=(get("mss63.loss"), get("mss63.cents"), get("mss63.cents80")))
    return R


def main():
    R = results()
    b = R["target"]["book"]
    for k, y in enumerate(b["years"]):
        print(y, "revenue", round(b["revenue"][k], 1), "adjusted", round(b["adjusted"][k], 1), "cash", round(b["cash_ebitda"][k], 1),
              "offices", round(b["active"][k]))
    print("deck", {k: round(v, 1) for k, v in R["deck"].items()})
    M = R["market"]
    print("market", M["dental"]["estab"], M["all"]["estab"], round(M["bottom_up"], 2), round(M["deck"], 2), round(M["share"], 1),
          round(M["deck_share"], 2), round(M["it_share"], 2), round(M["growth"], 1), round(M["dso_share"], 1), round(M["dso_estab"], 1))
    C = R["checks"]
    print("checks", {k: round(v, 1) if isinstance(v, float) else v for k, v in C["concentration"].items()},
          {k: round(v, 1) for k, v in C["qoe"].items()}, [round(x) for x in C["cash"]["conversion"]],
          round(C["unit_deck"]["ratio"], 1), round(C["unit_new"]["ratio"], 1), round(C["dso_growth"], 1))
    Dd = R["deal"]
    print("deal ask", round(Dd["ask"], 1), "implied", round(Dd["implied"], 1), "past", round(Dd["past"], 1))
    for k, r in Dd["runs"].items():
        print(" ", k, round(100 * r["irr"], 1), round(r["worst"], 2), r["breach"], "max", round(Dd["max_price"][k], 1))
    Mm = R["memo"]
    print("memo bid", Mm["bid"], round(Mm["multiple"], 1), round(Mm["cash_multiple"], 1),
          {k: (round(100 * r["irr"], 1), round(r["worst"], 2), r["breach"]) for k, r in Mm["at_bid"].items()})
    print("safe leverage", round(Mm["safe"], 2), Mm["safe_lev"],
          {k: (round(100 * r["irr"], 1), round(r["worst"], 2), r["breach"]) for k, r in Mm["at_safe"].items()})


if __name__ == "__main__":
    main()

"""Every number in Part 44 of *Industry, Built* ("Investment Banks and Markets"), from the Register, the Filing Room, the
transcribed tables and the Works.

    python -m videos.industry.industry44.compute        # prints the film's numbers; writes .cache/industry44/computed.json

Items:
    hook        Goldman Sachs, the last big partnership, goes public in 1999
    run         the Run it block trade: a bid, rivals, a seller who may know more, the unwind (the Works)
    three       advice, underwriting and markets under one roof: Goldman's and Morgan Stanley's revenue
    fee         the underwriting fee and the first-day pop (Ritter)
    advice      advisory fees through the cycle; the boutiques
    market      making markets: inventory, risk and the machines (Goldman's VaR; Virtu)
    traffic     the intermission's series: jobs in securities, dealers' assets, corporate stocks and bonds
    prime       prime brokerage, financing and Archegos
    after       leverage, returns and pay: 1998, 2007, 2025
    conflicts   the 2003 research settlement; the advisers' fees on AOL and Time Warner
    landscape   the firms by revenue, pre-tax margin and pay
    called      AOL and Time Warner's projected synergies; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.data.tables import table
from explainer.industry.register import get
from explainer.industry.works import dealer

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry44"

NAMES = {"GS": ("Goldman Sachs", "bulge"), "MS": ("Morgan Stanley", "bulge"), "JEF": ("Jefferies", "bulge"),
         "EVR": ("Evercore", "boutique"), "LAZ": ("Lazard", "boutique"), "MC": ("Moelis", "boutique"), "PJT": ("PJT Partners", "boutique"),
         "HLI": ("Houlihan Lokey", "boutique"), "PIPR": ("Piper Sandler", "middle"), "SF": ("Stifel", "middle"),
         "RJF": ("Raymond James", "middle"), "VIRT": ("Virtu", "machine"), "IBKR": ("Interactive Brokers", "machine"),
         "NMR": ("Nomura", "foreign"), "BCS": ("Barclays", "foreign"), "DB": ("Deutsche Bank", "foreign")}


def _q(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def _block() -> dealer.Block:
    return dealer.Block(value=get("wk44.value"), days_volume=get("wk44.days_volume"), sigma=get("wk44.sigma"), rival=get("wk44.rival"),
                        informed=get("wk44.informed"), news=get("wk44.news"), impact=get("wk44.impact"),
                        participation=get("wk44.participation"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _q(read("fred_ib"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_ib"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    # the hook: the 1999 prospectus
    R["hook"] = dict(founded=get("gs44.founded"), nr98=get("gs44.nr98"), assets98=get("gs44.assets98"), capital98=get("gs44.capital98"),
                     roc98=get("gs44.roc98"), price=get("gs44.ipo_price"), ipo_share=get("gs44.ipo_share"), ma_share=get("gs44.ma_share"), fee=get("gs44.ipo_fee"), staff99=get("gs44.staff99"),
                     fee_pct=100 * get("gs44.ipo_fee") / get("gs44.ipo_price"), lev98=get("gs44.assets98") / get("gs44.capital98"),
                     nr25=get("gs44.nr25"), staff25=get("gs44.staff25"))

    # Run it
    B = _block()
    grid = [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.05, 0.06]
    R["run"] = dict(block=dict(value=B.value, days_volume=B.days_volume, sigma=B.sigma, rival=B.rival, rival_sd=B.rival_sd,
                               informed=B.informed, news=B.news, news_days=B.news_days, impact=B.impact, participation=B.participation,
                               cost_of_capital=B.cost_of_capital),
                    by_bid={d: B.outcome(d) for d in grid}, best=B.best(),
                    sweep={round(d, 3): B.outcome(float(d))["expected_m"] for d in np.round(np.arange(0.005, 0.0651, 0.0025), 4)},
                    win={round(d, 3): B.win(float(d)) for d in np.round(np.arange(0.0, 0.0601, 0.0025), 4)},
                    speed={p: B.outcome(B.best()["discount"], p) for p in (0.05, 0.1, 0.2, 0.33, 0.5, 1.0)},
                    paths=B.paths(n=10, seed=3), days=B.days())

    # three businesses
    gs_parts = dict(adv=get("gs44.adv"), ecm=get("gs44.ecm"), dcm=get("gs44.dcm"), ficc_i=get("gs44.ficc_i"), ficc_f=get("gs44.ficc_f"),
                    eq_i=get("gs44.eq_i"), eq_f=get("gs44.eq_f"), other=get("gs44.gbm_other"), awm=get("gs44.awm"), ps=get("gs44.ps"))
    ms_parts = dict(adv=get("ms44.adv"), ecm=get("ms44.ecm"), dcm=get("ms44.dcm"), eq=get("ms44.eq"), fi=get("ms44.fi"), wm=get("ms44.wm"),
                    isg=get("ms44.isg"), nr=get("ms44.nr"))
    ib = gs_parts["adv"] + gs_parts["ecm"] + gs_parts["dcm"]
    mk = gs_parts["ficc_i"] + gs_parts["ficc_f"] + gs_parts["eq_i"] + gs_parts["eq_f"]
    R["three"] = dict(gs=gs_parts, ms=ms_parts, nr25=get("gs44.nr25"), ib=ib, markets=mk,
                      y98=dict(ib=get("gs44.ib98"), tpi=get("gs44.tpi98"), amss=get("gs44.amss98"), nr=get("gs44.nr98")),
                      ib_share98=100 * get("gs44.ib98") / get("gs44.nr98"), ib_share25=100 * ib / get("gs44.nr25"),
                      mk_share25=100 * mk / get("gs44.nr25"))

    # the underwriting fee
    R["fee"] = dict(first_day=table("ri44.first_day"), left=table("ri44.left"), proceeds=table("ri44.proceeds"), seven=table("ri44.seven"),
                    spread=table("ri44.spread"), spread_pw=table("ri44.spread_pw"), mid_seven=get("ri44.mid_seven"), big_seven=get("ri44.big_seven"),
                    mega=dict(Visa=(2008, get("ri44.visa")), GM=(2010, get("ri44.gm")), Facebook=(2012, get("ri44.fb")),
                              Uber=(2019, get("ri44.uber"))),
                    total_left=get("ri44.total_left"), gs_fee=100 * get("gs44.ipo_fee") / get("gs44.ipo_price"))
    p = R["fee"]["proceeds"]
    R["fee"]["fees_7"] = {y: 0.07 * p[y] for y in p}           # what a 7% spread would have cost on each year's proceeds
    R["fee"]["pop_vs_fee"] = {y: (R["fee"]["left"][y], 0.01 * R["fee"]["spread_pw"][y] * p[y]) for y in (1999, 2020, 2021, 2025)}

    # advice
    bout = []
    for tk in ("GS", "MS", "EVR", "LAZ", "PJT", "MC", "HLI", "PIPR"):
        if tk not in sec:
            continue
        y = max(k for k in sec[tk] if sec[tk][k].get("comp"))
        rr = sec[tk][y]
        rev = rr.get("revenue")
        bout.append(dict(ticker=tk, name=NAMES[tk][0], group=NAMES[tk][1], year=y, revenue=rev, comp=rr["comp"],
                         ratio=(100 * rr["comp"] / rev) if rev else None))
    R["advice"] = dict(ibfees=table("gs44.ibfees"), advisory=table("gs44.advisory"), ib07=get("gs44.ib07"), firms=bout,
                       ib9m26=get("gs44.ib9m26"), ib9m25=get("gs44.ib9m25"))

    # making markets
    R["market"] = dict(ficc_i=gs_parts["ficc_i"], ficc_f=gs_parts["ficc_f"], eq_i=gs_parts["eq_i"], eq_f=gs_parts["eq_f"],
                       var=get("gs44.var"), var_exc=get("gs44.var_exc"), vt_days=get("vt44.days"), vt_losing=get("vt44.losing"),
                       vt_rev=get("vt44.rev25"), vt_ni=get("vt44.ni25"), vt_staff=get("vt44.staff"),
                       per_head=dict(Virtu=1e3 * get("vt44.rev25") / get("vt44.staff"),
                                     **{"Goldman Sachs": 1e3 * get("gs44.nr25") / get("gs44.staff25"),
                                        "Morgan Stanley": get("ms44.nr") / get("ms44.staff")}))

    # the intermission
    R["traffic"] = dict(jobs={k: v for k, v in f["CES5552300001"].items()},
                        dealers={k: v / 1e6 for k, v in f["BOGZ1FL664090005Q"].items() if k >= 1980},
                        stocks={k: v / 1e6 for k, v in f["NCBEILQ027S"].items() if k >= 1980},
                        bonds={k: v / 1e6 for k, v in f["NCBDBIQ027S"].items() if k >= 1980})

    # prime brokerage and Archegos
    R["prime"] = dict(eqf={2023: 5.060, 2024: 5.495, 2025: get("gs44.eq_f")}, eqf9m26=get("gs44.eqf9m26"), eqf9m25=get("gs44.eqf9m25"),
                      loss=get("cs44.loss"), gross=get("cs44.gross"), equity=get("cs44.equity"), limit=get("cs44.limit"), pe=get("cs44.pe"),
                      rev20=get("cs44.rev20"), brokers=get("cs44.brokers"), lev=get("cs44.gross") / get("cs44.equity"))

    # after 2008
    gsrev = {y: sec["GS"][y]["revenue"] for y in sorted(sec["GS"]) if sec["GS"][y].get("revenue")}
    gsroe = {y: 100 * sec["GS"][y]["profit"] / sec["GS"][y]["equity"] for y in sorted(sec["GS"])
             if sec["GS"][y].get("profit") and sec["GS"][y].get("equity")}
    gslev = {y: sec["GS"][y]["assets"] / sec["GS"][y]["equity"] for y in sorted(sec["GS"])
             if sec["GS"][y].get("assets") and sec["GS"][y].get("equity")}
    R["after"] = dict(lev={1998: get("gs44.assets98") / get("gs44.capital98"), 2007: get("gs44.lev07"), 2025: get("gs44.lev25")},
                      roe={2007: get("gs44.roe07"), 2025: get("gs44.roe25")}, roc98=get("gs44.roc98"),
                      comp={1998: get("gs44.comp98"), 2007: 100 * get("gs44.comp07") / get("gs44.nr07"),
                            2025: 100 * get("gs44.comp25") / get("gs44.nr25")},
                      per_head={2007: 1e6 * get("gs44.comp07") / get("gs44.staff07"), 2025: 1e6 * get("gs44.comp25") / get("gs44.staff25")},
                      staff={1999: get("gs44.staff99"), 2007: get("gs44.staff07"), 2025: get("gs44.staff25")},
                      rev={2007: get("gs44.nr07"), **gsrev}, roe_series=gsroe, lev_series=gslev,
                      ms_comp=100 * get("ms44.comp") / get("ms44.nr"), roe9m26=get("gs44.roe9m26"))

    # conflicts
    R["conflicts"] = dict(firms=get("se44.firms"), total=get("se44.total"), penalties=get("se44.penalties"), research=get("se44.research"),
                          education=get("se44.education"), ssb=get("aol44.ssb_fee"), ssb_done=get("aol44.ssb_done"), ms=get("aol44.ms_fee"))

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec:
            continue
        ys = sorted(k for k in sec[tk] if sec[tk][k].get("revenue") and sec[tk][k].get("pretax") is not None)
        if not ys:
            continue
        yy = ys[-1]
        m = [sec[tk][k]["pretax"] / sec[tk][k]["revenue"] for k in ys if yy - 4 <= k <= yy]
        rr = sec[tk][yy]
        comp.append(dict(ticker=tk, name=nm, group=grp, revenue=rr["revenue"], currency=rr["currency"], fy=yy, margin=float(np.median(m)),
                         comp_ratio=(rr["comp"] / rr["revenue"]) if rr.get("comp") else None))
    # CITIC Securities from its Hong Kong results: revenue net of interest expense, as the American firms report it.
    # One year only, so its margin is 2025's, not a five-year median.
    ct_net = {y: get(f"ct44.total{y % 100}") - get(f"ct44.interest{y % 100}") for y in (2024, 2025)}
    comp.append(dict(ticker="6030.HK", name="CITIC Securities", group="foreign", revenue=ct_net[2025], currency="CNY", fy=2025,
                     margin=get("ct44.pbt25") / ct_net[2025], comp_ratio=get("ct44.staff25") / ct_net[2025], one_year=True,
                     margin24=get("ct44.pbt24") / ct_net[2024], growth=ct_net[2025] / ct_net[2024] - 1, volume=get("ct44.volume"),
                     rank=get("ct44.rank"), fees=get("ct44.fees25")))
    # dollars at the year's average rate from the Fed's annual series (Nomura's year to March 2026 at 2025's rate)
    fx: dict = collections.defaultdict(dict)
    for r_ in read("fred_auto"):
        if r_["series"] in ("AEXUSEU", "AEXJPUS", "AEXCHUS"):
            fx[r_["series"]][int(str(r_["month"])[:4])] = r_["value"]
    per_usd = {"USD": 1.0, "EUR": 1 / fx["AEXUSEU"][2025], "JPY": fx["AEXJPUS"][2025], "CNY": fx["AEXCHUS"][2025]}
    for c in comp:
        c["usd"] = c["revenue"] / per_usd[c["currency"]] if c["currency"] in per_usd else None
    R["landscape"] = dict(companies=comp, rates=dict(eur=fx["AEXUSEU"][2025], jpy=fx["AEXJPUS"][2025], cny=fx["AEXCHUS"][2025]))

    # Called it?
    ib26 = get("gs44.ib9m26") + get("gs44.ibq3")
    R["called"] = dict(synergy=get("aol44.synergy"), rev_proj=get("aol44.rev_proj"), ebitda_proj=get("aol44.ebitda_proj"),
                       rev01=get("aol44.rev01"), ebitda01=get("aol44.ebitda01"), rev02=get("aol44.rev02"), ebitda02=get("aol44.ebitda02"),
                       loss02=get("aol44.loss02"), cum=get("aol44.cum"), impair=get("aol44.impair"),
                       ib25=table("gs44.ibfees")[2025], ib21=table("gs44.ibfees")[2021], ib9m26=get("gs44.ib9m26"), ib9m25=get("gs44.ib9m25"),
                       ibq3=get("gs44.ibq3"), est26=ib26, target=12.0, prob=0.55)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", {k: round(v, 2) for k, v in R["hook"].items()})
    U = R["run"]
    for d, o in U["by_bid"].items():
        print(" bid", d, round(o["win"], 2), round(100 * o["mean_if_win"], 2), round(o["expected_m"], 2), round(o["sd_m"], 1), round(o["lose"], 2))
    print(" best", {k: round(v, 4) for k, v in U["best"].items()})
    for p_, o in U["speed"].items():
        print(" speed", p_, o["days"], round(100 * o["impact"], 2), round(100 * o["news"], 2), round(100 * o["capital"], 3),
              round(100 * o["cost"], 2), round(100 * o["sd_mkt"], 2))
    T = R["three"]
    print("three", round(T["ib"], 2), round(T["markets"], 2), round(T["ib_share98"], 1), round(T["ib_share25"], 1), round(T["mk_share25"], 1))
    F = R["fee"]
    print("fee", F["gs_fee"], {y: tuple(round(x, 2) for x in v) for y, v in F["pop_vs_fee"].items()})
    print("advice", [(b["name"], b["year"], b["revenue"] and round(b["revenue"], 2), b["ratio"] and round(b["ratio"], 1)) for b in R["advice"]["firms"]])
    print("market", {k: round(v) for k, v in R["market"]["per_head"].items()})
    Tr = R["traffic"]
    for k, v in Tr.items():
        ks = sorted(v)
        print(" traffic", k, ks[0], round(v[ks[0]], 2), ks[-1], round(v[ks[-1]], 2), "max", round(max(v.values()), 2), max(v, key=v.get))
    print("prime", {k: v for k, v in R["prime"].items()})
    A = R["after"]
    print("after", {k: A[k] for k in ("lev", "roe", "comp", "per_head", "ms_comp")})
    print(" gs rev", {y: round(v, 1) for y, v in A["rev"].items()}, {y: round(v, 1) for y, v in A["roe_series"].items()})
    print("landscape", sorted([(c["name"], c["fy"], round(c["revenue"], 2), c["currency"], round(100 * c["margin"], 1),
                                c["comp_ratio"] and round(100 * c["comp_ratio"], 1)) for c in R["landscape"]["companies"]], key=lambda t: -t[2]))
    print("called", R["called"])


if __name__ == "__main__":
    main()

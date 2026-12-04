"""Every number in Part 38 of *Industry, Built* ("Advertising"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry38.compute        # prints the film's numbers; writes .cache/industry38/computed.json

Items:
    hook        the two largest sellers of attention and the agencies that used to buy it
    run         the Run it publisher: ad load against users over five years (the Works)
    auction     the quality-scored second-price auction: one auction, competition, the reserve
    search      Google Search: revenue, clicks and prices, traffic acquisition, the court's findings and remedies
    social      Meta and YouTube: impressions and prices, revenue per person, margins
    openweb     the open web's chain of intermediaries, Google Network, The Trade Desk, AdX, AppLovin
    traffic     the intermission's series: newspaper jobs and advertising prices
    measure     does it work? eBay's experiment
    privacy     targeting on and off in the Works; Meta on Apple's change
    agencies    agencies against platforms; retail media
    landscape   the companies by revenue and margin
    beyond      the largest sellers of advertising outside America, latest year in dollars (Alibaba, PDD, Tencent, Baidu, LY, WPP)
    called      Google's 2020 plan for third-party cookies; this series' call on search
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import ads

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry38"

NAMES = {"GOOGL": ("Alphabet", "platform"), "META": ("Meta", "platform"), "PINS": ("Pinterest", "platform"), "SNAP": ("Snap", "platform"),
         "RDDT": ("Reddit", "platform"), "BIDU": ("Baidu", "platform"), "TTD": ("The Trade Desk", "adtech"), "APP": ("AppLovin", "adtech"),
         "MGNI": ("Magnite", "adtech"), "PUBM": ("PubMatic", "adtech"), "DV": ("DoubleVerify", "adtech"), "CRTO": ("Criteo", "adtech"),
         "TBLA": ("Taboola", "adtech"), "OMC": ("Omnicom", "agency"), "IPG": ("Interpublic", "agency"), "WPP": ("WPP", "agency"),
         "NYT": ("New York Times", "publisher"), "NWSA": ("News Corp", "publisher"), "ZD": ("Ziff Davis", "publisher"),
         "LAMR": ("Lamar", "outdoor"), "OUT": ("Outfront", "outdoor")}


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        by[r["series"]][str(r["month"])] = r["value"]
    return by


def _ym(p: str) -> float:
    return int(p[:4]) + (int(p[5:7]) - 0.5) / 12


def _fy(end: str) -> int:
    y, m = int(end[:4]), int(end[5:7])
    return y - 1 if m <= 4 else y


def _rebase(s: dict, start: str) -> dict:
    b = s[start]
    return {_ym(m): 100 * v / b for m, v in s.items() if m >= start}


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_ads"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_ads"):
        if not r.get("revenue"):
            continue
        sec[r["ticker"]][_fy(str(r["year_end"]))] = r
    last = {t: max(d) for t, d in sec.items()}

    def g(t, item, y=None):
        y = last[t] if y is None else y
        return sec[t][y].get(item) if y in sec[t] else None

    # the hook
    R["hook"] = dict(google=get("go38.ads25"), meta=get("me38.ads25"), amazon=get("am38.ads25"), arpp=get("me38.arpp"),
                     dap=get("me38.dap"), omc=g("OMC", "revenue"), media=get("om38.media"), people=get("om38.people"),
                     digital=get("ct38.digital"), goog_rev=g("GOOGL", "revenue"), meta_rev=g("META", "revenue"))

    # Run it
    M = ads.Market(advertisers=int(get("wk38.adv")), value=get("wk38.value"), spread=get("wk38.spread"), match=get("wk38.match"),
                   ctr1=get("wk38.ctr"), decay=get("wk38.decay"))
    Pb = ads.Publisher(users0=get("wk38.users"), pages=get("wk38.pages"), growth=get("wk38.growth"), churn=get("wk38.churn"),
                       annoy=get("wk38.annoy"), market=M)
    sw = Pb.sweep()
    best = max(sw, key=lambda k: sw[k]["total"])
    first = max(sw, key=lambda k: sw[k]["first"])
    R["run"] = dict(pub=dict(users=Pb.users0, pages=Pb.pages, growth=Pb.growth, churn=Pb.churn, annoy=Pb.annoy, years=Pb.years),
                    market=dict(n=M.advertisers, value=M.value, ctr1=M.ctr1, decay=M.decay),
                    sweep=sw, best=best, first_best=first, page={k: M.page(k) for k in (1, 2, 3, 4, 6, 8)})

    # the auction
    thin = M.with_(advertisers=3)
    R["auction"] = dict(example=dict(names=["A", "B", "C", "D", "E"], bid=[2.00, 3.00, 1.10, 2.50, 0.80],
                                     quality=[1.2, 0.6, 1.5, 0.9, 1.0]),
                        competition={n: M.with_(advertisers=n).page(3)["revenue"] for n in (2, 4, 10, 20)},
                        reserve={r_: thin.page(2, r_) for r_ in (0.0, 0.3, 0.6, 0.9, 1.5)},
                        clicks=get("go38.clicks"), cpc=get("go38.cpc"))
    ex = R["auction"]["example"]
    sc = np.array(ex["bid"]) * np.array(ex["quality"])
    wins, price = ads.gsp(sc, np.array(ex["quality"]), M.ctr(3))
    ex["score"] = [float(x) for x in sc]
    ex["wins"] = [int(i) for i in wins]
    ex["price"] = [float(p) for p in price]

    # search
    R["search"] = dict(rev={2023: get("go38.search23"), 2024: get("go38.search24"), 2025: get("go38.search25")},
                       tac=get("go38.tac25"), tacrate=get("go38.tacrate"), q3=get("go38.q3search"), q3p=get("go38.q3search_prev"),
                       ytd=get("go38.ytd_search"), ytdp=get("go38.ytd_search_prev"), share=get("ct38.share"), apple=get("ct38.apple"),
                       tac21=get("ct38.tac21"), tacx=get("ct38.tacx"), clicks=get("go38.clicks"), cpc=get("go38.cpc"))

    # social and video
    R["social"] = dict(ads={2023: get("me38.ads23"), 2024: get("me38.ads24"), 2025: get("me38.ads25")}, impr=get("me38.impr"),
                       price=get("me38.price"), dap=get("me38.dap"), arpp=get("me38.arpp"), foa=get("me38.foa"), rl=get("me38.rl"),
                       q3=get("me38.q3ads"), q3p=get("me38.q3ads_prev"), yt={2023: get("go38.yt23"), 2025: get("go38.yt25")},
                       meta_hist={y: sec["META"][y]["revenue"] for y in sorted(sec["META"]) if y >= 2012},
                       meta_op={y: sec["META"][y]["operating_income"] for y in sorted(sec["META"]) if y >= 2012})

    # the open web
    take = g("TTD", "revenue") / get("tt38.gross25")
    R["openweb"] = dict(chain=ads.chain(agency=get("wk38.agency"), dsp=take, data=get("wk38.data"), exchange=get("ct38.adx") / 100),
                        take=take, gross=get("tt38.gross25"), ttd_rev=g("TTD", "revenue"), ttd_q3=get("tt38.q3"),
                        net={2023: get("go38.net23"), 2025: get("go38.net25")}, impr=get("go38.impr"), adx=get("ct38.adx"),
                        dfp=get("ct38.dfp"), app_rev=g("APP", "revenue"), app_op=g("APP", "operating_income"))

    # the intermission
    R["traffic"] = dict(news={int(m[:4]): v for m, v in f["IPUJN511110W200000000"].items()},
                        tv=_rebase(f["WPU362101"], "2009-06"), print_=_rebase(f["WPU361"], "2009-06"), radio=_rebase(f["WPU363"], "2009-06"),
                        cpi=_rebase(f["CPIAUCNS"], "2009-06"), net=_rebase(f["WPU366101"], "2022-12"),
                        cpi22=_rebase(f["CPIAUCNS"], "2022-12"), agency=_rebase(f["PCU541810541810"], "2009-06"))

    # does it work?
    R["measure"] = dict(brand=get("eb38.brand"), ols=get("eb38.ols"), ols2=get("eb38.ols2"), roi=get("eb38.roi"))

    # privacy
    on, off = M.page(3), M.with_(targeted=False).page(3)
    R["privacy"] = dict(on=on, off=off, rev=off["revenue"] / on["revenue"] - 1, value=off["value"] / on["value"] - 1,
                        adv_on=on["value"] - on["revenue"], adv_off=off["value"] - off["revenue"])

    # agencies and retail media
    rv = {}
    for t in ("OMC", "IPG", "GOOGL", "META"):
        rv[NAMES[t][0]] = {y: sec[t][y]["revenue"] for y in sorted(sec[t]) if 2010 <= y <= 2025}
    R["agencies"] = dict(rev=rv, omc=g("OMC", "revenue"), omc_op=g("OMC", "operating_income"), media=get("om38.media"),
                         wpp=g("WPP", "revenue"), amazon={2023: get("am38.ads23"), 2025: get("am38.ads25")}, people=get("om38.people"))

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec or tk in ("IPG",):
            continue
        ys = sorted(sec[tk])
        yy = ys[-1]
        mm = [sec[tk][k]["operating_income"] / sec[tk][k]["revenue"] for k in ys if yy - 4 <= k <= yy and sec[tk][k].get("operating_income") is not None]
        if not mm:
            continue
        if sec[tk][yy]["currency"] != "USD":
            continue
        comp.append(dict(name=nm, group=grp, rev=sec[tk][yy]["revenue"], margin=float(np.median(mm)), fy=yy, tk=tk))
    R["landscape"] = dict(companies=comp)

    # beyond America: the largest sellers of advertising elsewhere, latest year, in dollars, from their own filings
    cny26, cny25, jpy, gbp = get("fx37.cny.fy26"), get("fx34.cny.2025"), get("fx34.jpy.fy25"), get("fx38.gbp.2025")
    beyond = [("Alibaba", "China", "merchants' placement on its shops", get("ba38.cmr") / cny26, get("ba38.cmr") / get("ba38.rev"), "platform"),
              ("PDD", "China", "merchants' placement on its shops", get("pd38.mkt") / cny25, get("pd38.mkt") / get("pd38.rev"), "platform"),
              ("Tencent", "China", "ads in Weixin and its apps", get("tc38.mkt") / cny25, get("tc38.mkt") / get("tc38.rev"), "platform"),
              ("Baidu", "China", "search and feed ads", get("bd38.mkt") / cny25, get("bd38.mkt") / get("bd38.rev"), "platform"),
              ("LY Corporation", "Japan", "Yahoo! JAPAN and LINE ads", get("ly38.media") / jpy, get("ly38.media") / get("ly38.rev"), "platform"),
              ("WPP", "Britain", "an agency: makes and buys ads", get("wp38.rev") * gbp, 1.0, "agency")]
    R["beyond"] = [dict(name=n, home=h, what=w, rev=float(v), share=float(sh), group=gp) for n, h, w, v, sh, gp in beyond]
    R["beyond_x"] = dict(baidu_fall=1 - get("bd38.mkt") / get("bd38.mkt23"), jp_net=get("ly38.jp_net") / get("ly38.jp_all"),
                         wpp_margin=get("wp38.op") / get("wp38.rev"), wpp_staff=get("wp38.staff"))

    # Called it?
    q4_25 = get("go38.search25") - get("go38.ytd_search_prev")
    est26 = get("go38.ytd_search") + q4_25 * get("go38.q3search") / get("go38.q3search_prev")
    R["called"] = dict(est26=est26, q4_25=q4_25, target=280.0, prob=0.55, need=280.0 / est26 - 1, g25=get("go38.search25") / get("go38.search24") - 1,
                       g_q3=get("go38.q3search") / get("go38.q3search_prev") - 1, g_ytd=get("go38.ytd_search") / get("go38.ytd_search_prev") - 1)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    print("sweep", {k: (round(v["total"] / 1e6), round(v["first"] / 1e6), round(v["last_users"] / 1e6, 2)) for k, v in U["sweep"].items()},
          "best", U["best"], "first", U["first_best"])
    print("page", {k: (round(1000 * v["revenue"], 1), round(v["cpm"], 1)) for k, v in U["page"].items()})
    A = R["auction"]
    print("auction", A["example"], {k: round(1000 * v, 1) for k, v in A["competition"].items()},
          {k: (round(1000 * v["revenue"], 1), round(v["empty"], 2)) for k, v in A["reserve"].items()})
    print("search", R["search"])
    print("social", {k: v for k, v in R["social"].items() if k not in ("meta_hist", "meta_op")})
    print("openweb", R["openweb"])
    T = R["traffic"]
    print("news", T["news"][min(T["news"])], T["news"][max(T["news"])], "tv", round(T["tv"][max(T["tv"])], 1), "print", round(T["print_"][max(T["print_"])], 1),
          "radio", round(T["radio"][max(T["radio"])], 1), "cpi", round(T["cpi"][max(T["cpi"])], 1), "net", round(T["net"][max(T["net"])], 1),
          "cpi22", round(T["cpi22"][max(T["cpi22"])], 1), "agency", round(T["agency"][max(T["agency"])], 1))
    print("measure", R["measure"])
    print("privacy", {k: (v if not isinstance(v, dict) else {a: round(b, 4) for a, b in v.items()}) for k, v in R["privacy"].items()})
    print("agencies", {k: v for k, v in R["agencies"].items() if k != "rev"}, {k: {y: round(x, 1) for y, x in v.items() if y in (2012, 2016, 2020, 2025)} for k, v in R["agencies"]["rev"].items()})
    print("called", R["called"])
    print("beyond", [(b["name"], round(b["rev"], 2), round(100 * b["share"], 1)) for b in R["beyond"]],
          {k: round(v, 3) for k, v in R["beyond_x"].items()})
    print("landscape", sorted([(c["name"], round(c["rev"], 2), round(100 * c["margin"], 1), c["fy"]) for c in R["landscape"]["companies"]], key=lambda t: -t[1]))


if __name__ == "__main__":
    main()

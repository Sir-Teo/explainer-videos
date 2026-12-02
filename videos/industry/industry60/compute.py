"""Every number in Part 60 of *Industry, Built* ("Decline"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry60.compute        # prints the film's numbers

Items:
    hook        two shrinking industries: Altria's cigarettes and dividends against America's newspapers
    run         Run it: a business shrinking 8% a year, harvested, reinvested or sold; as usual; sensitivity
    shapes      four declines against their peaks: cigarettes, newspaper advertising, department stores, coal
    newspapers  circulation and revenue (Pew), McClatchy, Lee and Gannett, The New York Times
    film        Kodak's sales as each year's 10-K reported them
    table       the intermission's table: peak year, peak, latest, fall
    stores      department and nonstore sales, Sears, Blockbuster, landlines, vinyl
    coal        production, the EIA's projections, jobs, Peabody, the UK
    endgame     the Works' exit order: who leaves first, and what the order is worth
    outlive     liabilities after the business: Peabody's obligations, Kodak's and Peabody's clean-up over time
    called      the EIA's coal outlooks and Blockbuster's warning against what happened; this series' call on coal
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import decline as D


def business() -> D.Business:
    return D.Business(revenue=get("wk60.revenue"), margin=get("wk60.margin") / 100, fixed=get("wk60.fixed"),
                      decline=get("wk60.decline") / 100, cut=get("wk60.cut") / 100, floor=get("wk60.floor") / 100,
                      liability=get("wk60.liability"), salvage=get("wk60.salvage"), rate=get("wk60.rate") / 100)


def options() -> dict:
    return {"reinvest": dict(spend=get("wk60.spend"), p=get("wk60.p") / 100),
            "sell": dict(buyer_cut=get("wk60.buyer_cut") / 100, share=get("wk60.share") / 100)}


GN_FIRMS = [("Ajax", 30.0, 1.0, 1.0), ("Brill", 20.0, 1.0, 1.0), ("Cole", 10.0, 1.0, 1.0)]
GN_A0, GN_DECLINE = 30.0, 0.03


def _annual(series: str, how: str = "mean") -> dict:
    by = collections.defaultdict(list)
    for r in read("fred_decline"):
        if r["series"] == series and r["value"] not in ("", None, "."):
            by[int(str(r["month"])[:4])].append(float(r["value"]))
    # a year counts when it is complete; for averages a single missing month is tolerated (the BLS published no CPI
    # for October 2025)
    full = {y: v for y, v in by.items() if len(v) == 12 or (how == "mean" and len(v) == 11 and y < max(by))}
    return {y: (float(np.mean(v)) if how == "mean" else float(np.sum(v))) for y, v in sorted(full.items())}


def _sec() -> dict:
    acc = collections.defaultdict(dict)
    for r in read("sec_decline"):
        y = str(r["year_end"])
        if y[5:10] == "09-03":          # Kodak's predecessor stub before fresh start
            continue
        acc[r["ticker"]][int(y[:4])] = {k: (float(v) if v not in ("", None) else None) for k, v in r.items()
                                        if k not in ("ticker", "year_end", "currency")}
    return acc


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    acc = _sec()
    cpi = _annual("CPIAUCSL")
    base = cpi[2025]

    # Pew: newspapers
    pew = collections.defaultdict(dict)
    for r in read("pew_newspapers"):
        pew[r["measure"]][int(r["year"])] = float(r["value"])
    ads = {y: v / 1e9 for y, v in pew["Advertising ($)"].items()}
    circ_rev = {y: v / 1e9 for y, v in pew["Circulation ($)"].items()}
    weekday = {y: v / 1e6 for y, v in pew["Weekday"].items()}
    ads_real = {y: v * base / cpi[y] for y, v in ads.items() if y in cpi}
    ad_peak = max(ads, key=ads.get)
    ad_real_peak = max(ads_real, key=ads_real.get)
    circ_peak = max(weekday, key=weekday.get)
    R["newspapers"] = dict(ads=ads, circ_rev=circ_rev, weekday=weekday, ad_peak=ad_peak, ads_real=ads_real,
                           ad_real_peak=ad_real_peak, circ_peak=circ_peak, last=max(ads),
                           digital_share=pew["Advertising revenue coming from digital advertising"],
                           lee={y: d["revenue"] for y, d in acc["LEE"].items() if d.get("revenue")},
                           gci={y: d["revenue"] for y, d in acc["GCI"].items() if d.get("revenue")},
                           mni={y: d["revenue"] for y, d in acc["MNI"].items() if d.get("revenue")},
                           nyt={y: d["revenue"] for y, d in acc["NYT"].items() if d.get("revenue")},
                           nyt_op={y: d["opinc"] for y, d in acc["NYT"].items() if d.get("opinc") is not None},
                           mni_debt=acc["MNI"][2019]["debt"])

    # Altria
    mo = acc["MO"]
    R["hook"] = dict(ship15=get("mo60.ship15"), ship20=get("mo60.ship20"), ship25=get("mo60.ship25"),
                     op15=mo[2015]["opinc"], op25=mo[2025]["opinc"], op_peak=max(d["opinc"] for d in mo.values()),
                     op_peak_year=max(mo, key=lambda y: mo[y]["opinc"]),
                     div15=mo[2015]["dividends"], div25=mo[2025]["dividends"], div09=mo[2009]["dividends"],
                     div_sum=sum(d["dividends"] or 0.0 for y, d in mo.items() if 2015 <= y <= 2025),
                     ads_peak=ads[ad_peak], ad_peak=ad_peak, ads_last=ads[max(ads)], ads_last_year=max(ads),
                     mni_ch11=int(get("mni60.ch11")), op=dict((y, d["opinc"]) for y, d in mo.items()),
                     div=dict((y, d["dividends"]) for y, d in mo.items()))

    # Run it
    b = business()
    kw = options()
    ch = D.choices(b, **kw)
    h, u = D.harvest(b), D.as_usual(b)
    rv = D.reinvest(b, **kw["reinvest"])
    sl = D.sell(b, **kw["sell"])
    sens = {}
    for d in (0.03, 0.05, 0.08, 0.12, 0.15):
        bb = D.replace(b, decline=d)
        sens[d] = D.choices(bb, **kw)
    ps = {p: D.reinvest(b, spend=kw["reinvest"]["spend"], p=p)["value"] for p in (0.1, 0.2, 0.35, 0.5, 0.6)}
    liab = {L: D.harvest(D.replace(b, liability=L))["value"] for L in (0.0, 0.5, 1.0, 1.5)}
    R["run"] = dict(liab=liab, b=b, choices=ch, harvest=h, usual=u, reinvest=rv, sell=sl, sens=sens, ps=ps,
                    years_cash=D.years_of_cash(h["profit"], h["pv_profit"]),
                    best=max((k for k in ch if k != "as usual"), key=ch.get))

    # shapes: each against its own peak (real where money)
    tob = _annual("IPG3122S")
    dept = _annual("RSDSELD", "sum")
    dept_real = {y: v / 1000 * base / cpi[y] for y, v in dept.items() if y in cpi}
    nonstore = _annual("RSNSR", "sum")
    nonstore_real = {y: v / 1000 * base / cpi[y] for y, v in nonstore.items() if y in cpi}
    coal = {int(r["year"]): float(r["value"]) for r in read("eia_coal")
            if r["kind"] == "actual" and r["measure"] == "production" and r["month"] in ("", None)}
    coal_use = {int(r["year"]): float(r["value"]) for r in read("eia_coal")
                if r["kind"] == "actual" and r["measure"] == "consumption" and r["month"] in ("", None)}

    def rel(d):
        pk = max(d, key=d.get)
        return {y: 100 * v / d[pk] for y, v in d.items()}, pk
    shapes = {}
    for k, d in (("cigarettes", tob), ("newspaper advertising", ads_real), ("department stores", dept_real), ("coal", coal)):
        rr, pk = rel(d)
        shapes[k] = dict(rel=rr, peak=pk, last=max(d), fall=100 - rr[max(d)])
    R["shapes"] = shapes
    R["tobacco"] = tob

    # film
    R["film"] = dict(sales={2000: get("ek60.sales00"), 2005: get("ek60.sales05"), 2008: get("kodak.sales.2008"),
                            2011: 6.02, 2017: get("kodak.sales.2017"), 2025: acc["KODK"][2025]["revenue"]},
                     ops00=get("ek60.ops00"), ch11=int(get("kodak.ch11")))

    # stores, rental, landlines
    R["stores"] = dict(dept=dept_real, nonstore=nonstore_real, dept_peak=max(dept_real, key=dept_real.get),
                       dept_last=max(dept_real), macy={y: d["revenue"] for y, d in acc["M"].items() if d.get("revenue")},
                       kss={y: d["revenue"] for y, d in acc["KSS"].items() if d.get("revenue")},
                       shld={y: d["revenue"] for y, d in acc["SHLD"].items() if d.get("revenue")},
                       jcp={y: d["revenue"] for y, d in acc["JCP"].items() if d.get("revenue")})

    # coal
    proj = collections.defaultdict(dict)
    for r in read("eia_coal"):
        if r["kind"] == "projection":
            proj[int(r["edition"])][int(r["year"])] = float(r["value"])
    months = collections.defaultdict(dict)
    for r in read("eia_coal"):
        if r["kind"] == "actual" and r["measure"] == "production" and r["month"] not in ("", None):
            months[int(r["year"])][int(r["month"])] = float(r["value"])
    last_y = max(months)
    n = len(months[last_y])
    ytd = sum(months[last_y].values())
    ytd_prev = sum(v for m, v in months[last_y - 1].items() if m <= n)
    jobs = _annual("CES1021210001")
    jobs_m = [(str(r["month"])[:7], float(r["value"])) for r in read("fred_decline") if r["series"] == "CES1021210001"]
    R["coal"] = dict(production=coal, use=coal_use, peak=max(coal, key=coal.get), proj=dict(proj), ytd=ytd, ytd_prev=ytd_prev,
                     ytd_year=last_y, ytd_months=n, jobs=jobs, jobs_last=jobs_m[-1], jobs_first=jobs_m[0],
                     btu_rev={y: d["revenue"] for y, d in acc["BTU"].items() if d.get("revenue")},
                     btu_aro={y: d["aro"] for y, d in acc["BTU"].items() if d.get("aro")},
                     arch_rev={y: d["revenue"] for y, d in acc["ARCH"].items() if d.get("revenue")})

    # the intermission's table
    def row_(name, d, unit, fmt):
        pk = max(d, key=d.get)
        last = max(d)
        return dict(name=name, peak_year=pk, peak=d[pk], last_year=last, last=d[last], fall=100 * (1 - d[last] / d[pk]),
                    unit=unit, fmt=fmt)
    R["table"] = [row_("newspaper advertising, $bn of 2025", ads_real, "", "{:.0f}"),
                  row_("daily newspapers sold, weekday, millions", weekday, "", "{:.1f}"),
                  row_("cigarettes made (index)", tob, "", "{:.0f}"),
                  row_("department store sales, $bn of 2025", dept_real, "", "{:.0f}"),
                  row_("coal mined, million short tons", coal, "", "{:.0f}"),
                  row_("coal-mining jobs, thousands", jobs, "", "{:.0f}"),
                  dict(name="Kodak's sales, $bn", peak_year=2005, peak=get("ek60.sales05"), last_year=2025,
                       last=acc["KODK"][2025]["revenue"], fall=100 * (1 - acc["KODK"][2025]["revenue"] / get("ek60.sales05")),
                       unit="", fmt="{:.1f}"),
                  dict(name="Blockbuster's stores", peak_year=2004, peak=get("bb60.stores04"), last_year=2010,
                       last=get("bb60.stores09"), fall=100 * (1 - get("bb60.stores09") / get("bb60.stores04")), unit="",
                       fmt="{:,.0f}"),
                  dict(name="Sears and Kmart stores in the US", peak_year=2008, peak=get("shld60.stores07"), last_year=2018,
                       last=get("shld60.stores17"), fall=100 * (1 - get("shld60.stores17") / get("shld60.stores07")), unit="",
                       fmt="{:,.0f}")]

    # the endgame
    gn = D.exit_order(GN_FIRMS, a0=GN_A0, decline=GN_DECLINE)
    sm = D.exit_order(GN_FIRMS, a0=GN_A0, decline=GN_DECLINE, rule="small first")
    cheap = D.exit_order([(GN_FIRMS[0][0], GN_FIRMS[0][1], 0.2, 0.2), GN_FIRMS[2]], a0=GN_A0, decline=GN_DECLINE)
    R["endgame"] = dict(firms=GN_FIRMS, gn=gn, small=sm, a0=GN_A0, decline=GN_DECLINE, cheap=cheap,
                        total_gn=sum(gn["pv"].values()), total_small=sum(sm["pv"].values()))

    # Called it?
    act25 = coal[2025]
    R["called"] = dict(proj25={ed: p.get(2025) for ed, p in sorted(proj.items())}, act25=act25,
                       proj20={ed: p.get(2020) for ed, p in sorted(proj.items())}, act20=coal[2020],
                       prob=get("wk60.call") / 100, threshold=act25, ytd=ytd, ytd_prev=ytd_prev, ytd_months=n,
                       ytd_year=last_y)
    return R


def main():
    R = results()
    H = R["hook"]
    print("hook", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in H.items() if k not in ("op", "div")})
    U = R["run"]
    print("run choices", {k: round(v, 3) for k, v in U["choices"].items()}, "best", U["best"])
    print("  harvest close", U["harvest"]["close"], "cash", round(U["harvest"]["cash"], 2), "usual close", U["usual"]["close"],
          "years of cash", round(U["years_cash"], 1))
    print("  reinvest", {k: round(v, 3) for k, v in U["reinvest"].items()})
    print("  sell", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in U["sell"].items()})
    print("  sens", {d: {k: round(v, 2) for k, v in c.items()} for d, c in U["sens"].items()})
    print("  reinvest by p", {p: round(v, 3) for p, v in U["ps"].items()})
    print("shapes", {k: (v["peak"], v["last"], round(v["fall"])) for k, v in R["shapes"].items()})
    N = R["newspapers"]
    print("newspapers ad peak", N["ad_peak"], round(N["ads"][N["ad_peak"]], 1), "real peak", N["ad_real_peak"],
          round(N["ads_real"][N["ad_real_peak"]], 1), "last", N["last"], round(N["ads"][N["last"]], 1),
          "circ peak", N["circ_peak"], N["weekday"][N["circ_peak"]], "2022", N["weekday"][2022])
    print("  lee", {y: round(v, 2) for y, v in N["lee"].items()})
    print("  gci", {y: round(v, 2) for y, v in N["gci"].items()})
    print("  nyt", {y: round(v, 2) for y, v in N["nyt"].items()})
    print("film", R["film"])
    for t in R["table"]:
        print("table", t["name"], t["peak_year"], round(t["peak"], 1), t["last_year"], round(t["last"], 1), round(t["fall"]))
    S = R["stores"]
    print("stores dept peak", S["dept_peak"], round(S["dept"][S["dept_peak"]]), S["dept_last"], round(S["dept"][S["dept_last"]]),
          "nonstore", round(S["nonstore"][S["dept_last"]]))
    C = R["coal"]
    print("coal peak", C["peak"], C["production"][C["peak"]], "2025", C["production"][2025], "ytd", round(C["ytd"], 1),
          round(C["ytd_prev"], 1), C["ytd_months"], "jobs", C["jobs_first"], C["jobs_last"])
    print("  btu aro", C["btu_aro"])
    E = R["endgame"]
    print("endgame gn", E["gn"]["order"], E["gn"]["exit"], {k: round(v) for k, v in E["gn"]["pv"].items()}, round(E["total_gn"]))
    print("        small", E["small"]["order"], E["small"]["exit"], {k: round(v) for k, v in E["small"]["pv"].items()}, round(E["total_small"]))
    print("called", {k: v for k, v in R["called"].items()})


if __name__ == "__main__":
    main()

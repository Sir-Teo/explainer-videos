"""Every number in Part 49 of *Industry, Built* ("The Toll Collectors"), from the Register, the Filing Room, the transcribed
tables and the Works.

    python -m videos.industry.industry49.compute        # prints the film's numbers

Items:
    hook        Moody's 1909 manual; the agencies today
    run         the Run it feed: a price raised every year against customers' costs of switching (the Works)
    exchanges   CME's revenue, volume and rate per contract; ICE's and Nasdaq's revenue before and after rebates; two venues
    clearing    netting through a central counterparty (the Works); CME's margin and default resources
    data        market data revenue at the exchanges and FactSet
    index       S&P Dow Jones Indices and MSCI: fees on assets that track their lists
    traffic     the intermission: Moody's Aaa and Baa yields since 1919
    ratings     S&P's and Moody's rating businesses; the SEC's shares; rating shopping (the Works)
    bureaus     Equifax, TransUnion and FICO
    custody     BNY and State Street; why the moats hold
    landscape   revenue and five-year median pre-tax margins
    called      the 2006-07 mortgage ratings against what happened; this series' call on CME's volume
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.data.tables import table
from explainer.industry.register import get
from explainer.industry.works import standard

NAMES = {"CME": ("CME Group", "exchange"), "ICE": ("Intercontinental Exchange", "exchange"), "NDAQ": ("Nasdaq", "exchange"),
         "CBOE": ("Cboe", "exchange"), "SPGI": ("S&P Global", "ratings"), "MCO": ("Moody's", "ratings"), "MSCI": ("MSCI", "data"),
         "FDS": ("FactSet", "data"), "MORN": ("Morningstar", "data"), "EFX": ("Equifax", "bureau"), "TRU": ("TransUnion", "bureau"),
         "FICO": ("FICO", "bureau"), "BK": ("BNY", "custody"), "STT": ("State Street", "custody")}
NET_REV = {"ICE": "ice49.net", "NDAQ": "nq49.net", "CBOE": "cb49.net"}


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def feed() -> standard.Feed:
    return standard.Feed(price0=get("wk49.price0"), alt=get("wk49.alt"), horizon=get("wk49.horizon"), switch_median=get("wk49.switch"),
                         switch_sigma=get("wk49.sigma"), spillover=get("wk49.spill"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_tolls"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    R["hook"] = dict(year=get("bfh49.1909"), price=get("bfh49.price"), mis=get("mo49.mis"), sp=get("sp49.ratings"),
                     big3=get("ocr49.big3"), sp_margin=get("sp49.rmargin"), mis_margin=get("mo49.mis_margin"))

    # Run it
    F = feed()
    sweep = F.sweep()
    best = float(max(sweep, key=lambda r: sweep[r]["pv"]))
    R["run"] = dict(best=best, sweep={k: v["pv"] for k, v in sweep.items()}, paths={r: F.run(r) for r in (0.0, best, 0.15, 0.25)},
                    cliff={r: F.cliff(r) for r in (best, 0.15, 0.25)}, start=F.run(0.0)["customers"][0],
                    params=dict(price0=F.price0, alt=F.alt, horizon=F.horizon, switch=F.switch_median, spill=F.spillover, n=F.n,
                                years=F.years, rate=F.rate),
                    no_spill_best=F.with_(spillover=0.0).best(), no_spill_cliff=F.with_(spillover=0.0).cliff(0.25))

    # exchanges
    adv = table("cme49.adv")
    days = get("cme49.ffo") * 1000 / (get("cme49.adv") * get("cme49.rpc"))
    R["exchanges"] = dict(rev=get("cme49.rev"), clear=get("cme49.clear"), data=get("cme49.data"), other=get("cme49.other"),
                          margin=get("cme49.margin"), adv=get("cme49.adv"), rpc=get("cme49.rpc"), ffo=get("cme49.ffo"), days=days,
                          staff=get("cme49.staff"), by_product=adv,
                          ice=dict(gross=get("ice49.gross"), net=get("ice49.net"), op=get("ice49.opinc"), exch=get("ice49.exch"),
                                   exch_op=get("ice49.exch_op"), fids=get("ice49.fids"), mort=get("ice49.mort"), recur=get("ice49.recur")),
                          ndaq=dict(total=get("nq49.total"), net=get("nq49.net"), rebates=get("nq49.rebates"), cap=get("nq49.cap"),
                                    fintech=get("nq49.fintech"), ms=get("nq49.ms")),
                          venues={"small cut": standard.venues(fee_a=0.30, fee_b=0.0), "big cut": standard.venues(fee_a=0.60, fee_b=0.0),
                                  "even start": standard.venues(fee_a=0.30, fee_b=0.0, share_a=0.55)})
    n = R["exchanges"]["ndaq"]
    n["ms_net"] = n["net"] - n["cap"] - n["fintech"] - get("nq49.other")
    n["non_trading"] = 100 * (n["cap"] + n["fintech"]) / n["net"]

    # clearing
    cl = standard.clearing()
    R["clearing"] = dict(net=cl, pb_cash=get("cme49.pb_cash"), pb_non=get("cme49.pb_non"), gf=get("cme49.gf"), corp=get("cme49.corp"),
                         assess=get("cme49.assess"), earn=get("cme49.earn"), paid=get("cme49.paid"), p99=get("cme49.p99"))

    # market data
    R["data"] = dict(cme=get("cme49.data"), cme_growth=100 * (get("cme49.data") / get("cme49.data24") - 1), adv_growth=100 * (get("cme49.adv") / get("cme49.adv24") - 1),
                     ice_fids=get("ice49.fids"), ndaq_cap=get("nq49.cap"), fds=get("fs49.rev"),
                     fds_margin={y: 100 * sec["FDS"][y]["opinc"] / sec["FDS"][y]["revenue"] for y in sorted(sec["FDS"]) if y >= 2019
                                 and sec["FDS"][y].get("opinc")})

    # index providers
    R["index"] = dict(sp=get("sp49.idx"), sp_asset=get("sp49.idx_asset"), sp_op=get("sp49.idx_op"), sp_margin=100 * get("sp49.idx_op") / get("sp49.idx"),
                      msci=get("ms49.index"), msci_abf=get("ms49.abf"), etf=get("ms49.etf"), etf24=get("ms49.etf24"), etf_avg=get("ms49.etf_avg"),
                      ceiling_bps=10_000 * get("ms49.abf") / get("ms49.etf_avg"))

    # the intermission
    f = _monthly(read("fred_tolls"))
    aaa, baa = f["AAA"], f["BAA"]
    spread = {k: baa[k] - aaa[k] for k in aaa if k in baa}
    peak = max((k for k in spread if k < 1940), key=spread.get)
    peak08 = max((k for k in spread if 2007 <= k < 2011), key=spread.get)
    R["traffic"] = dict(aaa=aaa, baa=baa, spread=spread, peak=peak, peak_v=spread[peak], peak08=peak08, peak08_v=spread[peak08],
                        last=max(spread), last_v=spread[max(spread)], aaa_last=aaa[max(aaa)], baa_last=baa[max(baa)])

    # ratings
    R["ratings"] = dict(sp=get("sp49.ratings"), sp_trans=get("sp49.rtrans"), sp_non=get("sp49.ratings") - get("sp49.rtrans"), sp_margin=get("sp49.rmargin"),
                        mis=get("mo49.mis"), mis_margin=get("mo49.mis_margin"), shares=table("ocr49.shares"), big3=get("ocr49.big3"),
                        big3_07=get("ocr49.big3_07"), gov=get("ocr49.gov"), n=get("ocr49.n"),
                        shop={(k, s): standard.shopping(k, s) for k in (1, 2, 3) for s in (0.5, 2.0)})

    # bureaus and scores
    R["bureaus"] = dict(efx=get("ef49.rev"), tru=get("tu49.rev"), fico=get("fc49.rev"), scores=get("fc49.scores"),
                        b2b={2024: get("fc49.b2b24"), 2025: get("fc49.b2b25"), 2026: get("fc49.b2b")}, b2c=get("fc49.b2c"),
                        seg_op=get("fc49.seg_op"), seg_margin=100 * get("fc49.seg_op") / get("fc49.scores"),
                        efx_margin={y: 100 * sec["EFX"][y]["opinc"] / sec["EFX"][y]["revenue"] for y in sorted(sec["EFX"]) if y >= 2019},
                        fico_margin={y: 100 * sec["FICO"][y]["opinc"] / sec["FICO"][y]["revenue"] for y in sorted(sec["FICO"]) if y >= 2019})

    # custody
    R["custody"] = dict(bk=get("bk49.auca"), stt=get("st49.auca"), stt_fees=get("st49.fees"), bps=10_000 * get("st49.fees") / (1000 * get("st49.auca")),
                        per_million=1e6 * get("st49.fees") / (1000 * get("st49.auca")), fds=get("fs49.rev"))

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(sec.get(tk, {}))
        if not ys:
            continue
        yy = ys[-1]
        rev = get(NET_REV[tk]) if tk in NET_REV else sec[tk][yy].get("revenue")
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys
              if yy - 4 <= y <= yy and sec[tk][y].get("pretax") is not None and sec[tk][y].get("revenue")]
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=rev, margin=(float(np.median(ms)) if len(ms) >= 3 else None)))
    # exchange groups abroad, in dollars at 2025 average rates (fx46.*, fx49.hkd), pre-tax margins on their own reports
    cy = max(sec["CME"])
    gbp, eur, hkd, jpy, inr = get("fx46.gbp"), get("fx46.eur"), get("fx49.hkd"), get("fx46.jpy"), get("fx46.inr")
    world = [dict(name="CME Group", where="America", fy="2025", revenue=sec["CME"][cy]["revenue"],
                  margin=100 * sec["CME"][cy]["pretax"] / sec["CME"][cy]["revenue"]),
             dict(name="LSEG", where="Britain", fy="2025", revenue=get("lseg49.income") * gbp / 1000,
                  margin=100 * get("lseg49.pbt") / get("lseg49.income"), adj=100 * get("lseg49.adj_pbt") / get("lseg49.income")),
             dict(name="Deutsche Börse", where="Germany", fy="2025", revenue=get("db49.rev") * eur / 1000,
                  margin=100 * get("db49.ebt") / get("db49.rev")),
             dict(name="HKEX", where="Hong Kong", fy="2025", revenue=get("hkex49.rev") / hkd / 1000,
                  margin=100 * get("hkex49.pbt") / get("hkex49.rev")),
             dict(name="Japan Exchange Group", where="Japan", fy="to March 2026", revenue=get("jpx49.rev") / jpy / 1000,
                  margin=100 * get("jpx49.pbt") / get("jpx49.rev")),
             dict(name="NSE", where="India", fy="to March 2026", revenue=get("nse49.income") * 10 / inr / 1000,
                  margin=100 * get("nse49.pbt") / get("nse49.income"))]
    R["landscape"] = dict(companies=comp, world=world, nse_rank=get("nse49.rank"))

    # Called it?
    R["called"] = dict(aaa=get("fcic49.aaa"), six=get("fcic49.six"), perday=get("fcic49.perday"), down06=get("fcic49.down06"),
                       junk06=get("fcic49.junk06"), junk07=get("fcic49.junk07"), cdo_aaa=get("fcic49.cdo_aaa"), cdo_baa=get("fcic49.cdo_baa"),
                       adv={2024: get("cme49.adv24"), 2025: get("cme49.adv")}, adv26=get("cme49.adv26"), call=32.0, prob=0.60)
    return R


def main():
    R = results()
    print("hook", R["hook"])
    U = R["run"]
    print("run best", U["best"], "cliff", U["cliff"], "start", U["start"], "no-spill", U["no_spill_best"], U["no_spill_cliff"])
    for r, p in U["paths"].items():
        print("  ", r, p["customers"][::2], round(p["pv"]))
    E = R["exchanges"]
    print("exchanges", {k: v for k, v in E.items() if k not in ("venues", "by_product")})
    print("  venues", {k: [round(x, 2) for x in v[::10]] for k, v in E["venues"].items()})
    print("clearing", R["clearing"])
    print("data", R["data"])
    print("index", R["index"])
    print("world", [(w["name"], round(w["revenue"], 2), round(w["margin"], 1)) for w in R["landscape"]["world"]])
    T = R["traffic"]
    print("traffic", T["peak"], round(T["peak_v"], 2), T["peak08"], round(T["peak08_v"], 2), T["last"], round(T["last_v"], 2), T["aaa_last"], T["baa_last"])
    print("ratings", {k: v for k, v in R["ratings"].items() if k != "shares"})
    print("bureaus", R["bureaus"])
    print("custody", R["custody"])
    print("landscape", [(c["name"], c["fy"], round(c["revenue"], 2), c["margin"] and round(c["margin"], 1)) for c in R["landscape"]["companies"]])
    print("called", R["called"])


if __name__ == "__main__":
    main()

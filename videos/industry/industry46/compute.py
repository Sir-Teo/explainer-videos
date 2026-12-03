"""Every number in Part 46 of *Industry, Built* ("Asset Management"), from the Register, the Filing Room, the transcribed
tables and the Works.

    python -m videos.industry.industry46.compute        # prints the film's numbers; writes .cache/industry46/computed.json

Items:
    hook        Vanguard's first index fund, 1976; BlackRock's assets and margins
    run         the Run it fee war: an index rival halves its fee; keep, trim or cut yours (the Works)
    arith       revenue = assets x fee: BlackRock's and T. Rowe Price's assets bridged; operating leverage in 2022
    beat        Sharpe's arithmetic; T. Rowe Price's own scorecard; luck
    index       index funds' share and fees (ICI); Vanguard 500's fee; BlackRock's assets against its fees; concentration
    etf         mutual funds against ETFs (Federal Reserve Z.1); BlackRock's ETF flows
    traffic     the intermission's series: funds, pensions and jobs
    dist        Schwab and Morgan Stanley's wealth management; target-date funds
    hedge       two and twenty; Form PF; BlackRock's alternatives
    owners      funds' share of American shares; index against active; pensions
    landscape   listed managers by revenue and operating margin; growth since 2019
    called      Bogle's fund and Buffett's bet, scored; this series' call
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
from explainer.industry.works import fund

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry46"

NAMES = {"BLK": ("BlackRock", "index"), "STT": ("State Street", "index"), "TROW": ("T. Rowe Price", "active"),
         "BEN": ("Franklin Resources", "active"), "IVZ": ("Invesco", "active"), "AMG": ("Affiliated Managers", "active"),
         "JHG": ("Janus Henderson", "active"), "AB": ("AllianceBernstein", "active"), "APAM": ("Artisan Partners", "active"),
         "FHI": ("Federated Hermes", "active"), "CNS": ("Cohen & Steers", "active"), "VCTR": ("Victory Capital", "active"),
         "VRTS": ("Virtus", "active"), "WT": ("WisdomTree", "index"), "SEIC": ("SEI", "platform"), "SCHW": ("Charles Schwab", "platform"),
         "LPLA": ("LPL Financial", "platform"), "AMP": ("Ameriprise", "platform")}
FEES = (0.0060, 0.0045, 0.0030)


def _q(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def _year_end(d: dict) -> dict:
    """Quarterly Z.1 levels at the fourth quarter of each year (stored at its first month, October)."""
    return {int(k): v for k, v in d.items() if abs(k - int(k) - 0.75) < 1e-6}


def _family() -> fund.Family:
    return fund.Family(aum0=get("wk46.aum0"), fee=get("wk46.fee") / 100, rival=get("wk46.rival") / 100,
                       rival_cut=get("wk46.rival") / 200, market=get("wk46.market") / 100, pull=get("wk46.pull") / 100,
                       sensitivity=get("wk46.sensitivity"), fixed=get("wk46.fixed"), variable=get("wk46.variable") / 100)


def _sec() -> dict:
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_am"):
        tk = "BLK" if r["ticker"] == "BLK0" else r["ticker"]
        y = int(str(r["year_end"])[:4])
        if r["ticker"] == "BLK0" and y in sec["BLK"]:
            continue
        if r.get("revenue") is None and tk == "BLK":
            continue
        sec[tk][y] = r
    return sec


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _q(read("fred_am"))
    sec = _sec()

    R["hook"] = dict(launch=get("vg46.launch"), raised=get("vg46.raised"), target=get("vg46.target"), grew=get("vg46.grew"),
                     aum25=get("bk46.aum25") / 1000, aum26=get("bq46.aum") / 1000, rev=get("bk46.rev"), margin=get("bk46.margin"),
                     margin_adj=get("bk46.margin_adj"), staff=get("bk46.staff"), er0=get("vg46.er0"), er=get("vg46.er_etf"))

    # Run it
    F = _family()
    runs = {y: {fe: F.path(fe, y) for fe in FEES} for y in (10, 20)}
    outs = {y: {fe: F.outcome(fe, y) for fe in FEES} for y in (10, 20)}
    crash = [F.market] * 2 + [-0.30] + [F.market] * 7
    R["run"] = dict(fees=list(FEES), runs=runs, outs=outs, lowest=F.lowest_fee(),
                    crash=dict(returns=crash, outs={fe: F.outcome(fe, 10, crash) for fe in FEES}),
                    family=dict(aum0=F.aum0, fee=F.fee, rival=F.rival, rival_cut=F.rival_cut, market=F.market, pull=F.pull,
                                sensitivity=F.sensitivity, fixed=F.fixed, variable=F.variable),
                    investor={fe: fund.grow(10_000, fe, 30, F.market) for fe in (0.0, F.rival_cut, F.fee)})

    # the arithmetic
    trow = {y: sec["TROW"][y] for y in sec["TROW"] if y >= 2019}
    tr_bridge_other = get("tr46.aum25") - get("tr46.aum24") - get("tr46.flows25") - get("tr46.market25")
    lev = fund.leverage(trow[2021]["revenue"], trow[2021]["revenue"] - trow[2021]["opinc"], 0.8,
                        1 - trow[2022]["revenue"] / trow[2021]["revenue"])
    R["arith"] = dict(blk=dict(start=get("bk46.aum24"), flows=get("bk46.flows25"), market=get("bk46.market25"), fx=get("bk46.fx25"),
                               acq=get("bk46.acq25"), real=get("bk46.real25"), end=get("bk46.aum25")),
                      trow=dict(start=get("tr46.aum24"), flows=get("tr46.flows25"), market=get("tr46.market25"), other=tr_bridge_other,
                                end=get("tr46.aum25"), fee=get("tr46.fee25"), rev=get("tr46.rev25"), opex=get("tr46.opex25"),
                                opinc=get("tr46.opinc25"), staff=get("tr46.staff"),
                                fee_rev=(get("tr46.aum24") + get("tr46.aum25")) / 2 * get("tr46.fee25") / 1e4),
                      crash=dict(aum21=get("tr46.aum22") - (get("tr46.market22") + get("tr46.flows22")), aum22=get("tr46.aum22"),
                                 market=get("tr46.market22"), flows=get("tr46.flows22"),
                                 rev21=trow[2021]["revenue"], rev22=trow[2022]["revenue"], op21=trow[2021]["opinc"], op22=trow[2022]["opinc"],
                                 model=lev),
                      tr_rev={y: v["revenue"] for y, v in trow.items()}, tr_op={y: v["opinc"] for y, v in trow.items()})

    # beating the market
    er = table("ici46.er")
    luck = fund.luck(1000, 10)
    R["beat"] = dict(sharpe=fund.sharpe(F.market, er["index"][2024] / 100, er["active"][2024] / 100),
                     score=table("tr46.score"), luck=dict(streak=luck["streak"], expected=luck["expected"], most=luck["most"],
                                                         hist=[int(x) for x in luck["hist"]]),
                     take=fund.fee_take(10_000, (er["active"][2024] - er["index"][2024]) / 100, 30, F.market))

    # indexing
    sh = table("bk46.shares")
    lt_base = get("bk46.base") - get("bk46.f_cash")
    lt_aum = get("bk46.aum25") - get("bk46.cash")
    avg_bp = 1e4 * lt_base / lt_aum
    R["index"] = dict(share=table("ici46.index_share"), lt=table("ici46.lt_assets"), er=er, top=table("ici46.top"),
                      vg0=get("vg46.er0"), vg_etf=get("vg46.er_etf"), saved=get("vg46.saved"), channels=sh,
                      channel_bp={k: avg_bp * v["fees"] / v["aum"] for k, v in sh.items()}, avg_bp=avg_bp,
                      assets=table("bk46.assets"), seclend=get("bk46.seclend"), idx_size=get("ici46.idx_size"), act_size=get("ici46.act_size"))

    # the ETF
    mf = _year_end(f["BOGZ1LM654090000Q"])
    etf = _year_end(f["BOGZ1FL564090005Q"])
    R["etf"] = dict(mf={y: v / 1e6 for y, v in mf.items() if y >= 1995}, etf={y: v / 1e6 for y, v in etf.items() if y >= 1995},
                    blk25=get("bk46.etf") / 1000, blk26=get("bq46.etf") / 1000, flows_etf=get("bq46.flows_etf"),
                    flows_index=get("bq46.flows_index"), flows_active=get("bq46.flows_active"), active_share=get("ici46.etf_active"),
                    us_etf=10.3)

    # the intermission
    last = max(f["BOGZ1LM654090000Q"])
    jobs = _q(read("fred_ib"))["CES5552300001"]
    R["traffic"] = dict(at=last, mf=f["BOGZ1LM654090000Q"][last] / 1e6, etf=f["BOGZ1FL564090005Q"][last] / 1e6,
                        mmf=f["MMMFFAQ027S"][last] / 1e6, pens=f["BOGZ1FL594090005Q"][last] / 1e6,
                        private=f["BOGZ1FL574090005Q"][last] / 1e6, state=f["BOGZ1FL224090005Q"][last] / 1e6,
                        jobs={k: v for k, v in jobs.items() if k >= 1990}, world=get("ici46.world"))

    # distribution
    sw_other = sec["SCHW"][2025]["revenue"] - get("sw46.nii") - get("sw46.amfees") - get("sw46.trading")
    ms_other = get("ms46.rev") - get("ms46.am") - get("ms46.trans") - get("ms46.nii")
    R["dist"] = dict(sw=dict(assets=get("sw46.assets"), accounts=get("sw46.accounts"), nna=get("sw46.nna"),
                             mix={"interest on clients' cash": get("sw46.nii"), "asset management fees": get("sw46.amfees"),
                                  "trading": get("sw46.trading"), "other": sw_other}, rev=sec["SCHW"][2025]["revenue"]),
                     ms=dict(clients=get("ms46.clients"), feebased=get("ms46.feebased"), rev=get("ms46.rev"), comp=get("ms46.comp"),
                             pretax=get("ms46.pretax"), mix={"asset management": get("ms46.am"), "net interest": get("ms46.nii"),
                                                             "transactions": get("ms46.trans"), "other": ms_other},
                             fee_rate=100 * get("ms46.am") / ((get("ms46.feebased") + 2347) / 2)),
                     tdf=get("tr46.tdf"), tdf_share=100 * get("tr46.tdf") / get("tr46.aum25"), plans=get("vg46.tdf"))

    # hedge funds and alternatives
    bet = table("bf46.final")
    R["hedge"] = dict(gross=0.08, net=fund.two_and_twenty(0.08), fof=fund.fund_of_funds(0.08), fees=get("bf46.fees"),
                      n=get("pf46.hf_n"), gav=get("pf46.hf_gav") / 1000, nav=get("pf46.hf_nav") / 1000,
                      lev=get("pf46.hf_gav") / get("pf46.hf_nav"), pe_n=get("pf46.pe_n"), alts=table("bk46.assets")["alternatives"],
                      pm_fees=get("bk46.f_pm"), perf=get("bk46.perf"), take={g: 100 * (g - fund.two_and_twenty(g)) / g
                                                                             for g in (0.04, 0.08, 0.12)},
                      bet=bet)

    # the owners of everything
    eq_all = _year_end(f["BOGZ1LM893064105Q"])
    eq_mf = _year_end(f["BOGZ1LM653064100Q"])
    eq_etf = _year_end(f["BOGZ1LM563064100Q"])
    eq_hh = _year_end(f["HNOCEAQ027S"])
    R["owners"] = dict(funds={y: 100 * (eq_mf[y] + eq_etf.get(y, 0)) / eq_all[y] for y in eq_all if y >= 1980},
                       hh={y: 100 * eq_hh[y] / eq_all[y] for y in eq_all if y >= 1980},
                       now=100 * (f["BOGZ1LM653064100Q"][last] + f["BOGZ1LM563064100Q"][last]) / f["BOGZ1LM893064105Q"][last],
                       hh_now=100 * f["HNOCEAQ027S"][last] / f["BOGZ1LM893064105Q"][last], at=last,
                       mkt=table("ici46.mkt"), pens=R["traffic"]["pens"], all_eq=f["BOGZ1LM893064105Q"][last] / 1e6)

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(k for k in sec.get(tk, {}) if sec[tk][k].get("revenue"))
        if not ys:
            continue
        yy = ys[-1]
        rr = sec[tk][yy]
        pretax = rr.get("opinc") is None

        def m(k):
            x = sec[tk][k]
            o = x.get("pretax") if pretax else x.get("opinc")
            return None if o is None or not x.get("revenue") else 100 * o / x["revenue"]
        ms = [m(k) for k in ys if yy - 4 <= k <= yy and m(k) is not None]
        y0 = yy - 6 if (yy - 6) in sec[tk] and sec[tk][yy - 6].get("revenue") else None
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=rr["revenue"], margin=float(np.median(ms)), margin_last=m(yy),
                         op_is_pretax=pretax, growth=(100 * (rr["revenue"] / sec[tk][y0]["revenue"] - 1) if y0 else None)))
    rev = {tk: {y: sec[tk][y]["revenue"] for y in sec[tk] if 2019 <= y <= 2025 and sec[tk][y].get("revenue")}
           for tk in ("BLK", "TROW", "BEN", "IVZ")}
    # outside America: each manager's own annual report, in dollars at the 2025 H.10 average (revenue in US$ billion)
    eur, gbp, jpy, cny, inr = get("fx46.eur"), get("fx46.gbp"), get("fx46.jpy"), get("fx46.cny"), get("fx46.inr")
    world = [
        dict(name="UBS Global Wealth Management", home="Switzerland", fy="2025", revenue=get("ubs46.gwm_rev") / 1000,
             margin=100 * get("ubs46.gwm_pbt") / get("ubs46.gwm_rev"), basis="pre-tax"),
        dict(name="Amundi", home="France", fy="2025", revenue=get("am46.rev") * eur / 1000,
             margin=100 * get("am46.goi") / get("am46.rev"), basis="operating"),
        dict(name="Schroders", home="Britain", fy="2025", revenue=get("sdr46.rev") * gbp / 1000,
             margin=100 * get("sdr46.op") / get("sdr46.rev"), basis="operating"),
        dict(name="UBS Asset Management", home="Switzerland", fy="2025", revenue=get("ubs46.am_rev") / 1000,
             margin=100 * get("ubs46.am_pbt") / get("ubs46.am_rev"), basis="pre-tax"),
        dict(name="E Fund", home="China", fy="2025", revenue=get("efd46.rev") / cny / 1000,
             margin=100 * get("efd46.profit") / get("efd46.rev"), basis="after tax"),
        dict(name="Nomura Investment Mgmt", home="Japan", fy="to March 2026", revenue=get("nmr46.rev") / jpy / 1000,
             margin=100 * get("nmr46.pbt") / get("nmr46.rev"), basis="pre-tax"),
        dict(name="HDFC Asset Management", home="India", fy="to March 2026", revenue=get("hdfc46.rev") / inr / 1000,
             margin=100 * get("hdfc46.op") / get("hdfc46.rev"), basis="operating"),
    ]
    R["landscape"] = dict(companies=comp, rev=rev, blk_aum26=get("bq46.aum") / 1000, tr_aum26=get("tq46.aum"), world=world)

    # Called it?
    yrs = table("bf46.bet")
    paths = {k: {2007: 100.0, **{y: 100 * float(np.prod([1 + v[z] / 100 for z in sorted(v) if z <= y])) for y in v}} for k, v in yrs.items()}
    R["called"] = dict(raised=get("vg46.raised"), target=get("vg46.target"), grew=get("vg46.grew"), share=table("ici46.index_share"),
                       saved=get("vg46.saved"), bet=bet, paths=paths, prize=get("bf46.prize"), date=get("bf46.date"),
                       flows={2022: get("tr46.flows22"), 2023: get("tr46.flows23"), 2024: get("tr46.flows24"), 2025: get("tr46.flows25")},
                       flows26=get("tq46.flows"), prob=0.80, aum26=get("tq46.aum"))
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    for y, o in U["outs"].items():
        for fe, r in o.items():
            print(" run", y, fe, {k: round(v, 3) for k, v in r.items()})
    print(" crash", {fe: round(r["profit"], 2) for fe, r in U["crash"]["outs"].items()}, " lowest", U["lowest"], " investor",
          {k: round(v) for k, v in U["investor"].items()})
    A = R["arith"]
    print("arith", A["blk"], {k: round(v, 2) for k, v in A["trow"].items()})
    print(" crash", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in A["crash"].items() if k != "model"},
          {k: round(v, 3) for k, v in A["crash"]["model"].items()})
    B = R["beat"]
    print("beat", B["sharpe"], B["luck"]["streak"], B["luck"]["most"], round(B["take"]))
    I = R["index"]
    print("index", round(I["avg_bp"], 1), {k: round(v, 1) for k, v in I["channel_bp"].items()})
    E = R["etf"]
    print("etf", {y: (round(E["mf"][y], 2), round(E["etf"][y], 2)) for y in (1995, 2000, 2005, 2010, 2015, 2020, 2025)})
    T = R["traffic"]
    print("traffic", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items() if k != "jobs"},
          [(k, round(T["jobs"][k], 1)) for k in (min(T["jobs"]), max(T["jobs"]))])
    D = R["dist"]
    print("dist", D)
    H = R["hedge"]
    print("hedge", {k: v for k, v in H.items() if k != "bet"})
    O = R["owners"]
    print("owners", round(O["now"], 1), round(O["hh_now"], 1), {y: round(O["funds"][y], 1) for y in (1980, 1990, 2000, 2010, 2020, 2025)})
    print("landscape", sorted([(c["name"], c["fy"], round(c["revenue"], 2), round(c["margin"], 1), round(c["margin_last"], 1), c["op_is_pretax"],
                                c["growth"] and round(c["growth"]))
                               for c in R["landscape"]["companies"]], key=lambda t: -t[2]))
    print("called", {k: v for k, v in R["called"].items() if k not in ("paths", "bet")}, {k: round(v[2017 if 2017 in v else 2016]) for k, v in
                                                                                          R["called"]["paths"].items()})


if __name__ == "__main__":
    main()

"""Every number in Part 47 of *Industry, Built* ("Private Equity and Venture Capital"), from the Register, the Filing Room,
the transcribed tables and the Works.

    python -m videos.industry.industry47.compute        # prints the film's numbers; writes .cache/industry47/computed.json

Items:
    hook        KKR's 1976 Fund; RJR Nabisco; Blackstone's assets
    run         the Run it buyout: how much debt, with and without a recession in year three (the Works)
    arith       where a buyout's gain comes from; the model in ten rows
    debt        the debt stack; RJR's interest bill; interest rates since 1980
    fund        a fund's drawdowns, fees, the carry waterfall and the J-curve (the Works)
    returns     KKR's and Blackstone's funds: multiples, gross and net IRRs, vintages; Blackstone's flows
    traffic     the intermission's series: Form PF's funds; managers' growth and staff
    firms       a manager's revenue: fees against carry; perpetual capital; insurers
    venture     the power law (the Works); a start-up's dilution and a liquidation preference; Form PF's venture funds
    credit      private credit: the managers' credit businesses and the insurers that fund them
    landscape   the listed managers' assets, revenue and margins
    called      KKR's 2015 marks scored against 2025; this series' call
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
from explainer.industry.works import buyout

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry47"
LEVS = (2.0, 4.0, 6.0, 7.0)
NAMES = {"BX": "Blackstone", "KKR": "KKR", "APO": "Apollo", "CG": "Carlyle", "ARES": "Ares", "TPG": "TPG", "HLNE": "Hamilton Lane",
         "STEP": "StepStone", "ARCC": "Ares Capital"}


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def _deal() -> buyout.Deal:
    return buyout.Deal(ebitda0=get("wk47.ebitda"), entry=get("wk47.entry"), exit_calm=get("wk47.entry"), exit_storm=get("wk47.entry") - 1,
                       conversion=get("wk47.conversion"), base_rate=get("wk47.rate") / 100, covenant=get("wk47.covenant"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_pe"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_pe"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r
    kf = table("kkr47.funds")

    R["hook"] = dict(founded=get("kk47.founded"), f76=kf["1976 Fund"], closed=get("rj47.closed"), bx=get("bx47.aum"),
                     bx26=get("bx47.aum26"), kkr=get("kk47.aum"), pe_nav=get("pf47.pe_nav"))

    # Run it
    D = _deal()
    runs = {lv: {"calm": D.run(lv, False), "storm": D.run(lv, True)} for lv in LEVS}
    sweep = D.sweep([x / 2 for x in range(0, 15)], p_recession=0.3)
    best_exp = max(sweep, key=lambda k: sweep[k]["expected"])
    best_calm = max(sweep, key=lambda k: sweep[k]["calm"])
    cliff = min(k for k, v in sweep.items() if v["storm"] == 0.0)
    R["run"] = dict(levs=list(LEVS), runs=runs, sweep=sweep, best_exp=best_exp, best_calm=best_calm, cliff=cliff,
                    deal=dict(ebitda0=D.ebitda0, entry=D.entry, conversion=D.conversion, base_rate=D.base_rate, spread=D.spread,
                              covenant=D.covenant, fees=D.fees, years=D.years),
                    calm=list(buyout.CALM), storm=list(buyout.RECESSION))

    # the arithmetic
    R["arith"] = dict(bridge=D.bridge(4.0, False), bridge6=D.bridge(6.0, False), run=runs[4.0]["calm"])

    # the debt
    ff = {k: v for k, v in f["FEDFUNDS"].items() if k >= 1980}
    baa = {k: v for k, v in f["BAA"].items() if k >= 1980}
    R["debt"] = dict(ff=ff, baa=baa, int92=get("rj47.int92"), int93=get("rj47.int93"), int91=get("rj47.int92") / (1 - 0.32),
                     debt93=get("rj47.debt93"), fcf93=get("rj47.fcf93"), ff_now=ff[max(ff)], baa_now=baa[max(baa)], at=max(ff))

    # the fund
    F = buyout.Fund(gross_moic=get("wk47.fund_gross"), hurdle=get("wk47.hurdle") / 100)
    R["fund"] = dict(run=F.run(), commitments=F.commitments, fee_invest=F.fee_invest, fee_after=F.fee_after, carry=F.carry,
                     hurdle=F.hurdle, invest_years=F.invest_years, hold=F.hold, life=F.life)

    # returns
    bcp = table("bx47.bcp")
    legacy = {k: v for k, v in kf.items() if v["year"] <= 1996}
    R["returns"] = dict(kkr=kf, bcp=bcp, legacy=legacy,
                        gap={k: v["gross"] - v["net"] for k, v in kf.items()},
                        bx_flows=dict(inflows=get("bx47.pe_in"), market=get("bx47.pe_mkt"), real=get("bx47.pe_real"), dry=get("bx47.dry"),
                                      bcp9=get("bx47.bcp9")))

    # the intermission
    pfs = table("pf47.funds")
    R["traffic"] = dict(pf=pfs, pe_n=get("pf47.pe_n"), vc_n=get("pf47.vc_n"), pe_nav=get("pf47.pe_nav"), vc_nav=get("pf47.vc_nav"),
                        pe_adv=get("pf47.pe_adv"), ares=(get("ar47.aum15"), get("ar47.aum")), tpg=(get("tp47.aum21"), get("tp47.aum")),
                        staff={"Blackstone": get("bx47.staff"), "KKR": get("kk47.staff"), "Apollo (asset management)": get("ap47.staff")})

    # the firms
    other = get("bx47.rev") - get("bx47.mgmt") - get("bx47.incentive") - get("bx47.perf_real") - get("bx47.perf_unreal")
    R["firms"] = dict(rev=get("bx47.rev"), mix={"management fees": get("bx47.mgmt"), "incentive fees": get("bx47.incentive"),
                                                "carry realized": get("bx47.perf_real"), "carry unrealized": get("bx47.perf_unreal"),
                                                "investment income and other": other},
                      fre=get("bx47.fre"), de=get("bx47.de"), perp=get("bx47.perp"), aum=get("bx47.aum"), feaum=get("bx47.feaum"),
                      perf_comp=get("bx47.perf_comp"), comp=get("bx47.comp"), pe2010=get("kk47.pe2010"), pe2025=get("kk47.pe2025"),
                      ga=get("kk47.ga"), kkr=get("kk47.aum"), athene=get("ap47.athene"), apo=get("ap47.aum"),
                      smd=268, staff=get("bx47.staff"))

    # venture
    V = buyout.venture(p_fail=get("wk47.vc_fail") / 100, alpha=get("wk47.vc_alpha"))
    hist, edges = np.histogram(np.clip(V["multiples"], 0, 6), bins=24, range=(0, 6))
    R["venture"] = dict(median=V["median"], mean=V["mean"], below_1=V["below_1"], above_3=V["above_3"], best_share=V["best_share"],
                        pct=V["pct"], fail=V["company_fail"], hist=[int(h) for h in hist], edges=[float(e) for e in edges],
                        one=[float(x) for x in sorted(V["companies"][0], reverse=True)],
                        dilution=buyout.dilution(), pref={v: buyout.preference(v, 100.0, 0.2) for v in (60.0, 150.0, 500.0, 1000.0)},
                        vc_n=get("pf47.vc_n"), vc_nav=get("pf47.vc_nav"), pe_nav=get("pf47.pe_nav"),
                        )

    # credit
    R["credit"] = dict(bx_credit=get("bx47.credit"), bx_pe=get("bx47.pe"), bx_re=get("bx47.re"), kkr_credit=get("kk47.credit"),
                       ares=get("ar47.aum"), ares15=get("ar47.aum15"), athene=get("ap47.athene"), apo=get("ap47.aum"), ga=get("kk47.ga"),
                       arcc={y: sec["ARCC"][y]["revenue"] for y in sec["ARCC"] if y >= 2015 and sec["ARCC"][y].get("revenue")},
                       arcc_profit={y: sec["ARCC"][y]["profit"] for y in sec["ARCC"] if y >= 2015 and sec["ARCC"][y].get("profit")})

    # landscape
    aum = {"Blackstone": get("bx47.aum"), "Apollo": get("ap47.aum"), "KKR": get("kk47.aum"), "Ares": get("ar47.aum"),
           "Carlyle": get("cg47.aum"), "TPG": get("tp47.aum")}
    comp = []
    for tk in ("BX", "KKR", "APO", "CG", "ARES", "TPG", "HLNE", "STEP"):
        ys = sorted(y for y in sec[tk] if sec[tk][y].get("revenue") and sec[tk][y].get("pretax") is not None)
        yy = ys[-1]
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys if yy - 4 <= y <= yy]
        comp.append(dict(ticker=tk, name=NAMES[tk], fy=yy, revenue=sec[tk][yy]["revenue"], pretax=sec[tk][yy]["pretax"],
                         margin=float(np.median(ms)), years=len(ms)))
    # outside America: two European managers (adjusted EBITDA over adjusted revenue, their own measures), SoftBank's
    # Vision Funds, and the regulators' counts in China and India, in dollars at 2025's average rates
    eur, cny, inr = get("fx46.eur"), get("fx46.cny"), get("fx46.inr")
    world = [dict(name="EQT", home="Sweden", aum=get("eqt47.aum") * eur, revenue=get("eqt47.rev") * eur / 1000,
                  margin=100 * get("eqt47.ebitda") / get("eqt47.rev")),
             dict(name="CVC", home="Europe (Amsterdam-listed)", aum=get("cvc47.aum") * eur, revenue=get("cvc47.rev") * eur / 1000,
                  margin=100 * get("cvc47.ebitda") / get("cvc47.rev"))]
    svf = {"Vision Fund 1": (get("sb47.svf1_cost"), get("sb47.svf1_ret")), "Vision Fund 2": (get("sb47.svf2_cost"), get("sb47.svf2_ret")),
           "openai": get("sb47.openai"), "svf2_fy": get("sb47.svf2_fy")}
    regs = [dict(region="America", regulator="SEC (Form PF)", asof="Sept 2025", pe=get("pf47.pe_nav"), vc=get("pf47.vc_nav"),
                 measure="net asset value"),
            dict(region="China", regulator="AMAC", asof="Oct 2026", pe=get("amac47.pe") * 1000 / cny, vc=get("amac47.vc") * 1000 / cny,
                 measure="net assets"),
            dict(region="India", regulator="SEBI", asof="Sept 2026", pe=get("sebi47.cat2") * 1e7 / inr / 1e9,
                 vc=get("sebi47.vc") * 1e7 / inr / 1e9, measure="money invested to date")]
    R["landscape"] = dict(aum=aum, companies=comp, world=world, svf=svf, regs=regs)

    # Called it?
    mk = table("kkr47.marks")
    R["called"] = dict(marks=mk, diff={k: 100 * (v["value25"] / v["value15"] - 1) for k, v in mk.items()},
                       bx=get("bx47.aum"), bx24=get("bx47.aum24"), bx26=get("bx47.aum26"), target=1500.0, prob=0.60)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    for lv, rr in U["runs"].items():
        c, s = rr["calm"], rr["storm"]
        print(" run", lv, round(c["equity"]), round(c["rate"], 3), round(c["moic"], 2), round(c["irr"], 3), "|", round(s["moic"], 2), s["default"], s["year"],
              [round(x, 2) for x in s["path"]["coverage"]])
    print(" sweep", {k: tuple(round(x, 2) for x in v.values()) for k, v in U["sweep"].items()}, "best", U["best_exp"], U["best_calm"], "cliff", U["cliff"])
    print("arith", {k: round(v, 1) for k, v in R["arith"]["bridge"].items()})
    Dt = R["debt"]
    print("debt", round(Dt["int91"], 2), Dt["int92"], Dt["int93"], Dt["debt93"], Dt["ff_now"], Dt["baa_now"])
    Fr = R["fund"]["run"]
    print("fund", round(Fr["gross_irr"], 3), round(Fr["net_irr"], 3), round(Fr["tvpi"], 2), round(Fr["fee_total"]), round(Fr["carry_total"]),
          round(Fr["trough"]), Fr["trough_year"], [round(x) for x in Fr["cum"]])
    Rt = R["returns"]
    print("returns gap", {k: round(v, 1) for k, v in Rt["gap"].items()})
    print("traffic", {k: v for k, v in R["traffic"].items() if k != "pf"})
    print("firms", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in R["firms"].items() if k != "mix"}, {k: round(v, 2) for k, v in R["firms"]["mix"].items()})
    V = R["venture"]
    print("venture", round(V["median"], 2), round(V["mean"], 2), round(V["below_1"], 3), round(V["above_3"], 3), round(V["best_share"], 3),
          {k: round(v, 2) for k, v in V["pct"].items()}, [round(x, 1) for x in V["one"][:6]], V["dilution"][-1], V["pref"])
    print("credit", {k: v for k, v in R["credit"].items() if k not in ("arcc", "arcc_profit")}, R["credit"]["arcc"])
    print("landscape", R["landscape"]["aum"], [(c["name"], c["fy"], round(c["revenue"], 2), round(c["margin"], 1)) for c in R["landscape"]["companies"]])
    print("called", {k: round(v, 1) for k, v in R["called"]["diff"].items()})


if __name__ == "__main__":
    main()

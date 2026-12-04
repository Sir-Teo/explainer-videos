"""Every number in Part 48 of *Industry, Built* ("Payments"), from the Register, the Filing Room, the transcribed tables and
the Works.

    python -m videos.industry.industry48.compute        # prints the film's numbers; writes .cache/industry48/computed.json

Items:
    hook        1958; the networks' scale; Visa's revenue and margin
    run         the Run it network: interchange against acceptance and usage (the Works)
    dollar      where a $100 card purchase goes (the Works); Visa's and PayPal's take on a dollar of volume
    cap         debit interchange with and without the cap (the Federal Reserve)
    rewards     American Express's merchant fees against its rewards; who pays (the Works)
    network     the networks' volumes, cards and transactions; Visa's revenue lines; margins
    traffic     the intermission's series: revolving credit, card interest, delinquency, currency
    processors  PayPal, Block and the processors
    instant     UPI and Pix against Visa
    edges       Western Union, Affirm and cash
    landscape   revenue and five-year median operating margins
    called      the RBI's 50% a year for UPI, scored; this series' call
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
from explainer.industry.works import cards

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry48"
NAMES = {"V": ("Visa", "network"), "MA": ("Mastercard", "network"), "AXP": ("American Express", "network"), "PYPL": ("PayPal", "wallet"),
         "FI": ("Fiserv", "processor"), "GPN": ("Global Payments", "processor"), "XYZ": ("Block", "wallet"), "TOST": ("Toast", "processor"),
         "FOUR": ("Shift4", "processor"), "AFRM": ("Affirm", "lender"), "WU": ("Western Union", "transfer")}


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def _net() -> cards.Network:
    return cards.Network(acquirer=get("wk48.acquirer") / 100, network=get("wk48.network") / 100, issuer_cost=get("wk48.issuer_cost") / 100,
                         m0=get("wk48.m0") / 100, u0=get("wk48.u0") / 100, u1=get("wk48.u1") * 10)


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_cards"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_cards"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r
    nets = table("vi48.networks")

    R["hook"] = dict(year=get("vh48.1958"), visa=nets["Visa"], rev=get("vi48.rev"), opinc=get("vi48.opinc"),
                     margin=100 * get("vi48.opinc") / get("vi48.rev"), staff=get("vi48.staff"))

    # Run it
    N = _net()
    best = N.best()
    R["run"] = dict(best=best, sweep=N.sweep(), at_best=dict(acceptance=N.acceptance(best), usage=N.usage(best), volume=N.volume(best)),
                    low=dict(i=0.005, **{k: getattr(N, k)(0.005) for k in ("acceptance", "usage", "volume")}),
                    high=dict(i=0.03, **{k: getattr(N, k)(0.03) for k in ("acceptance", "usage", "volume")}),
                    params=dict(acquirer=N.acquirer, network=N.network, issuer_cost=N.issuer_cost, m0=N.m0, u0=N.u0, u1=N.u1))

    # the $100 purchase
    R["dollar"] = dict(purchase=N.purchase(best), best=best,
                       visa_take=100 * get("vi48.rev") / nets["Visa"]["payments"],
                       visa_gross=100 * (get("vi48.rev") + get("vi48.incent")) / nets["Visa"]["payments"],
                       pp_take=100 * get("pp48.rev") / (get("pp48.tpv") * 1000), pp_exp=get("pp48.txexp"))

    # the cap
    R["cap"] = dict(debit=table("fd48.debit"), exempt=get("fd48.exempt"), covered=get("fd48.covered"), exempt_pct=get("fd48.exempt_pct"),
                    covered_pct=get("fd48.covered_pct"), covered_share=get("fd48.covered_share"),
                    capped=dict(i=0.005, **{k: getattr(N, k)(0.005) for k in ("acceptance", "usage", "volume", "rewards")}))

    # rewards
    R["rewards"] = dict(disc=get("ax48.disc"), rewards=get("ax48.rewards"), services=get("ax48.services"), cardfees=get("ax48.cardfees"),
                        nii=get("ax48.nii"), rev=get("ax48.rev"), share=get("ax48.rewards") / get("ax48.disc"),
                        who=N.who_pays(best), who_capped=N.who_pays(0.005))

    # the network
    R["network"] = dict(nets=nets, lines={"service": get("vi48.service"), "data processing": get("vi48.dp"), "international": get("vi48.intl"),
                                          "other": get("vi48.other")}, incent=get("vi48.incent"), rev=get("vi48.rev"),
                        v_margin=100 * get("vi48.opinc") / get("vi48.rev"), ma_margin=get("ma48.margin"), ma_rev=get("ma48.rev"),
                        per_txn=100 * get("vi48.rev") / nets["Visa"]["transactions"],
                        v_hist={y: 100 * sec["V"][y]["opinc"] / sec["V"][y]["revenue"] for y in sec["V"] if y >= 2016 and sec["V"][y].get("opinc")},
                        ma_hist={y: 100 * sec["MA"][y]["opinc"] / sec["MA"][y]["revenue"] for y in sec["MA"] if y >= 2016 and sec["MA"][y].get("opinc")})

    # the intermission
    gdp = f["GDP"]
    cur = f["MBCURRCIR"]
    cur_gdp = {}
    for k, v in gdp.items():
        if k >= 1980 and k in cur:
            cur_gdp[k] = 100 * cur[k] / v
    R["traffic"] = dict(revolving={k: v / 1000 for k, v in f["REVOLSL"].items() if k >= 1980}, apr={k: v for k, v in f["TERMCBCCALLNS"].items() if k >= 1995},
                        delinq={k: v for k, v in f["DRCCLACBS"].items() if k >= 1991}, currency={k: v / 1000 for k, v in cur.items() if k >= 1980},
                        cur_gdp=cur_gdp)

    # processors and wallets
    R["processors"] = dict(tpv=get("pp48.tpv"), pp_rev=get("pp48.rev"), pp_op=get("pp48.opinc"), pp_exp=get("pp48.txexp"), gpv=get("bk48.gpv"),
                           rev={NAMES[t][0]: sec[t][max(sec[t])]["revenue"] for t in ("FI", "GPN", "XYZ", "TOST", "FOUR", "PYPL")})

    # instant payments
    visa_month = nets["Visa"]["transactions"] / 12
    R["instant"] = dict(upi_oct=get("up48.oct26"), pix_dec21=get("bc48.dec21"), pix_dec25=get("bc48.dec25"), pix_value=get("bc48.value25"),
                        visa_month=visa_month, ma_month=nets["Mastercard"]["transactions"] / 12,
                        upi_fy={2023: get("up48.fy23"), 2024: get("up48.fy24"), 2025: get("up48.fy25"), 2026: get("up48.fy26")},
                        upi_cy={y: get(f"rbi48.cy{y % 100}") for y in range(2021, 2026)}, upi_sep26=get("rbi48.sep26"),
                        upi_sep25=get("rbi48.sep25"), upi_fy26=get("rbi48.fy26"))

    # edges
    R["edges"] = dict(wu_principal=get("wu48.principal"), wu_cmt=get("wu48.cmt"), wu_rate=100 * get("wu48.cmt") / get("wu48.principal"),
                      af_gmv=get("af48.gmv"), af_rev=get("af48.rev"), af_rate=100 * get("af48.rev") / get("af48.gmv"),
                      af_hist={2024: get("af48.gmv24"), 2025: get("af48.gmv25"), 2026: get("af48.gmv")})

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(y for y in sec.get(tk, {}) if sec[tk][y].get("revenue"))
        if not ys:
            continue
        yy = ys[-1]
        rev = get("ax48.rev") if tk == "AXP" else sec[tk][yy]["revenue"]
        ms = [100 * sec[tk][y]["opinc"] / sec[tk][y]["revenue"] for y in ys if yy - 4 <= y <= yy and sec[tk][y].get("opinc") is not None]
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=rev, margin=(float(np.median(ms)) if ms else None)))
    # abroad: the leaders' own reports in euros, yen and rupees, converted at 2025 average rates (fx46.*)
    eur, jpy, inr, cny = get("fx46.eur"), get("fx46.jpy"), get("fx46.inr"), get("fx46.cny")
    world = [dict(name="Adyen", where="Netherlands", fy="2025", revenue=get("ady48.rev") * eur / 1000,
                  margin=100 * get("ady48.ebitda") / get("ady48.rev"), measure="EBITDA"),
             dict(name="PayPay", where="Japan", fy="to March 2026", revenue=get("ppy48.rev") * 1e6 / jpy / 1e9,
                  margin=100 * get("ppy48.op") / get("ppy48.rev"), measure="operating"),
             dict(name="Paytm", where="India", fy="to March 2026", revenue=get("ptm48.rev") * 1e7 / inr / 1e9,
                  margin=100 * get("ptm48.ebitda") / get("ptm48.rev"), measure="EBITDA")]
    china = dict(nb_n=get("pbc48.nb_n"), nb_val=get("pbc48.nb_val"), nb_usd=get("pbc48.nb_val") / cny, cards=get("pbc48.cards"),
                 unionpay=get("pbc48.unionpay"),
                 visa_n=nets["Visa"]["transactions"], visa_usd=nets["Visa"]["payments"] / 1000)
    R["landscape"] = dict(companies=comp, world=world, china=china, adyen_vol=get("ady48.vol") * eur / 1000,
                          paypay_users=get("ppy48.users"), paytm_pat=get("ptm48.pat") * 1e7 / inr / 1e6)

    # Called it?
    fy = R["instant"]["upi_fy"]
    cy = R["instant"]["upi_cy"]
    growth = {y: 100 * (fy[y] / fy[y - 1] - 1) for y in (2024, 2025, 2026)}
    R["called"] = dict(target=get("up48.target"), growth=growth, avg_23_25=100 * ((fy[2025] / fy[2023]) ** 0.5 - 1),
                       cy=cy, cy_growth={y: 100 * (cy[y] / cy[y - 1] - 1) for y in range(2022, 2026)},
                       sep26=get("rbi48.sep26"), yoy=100 * (get("rbi48.sep26") / get("rbi48.sep25") - 1),
                       oct26=get("up48.oct26"), call=30.0, prob=0.60, fy=fy,
                       cy21=get("rbi48.cy21"), cy25=get("rbi48.cy25"), cagr=get("rbi48.cagr"),
                       cagr_check=100 * ((get("rbi48.cy25") / get("rbi48.cy21")) ** 0.25 - 1))
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    print("run", R["run"]["best"], R["run"]["at_best"], R["run"]["low"], R["run"]["high"])
    print("dollar", R["dollar"])
    print("cap", {k: v for k, v in R["cap"].items() if k != "debit"})
    print("rewards", R["rewards"])
    print("network", {k: v for k, v in R["network"].items() if k not in ("nets",)})
    T = R["traffic"]
    for k, v in T.items():
        ks = sorted(v)
        print(" traffic", k, ks[0], round(v[ks[0]], 2), ks[-1], round(v[ks[-1]], 2))
    print("processors", R["processors"])
    print("instant", R["instant"])
    print("edges", R["edges"])
    print("landscape", [(c["name"], c["fy"], round(c["revenue"], 2), c["margin"] and round(c["margin"], 1)) for c in R["landscape"]["companies"]])
    print("world", R["landscape"]["world"], R["landscape"]["china"])
    print("called", R["called"])


if __name__ == "__main__":
    main()

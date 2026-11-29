"""Every number in Part 43 of *Industry, Built* ("Banks"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry43.compute        # prints the film's numbers; writes .cache/industry43/computed.json

Items:
    hook        Silicon Valley Bank's last days; Bagehot
    run         the Run it bank: loan growth in a boom and the losses that follow (the Works)
    sheet       the banking system's balance sheet (FDIC, Federal Reserve) and JPMorgan's
    spread      interest earned and paid; the deposit franchise; the Works' margin by policy rate
    credit      charge-offs and delinquencies through the cycle; provisions
    roe         return on equity taken apart, for all insured banks and for JPMorgan
    traffic     the intermission's series: the number of banks, deposits and loans, the policy rate
    rates       what rising rates did to a book of bonds; Silicon Valley Bank's securities
    capital     capital rules and ratios
    landscape   the banks by assets and return on assets
    called      Silicon Valley Bank's interest-rate forecasts; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.economics.agora import bank as agora_bank
from explainer.industry.data.fetch import read
from explainer.industry.register import get, span
from explainer.industry.works import bank

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry43"

NAMES = {"JPM": ("JPMorgan Chase", "universal"), "BAC": ("Bank of America", "universal"), "WFC": ("Wells Fargo", "universal"),
         "C": ("Citigroup", "universal"), "USB": ("U.S. Bancorp", "regional"), "PNC": ("PNC", "regional"), "TFC": ("Truist", "regional"),
         "COF": ("Capital One", "cards"), "ALLY": ("Ally", "cards"), "FITB": ("Fifth Third", "regional"), "KEY": ("KeyCorp", "regional"),
         "RF": ("Regions", "regional"), "MTB": ("M&T", "regional"), "HBAN": ("Huntington", "regional"), "CFG": ("Citizens", "regional"),
         "HSBC": ("HSBC", "foreign"), "UBS": ("UBS", "foreign")}


def _q(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _q(read("fred_banks"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_banks"):
        if r.get("assets"):
            sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    svb_hist = {y: sec["SIVB"][y]["assets"] for y in sorted(sec["SIVB"]) if y >= 2015}
    R["hook"] = dict(svb_hist=svb_hist, assets=get("fr43.assets"), outflow=get("fr43.outflow"), expected=get("fr43.expected"),
                     uninsured=get("fr43.uninsured"), sale=get("fr43.sale"))

    # Run it
    B = bank.Bank(looseness=get("wk43.looseness"), severity=get("wk43.severity"), beta=get("wk43.beta"))
    grid = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]
    runs = {g: B.run(g) for g in grid}
    best = max(runs, key=lambda g: runs[g]["cum_profit"])
    R["run"] = dict(bank=dict(loans0=B.loans0, securities=B.securities, cash=B.cash, equity0=B.equity0, loan_yield=B.loan_yield,
                              policy=B.policy, beta=B.beta, cost=B.cost, fees=B.fees, loss0=B.loss0, growth0=B.growth0, boom=B.boom,
                              recession=B.recession, severity=B.severity, payout=B.payout, years=B.years, minimum=B.minimum,
                              buffer=B.buffer),
                    runs=runs, best=best, choice=get("wk43.growth"), seasoning=list(bank.SEASONING),
                    vintage={g: B.vintage_loss(g) for g in grid})

    # the balance sheet
    last = max(f["QBPBSTAS"])
    R["sheet"] = dict(assets=f["QBPBSTAS"][last] / 1e6, equity=f["QBPBSTLKTEQK"][last] / 1e6, when=last,
                      deposits=f["DPSACBM027SBOG"][max(f["DPSACBM027SBOG"])] / 1e3, loans=f["LOANS"][max(f["LOANS"])] / 1e3,
                      inst={k: v for k, v in f["QBPBSNUMINST"].items()}, inst0=f["QBPBSNUMINST"][min(f["QBPBSNUMINST"])],
                      inst_last=f["QBPBSNUMINST"][last], jpm_dep=get("jp43.deposits"), jpm_ltd=get("jp43.ltd"))

    # the spread
    qs = sorted(f["QBPQYTIY"])
    nim = {}
    for k in qs:
        if k in f["QBPBSTAS"]:
            nim[k] = 100 * 4 * f["QBPQYNTIY"][k] / f["QBPBSTAS"][k]
    ff = {k: v for k, v in f["FEDFUNDS"].items() if k >= 2021}
    sv = {k: v for k, v in f["SNDR"].items()}
    R["spread"] = dict(nim=nim, ff=ff, sav=sv, ty=f["QBPQYTIY"], tx=f["QBPQYTIEX"],
                       margin={p: 100 * bank.margin(p / 100, beta=get("wk43.beta")) for p in (0, 1, 2, 3, 4, 5)},
                       margin_hi={p: 100 * bank.margin(p / 100, beta=span("wk43.beta")[1]) for p in (0, 1, 2, 3, 4, 5)},
                       jpm_rate=get("jp43.dep_rate"), jpm_rate24=get("jp43.dep_rate24"), nii=get("jp43.nii"),
                       ff_avg25=float(np.mean([v for k, v in f["FEDFUNDS"].items() if 2025 <= k < 2026])),
                       ff_avg24=float(np.mean([v for k, v in f["FEDFUNDS"].items() if 2024 <= k < 2025])))
    R["spread"]["beta_jpm"] = agora_bank.deposit_beta(0.0, R["spread"]["ff_avg25"], 0.0, get("jp43.dep_rate"))

    # credit
    R["credit"] = dict(co=f["CORALACBN"], dq=f["DRALACBN"], prov={k: 4 * v / 1e3 for k, v in f["QBPQYLNLOSS"].items()},
                       co_peak=max(f["CORALACBN"].values()), co_peak_t=max(f["CORALACBN"], key=f["CORALACBN"].get),
                       co_last=f["CORALACBN"][max(f["CORALACBN"])], nco=get("jp43.nco"), nco_rate=get("jp43.nco_rate"),
                       card=get("jp43.card_nco"), provision=get("jp43.provision"))

    # ROE taken apart: the latest four quarters for all insured banks
    l4 = sorted(f["QBPQYNTIY"])[-4:]
    s4 = lambda key: sum(f[key][k] for k in l4) / 1e3  # noqa: E731
    assets = float(np.mean([f["QBPBSTAS"][k] for k in l4])) / 1e6
    equity = float(np.mean([f["QBPBSTLKTEQK"][k] for k in l4])) / 1e6
    parts = dict(nii=s4("QBPQYNTIY"), fees=s4("QBPQYTNIY"), costs=s4("QBPQYTNIEX"), provisions=s4("QBPQYLNLOSS"), net=s4("QBPQYNTYBKNI"))
    parts["other"] = parts["nii"] + parts["fees"] - parts["costs"] - parts["provisions"] - parts["net"]
    R["roe"] = dict(parts=parts, assets=assets, equity=equity, roa=100 * parts["net"] / (assets * 1e3), roe=100 * parts["net"] / (equity * 1e3),
                    leverage=assets / equity, quarters=l4, jpm_roe=get("jp43.roe"), jpm_roa=get("jp43.roa"), jpm_overhead=get("jp43.overhead"),
                    jpm_rotce=get("jp43.rotce"))
    ni = f["QBPQYNTYBKNI"]
    R["roe"]["ni_year"] = {y: sum(v for k, v in ni.items() if int(k) == y) / 1e3 for y in range(2012, 2026)}

    # the intermission
    R["traffic"] = dict(inst=f["QBPBSNUMINST"], ff=f["FEDFUNDS"], dep={k: v / 1e3 for k, v in f["DPSACBM027SBOG"].items()},
                        loans={k: v / 1e3 for k, v in f["LOANS"].items() if k >= 1973})

    # rates and SVB
    cpn = get("wk43.duration_coupon")
    R["rates"] = dict(coupon=cpn, prices={y: bank.bond_value(cpn, 10, y / 100) for y in (1.5, 2.5, 3.5, 4.5, 5.5)},
                      loss=agora_bank.bond_loss(cpn, 10, cpn, 0.045), htm=get("sv43.htm"), htm_loss=get("sv43.htm_loss"),
                      htm_loss21=get("sv43.htm_loss21"), equity=get("sv43.equity"), deposits=get("sv43.deposits"),
                      gs10={k: v for k, v in f["GS10"].items() if k >= 2019}, uninsured=get("fr43.uninsured"),
                      duration=get("fr43.htm_duration"))
    R["runs"] = dict(queue=bank.run_queue(cash=get("wk43.cash"), fire_sale=get("wk43.fire_sale")),
                     insured=bank.run_queue(cash=get("wk43.cash"), fire_sale=get("wk43.fire_sale"), insured=1.0),
                     calm=bank.run_queue(cash=get("wk43.cash"), fire_sale=0.0),
                     share=get("fr43.run_share"), wachovia=get("fr43.wachovia"), wachovia_days=get("fr43.wachovia_days"),
                     wamu=get("fr43.wamu"), wamu_days=get("fr43.wamu_days"), outflow=get("fr43.outflow"), expected=get("fr43.expected"),
                     uninsured=get("fr43.uninsured"), cash=get("wk43.cash"), fire_sale=get("wk43.fire_sale"))

    # capital
    R["capital"] = dict(cet1=get("jp43.cet1"), req=get("jp43.cet1_req"), minimum=get("jp43.cet1_min"), svb=get("fr43.cet1"),
                        roa=get("jp43.roa"), roe=get("jp43.roe"), capital=get("jp43.cet1_capital"), rwa=get("jp43.rwa"),
                        excess=get("jp43.cet1_capital") - get("jp43.cet1_req") / 100 * get("jp43.rwa"), aoci=get("fr43.aoci"))

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec:
            continue
        ys = sorted(sec[tk])
        yy = ys[-1]
        rr = [sec[tk][k]["profit"] / sec[tk][k]["assets"] for k in ys if yy - 4 <= k <= yy and sec[tk][k].get("profit") is not None]
        if not rr:
            continue
        comp.append(dict(name=nm, group=grp, assets=sec[tk][yy]["assets"], roa=float(np.median(rr)), profit=sec[tk][yy].get("profit"), fy=yy))
    R["landscape"] = dict(companies=comp)

    # Called it?
    est26 = sum(v for k, v in ni.items() if int(k) == 2026) / 1e3
    ytd25 = sum(v for k, v in ni.items() if int(k) == 2025 and k - 2025 < 0.7) / 1e3
    ffm = f["FEDFUNDS"]
    rise22 = ffm[min(ffm, key=lambda k: abs(k - (2022 + 11 / 12)))] - ffm[min(ffm, key=lambda k: abs(k - (2021 + 11 / 12)))]
    R["called"] = dict(rise22=rise22, nii200=get("sv43.nii200"), nii200_21=get("sv43.nii200_21"), ni25=R["roe"]["ni_year"][2025], ytd26=est26, ytd25=ytd25,
                       q3=ni[max(ni)] / 1e3, target=350.0, prob=0.55, est26=est26 + ni[max(ni)] / 1e3)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    for g, r in U["runs"].items():
        print(" run", g, [round(100 * x, 1) for x in r["roe"]], [round(100 * x, 1) for x in r["capital"]], r["failed_at"], round(r["cum_profit"], 1))
    print(" best", U["best"], {g: round(100 * v, 2) for g, v in U["vintage"].items()})
    S = R["sheet"]
    print("sheet", {k: (round(v, 1) if isinstance(v, float) else v) for k, v in S.items() if k != "inst"})
    Sp = R["spread"]
    print("spread nim last", round(Sp["nim"][max(Sp["nim"])], 2), "min", round(min(Sp["nim"].values()), 2), "ff avg25", round(Sp["ff_avg25"], 2),
          "beta jpm", Sp["beta_jpm"], "margin", {k: round(v, 2) for k, v in Sp["margin"].items()})
    C = R["credit"]
    print("credit peak", C["co_peak"], C["co_peak_t"], "last", C["co_last"])
    Ro = R["roe"]
    print("roe", {k: round(v, 1) for k, v in Ro["parts"].items()}, round(Ro["assets"], 1), round(Ro["equity"], 1), round(Ro["roa"], 2), round(Ro["roe"], 1),
          round(Ro["leverage"], 1), {y: round(v, 1) for y, v in Ro["ni_year"].items()})
    Ra = R["rates"]
    print("rates", {k: round(v, 1) for k, v in Ra["prices"].items()}, Ra["loss"])
    print("runs", [round(x, 2) for x in R["runs"]["queue"]])
    print("landscape", sorted([(c["name"], round(c["assets"], 0), round(100 * c["roa"], 2)) for c in R["landscape"]["companies"]], key=lambda t: -t[1]))
    print("called", R["called"])


if __name__ == "__main__":
    main()

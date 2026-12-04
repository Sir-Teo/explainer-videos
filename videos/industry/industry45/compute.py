"""Every number in Part 45 of *Industry, Built* ("Insurance"), from the Register, the Filing Room, the transcribed tables and
the Works.

    python -m videos.industry.industry45.compute        # prints the film's numbers; writes .cache/industry45/computed.json

Items:
    hook        a coffee shop by the Thames; Berkshire Hathaway's float
    run         the Run it cycle: rivals cut prices; follow them or hold yours (the Works)
    pool        the law of large numbers, and the catastrophe no pool removes (the Works)
    price       a premium built from frequency and severity; premiums since 1998
    reserves    Progressive's claims triangles and the chain ladder
    float       the combined ratio, GEICO's dollar, Berkshire's float, Progressive's thirty years
    traffic     the intermission's series: insurers' assets and jobs
    cycle       Allstate and RenaissanceRe through the latest cycle; prices against inflation
    cat         catastrophe, the reinsurance layer, the wildfires of 2025 and California
    life        a life insurer's balance sheet
    landscape   the firms by premiums and return on equity; the brokers
    called      Progressive's 96 goal and its reserve estimates, scored; this series' call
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
from explainer.industry.works import insurer

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry45"

NAMES = {"BRK": ("Berkshire Hathaway", "pc"), "PGR": ("Progressive", "pc"), "ALL": ("Allstate", "pc"), "TRV": ("Travelers", "pc"),
         "CB": ("Chubb", "pc"), "AIG": ("AIG", "pc"), "HIG": ("Hartford", "pc"), "CINF": ("Cincinnati Financial", "pc"),
         "WRB": ("W. R. Berkley", "pc"), "MKL": ("Markel", "pc"), "RNR": ("RenaissanceRe", "re"), "EG": ("Everest", "re"),
         "ACGL": ("Arch", "re"), "MET": ("MetLife", "life"), "PRU": ("Prudential", "life"), "AFL": ("Aflac", "life"),
         "MMC": ("Marsh McLennan", "broker"), "AON": ("Aon", "broker"), "AJG": ("Gallagher", "broker"), "WTW": ("WTW", "broker"),
         "LMND": ("Lemonade", "new"), "ROOT": ("Root", "new")}


def _q(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def _cycle() -> insurer.Cycle:
    return insurer.Cycle(loss0=get("wk45.loss0"), target=get("wk45.loss0"), inflation=get("wk45.inflation"), expense=get("wk45.expense"),
                         cat=get("wk45.cat"), elasticity=get("wk45.elasticity"), selection=get("wk45.selection"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _q(read("fred_ins"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_ins"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    R["hook"] = dict(float25=get("bk45.float25"), float20=get("bk45.float20"), uw25=get("bk45.uw25"), inv25=get("bk45.inv25"),
                     cash=get("bk45.cash"), uw=dict(zip((2023, 2024, 2025), (get("bk45.uw23"), get("bk45.uw24"), get("bk45.uw25")))))

    # Run it
    C = _cycle()
    grid = [0.0, 0.25, 0.5, 0.75, 1.0]
    runs = {d: C.run(d) for d in grid}
    sweep = {round(float(d), 2): C.run(float(d))["cum_profit"] for d in np.round(np.arange(0, 1.001, 0.05), 2)}
    best = max(sweep, key=sweep.get)
    runs[best] = C.run(best)
    R["run"] = dict(market=list(insurer.MARKET), cat_year=insurer.CAT_YEAR, runs=runs, best=best, choice=get("wk45.discipline"),
                    cycle=dict(loss0=C.loss0, inflation=C.inflation, expense=C.expense, cat=C.cat, elasticity=C.elasticity,
                               selection=C.selection, leverage=C.leverage, capital0=C.capital0, yield_=C.yield_, years=C.years),
                    sweep=sweep,
                    cut=get("pg45.cut"))

    # pooling
    p, sev = get("wk45.p"), get("wk45.sev")
    R["pool"] = dict(p=p, sev=sev, by_n={n: insurer.pool(n, p, sev) for n in (1, 10, 100, 1_000, 10_000, 100_000, 1_000_000)},
                     shared={n: insurer.pool(n, p, sev, shared=0.10) for n in (1, 10, 100, 1_000, 10_000, 100_000, 1_000_000)})

    # pricing
    ppi = {k: v for k, v in f["PCU9241269241261"].items()}
    home = {k: v for k, v in f["PCU9241269241262"].items()}
    cpi = f["CPIAUCSL"]
    base = 2018.0

    def idx(d):
        b = d[min(d, key=lambda k: abs(k - base))]
        return {k: 100 * v / b for k, v in d.items() if k >= base}

    def chg(d, a, b=None):
        b = max(d) if b is None else b
        return 100 * (d[min(d, key=lambda k: abs(k - b))] / d[min(d, key=lambda k: abs(k - a))] - 1)
    R["price"] = dict(freq=p, sev=sev, pure=p * sev, expense=get("wk45.expense"), target=get("wk45.loss0"),
                      premium=p * sev / get("wk45.loss0"), auto=idx(ppi), home=idx(home), cpi=idx(cpi), base=base,
                      auto_jump=chg(ppi, 2022.0), home_jump=chg(home, 2022.0), cpi_jump=chg(cpi, 2022.0), auto_2026=chg(ppi, 2026.0),
                      commercial=idx(f["PCU9241269241263"]), com_jump=chg(f["PCU9241269241263"], 2018.0), cpi18=chg(cpi, 2018.0),
                      auto18=chg(ppi, 2018.0), home18=chg(home, 2018.0))

    # reserves
    inc = {ay: table(f"pg45.inc{ay}") for ay in range(2021, 2026)}
    paid = {ay: table(f"pg45.paid{ay}") for ay in range(2021, 2026)}
    tri = [[paid[ay][y] for y in sorted(paid[ay])] for ay in range(2021, 2026)]
    cl = insurer.chain_ladder(tri)
    R["reserves"] = dict(inc=inc, paid=paid, chain=cl, reserve=get("pg45.reserve"),
                         change={ay: 100 * (v[max(v)] / v[min(v)] - 1) for ay, v in inc.items() if len(v) > 1})

    # the combined ratio and the float
    pm = table("pg45.margin")
    R["float"] = dict(geico=dict(prem=get("bk45.geico_prem"), lr=get("bk45.geico_lr"), er=get("bk45.geico_er"), cr=get("bk45.geico_cr"),
                                 cr23=get("bk45.geico_cr23")),
                      float_=dict(zip((2020, 2025), (get("bk45.float20"), get("bk45.float25")))), uw25=get("bk45.uw25"),
                      pgr_cr={y: 100 - v for y, v in pm.items()}, goal=get("pg45.goal"))

    # the intermission
    R["traffic"] = dict(jobs={k: v for k, v in f["CES5552400001"].items()},
                        pc={k: v / 1e6 for k, v in f["BOGZ1FL514090005Q"].items() if k >= 1980},
                        life={k: v / 1e6 for k, v in f["BOGZ1FL544090005Q"].items() if k >= 1980})

    # the cycle
    R["cycle"] = dict(all_cr={2023: get("al45.cr23"), 2024: get("al45.cr24"), 2025: get("al45.cr25")}, all_uw25=get("al45.uw25"),
                      all_uw23=get("al45.uw23"), auto23=get("al45.auto23"), rnr=table("rn45.cr"),
                      pgr_npw={2021: 46.405, 2025: get("pg45.npw25")}, pif={2021: 25.512, 2025: get("pg45.pif25")},
                      cr10m=get("pg45.cr10m26"), cr_oct=get("pg45.cr_oct"), npw_oct=get("pg45.npw_oct"))

    # catastrophe and reinsurance
    R["cat"] = dict(fires=get("rn45.fires"), all_cat=get("al45.cat25"), ca=get("al45.ca"), rnr_roe=get("rn45.roe25"),
                    layer=dict(attach=500, limit=500, losses={L: insurer.layer(L, 500, 500) for L in (300, 600, 900, 1200, 1500)}))

    # life insurance
    R["life"] = dict(assets=get("mt45.assets"), invest=get("mt45.invest"), equity=get("mt45.equity"), nii=get("mt45.nii"),
                     prem=get("mt45.prem"), lev=get("mt45.assets") / get("mt45.equity"))

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec:
            continue
        ys = sorted(k for k in sec[tk] if sec[tk][k].get("profit") is not None and sec[tk][k].get("equity"))
        if not ys:
            continue
        yy = ys[-1]
        roe = [sec[tk][k]["profit"] / sec[tk][k]["equity"] for k in ys if yy - 4 <= k <= yy]
        rr = sec[tk][yy]
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, premiums=rr.get("premiums"), revenue=rr.get("revenue"),
                         roe=float(np.median(roe)), assets=rr.get("assets")))
    # the world outside America, in dollars: calendar 2025 at the Fed's annual averages; Japan Post Insurance's and LIC's
    # fiscal years (to March 2026 and March 2025) at the monthly averages over those twelve months
    fx: dict = collections.defaultdict(dict)
    for name in ("fred_auto", "fred_banks"):
        for r_ in read(name):
            if r_["series"] in ("AEXUSEU", "AEXCHUS", "EXJPUS", "EXINUS"):
                fx[r_["series"]][str(r_["month"])] = r_["value"]
    fy_avg = lambda s, a, b: float(np.mean([v for m, v in fx[s].items() if a <= m <= b]))  # noqa: E731
    eur, cny = fx["AEXUSEU"]["2025-01"], fx["AEXCHUS"]["2025-01"]
    jpy, inr = fy_avg("EXJPUS", "2025-04", "2026-03"), fy_avg("EXINUS", "2024-04", "2025-03")
    world = [dict(name="Ping An", country="China", what="insurance revenue", year="2025", usd=get("pa45.rev") / cny,
                  note=f"its property and casualty arm's combined ratio: {get('pa45.pc_cr'):.1f}"),
             dict(name="Munich Re", country="Germany", what="insurance revenue", year="2025", usd=get("mr45.rev") * eur,
                  note=f"property-casualty reinsurance combined ratio {get('mr45.cr'):.1f}; return on equity {get('mr45.roe'):.1f}%"),
             dict(name="LIC", country="India", what="premiums", year="year to March 2025", usd=get("lic45.prem") / inr,
                  note=f"{100 * get('lic45.prem') / get('ind45.life_prem'):.0f}% of India's life premiums"),
             dict(name="Japan Post Insurance", country="Japan", what="ordinary income", year="year to March 2026",
                  usd=get("jp45.income") / jpy, note=f"about {get('jp45.customers'):.0f} million customers")]
    R["landscape"] = dict(companies=comp, mmc=dict(rev=get("mm45.rev"), op=get("mm45.opinc"), staff=get("mm45.staff")),
                          world=world, rates=dict(eur=eur, cny=cny, jpy=jpy, inr=inr),
                          lic_share=get("lic45.prem") / get("ind45.life_prem"), lic_policies=get("lic45.policies"),
                          jp_stake=get("jp45.stake"), jp_gov=get("jp45.gov"), pa_pc_cr=get("pa45.pc_cr"), mr_cr=get("mr45.cr"),
                          mr_net=get("mr45.net") * eur, pa_pc_rev=get("pa45.pc_rev") / cny)

    # Called it?
    R["called"] = dict(goal=get("pg45.goal"), cr={y: 100 - v for y, v in pm.items()},
                       met=sum(1 for v in pm.values() if 100 - v <= get("pg45.goal")), years=len(pm),
                       missed=[y for y, v in pm.items() if 100 - v > get("pg45.goal")],
                       cr25=100 - pm[2025], cr10m=get("pg45.cr10m26"), cr_oct=get("pg45.cr_oct"), target=90.0, prob=0.55,
                       reserve_change=R["reserves"]["change"])
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    for d, r in U["runs"].items():
        print(" run", d, round(r["cum_profit"], 1), round(r["final_capital"], 1), [round(x) for x in r["premium"]],
              [round(100 * x) for x in r["combined"]], "".join(str(int(x)) for x in r["constrained"]))
    print(" best", U["best"])
    P = R["pool"]
    print("pool", {n: round(v["cv"], 4) for n, v in P["by_n"].items()}, {n: round(v["cv"], 4) for n, v in P["shared"].items()})
    Pr = R["price"]
    print("price", Pr["pure"], round(Pr["premium"]), round(Pr["auto_jump"], 1), round(Pr["home_jump"], 1), round(Pr["cpi_jump"], 1),
          round(Pr["auto_2026"], 1))
    Rs = R["reserves"]
    print("reserves", [round(x, 3) for x in Rs["chain"]["factors"]], [round(x) for x in Rs["chain"]["ultimate"]],
          round(sum(Rs["chain"]["reserve"])), {k: round(v, 1) for k, v in Rs["change"].items()})
    print("float", R["float"]["pgr_cr"])
    for k, v in R["traffic"].items():
        ks = sorted(v)
        print(" traffic", k, ks[0], round(v[ks[0]], 2), ks[-1], round(v[ks[-1]], 2))
    print("cycle", R["cycle"])
    print("cat", R["cat"])
    print("life", R["life"])
    print("landscape", sorted([(c["name"], c["fy"], c["premiums"] and round(c["premiums"], 1), round(100 * c["roe"], 1))
                               for c in R["landscape"]["companies"]], key=lambda t: -(t[2] or 0)))
    print("called", {k: v for k, v in R["called"].items() if k != "cr"})


if __name__ == "__main__":
    main()

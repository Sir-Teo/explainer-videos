"""Every number in Part 56 of *Industry, Built* ("The Energy Transition"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry56.compute        # prints the film's numbers

Items:
    hook        solar module prices against cumulative capacity since 1975, and the learning rate fitted to them
    run         the Works' five technologies: their buydown costs and what a $100bn budget buys
    curves      learning measured: solar modules, IRENA's levelized costs, DOE's battery packs; Vogtle's cost
    capital     the levelized cost of a solar farm, a gas plant and a nuclear plant at each cost of capital; interest rates
    solar       the chain: polysilicon, modules, First Solar and its credits, inverters and trackers
    wind        GE Vernova's wind, grid and power businesses; wind capacity; capacity factors
    capacity    the intermission: solar and wind capacity by country since 2000
    batteries   battery packs, electric cars' share, lithium, storage
    system      America's power in 2025: capacity, generation, capacity factors, solar's seasons
    hard        hydrogen's arithmetic; fuel cells; nuclear old and new
    landscape   the listed companies of the transition; the credits and their end
    called      the EIA's projections of US solar generation in 2025, outlook by outlook, against the outcome; this series' call
"""

from __future__ import annotations

import collections
import functools
import math

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import transition as tr

NAMES = {"FSLR": ("First Solar", "solar"), "CSIQ": ("Canadian Solar", "solar"), "DQ": ("Daqo (polysilicon)", "solar"),
         "ENPH": ("Enphase", "solar"), "SEDG": ("SolarEdge", "solar"), "ARRY": ("Array Technologies", "solar"),
         "NXT": ("Nextpower (formerly Nextracker)", "solar"), "RUN": ("Sunrun", "developer"), "NEE": ("NextEra Energy", "developer"),
         "BEP": ("Brookfield Renewable", "developer"), "AES": ("AES", "developer"), "GEV": ("GE Vernova", "equipment"),
         "FLNC": ("Fluence", "storage"), "TSLA": ("Tesla", "storage"), "ALB": ("Albemarle", "lithium"), "SQM": ("SQM", "lithium"),
         "PLUG": ("Plug Power", "hydrogen"), "BE": ("Bloom Energy", "hydrogen"), "CEG": ("Constellation", "nuclear"),
         "CCJ": ("Cameco", "nuclear"), "SMR": ("NuScale", "nuclear"), "LEU": ("Centrus", "nuclear"), "SO": ("Southern Company", "nuclear"),
         "CHPT": ("ChargePoint", "storage")}
EIA_B = ["geothermal", "hydro", "nuclear", "biomass", "other_gas", "solar", "solar_thermal", "wind", "wood"]


def at(s: dict, k: float):
    return next(v for kk, v in s.items() if abs(kk - k) < 1e-6)


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def techs() -> list:
    def t(name, k, unit="US$/kW"):
        return tr.Tech(name, get(f"wk56.{k}_cost"), get(f"wk56.{k}_target"), get(f"wk56.{k}_cum"), get(f"wk56.{k}_rate") / 100, unit)
    return [t("offshore wind", "off"), t("grid batteries", "bat", "US$/kWh"), t("electrolysers", "ely"), t("small reactors", "smr")]


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    ow: dict = collections.defaultdict(dict)
    for r in read("owid_transition"):
        ow[(r["series"], r["column"], r["entity"])][int(r["year"])] = r["value"]
    price = ow[("solar-pv-prices-vs-cumulative-capacity", "cost", "World")]
    cumcap = ow[("solar-pv-prices-vs-cumulative-capacity", "cumulative_capacity", "World")]
    yrs = sorted(y for y in price if y in cumcap)
    lr, b, r2 = tr.learning_rate([cumcap[y] for y in yrs], [price[y] for y in yrs])
    doublings = math.log2(cumcap[yrs[-1]] / cumcap[yrs[0]])
    R["hook"] = dict(years=yrs, price={y: price[y] for y in yrs}, cum={y: cumcap[y] for y in yrs}, lr=100 * lr, b=b, r2=r2,
                     p0=price[yrs[0]], p1=price[yrs[-1]], c0=cumcap[yrs[0]], c1=cumcap[yrs[-1]], y0=yrs[0], y1=yrs[-1],
                     doublings=doublings, fall=100 * (1 - price[yrs[-1]] / price[yrs[0]]),
                     p10=price[2010], p20=price[2020])

    # Run it
    T = techs()
    budget = get("wk56.budget")
    buy = {t.name: t.buydown() for t in T}
    plans = {"equal": [budget / 4] * 4,
             "reactors and batteries": [0, buy["grid batteries"], 0, buy["small reactors"]],
             "offshore wind and reactors": [buy["offshore wind"], 0, 0, buy["small reactors"]],
             "all on electrolysers": [0, 0, budget, 0]}
    spend = learn = 0.0
    for y0_, y1_ in zip(yrs, yrs[1:]):
        dq = cumcap[y1_] - cumcap[y0_]                 # MW added
        spend += dq * price[y1_] / 1000                # US$ million -> billion (MW x $/W = $m)
        learn += dq * max(price[y1_] - price[yrs[-1]], 0) / 1000
    half = next(y for y in yrs if sum((cumcap[b_] - cumcap[a_]) * price[b_] for a_, b_ in zip(yrs, yrs[1:]) if b_ <= y) / 1000 >= spend / 2)
    R["run"] = dict(hist_spend=spend, hist_learn=learn, hist_half=half, techs=[dict(name=t.name, cost=t.cost, target=t.target, cum=t.cumulative, rate=100 * t.rate, unit=t.unit,
                                parity=t.parity(), buydown=t.buydown(),
                                curve=[(q, t.cost_at(q)) for q in np.geomspace(t.cumulative, max(t.parity(), t.cumulative * 2) * 1.5, 40)])
                         for t in T],
                    budget=budget, plans={k: tr.split(T, v) for k, v in plans.items()}, total=sum(buy.values()),
                    no_learning=T[3].with_(rate=0.0).buydown())

    # learning measured
    lc = {k: ow[("levelized-cost-of-energy", k, "World")] for k in ("solar_photovoltaic", "onshore_wind", "offshore_wind")}
    bat = {int(r["year"]): r["usd2023_kwh"] for r in read("doe_battery")}
    ev: dict = collections.defaultdict(dict)
    for r in read("owid_ev"):
        ev[(r["series"], r["entity"])][int(r["year"])] = r["value"]
    evs = ev[("ev_sales", "World")]
    cum_ev, run_ = {}, 0.0
    for y in sorted(evs):
        run_ += evs[y]
        cum_ev[y] = run_
    by = [y for y in sorted(bat) if y in cum_ev]
    blr, _, br2 = tr.learning_rate([cum_ev[y] for y in by], [bat[y] for y in by])
    vog_kw = 1e9 * get("so56.invest") / (2 * get("so56.mw") * 1000)
    R["curves"] = dict(lcoe={k: {y: 1000 * v for y, v in s.items()} for k, s in lc.items()},
                       bat=bat, bat_lr=100 * blr, bat_r2=br2, bat_fall=100 * (1 - bat[2023] / bat[2008]), cum_ev=cum_ev,
                       solar_lr=100 * lr, vog_kw=vog_kw, vog=get("so56.invest"), vog_mw=2 * get("so56.mw"),
                       sol_capex=get("wk56.sol_capex"))

    # the cost of capital
    rows = read("eia_power")

    def table(name):
        return [r["value"] for r in rows if r["table"] == name and str(r["row"]).startswith("2025")]
    cfv = table("epa_04_08_b")
    cf = {nm: dict(gw=cfv[2 * k] / 1e3, cf=cfv[2 * k + 1]) for k, nm in enumerate(EIA_B)}
    life = int(get("wk56.life"))
    rates = [0.02, 0.04, 0.06, 0.08, 0.10, 0.12]
    gas_fuel = get("wk56.gas_heat") * get("wk56.gas_price")
    lc_rows = {r_: dict(solar=tr.lcoe(get("wk56.sol_capex"), get("wk56.sol_om"), cf["solar"]["cf"], life, r_),
                        gas=tr.lcoe(get("wk56.gas_capex"), get("wk56.gas_om"), get("wk56.gas_cf") / 100, life, r_, fuel=gas_fuel),
                        nuclear=tr.lcoe(vog_kw, get("wk56.nuc_om"), cf["nuclear"]["cf"], 40, r_, fuel=get("wk56.nuc_fuel")))
              for r_ in rates}
    f = _monthly(read("fred_transition"))
    R["capital"] = dict(lc=lc_rows, rates=rates, cf=cf, gas_fuel=gas_fuel, gs10={k: v for k, v in f["GS10"].items() if k >= 2015},
                        baa={k: v for k, v in f["BAA"].items() if k >= 2015},
                        gs_low=min(v for k, v in f["GS10"].items() if 2020 <= k < 2022),
                        gs_high=max(v for k, v in f["GS10"].items() if 2022 <= k < 2025), gs_last=f["GS10"][max(f["GS10"])],
                        ratio=lc_rows[0.12]["solar"]["total"] / lc_rows[0.04]["solar"]["total"],
                        gas_ratio=lc_rows[0.12]["gas"]["total"] / lc_rows[0.04]["gas"]["total"])

    # the solar chain
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_transition"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    def path(tk, item="revenue", start=2018):
        return {y: v[item] for y, v in sorted(sec[tk].items()) if y >= start and v.get(item) is not None}
    credits = get("fs56.credit1") + get("fs56.credit2")
    R["solar"] = dict(asp={2023: get("dq56.asp23"), 2024: get("dq56.asp24"), 2025: get("dq56.asp25")},
                      vol={2023: get("dq56.vol23"), 2024: get("dq56.vol24"), 2025: get("dq56.vol25")},
                      dq=path("DQ"), dq_pre=path("DQ", "pretax"),
                      jk={2023: get("jk56.rev23"), 2024: get("jk56.rev24"), 2025: get("jk56.rev25")},
                      jk_pre25=sec["JKS"][2025]["pretax"] if "JKS" in sec and 2025 in sec["JKS"] else None,
                      jk_ship=get("jk56.ship"), fs_sold=get("fs56.sold"), fs_rev=sec["FSLR"][2025]["revenue"],
                      fs_pre=sec["FSLR"][2025]["pretax"], fs_path=path("FSLR"), credits=credits,
                      cell=get("law56.cell"), module=get("law56.module"),
                      enph=path("ENPH"), sedg=path("SEDG"), nxt=path("NXT"), arry=path("ARRY"),
                      module_2025=price[yrs[-1]], fs_per_w=1e9 * sec["FSLR"][2025]["revenue"] / (get("fs56.sold") * 1e9),
                      credit_per_w=1e6 * credits / (get("fs56.produced") * 1e9))

    # wind, grid and power
    wcap = ow[("cumulative-installed-wind-energy-capacity-gigawatts", "wind__total_gw", "World")]
    R["wind"] = dict(wind={2023: get("gev56.wind23"), 2024: get("gev56.wind24"), 2025: get("gev56.wind25")},
                     windeb={2023: get("gev56.windeb23"), 2024: get("gev56.windeb24"), 2025: get("gev56.windeb25")},
                     offshore23=get("gev56.offshore23"), offshore25=get("gev56.offshore25"), grid23=get("gev56.grid23"),
                     grid25=get("gev56.grid25"), poweb=get("gev56.poweb25"), eleceb=get("gev56.eleceb25"),
                     gev=path("GEV", start=2021), wcap={y: v for y, v in wcap.items() if y >= 2000},
                     lcoe_on=lc["onshore_wind"], lcoe_off=lc["offshore_wind"])

    # capacity by country
    sc = {e: ow[("installed-solar-pv-capacity", "solar__total_gw", e)] for e in
          ("World", "China", "United States", "European Union (27)", "India", "Japan")}
    wc = {e: ow[("cumulative-installed-wind-energy-capacity-gigawatts", "wind__total_gw", e)] for e in
          ("World", "China", "United States", "European Union (27)", "India")}
    ly = max(sc["World"])
    R["capacity"] = dict(solar=sc, wind=wc, year=ly, china_share=100 * sc["China"][ly] / sc["World"][ly],
                         china_wind=100 * wc["China"][ly] / wc["World"][ly], s00=sc["World"].get(2000), s_last=sc["World"][ly],
                         w00=wc["World"].get(2000), w_last=wc["World"][ly], s15=sc["World"][2015])

    # batteries and cars
    share = ev[("ev_sales_share", "World")]
    R["batteries"] = dict(bat=bat, share={y: v for y, v in share.items() if y >= 2012}, share_last=share[max(share)],
                          share_cn=ev[("ev_sales_share", "China")][max(share)], share_us=ev[("ev_sales_share", "United States")][max(share)],
                          share_eu=ev[("ev_sales_share", "Europe")][max(share)], ev_year=max(share),
                          alb=path("ALB", start=2019), alb_es25=get("alb56.es25"), alb_es24=get("alb56.es24"), sqm=path("SQM", start=2019),
                          tsla=path("TSLA", start=2019), flnc=path("FLNC", start=2021), stock=ev[("ev_stock", "World")][max(share)],
                          pack_ev=60 * bat[2023] / 1000)

    # the system
    annual = [r for r in rows if r["table"] == "epa_03_01_a" and r["block"] == "Annual Totals" and isinstance(r["row"], float)]
    gen = {r["column"]: r["value"] / 1000 for r in annual if int(r["row"]) == 2025}
    capr = {r["row"]: r["value"] / 1000 for r in rows if r["table"] == "epa_04_03" and r["column"] == "Net Summer Capacity"}
    months = [r["value"] / 1000 for r in rows if r["table"] == "epa_03_01_a" and r["column"] == "Estimated Total Solar"
              and str(r["row"]) in ("January", "February", "March", "April", "May", "June", "July", "August", "September",
                                    "October", "November", "December")][-12:]
    R["system"] = dict(gen=gen, cap=capr, months=months, cf=cf, total=gen.get("Total Generation at Utility Scale Facilities"),
                       solar_total=gen.get("Estimated Total Solar"), solar_share=100 * gen.get("Estimated Total Solar") /
                       (gen.get("Total Generation at Utility Scale Facilities") + gen.get("Estimated Total Solar") - gen.get("Solar")))

    # the hard cases
    h_base = tr.hydrogen(get("wk56.h2_power"), get("wk56.h2_kwh"), get("wk56.h2_capex"), get("wk56.h2_util") / 100)
    h_cheap = tr.hydrogen(20.0, get("wk56.h2_kwh"), 1000.0, 0.3)
    h_ideal = tr.hydrogen(20.0, get("wk56.h2_kwh"), 1000.0, 0.8)
    R["hard"] = dict(h=h_base, h_cheap=h_cheap, h_ideal=h_ideal, grey=get("wk56.h2_grey"), kwh=get("wk56.h2_kwh"),
                     plug=path("PLUG", start=2019), plug_pre=path("PLUG", "pretax", 2019), be=path("BE", start=2019),
                     ceg=path("CEG", start=2022), ceg_pre=path("CEG", "pretax", 2022), smr_pre=path("SMR", "pretax", 2021),
                     oklo_pre=path("OKLO", "pretax", 2021), ccj=path("CCJ", start=2019), vog_kw=vog_kw, vog=get("so56.invest"),
                     nuc_cf=cf["nuclear"]["cf"], sol_cf=cf["solar"]["cf"],
                     per_avg_nuc=vog_kw / cf["nuclear"]["cf"], per_avg_sol=get("wk56.sol_capex") / cf["solar"]["cf"])

    # the landscape
    def m3(tk):
        ys = sorted(sec.get(tk, {}))[-3:]
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys
              if sec[tk][y].get("pretax") is not None and sec[tk][y].get("revenue")]
        return float(np.median(ms)) if len(ms) >= 2 else None
    comp = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(y for y, v in sec.get(tk, {}).items() if v.get("revenue"))
        if not ys:
            continue
        yy = ys[-1]
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=sec[tk][yy]["revenue"], currency=sec[tk][yy]["currency"],
                         margin=m3(tk)))
    # the leaders outside America, from their own reports, in US$ billion at 2025's average rates (H.10)
    eur, cny, krw, jpy, inr = (get(f"fx56.{c}") for c in ("eur", "cny", "krw", "jpy", "inr"))
    jk_pre = sec["JKS"][2025]["pretax"] if "JKS" in sec and 2025 in sec["JKS"] else None
    abroad = [dict(region="China", name="CATL", makes="battery cells", rev=get("catl56.rev25") / cny,
                   margin=100 * get("catl56.pre25") / get("catl56.rev25"), fy="2025"),
              dict(region="China", name="JinkoSolar", makes="solar modules", rev=get("jk56.rev25") / cny,
                   margin=100 * jk_pre / get("jk56.rev25") if jk_pre is not None else None, fy="2025"),
              dict(region="Europe", name="Siemens Energy", makes="grid, gas and wind (Siemens Gamesa)", rev=get("enr56.rev25") * eur / 1000,
                   margin=100 * get("enr56.pre25") / get("enr56.rev25"), fy="year to Sep 2025"),
              dict(region="Europe", name="Vestas", makes="wind turbines", rev=get("vws56.rev25") * eur / 1000,
                   margin=100 * get("vws56.pre25") / get("vws56.rev25"), fy="2025"),
              dict(region="Korea", name="LG Energy Solution", makes="battery cells", rev=get("lges56.rev25") / krw,
                   margin=100 * get("lges56.pre25") / get("lges56.rev25"), fy="2025"),
              dict(region="Japan", name="Panasonic Energy", makes="battery cells (a segment)", rev=get("pana56.rev") / jpy,
                   margin=100 * get("pana56.op") / get("pana56.rev"), fy="year to Mar 2026"),
              dict(region="India", name="ReNew", makes="wind and solar farms, modules", rev=get("rnw56.rev") / inr / 1000,
                   margin=100 * get("rnw56.pre") / get("rnw56.rev"), fy="year to Mar 2026")]
    R["landscape"] = dict(companies=comp, term=int(get("law56.term")), ira=int(get("law56.ira")), nee_capex=path("NEE", "capex", 2019),
                          nee=path("NEE", start=2019), abroad=abroad,
                          lges_op=get("lges56.op25") / krw, lges_ampc=get("lges56.ampc25") / krw,
                          rnw_fin_share=100 * get("rnw56.fin") / get("rnw56.rev"), rnw_gw=get("rnw56.gw"),
                          sgre_rev=get("enr56.sgre_rev") * eur / 1000, sgre_pro=get("enr56.sgre_pro") * eur / 1000,
                          grid_rev=get("enr56.grid_rev") * eur / 1000, grid_pro=get("enr56.grid_pro") * eur / 1000)

    # Called it?
    aeo: dict = collections.defaultdict(dict)
    for r in read("eia_aeo_solar"):
        if r["tech"] == "solar" and r["measure"] == "generation_bkwh":
            aeo[int(r["edition"])][int(r["year"])] = r["value"]
    actual = {int(r["row"]): r["value"] / 1000 for r in annual if r["column"] == "Estimated Total Solar"}
    grow = {y: 100 * (actual[y] / actual[y - 1] - 1) for y in actual if y - 1 in actual}
    R["called"] = dict(aeo={k: v for k, v in sorted(aeo.items())}, actual=actual, a25=actual[2025],
                       f25={k: v.get(2025) for k, v in sorted(aeo.items())}, grow=grow, threshold=get("wk56.call"),
                       need=100 * (get("wk56.call") / actual[2025] - 1), prob=0.6,
                       ratio10=actual[2025] / aeo[2010][2025], ratio20=actual[2025] / aeo[2020][2025])
    return R


def main():
    R = results()
    H = R["hook"]
    print("hook", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in H.items() if k not in ("years", "price", "cum")})
    U = R["run"]
    print("run", [(t["name"], round(t["parity"], 1), round(t["buydown"], 1)) for t in U["techs"]], round(U["total"], 1), U["no_learning"])
    for k, v in U["plans"].items():
        print("  plan", k, [(o["name"], o["parity"], round(o["cost"], 0), round(100 * o["share"])) for o in v])
    C = R["curves"]
    print("curves", {k: (round(v[2010]), round(v[max(v)])) for k, v in C["lcoe"].items()}, round(C["bat_lr"], 1), round(C["bat_r2"], 2),
          round(C["bat_fall"]), round(C["vog_kw"]))
    K = R["capital"]
    print("capital", {r: {k: round(v["total"], 1) for k, v in d.items()} for r, d in K["lc"].items()}, K["gs_low"], K["gs_high"], K["gs_last"],
          round(K["ratio"], 2), round(K["gas_ratio"], 2), {k: round(v["cf"], 3) for k, v in K["cf"].items()})
    S = R["solar"]
    print("solar", {k: v for k, v in S.items() if k not in ("fs_path", "enph", "sedg", "nxt", "arry", "dq", "dq_pre")})
    print("  ", {k: {y: round(x, 2) for y, x in S[k].items()} for k in ("enph", "sedg", "nxt", "dq")})
    W = R["wind"]
    print("wind", {k: v for k, v in W.items() if k not in ("wcap", "lcoe_on", "lcoe_off", "gev")})
    Cp = R["capacity"]
    print("capacity", Cp["year"], round(Cp["china_share"]), round(Cp["china_wind"]), Cp["s00"], Cp["s_last"], Cp["w00"], Cp["w_last"], Cp["s15"])
    B = R["batteries"]
    print("batteries", B["share_last"], B["share_cn"], B["share_us"], B["share_eu"], B["ev_year"], B["alb"], B["tsla"], B["stock"])
    Sy = R["system"]
    print("system", {k: round(v) for k, v in Sy["gen"].items()}, {k: round(v) for k, v in Sy["cap"].items()}, [round(m, 1) for m in Sy["months"]],
          round(Sy["solar_share"], 1))
    Hd = R["hard"]
    print("hard", {k: v for k, v in Hd.items() if k in ("h", "h_cheap", "h_ideal", "grey", "per_avg_nuc", "per_avg_sol", "plug_pre", "ceg_pre")})
    print("landscape", [(c["name"], c["fy"], round(c["revenue"], 2), c["margin"] and round(c["margin"], 1)) for c in R["landscape"]["companies"]])
    Cl = R["called"]
    print("called", {k: round(v, 1) for k, v in Cl["f25"].items()}, round(Cl["a25"], 1), {k: round(v, 1) for k, v in Cl["grow"].items()},
          round(Cl["need"], 1), round(Cl["ratio10"], 1), round(Cl["ratio20"], 2))


if __name__ == "__main__":
    main()

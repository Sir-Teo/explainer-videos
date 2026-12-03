"""Every number in Part 57 of *Industry, Built* ("Chokepoints"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry57.compute        # prints the film's numbers

Items:
    run         the Works' web: each chokepoint stopped for 90 days (and 30), the damage by final good; leaner and fuller stocks
    web         the web itself: nodes, tiers and links for the drawing
    table       the chokepoint table: rare earths, gallium, graphite, cobalt, EUV tools, solar manufacturing, drug ingredients
    shortage    the chip shortage: American vehicle assemblies, auto inventories, chip output, 2019-2026; Europe's car output
    shocks      the Ever Given's week in the Suez Canal; the Red Sea since 2023; Europe's gas price in 2022
    imports     the intermission: America's imports from China, Mexico and Vietnam since 2017
    weapons     export controls on chips, gallium, germanium and rare earths
    firms       private against social resilience in the Works; a bigger stock or a second source
    states      Intel's Ohio, TSMC's Arizona; manufacturing construction spending; Japan's, Germany's, China's and India's chip money
    called      Intel's 2022 forecast for Ohio against its 2025 report; this series' call on the Suez Canal
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import world

SHARE_KEYS = {"PA12 plant": "wk57.pa12", "car-chip plant": "wk57.carchip", "leading-edge fabs": "wk57.fabs",
              "rare-earth separation": "wk57.ree", "polysilicon plants": "wk57.poly", "neon supplier": "wk57.neon",
              "EUV toolmaker": "wk57.euv", "shipping lane": "wk57.lane"}


def at(s: dict, k: float):
    return next(v for kk, v in s.items() if abs(kk - k) < 1e-6)


def _month_label(k: float) -> str:
    """2026.75 -> 'October 2026'."""
    import calendar
    return f"{calendar.month_name[round((k - int(k)) * 12) + 1]} {int(k)}"


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def web(**over):
    shares = {k: get(v) / 100 for k, v in SHARE_KEYS.items()}
    shares.update(over)
    w = world.example_web(**shares)
    vals = {"cars": get("wk57.cars"), "phones": get("wk57.phones"), "solar modules": get("wk57.solar")}
    from dataclasses import replace
    return {k: (replace(n, value=vals[k]) if k in vals else n) for k, n in w.items()}


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    W = web()
    days = int(get("wk57.outage"))
    r90 = world.rank(W, days, horizon=365)
    r30 = world.rank(W, 30, horizon=365)
    pa = world.simulate(W, {"PA12 plant": days}, horizon=240)
    lean = world.with_slot(W, "nylon fuel lines", "PA12 plant", stock=5.0)
    full = world.with_slot(W, "nylon fuel lines", "PA12 plant", stock=40.0)
    dual = world.with_slot(W, "nylon fuel lines", "PA12 plant", share=0.2)
    R["run"] = dict(days=days, r90=r90, r30=r30, top=r90[0], pa_cars=pa["output"]["cars"], pa_lines=pa["output"]["nylon fuel lines"],
                    pa_loss=pa["total"], lean=world.simulate(lean, {"PA12 plant": days}, 365)["total"],
                    full=world.simulate(full, {"PA12 plant": days}, 365)["total"],
                    dual=world.simulate(dual, {"PA12 plant": days}, 365)["total"],
                    year_cars=365 * get("wk57.cars"),
                    by_days={d: world.rank(W, d, horizon=365) for d in (30, 60, 90, 180)})

    # the web for the drawing
    R["web"] = dict(nodes=[(n.name, n.tier, n.final) for n in W.values()],
                    edges=[(s.supplier, n.name, s.share) for n in W.values() for s in n.inputs])

    # the chokepoint table
    R["table"] = dict(ree=100 * get("usgs.ree.china") / get("usgs.ree.world"), ga=get("usgs57.ga.china"), gr=get("usgs57.gr.china"),
                      co=get("usgs.co.congo"), pv=100 * get("iea.pv_china"), api_us=get("fda57.us"), api_cn=get("fda57.china"),
                      ree_imp=get("usgs.ree.import.china"))

    f = _monthly(read("fred_choke"))
    asm = f["MVAAUTLTTS"]
    inv = f["AISRSA"]
    chips = f["IPG3344S"]
    R["shortage"] = dict(asm={k: v for k, v in asm.items() if k >= 2018}, inv={k: v for k, v in inv.items() if k >= 2018},
                         asm19=float(np.mean([v for k, v in asm.items() if 2019 <= k < 2020])),
                         asm21=float(np.mean([v for k, v in asm.items() if 2021 <= k < 2022])),
                         asm_low=min((v, k) for k, v in asm.items() if 2021 <= k < 2022),
                         inv19=float(np.mean([v for k, v in inv.items() if 2019 <= k < 2020])),
                         inv_low=min((v, k) for k, v in inv.items() if 2021 <= k < 2023),
                         inv_last=inv[max(inv)], chips={k: v for k, v in chips.items() if k >= 2018})

    used = {int(r["month"][:4]) + (int(r["month"][5:7]) - 1) / 12: r["value"] for r in read("fred_auto")
            if r["series"] == "CUUR0000SETA02"}
    R["shortage"]["used"] = {k: v for k, v in used.items() if k >= 2018}
    R["shortage"]["used_jan21"] = used[2021.0]
    R["shortage"]["used_peak"] = max((v, k) for k, v in used.items() if 2021 <= k < 2023)
    R["shortage"]["inv_last_label"] = _month_label(max(inv))
    asm20 = float(np.mean([v for k, v in asm.items() if 2020 <= k < 2021]))
    # the same shortage in Europe: Eurostat's volume index of motor vehicle production (2021 = 100)
    R["shortage"]["fall"] = {"United States": 100 * (1 - R["shortage"]["asm21"] / R["shortage"]["asm19"]),
                             "European Union": 100 * (1 - get("es57.eu.2021") / get("es57.eu.2019")),
                             "Germany": 100 * (1 - get("es57.de.2021") / get("es57.de.2019"))}
    R["shortage"]["eu_sliding"] = get("es57.eu.2019") < get("es57.eu.2017")   # already falling before the pandemic
    R["shortage"]["worse_than_2020"] = {"United States": R["shortage"]["asm21"] < asm20,
                                        "European Union": get("es57.eu.2021") < get("es57.eu.2020"),
                                        "Germany": get("es57.de.2021") < get("es57.de.2020")}

    # shocks
    pw: dict = collections.defaultdict(dict)
    for r in read("imf_portwatch"):
        pw[(r["chokepoint"], r["measure"])][str(r["period"])] = r["value"]
    daily = {k: v for k, v in pw[("Suez Canal", "n_total")].items()}
    # whole months only: the extract's last month is partial (its "days" count is below 28)
    monthly = {c: {int(p[:4]) + (int(p[5:7]) - 1) / 12: v for p, v in pw[(c, "n_total_mean")].items()
                   if pw[(c, "days")].get(p, 0) >= 28}
               for c in ("Suez Canal", "Bab el-Mandeb Strait", "Cape of Good Hope", "Panama Canal", "Malacca Strait",
                         "Strait of Hormuz")}

    def yavg(c, y):
        return float(np.mean([v for k, v in monthly[c].items() if y <= k < y + 1]))
    gas = f["PNGASEUUSDM"]
    R["shocks"] = dict(daily=daily, monthly=monthly, suez23=yavg("Suez Canal", 2023), suez25=yavg("Suez Canal", 2025),
                       cape23=yavg("Cape of Good Hope", 2023), cape25=yavg("Cape of Good Hope", 2025),
                       bab23=yavg("Bab el-Mandeb Strait", 2023), bab25=yavg("Bab el-Mandeb Strait", 2025),
                       suez_last=monthly["Suez Canal"][max(monthly["Suez Canal"])], last=max(monthly["Suez Canal"]),
                       last_label=_month_label(max(monthly["Suez Canal"])),
                       eg=get("e2.evergiven"), gas={k: v for k, v in gas.items() if k >= 2019},
                       gas19=float(np.mean([v for k, v in gas.items() if 2019 <= k < 2020])),
                       gas_peak=max((v, k) for k, v in gas.items() if 2022 <= k < 2023), gas_last=gas[max(gas)],
                       pan22=yavg("Panama Canal", 2022), pan_low=min((v, k) for k, v in monthly["Panama Canal"].items() if 2023 <= k < 2025),
                       pan24=monthly["Panama Canal"][2024 + 11 / 12],
                       chem_de={y: get(f"es57.chem.de.{y}") for y in (2021, 2022, 2023, 2025)},
                       lanes={c: yavg(c, 2025) for c in ("Malacca Strait", "Strait of Hormuz", "Cape of Good Hope", "Suez Canal",
                                                         "Bab el-Mandeb Strait", "Panama Canal")})

    # imports by country
    tot = {int(k): 0.0 for k in ()}
    ann: dict = collections.defaultdict(lambda: collections.defaultdict(float))
    cnt: dict = collections.defaultdict(lambda: collections.defaultdict(int))
    for s in ("IMPCH", "IMPMX", "IMP5520", "BOPGIMP"):
        for k, v in f[s].items():
            y = int(k + 1e-9)
            ann[s][y] += v
            cnt[s][y] += 1
    full_years = [y for y in sorted(ann["IMPCH"]) if cnt["IMPCH"][y] == 12 and cnt["BOPGIMP"][y] == 12 and y >= 2015]
    share = {s: {y: 100 * ann[s][y] / ann["BOPGIMP"][y] for y in full_years} for s in ("IMPCH", "IMPMX", "IMP5520")}
    _ = tot
    R["imports"] = dict(share=share, years=full_years, cn17=share["IMPCH"][2017], cn_last=share["IMPCH"][full_years[-1]],
                        mx17=share["IMPMX"][2017], mx_last=share["IMPMX"][full_years[-1]], vn17=share["IMP5520"][2017],
                        vn_last=share["IMP5520"][full_years[-1]], last=full_years[-1],
                        cn_bn={y: ann["IMPCH"][y] / 1000 for y in full_years},
                        bn={c: {y: ann[s][y] / 1000 for y in full_years} for c, s in (("China", "IMPCH"), ("Mexico", "IMPMX"),
                                                                                       ("Vietnam", "IMP5520"))})

    # weapons
    R["weapons"] = dict(ga=get("usgs57.ga.china"), ga_year=int(get("usgs57.ga.controls")), ge_year=int(get("usgs57.ge.controls")),
                        bis22=int(get("bis.2022")), bis23=int(get("bis.2023")), ree_imp=get("usgs.ree.import.china"))

    # firms: private against social
    res = world.resilience(get("wk57.p_out") / 100, days, get("wk57.own"), get("wk57.cars") * 0.4, get("wk57.cost2"))
    R["firms"] = dict(res=res, p=get("wk57.p_out"), own=get("wk57.own"), cost=get("wk57.cost2"), down=get("wk57.cars") * 0.4,
                      p_firm=100 * get("wk57.cost2") / (days * get("wk57.own")),
                      p_all=100 * get("wk57.cost2") / (days * (get("wk57.own") + get("wk57.cars") * 0.4)),
                      lean=R["run"]["lean"], base=R["run"]["r90"][0]["loss"] if R["run"]["r90"][0]["node"] == "PA12 plant" else R["run"]["pa_loss"],
                      full=R["run"]["full"], dual=R["run"]["dual"])

    # states
    mc = f["TLMFGCONS"]
    chips_y = {y: float(np.mean([v for k, v in chips.items() if y <= k < y + 1])) for y in (2019, 2022, 2025)}
    R["states"] = dict(ohio=get("intc57.ohio"), ohio_max=get("intc57.ohio.max"), az=get("tsm57.az.cost"), az_now=get("tsm.us_invest"),
                       grant=get("tsm.chips_grant"), mc={k: v / 1000 for k, v in mc.items() if k >= 2015},
                       mc19=float(np.mean([v for k, v in mc.items() if 2019 <= k < 2020])) / 1000,
                       mc_peak=max((v, k) for k, v in mc.items()), mc_last=mc[max(mc)] / 1000,
                       chips_y=chips_y, chips_last=(chips[max(chips)], _month_label(max(chips))))
    # other states' chip money, in their own currencies and in dollars at 2025's average rates (Part 56's H.10 rows)
    R["states"]["abroad"] = dict(jp=get("jp.nedo.budget"), jp_usd=get("jp.nedo.budget") / get("fx56.jpy"),
                                 de=get("tsm.esmc_aid"), de_usd=get("tsm.esmc_aid") * get("fx56.eur"),
                                 cn=get("cn.bigfund3"), cn_usd=get("cn.bigfund3") / get("fx56.cny"),
                                 inr=get("in.ism"), in_usd=get("in.ism") / 100 / get("fx56.inr"))

    # Called it?
    R["called"] = dict(promised=int(get("intc57.ohio.prod")), slowed=int(get("intc57.ohio.slow")), az_year=int(get("tsm57.az.prod")),
                       threshold=get("wk57.call"), prob=0.7, suez23=R["shocks"]["suez23"], suez_last=R["shocks"]["suez_last"],
                       suez25=R["shocks"]["suez25"], last=R["shocks"]["last"],
                       last_label=R["shocks"]["last_label"])
    return R


def main():
    R = results()
    U = R["run"]
    print("run 90", [(r["node"], round(r["loss"], 1)) for r in U["r90"]])
    print("run 30", [(r["node"], round(r["loss"], 1)) for r in U["r30"]])
    print("  pa12", round(U["pa_loss"], 1), "lean", round(U["lean"], 1), "full", round(U["full"], 1), "dual", round(U["dual"], 1))
    print("  by days", {d: [(r["node"], round(r["loss"])) for r in v[:3]] for d, v in U["by_days"].items()})
    print("table", R["table"])
    S = R["shortage"]
    print("shortage", round(S["asm19"], 2), round(S["asm21"], 2), S["asm_low"], round(S["inv19"], 2), S["inv_low"], S["inv_last"])
    Sh = R["shocks"]
    print("shocks", {k: v for k, v in Sh.items() if k not in ("daily", "monthly", "gas")})
    print("  daily", Sh["daily"])
    I = R["imports"]
    print("imports", I["last"], {k: (round(I[k], 1)) for k in ("cn17", "cn_last", "mx17", "mx_last", "vn17", "vn_last")}, {y: round(v) for y, v in I["cn_bn"].items()})
    print("weapons", R["weapons"])
    print("firms", R["firms"])
    print("lanes", {k: round(v, 1) for k, v in Sh["lanes"].items()}, Sh["pan22"], Sh["pan_low"], Sh["pan24"])
    print("imports bn", {c: {y: round(v) for y, v in d.items() if y in (2017, 2025)} for c, d in I["bn"].items()})
    St = R["states"]
    print("states", {k: v for k, v in St.items() if k != "mc"})
    print("shortage abroad", R["shortage"]["fall"], R["shortage"]["worse_than_2020"], R["shortage"]["inv_last_label"])
    print("called", R["called"])


if __name__ == "__main__":
    main()

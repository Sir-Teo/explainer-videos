"""Every number in Part 61 of *Industry, Built* ("One Industry, Five Countries"), from the Register, the Filing Room
and the Works.

    python -m videos.industry.industry61.compute        # prints the film's numbers

Items:
    steel      crude steel by country, 1992-2025 (worldsteel), and China's share of the world
    run        Run it: one steel industry under five rule books (the Works' regimes)
    finance    how the five finance and organize industry: bank credit, manufacturing, industry jobs, exports (WDI)
    america    America's steel, electric furnaces, its steel tariffs, and Nippon Steel's purchase of U. S. Steel
    germany    Germany's steel and its boards; thyssenkrupp Steel's 2025 restructuring agreement
    asia       Japan's and Korea's steel; POSCO; the HCI drive
    china      China's steel and its demand; the State Council's 2016 order to cut capacity
    india      India's steel and demand, worldsteel's forecast, and the National Steel Policy 2017
    converge   GDP per person against America's, 1990 and 2025
    table      the intermission's table
    called     Nippon Steel's closing date and worldsteel's India forecast against what happened; this series' call
"""

from __future__ import annotations

import collections
import functools

from explainer.industry.data.fetch import read
from explainer.industry.data.tables import table
from explainer.industry.register import get, span
from explainer.industry.works import regimes as G

COUNTRIES = {"us": "America", "germany": "Germany", "japan": "Japan", "korea": "South Korea", "china": "China",
             "india": "India"}
ISO = {"us": "USA", "germany": "DEU", "japan": "JPN", "korea": "KOR", "china": "CHN", "india": "IND"}


def rulebooks() -> list:
    """The film's five rule books, from the Register's assumptions."""
    return [G.Rules("America", rate=get("wk61.rate_us") / 100, fire=get("wk61.fire_us") / 100, entry="free", exit=True),
            G.Rules("Germany", rate=get("wk61.rate_de") / 100, fire=get("wk61.fire_de") / 100, entry="free", exit=True),
            G.Rules("Japan and Korea", rate=get("wk61.rate_jk") / 100, fire=get("wk61.fire_jk") / 100, entry="coordinated",
                    subsidy=get("wk61.sub_jk") / 100, exit=False),
            G.Rules("China", rate=get("wk61.rate_cn") / 100, fire=get("wk61.fire_cn") / 100, entry="subsidized",
                    subsidy=get("wk61.sub_cn") / 100, exit=False, state_push=get("wk61.push_cn") / 100),
            G.Rules("India (licences)", rate=get("wk61.rate_in") / 100, fire=get("wk61.fire_in") / 100, entry="licensed",
                    exit=False)]


def steel() -> dict:
    s = {"us": table("worldsteel.us_long"), "germany": table("worldsteel.germany"), "japan": table("worldsteel.japan"),
         "korea": table("worldsteel.korea"), "china": table("worldsteel.china"), "india": table("worldsteel.india")}
    return {k: {int(y): float(v) for y, v in d.items()} for k, d in s.items()}


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    S = steel()
    world = {int(y): float(v) for y, v in table("worldsteel.world_annual").items()}
    R["steel"] = dict(series=S, world=world, china_share={y: 100 * S["china"][y] / world[y] for y in S["china"] if y in world},
                      last=max(S["china"]))
    R["hook"] = dict(china92=S["china"][1992], china25=S["china"][2025], china_peak=max(S["china"].values()),
                     china_peak_year=max(S["china"], key=S["china"].get), share25=100 * S["china"][2025] / world[2025],
                     world25=world[2025], india25=S["india"][2025], india92=S["india"][1992], us25=S["us"][2025],
                     japan25=S["japan"][2025], korea25=S["korea"][2025], germany25=S["germany"][2025])

    # Run it
    books = rulebooks()
    res = G.compare(books=books)
    m = G.Market()
    demand = [G.demand(m, t) / m.c for t in range(m.years)]
    cn = res["China"]["capacity"]
    after = range(m.boom_years, m.years)
    R["run"] = dict(books=books, res=res, market=m, demand=demand, usd=get("wk61.usd"),
                    cn_over_years=sum(1 for t in after if cn[t] > demand[t]),
                    cn_over_peak=max(100 * (cn[t] / demand[t] - 1) for t in after),
                    in_ratio=res["India (licences)"]["cap_end"] / demand[-1])

    # finance and organization (WDI)
    wdi = collections.defaultdict(dict)
    for r in read("wb_regimes"):
        wdi[(r["indicator"], r["iso3"])][int(r["year"])] = float(r["value"])

    def latest(ind, iso, upto=2025):
        d = wdi[(ind, iso)]
        ys = [y for y in d if y <= upto]
        return (max(ys), d[max(ys)]) if ys else (None, None)

    def at(ind, iso, y):
        return wdi[(ind, iso)].get(y)
    fin = {}
    for k, iso in ISO.items():
        fin[k] = dict(credit=latest("FS.AST.PRVT.GD.ZS", iso), credit00=at("FS.AST.PRVT.GD.ZS", iso, 2000) or
                      at("FS.AST.PRVT.GD.ZS", iso, 2001),
                      manuf=latest("NV.IND.MANF.ZS", iso), jobs=latest("SL.IND.EMPL.ZS", iso),
                      jobs91=at("SL.IND.EMPL.ZS", iso, 1991), exports=latest("NE.EXP.GNFS.ZS", iso),
                      gdp90=at("NY.GDP.PCAP.PP.KD", iso, 1990), gdp25=latest("NY.GDP.PCAP.PP.KD", iso)[1])
    R["finance"] = fin
    R["converge"] = {k: dict(r90=100 * fin[k]["gdp90"] / fin["us"]["gdp90"], r25=100 * fin[k]["gdp25"] / fin["us"]["gdp25"])
                     for k in ISO}

    # the countries
    eaf = {int(y): float(v) for y, v in table("worldsteel.eaf_share").items()}
    R["america"] = dict(eaf=eaf, steel=S["us"], price=get("x61.price"), ev=get("x61.ev"), expected=int(get("x61.expected")),
                        closed=int(get("x61.closed")), tariff18=get("us61.s232_18"), tariff25=get("us61.s232_25"))
    R["germany"] = dict(tk_jobs=get("tk61.jobs"), tk_ship=span("tk61.ship"))
    R["policy_cn"] = dict(cut=span("cn61.cut"))
    R["policy_in"] = dict(cap92=get("in61.cap92"), cap16=get("in61.cap16"), target=get("in61.target"),
                          percap=get("in61.percap"))
    R["asia"] = dict(japan=S["japan"], korea=S["korea"], posco=get("pkx61.crude25"), posco_cap=get("pkx61.cap25"),
                     founded=int(get("pkx61.founded")))
    asu = {int(y): float(v) for y, v in table("worldsteel.china_asu").items()}
    R["china"] = dict(steel=S["china"], asu=asu, share=R["steel"]["china_share"])
    india_asu = {2023: get("ws61.asu_india23"), 2024: get("ws61.asu_india24"), 2025: get("ws61.asu_india")}
    R["india"] = dict(steel=S["india"], asu=india_asu, sro=get("ws61.sro_india"),
                      growth24=100 * (india_asu[2024] / india_asu[2023] - 1), growth25=100 * (india_asu[2025] / india_asu[2024] - 1))

    # the intermission's table
    yrs = (1992, 2000, 2010, 2019, 2025)
    R["table"] = dict(years=yrs, rows={k: [S[k][y] for y in yrs] for k in COUNTRIES}, world=[world.get(y) for y in yrs])

    # Called it?
    g = S["india"]
    R["called"] = dict(expected=int(get("x61.expected")), closed=int(get("x61.closed")), sro=get("ws61.sro_india"),
                       growth24=R["india"]["growth24"], growth25=R["india"]["growth25"], prob=get("wk61.call") / 100,
                       threshold=185, india25=g[2025], india24=g[2024], india23=g[2023],
                       need=100 * ((185 / g[2025]) ** 0.5 - 1))
    return R


def main():
    R = results()
    print("hook", {k: round(v, 1) for k, v in R["hook"].items()})
    for k, v in R["run"]["res"].items():
        print("run", f"{k:18s}", {kk: round(v[kk], 2) for kk in ("overcapacity", "util_after", "price_boom", "price_after",
                                                                   "slump_job_cut", "pv", "own_share_end", "cap_end")})
    for k, v in R["finance"].items():
        print("finance", k, v)
    print("converge", {k: (round(v["r90"]), round(v["r25"])) for k, v in R["converge"].items()})
    print("america", {k: v for k, v in R["america"].items() if k != "steel"})
    print("china asu", R["china"]["asu"], "share25", round(R["china"]["share"][2025], 1))
    print("india", R["india"]["asu"], round(R["india"]["growth24"], 1), round(R["india"]["growth25"], 1))
    print("table", R["table"])
    print("called", R["called"])


if __name__ == "__main__":
    main()

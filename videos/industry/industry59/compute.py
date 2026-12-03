"""Every number in Part 59 of *Industry, Built* ("Birth"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry59.compute        # prints the film's numbers

Items:
    hook        orbital launch in 2025: organizations attempting, SpaceX's share of attempts and of payload mass
    run         Run it: twenty entrants in the Works' new industry, and the five still producing fifty years on
    cycle       the Works' industry: producers, entry, exit and price by year; survival by entry year (many runs)
    young       American firms: survival of each year's new firms to age five; death rates by age (Census BDS); EU27
                survival to ages one to three (Eurostat)
    adoption    launch cost per kilogram by vehicle; orbital payload mass by year
    money       the newborns' accounts: revenue against operating losses and equity raised
    space       launches by year, SpaceX's shares, the organizations attempting orbit, and the new launch companies
    autonomy    robotaxi fleets and revenue; the Works' robotaxi mile against a driven one
    others      a new category of medicine (Lilly), quantum computers, air taxis: revenue against losses
    called      Rocket Lab's and Joby's own dates against what happened; this series' call on SpaceX's share
"""

from __future__ import annotations

import collections
import functools
from dataclasses import replace

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import lifecycle as L

# new companies that have attempted orbit since 2006, by GCAT organization code (divisions of incumbents left out)
NEW_LAUNCHERS = {"SPX": "SpaceX", "RLABN": "Rocket Lab", "LANDSP": "LandSpace", "LYK": "OneSpace", "XJRY": "iSpace",
                 "ASTRV": "Astra", "VORB": "Virgin Orbit", "XIDO": "Galactic Energy", "FFLY": "Firefly", "ZKYT": "CAS Space",
                 "ABLSS": "ABL Space Systems", "RELSP": "Relativity Space", "TIANB": "Space Pioneer", "DFK": "Orienspace",
                 "SPONE": "Space One", "BLOR": "Blue Origin", "GILM": "Gilmour Space", "INNOSP": "Innospace",
                 "ISAR": "Isar Aerospace", "SKYRT": "Skyroot"}
COUNTRY = {"US": "US", "NZ": "US/NZ", "CN": "China", "J": "Japan", "AU": "Australia", "KR": "Korea", "D": "Germany", "IN": "India"}

RUN_ENTRANTS = None


def run_entrants():
    """Run it's twenty entrants: (name, entry year, starting cost, starting output), drawn once (seed 7) and fixed."""
    rng = np.random.default_rng(7)
    names = [chr(65 + i) for i in range(20)]
    years = [0, 0, 1, 1, 2, 2, 3, 3, 4, 5, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
    costs = np.round(np.exp(0.18 * rng.standard_normal(20)), 2)
    outs = np.round(rng.uniform(0.3, 0.6, 20), 2)
    return [(n, y, float(c), float(q)) for n, y, c, q in zip(names, years, costs, outs)]


def market():
    return replace(L.Market(), pool=int(get("wk59.pool")), learn=get("wk59.learn") / 100, min_share=get("wk59.min_share") / 100,
                   floor=get("wk59.floor") / 100)


def robotaxi():
    return L.per_mile(get("wk59.vehicle"), get("wk59.life"), get("wk59.remote"), get("wk59.ratio"), get("wk59.mph"),
                      get("wk59.insure"), get("wk59.energy"), get("wk59.upkeep"), get("wk59.depot"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    m = market()

    # launch (GCAT)
    g = read("gcat_launch")
    by = collections.defaultdict(lambda: collections.Counter())
    orgs = collections.defaultdict(set)
    first, last, succ, first_ok = {}, {}, collections.Counter(), {}
    for r in g:
        y, a = int(r["year"]), r["agency"]
        by[y]["att"] += int(r["attempts"])
        by[y]["ok"] += int(r["successes"])
        by[y]["pay"] += float(r["payload_t"])
        if a == "SPX":
            by[y]["spx"] += int(r["attempts"])
            by[y]["spx_pay"] += float(r["payload_t"])
            by[y]["starlink"] += int(r["starlink_attempts"])
            by[y]["starlink_pay"] += float(r["starlink_payload_t"])
        orgs[y].add(a)
        first[a] = min(first.get(a, 9999), y)
        last[a] = max(last.get(a, 0), y)
        succ[a] += int(r["successes"])
        if int(r["successes"]) > 0:
            first_ok[a] = min(first_ok.get(a, 9999), y)
    yrs = sorted(by)
    space = dict(att={y: by[y]["att"] for y in yrs}, pay={y: by[y]["pay"] for y in yrs},
                 spx={y: by[y]["spx"] for y in yrs}, spx_pay={y: by[y]["spx_pay"] for y in yrs},
                 orgs={y: len(orgs[y]) for y in yrs}, last=max(yrs),
                 starlink={y: by[y]["starlink"] for y in yrs}, starlink_pay={y: by[y]["starlink_pay"] for y in yrs})
    space["spx_share"] = {y: 100 * by[y]["spx"] / by[y]["att"] for y in yrs if by[y]["att"]}
    space["spx_pay_share"] = {y: 100 * by[y]["spx_pay"] / by[y]["pay"] for y in yrs if by[y]["pay"]}
    states = {r["agency"]: r["state"] for r in g}
    cn = collections.Counter()
    for r in g:
        if r["state"] == "CN":
            cn[int(r["year"])] += int(r["attempts"])
    space["china"] = {y: cn[y] for y in yrs}
    newco = []
    for code, name in NEW_LAUNCHERS.items():
        if code in first:
            newco.append(dict(code=code, name=name, first=first[code], last=last[code], successes=succ[code],
                              first_ok=first_ok.get(code),
                              country=COUNTRY.get(states.get(code, ""), states.get(code, ""))))
    space["new"] = sorted(newco, key=lambda d: d["first"])
    space["new_by_year"] = collections.Counter(d["first"] for d in newco)
    space["stopped"] = [d for d in newco if d["last"] <= space["last"] - 2]
    R["space"] = space
    R["hook"] = dict(year=2025, orgs=space["orgs"][2025], att=space["att"][2025], spx=space["spx"][2025],
                     spx_share=space["spx_share"][2025], spx_pay=space["spx_pay_share"][2025], att15=space["att"][2015],
                     spx15=space["spx"][2015])

    # Run it
    ent = run_entrants()
    fate = L.cohort(ent, m, years=50)
    paths = {f["name"]: f["path"] for f in fate}

    def moved(name, year):
        alt = [(n, (year if n == name else y), c, q) for n, y, c, q in ent]
        return next(f for f in L.cohort(alt, m, years=50) if f["name"] == name)
    what_if = {"S_early": moved("S", 2), "F_late": moved("F", 12)}
    R["run"] = dict(entrants=[dict(name=n, year=y, cost=c, out=q) for n, y, c, q in ent], fate=fate, paths=paths,
                    survivors=[f["name"] for f in fate if f["alive"]], years=50, what_if=what_if,
                    at30=[f["name"] for f in L.cohort(ent, m, years=30) if f["alive"]])

    # the Works' industry
    ind = L.industry(m, seed=59)
    tot, alive = collections.Counter(), collections.Counter()
    for s in range(40):
        r = L.industry(m, seed=s)
        for k, v in r["cohorts"].items():
            if k < 30:
                b = k // 5
                tot[b] += v[0]
                alive[b] += v[1]
    flat = L.industry(replace(m, learn=0.0), seed=59)
    R["flat"] = dict(peak=flat["peak"], survivors=flat["survivors"], top4=100 * flat["top4"], price=flat["price"][-1])
    R["cycle"] = dict(firms=ind["firms"], entry=ind["entry"], exit=ind["exit"], price=ind["price"], top4_path=ind["top4_path"],
                      peak=ind["peak"],
                      peak_year=ind["peak_year"], survivors=ind["survivors"], entrants=ind["entrants"], top4=100 * ind["top4"],
                      survival={b: 100 * alive[b] / tot[b] for b in sorted(tot)},
                      last_entry=max(t for t, e in enumerate(ind["entry"]) if e > 0))

    # young American firms (BDS)
    bds = collections.defaultdict(dict)
    deaths = collections.defaultdict(dict)
    for r in read("bds_age"):
        try:
            bds[int(r["year"])][r["fage"]] = int(r["firms"])
            deaths[int(r["year"])][r["fage"]] = int(r["firmdeath_firms"])
        except (ValueError, TypeError):
            continue
    age = {0: "a) 0", 1: "b) 1", 2: "c) 2", 3: "d) 3", 4: "e) 4", 5: "f) 5"}
    surv5 = {}
    for y in range(1980, 2019):
        if age[0] in bds[y] and age[5] in bds.get(y + 5, {}):
            surv5[y] = 100 * bds[y + 5][age[5]] / bds[y][age[0]]
    yr = max(y for y in bds if age[0] in bds[y])
    path = {k: 100 * bds[yr - 5 + k][age[k]] / bds[yr - 5][age[0]] for k in range(6)} if yr - 5 in bds else {}
    death = {k: 100 * deaths[yr][age[k]] / bds[yr][age[k]] for k in range(0, 6) if age[k] in deaths[yr] and bds[yr][age[k]]}
    old = [k for k in bds[yr] if k.startswith(("j)", "k)", "l)"))]
    death_old = 100 * sum(deaths[yr][k] for k in old) / sum(bds[yr][k] for k in old) if old else None
    R["young"] = dict(death=death, death_old=death_old, old_label="aged 21 and over" if old else "",
                      surv5=surv5, mean5=float(np.mean(list(surv5.values()))), last_year=yr, births=bds[yr][age[0]],
                      path=path, path_year=yr - 5, births_path=bds[yr - 5][age[0]],
                      eu={k: get(f"eu59.srv.{k}") for k in (1, 2, 3)}, eu14={k: get(f"eu59.srv14.{k}") for k in (1, 2, 3)})

    # launch cost
    lc = {r["vehicle"]: (int(r["year"]), float(r["cost_per_kg"]), r["launch_class"]) for r in read("owid_launch_cost")}
    R["adoption"] = dict(cost=lc, pay={y: space["pay"][y] for y in range(2000, space["last"] + 1)})

    # the newborns' accounts
    acc = collections.defaultdict(dict)
    for r in read("sec_birth"):
        acc[r["ticker"]][int(str(r["year_end"])[:4])] = {k: (float(v) if v not in ("", None) else None) for k, v in r.items()
                                                        if k not in ("ticker", "year_end", "currency")}

    def cum(t, k, y0=2020):
        return sum((d[k] or 0.0) for y, d in acc[t].items() if y >= y0)
    money = {}
    for t, nm in (("JOBY", "Joby (air taxis)"), ("ACHR", "Archer (air taxis)"), ("QS", "QuantumScape (batteries)"),
                  ("SPCE", "Virgin Galactic (space tourism)"), ("IONQ", "IonQ (quantum computers)"), ("RKLB", "Rocket Lab (launch)"),
                  ("PONY", "Pony.ai (robotaxis)"), ("PL", "Planet (satellite images)")):
        money[t] = dict(name=nm, revenue=cum(t, "revenue"), opinc=cum(t, "opinc"), ocf=cum(t, "ocf"),
                        rev25=(acc[t].get(2025) or acc[t].get(2026) or {}).get("revenue"),
                        op25=(acc[t].get(2025) or acc[t].get(2026) or {}).get("opinc"),
                        cash=(acc[t].get(2025) or acc[t].get(2026) or {}).get("cash"))
    for t, d in money.items():
        last_y = max(acc[t])
        o = acc[t][last_y]
        d["runway"] = (o["cash"] / -o["ocf"] * 12) if (o.get("cash") and o.get("ocf") and o["ocf"] < 0) else None
        d["burn"] = -o["ocf"] if (o.get("ocf") and o["ocf"] < 0) else None
    R["money"] = money
    R["ionq"] = {y: acc["IONQ"][y]["revenue"] for y in range(2021, 2026)}

    # autonomy
    rt = robotaxi()
    dear = L.per_mile(250000, get("wk59.life"), get("wk59.remote"), 5, get("wk59.mph"), get("wk59.insure"), get("wk59.energy"),
                      get("wk59.upkeep"), get("wk59.depot"))["total"]
    cheap = L.per_mile(80000, 400000, get("wk59.remote"), 40, get("wk59.mph"), get("wk59.insure"), get("wk59.energy"),
                       get("wk59.upkeep"), get("wk59.depot"))["total"]
    R["autonomy"] = dict(pony_fleet=get("pony59.fleet"), pony_target=get("pony59.target"), wrd_fleet=get("wrd59.fleet"),
                         wrd_target=get("wrd59.target"), rt25=get("pony59.rt25"), rt24=get("pony59.rt24"),
                         robotaxi=rt, driven=get("wk59.driver") + get("wk59.car"), driver=get("wk59.driver"), car=get("wk59.car"),
                         dear=dear, cheap=cheap)

    # a new category of medicine
    R["others"] = dict(mounjaro={2024: get("lly59.mounjaro24"), 2025: get("lly59.mounjaro25")},
                       zepbound={2024: get("lly59.zepbound24"), 2025: get("lly59.zepbound25")}, share=get("lly59.share"),
                       total=get("lly59.total25"))

    # Called it?
    R["called"] = dict(neutron26=int(get("rklb59.neutron26")), neutron27=int(get("rklb59.neutron27")),
                       joby25=int(get("joby59.plan25")), joby26=int(get("joby59.plan26")), electron=int(get("rklb59.electron")),
                       share25=space["spx_pay_share"][2025], share24=space["spx_pay_share"][2024],
                       share26=space["spx_pay_share"][space["last"]], prob=get("wk59.call") / 100, threshold=75)
    return R


def main():
    R = results()
    print("hook", R["hook"])
    U = R["run"]
    print("run survivors", U["survivors"], "at 30", U["at30"])
    for f in U["fate"]:
        print("   ", f)
    C = R["cycle"]
    print("cycle peak", C["peak"], "year", C["peak_year"], "survivors", C["survivors"], "entrants", C["entrants"], "top4", round(C["top4"]))
    print("  survival by entry", {k: round(v, 1) for k, v in C["survival"].items()})
    Y = R["young"]
    print("young mean5", round(Y["mean5"], 1), "last", Y["last_year"], Y["births"], "path", {k: round(v, 1) for k, v in Y["path"].items()})
    S = R["space"]
    print("space", {y: (S["att"][y], S["orgs"][y], round(S["spx_share"][y]), round(S["spx_pay_share"][y])) for y in range(2015, S["last"] + 1)})
    print("  new", [(d["name"], d["first"], d["last"], d["successes"]) for d in S["new"]])
    print("adoption", {k: v for k, v in R["adoption"]["cost"].items() if k in ("Falcon 9", "Falcon Heavy", "Space Shuttle", "Electron", "Saturn V", "Atlas V")})
    print("money", {k: {kk: (round(vv, 2) if isinstance(vv, float) else vv) for kk, vv in v.items()} for k, v in R["money"].items()})
    print("ionq", R["ionq"])
    A = R["autonomy"]
    print("autonomy", {k: v for k, v in A.items() if k != "robotaxi"}, {k: round(v, 3) for k, v in A["robotaxi"]["parts"].items()}, round(A["robotaxi"]["total"], 2))
    print("others", R["others"])
    print("called", R["called"])


if __name__ == "__main__":
    main()

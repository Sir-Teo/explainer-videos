"""Every number in Part 50 of *Industry, Built* ("Hospitals and Doctors"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry50.compute        # prints the film's numbers

Items:
    hook        the Baylor plan, 1929; national and hospital spending; who pays at the bedside
    run         the Run it budget: wages against public prices, and the board's levers (the Works)
    triangle    hospital care by source of funds, 1970-2024
    paid        paying by the day, the case, the service and the head (the Works); 1983
    prices      charges against costs at HCA; the price study
    mix         HCA's payers; MedPAC's margins; the Works by payer; DaVita's commercial patients
    traffic     the intermission: health spending as a share of GDP; hospital jobs; hospital prices
    costs       HCA's costs and capacity; agency staff
    outside     doctors, surgery centres, dialysis
    world       spending, out-of-pocket shares and life expectancy by country
    landscape   revenue and five-year median pre-tax margins
    called      CMS's 2016 projection, scored; this series' call
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import hospital

NAMES = {"HCA": ("HCA Healthcare", "hospital"), "THC": ("Tenet", "hospital"), "CYH": ("Community Health Systems", "hospital"),
         "UHS": ("Universal Health Services", "hospital"), "ARDT": ("Ardent Health", "hospital"), "DVA": ("DaVita", "outpatient"),
         "EHC": ("Encompass Health", "specialty"), "SEM": ("Select Medical", "specialty"), "SGRY": ("Surgery Partners", "outpatient"),
         "ACHC": ("Acadia Healthcare", "specialty"), "ENSG": ("Ensign Group", "specialty"), "AMN": ("AMN Healthcare", "staffing")}
COUNTRIES = {"USA": "United States", "CHE": "Switzerland", "DEU": "Germany", "GBR": "United Kingdom", "FRA": "France", "JPN": "Japan",
             "CAN": "Canada", "AUS": "Australia", "SGP": "Singapore", "KOR": "South Korea", "CHN": "China", "IND": "India", "BRA": "Brazil",
             "MEX": "Mexico", "NLD": "Netherlands", "SWE": "Sweden", "ITA": "Italy", "ESP": "Spain"}


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def works() -> hospital.Hospital:
    return hospital.Hospital(beds=int(get("wk50.beds")), staff_day=get("wk50.staff_day"), supplies_case=get("wk50.supplies"),
                             fixed=get("wk50.fixed") * 1e6,
                             price=(("Medicare", get("wk50.p_medicare")), ("Medicaid", get("wk50.p_medicaid")),
                                    ("commercial", get("wk50.p_comm")), ("uninsured", 1_500.0)))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    nhe: dict = collections.defaultdict(dict)
    for r in read("cms_nhe"):
        nhe[r["series"]][int(r["year"])] = r["value"]
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_care"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    R["hook"] = dict(year=get("bc50.1929"), cents=get("bc50.cents"), days=get("bc50.days"), enrolled=get("bc50.enrolled"),
                     nhe=get("nh50.nhe"), pc=get("nh50.pc"), share=get("nh50.share"), hosp=get("nh50.hosp"), oop=get("nh50.hosp_oop"),
                     oop_share=100 * get("nh50.hosp_oop") / get("nh50.hosp"),
                     oop70=100 * nhe["hosp_oop"][1970] / nhe["hosp_total"][1970])

    # Run it
    H = works()
    wg = get("wk50.wages") / 100
    raises = [round(x, 3) for x in np.arange(0, 0.121, 0.005)]
    finals = {r: H.budget(r, wages=wg)["final"] for r in raises}
    best = max(finals, key=finals.get)
    R["run"] = dict(base=H.year(), line=H.line(), closed=H.year(close_line=True),
                    paths={k: H.budget(r, wages=wg, close_line=c)["path"] for k, (r, c) in
                           {"nothing": (0.0, False), "3%": (0.03, False), "best": (best, False), "10%": (0.10, False),
                            "close": (0.03, True)}.items()},
                    finals=finals, best=best, cut=H.budget(0.03, wages=wg, staff_cut=0.05)["path"], wages=wg,
                    params=dict(beds=H.beds, occupancy=H.occupancy, alos=H.alos, mix=dict(H.mix), price=dict(H.price)))

    # the triangle
    ys = sorted(nhe["hosp_total"])
    R["triangle"] = dict(y2024={k: nhe[k][2024] for k in ("hosp_private", "hosp_medicare", "hosp_medicaid", "hosp_other_ins", "hosp_other_3p",
                                                           "hosp_oop")},
                         total=nhe["hosp_total"][2024],
                         shares={k: {y: 100 * nhe[k][y] / nhe["hosp_total"][y] for y in ys} for k in
                                 ("hosp_private", "hosp_medicare", "hosp_medicaid", "hosp_oop")})

    # how a hospital is paid
    alos = [round(a, 1) for a in np.arange(2.5, 8.01, 0.5)]
    R["paid"] = dict(curves={s: {a: H.incentive(s, a) for a in alos} for s in ("per day", "per case", "per service", "per head")},
                     year=get("mp50.1983"))

    # the price list
    charges = get("hc50.care_costs") / (get("hc50.ctc") / 100)
    R["prices"] = dict(ctc=get("hc50.ctc"), care_costs=get("hc50.care_costs"), charges=charges, rev=get("hc50.rev"),
                       collected=100 * get("hc50.rev") / charges, uncomp=get("hc50.uncomp"), uncomp_cost=get("hc50.uncomp_cost"),
                       three=get("co50.three"), corr=get("co50.corr"), half=get("co50.half"), within=get("co50.within"),
                       monopoly=get("co50.monopoly"))

    # payer mix
    mix = {"Medicare": get("hc50.medicare"), "managed Medicare": get("hc50.mmedicare"), "Medicaid": get("hc50.medicaid"),
           "managed Medicaid": get("hc50.mmedicaid"), "private insurers": get("hc50.private"), "international insurers": get("hc50.intl"),
           "other, including the uninsured": get("hc50.otherpay")}
    b = R["run"]["base"]["by_payer"]
    dv_ratio = (get("dv50.rev_share") / get("dv50.pat_share")) / ((100 - get("dv50.rev_share")) / (100 - get("dv50.pat_share")))
    R["mix"] = dict(hca=mix, allpayer=get("mp50.allpayer"), ffs=get("mp50.ffs"), efficient=get("mp50.efficient"), proj26=get("mp50.proj26"),
                    works={k: 100 * v["margin"] / v["revenue"] if v["revenue"] else None for k, v in b.items()},
                    works_dollars={k: v["margin"] / 1e6 for k, v in b.items()},
                    dv_rev=get("dv50.rev_share"), dv_pat=get("dv50.pat_share"), dv_ratio=dv_ratio)

    # the intermission
    share = {y: 100 * nhe["nhe"][y] / nhe["gdp"][y] for y in nhe["nhe"] if y in nhe["gdp"]}
    f = _monthly(read("fred_care"))
    cpi_h, cpi = f["CUSR0000SEMD"], f["CPIAUCSL"]
    k0 = min(k for k in cpi_h if k in cpi)
    rel = {k: 100 * (cpi_h[k] / cpi_h[k0]) / (cpi[k] / cpi[k0]) for k in cpi_h if k in cpi}
    jobs = {k: v / 1000 for k, v in f["CES6562200001"].items()}
    amb = {k: v / 1000 for k, v in f["CES6562100001"].items()}
    ppi = f["PCU622622"]
    p0 = min(ppi)
    two = {"cpi": {k: 100 * cpi_h[k] / cpi_h[p0] for k in cpi_h if k >= p0}, "ppi": {k: 100 * v / ppi[p0] for k, v in ppi.items()}}
    R["traffic"] = dict(share=share, jobs=jobs, amb=amb, cpi_rel=rel, k0=k0, hosp_price_ratio=cpi_h[max(cpi_h)] / cpi_h[k0],
                        all_price_ratio=cpi[max(cpi)] / cpi[k0], nhe=nhe["nhe"], two=two, p0=p0, scope=get("bls50.scope"))

    # costs
    R["costs"] = dict(rev=get("hc50.rev"), lines={"salaries and benefits": get("hc50.salaries"), "supplies": get("hc50.supplies"),
                                                  "other operating costs": get("hc50.other"), "depreciation": get("hc50.da"),
                                                  "interest": get("hc50.interest")},
                      pretax=get("hc50.pretax"), alos=get("hc50.alos"), occupancy=get("hc50.occupancy"), beds=get("hc50.beds"),
                      hospitals=get("hc50.hospitals"), admissions=get("hc50.admissions"), eqadm=get("hc50.eqadm"), er=get("hc50.er"), staff=get("hc50.staff"),
                      amn={y: sec["AMN"][y]["revenue"] for y in sorted(sec["AMN"]) if y >= 2019 and sec["AMN"][y].get("revenue")},
                      amn_rev=get("am50.rev"))

    # outside the hospital
    R["outside"] = dict(phys=get("nh50.phys"), hosp=get("nh50.hosp"), drugs=get("nh50.drugs"), tn_amb=get("tn50.amb"), tn_cases=get("tn50.cases"),
                        dv_tx=get("dv50.tx"), dv_per=get("dv50.per_tx"), dv_patients=get("dv50.patients"),
                        types={k: nhe[k][2024] for k in ("hospital", "physician", "drugs", "nursing", "home", "dental")})

    # other systems
    w: dict = collections.defaultdict(dict)
    for r in read("wb_health"):
        w[(r["indicator"], r["iso3"])][int(r["year"])] = r["value"]

    def latest(ind, c):
        d = w.get((ind, c), {})
        return (max(d), d[max(d)]) if d else (None, None)
    world = {}
    for c, nm in COUNTRIES.items():
        y1, pc = latest("SH.XPD.CHEX.PC.CD", c)
        y2, le = latest("SP.DYN.LE00.IN", c)
        y3, gdp = latest("SH.XPD.CHEX.GD.ZS", c)
        y4, oop = latest("SH.XPD.OOPC.CH.ZS", c)
        world[c] = dict(name=nm, pc=pc, pc_year=y1, life=le, life_year=y2, gdp=gdp, gdp_year=y3, oop=oop, oop_year=y4)
    R["world"] = dict(countries=world)

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        ys_ = sorted(sec.get(tk, {}))
        if not ys_:
            continue
        yy = ys_[-1]
        rev = sec[tk][yy].get("revenue")
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys_
              if yy - 4 <= y <= yy and sec[tk][y].get("pretax") is not None and sec[tk][y].get("revenue")]
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=rev, margin=(float(np.median(ms)) if len(ms) >= 3 else None)))
    pay = {NAMES[tk][0]: 100 * sec[tk][max(sec[tk])]["salaries"] / sec[tk][max(sec[tk])]["revenue"] for tk in NAMES
           if sec.get(tk) and sec[tk][max(sec[tk])].get("salaries") and sec[tk][max(sec[tk])].get("revenue")}
    # abroad: the leading private groups in dollars at 2025 average rates; China's and Japan's hospitals by owner
    hy = max(sec["HCA"])
    abroad = [dict(name="HCA Healthcare", where="America", revenue=sec["HCA"][hy]["revenue"],
                   margin=100 * sec["HCA"][hy]["pretax"] / sec["HCA"][hy]["revenue"], measure="pre-tax"),
              dict(name="Fresenius Helios", where="Germany, Spain", revenue=get("fse50.rev") * get("fx46.eur") / 1000,
                   margin=100 * get("fse50.ebit") / get("fse50.rev"), measure="EBIT"),
              dict(name="Apollo Hospitals", where="India", revenue=get("apl50.rev") * 10 / get("fx46.inr") / 1000,
                   margin=get("apl50.ebitda"), measure="EBITDA")]
    owners = dict(cn_public=get("nhc50.public_n"), cn_private=get("nhc50.private_n"), cn_public_beds=get("nhc50.public_beds"),
                  cn_public_adm=get("nhc50.public_adm"), jp_n=get("mhlw50.n"), jp_mc=get("mhlw50.mc_n"),
                  jp_mc_beds=get("mhlw50.mc_beds"), jp_public=get("mhlw50.public_n"), jp_public_beds=get("mhlw50.public_beds"),
                  jp_beds=get("mhlw50.beds"), helios_n=get("fse50.hospitals"), apollo_beds=get("apl50.beds"))
    listed = sum(c["revenue"] for c in comp if c["group"] == "hospital" and c["revenue"])
    R["landscape"] = dict(companies=comp, pay=pay, hca_share=100 * get("hc50.rev") / get("nh50.hosp"), abroad=abroad, owners=owners,
                          listed_share=100 * listed / get("nh50.hosp"))

    # Called it?
    g_actual = 100 * ((nhe["nhe"][2024] / nhe["nhe"][2014]) ** (1 / 10) - 1)
    R["called"] = dict(growth=get("pj50.growth"), share25=get("pj50.share25"), share14=get("pj50.share14"), g_actual=g_actual,
                       share24=share[2024], share14_now=share[2014], share_path={y: v for y, v in share.items() if y >= 2010},
                       gdp_growth=100 * ((nhe["gdp"][2024] / nhe["gdp"][2014]) ** (1 / 10) - 1),
                       hosp={y: nhe["hosp_total"][y] for y in nhe["hosp_total"] if y >= 2015}, call=1900.0, prob=0.60)
    return R


def main():
    R = results()
    print("abroad", [(a["name"], round(a["revenue"], 2), round(a["margin"], 1)) for a in R["landscape"]["abroad"]])
    for k in ("hook", "prices", "mix", "costs", "outside", "called"):
        v = R[k]
        print(k, {a: b for a, b in v.items() if a not in ("share_path", "hosp", "amn", "lines", "hca", "works", "works_dollars", "types")})
    U = R["run"]
    print("run base", round(100 * U["base"]["margin"], 2), "closed", round(100 * U["closed"]["margin"], 2), "best", U["best"],
          "line", {k: round(v / 1e6, 1) for k, v in U["line"].items()})
    for k, p in U["paths"].items():
        print("  ", k, [round(100 * x["margin"], 1) for x in p])
    print("paid", {s: {a: round(v) for a, v in c.items() if a in (3.0, 4.5, 6.0)} for s, c in R["paid"]["curves"].items()})
    print("triangle", R["triangle"]["y2024"], {k: (round(v[1970], 1), round(v[2024], 1)) for k, v in R["triangle"]["shares"].items()})
    T = R["traffic"]
    print("traffic", round(T["share"][1960], 1), round(T["share"][2024], 1), round(T["jobs"][max(T["jobs"])], 2), round(T["amb"][max(T["amb"])], 2),
          T["k0"], round(T["hosp_price_ratio"], 2), round(T["all_price_ratio"], 2))
    print("world", {c: (round(v["pc"] or 0), round(v["life"] or 0, 1), round(v["gdp"] or 0, 1), round(v["oop"] or 0, 1)) for c, v in R["world"]["countries"].items()})
    print("landscape", [(c["name"], c["fy"], c["revenue"] and round(c["revenue"], 2), c["margin"] and round(c["margin"], 1)) for c in R["landscape"]["companies"]])
    print("amn", R["costs"]["amn"])


if __name__ == "__main__":
    main()

"""Every number in Part 52 of *Industry, Built* ("Education"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry52.compute        # prints the film's numbers

Items:
    hook        tuition then and now, in current and constant dollars; tuition prices against all prices since 1978
    run         the Run it college: one price for all against a list price with aid (the Works)
    accounts    public and private nonprofit universities' revenue and spending, 2021-22
    listnet     list against net: who gets institutional grants and how large they are
    costs       why costs rise: Baumol (the Works); real tuition; instruction's share; people employed in education
    whopays     states' appropriations per public student; student loans; borrowing by sector
    traffic     the intermission: seventy-six years of enrolment; the number of institutions
    forprofit   for-profit colleges: enrolment, revenue, borrowing and the partnership model
    schools     public schools' spending; online learning; China's tutoring ban
    landscape   revenue and five-year median pre-tax margins of listed companies; spending and enrolment abroad
    called      NCES's 2014 projection of enrolment, scored; this series' call
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import university

NAMES = {"LOPE": ("Grand Canyon Education", "college"), "ATGE": ("Adtalem", "college"), "STRA": ("Strategic Education", "college"),
         "PRDO": ("Perdoceo", "college"), "APEI": ("American Public Education", "college"), "LAUR": ("Laureate", "college"),
         "UTI": ("Universal Technical Institute", "college"), "COUR": ("Coursera", "online"), "DUOL": ("Duolingo", "online"),
         "CHGG": ("Chegg", "online"), "LRN": ("Stride", "schools"), "BFAM": ("Bright Horizons", "schools"),
         "GHC": ("Graham Holdings (Kaplan)", "schools"), "MH": ("McGraw Hill", "schools"), "EDU": ("New Oriental", "china"),
         "TAL": ("TAL Education", "china")}
COUNTRIES = {"USA": "United States", "GBR": "United Kingdom", "DEU": "Germany", "FRA": "France", "JPN": "Japan", "CAN": "Canada",
             "AUS": "Australia", "KOR": "South Korea", "FIN": "Finland", "SWE": "Sweden", "NLD": "Netherlands", "ITA": "Italy",
             "ESP": "Spain", "CHN": "China", "IND": "India", "BRA": "Brazil", "MEX": "Mexico"}


def college() -> university.College:
    return university.College(n=int(get("wk52.n")), seats=int(get("wk52.seats")), median_income=get("wk52.income"),
                              value0=get("wk52.value"), efc_share=get("wk52.efc") / 100, cost=get("wk52.cost"))


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    n: dict = collections.defaultdict(dict)
    for r in read("nces_edu"):
        n[r["series"]][int(r["year"])] = r["value"]
    f = _monthly(read("fred_edu"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_edu"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r

    # the hook
    tu, cp = f["CUSR0000SEEB"], f["CPIAUCSL"]
    k0 = min(k for k in tu if k in cp)
    kl = max(k for k in tu if k in cp)
    R["hook"] = dict(pub64=n["tuition_public"][1964], pub24=n["tuition_public"][2024], pub64_real=n["tuition_public_real"][1964],
                     pub24_real=n["tuition_public_real"][2024], pub4_24=n["tuition_public4"][2024],
                     np00=n["tuition_nonprofit"][2000], np24=n["tuition_nonprofit"][2024], np00_real=n["tuition_nonprofit_real"][2000],
                     cost_np24=n["cost_nonprofit"][2024], cost_pub24=n["cost_public"][2024],
                     tu_ratio=tu[kl] / tu[k0], cpi_ratio=cp[kl] / cp[k0], k0=k0,
                     rel={k: 100 * (tu[k] / tu[k0]) / (cp[k] / cp[k0]) for k in tu if k in cp},
                     real_path={y: n["tuition_public_real"][y] for y in n["tuition_public_real"]},
                     np_real_path={y: n["tuition_nonprofit_real"][y] for y in n["tuition_nonprofit_real"]})

    # Run it
    C = college()
    L = get("wk52.list")
    front = C.frontier()
    schemes = {"one price, $35,000": C.admit(35_000.0), "one price, $52,500": C.admit(52_500.0),
               "list and need-based aid": C.admit(L, need=1.0),
               "list, need and merit aid": C.admit(L, need=1.0, merit=4_000.0),
               "list and merit aid only": C.admit(L, merit=12_000.0)}
    big = C.with_(seats=1_500).admit(L, need=1.0, merit=4_000.0)
    R["run"] = dict(front=front, schemes=schemes, big=big, list=L, seats=C.seats, n=C.n, cost=C.cost, efc=C.efc_share,
                    best=C.best_flat(), cheap=C.admit(20_000.0))

    # the accounts
    def comp(prefix, keys):
        return {k: n[f"{prefix}_{k}"][2022] / 1e6 for k in keys}
    R["accounts"] = dict(pub_rev=comp("pub_rev", ("total", "tuition", "state_approp", "fed_grants", "fed_nonop", "hospital", "auxiliary",
                                                  "gifts", "investment")),
                         pub_exp=comp("pub_exp", ("total", "instruction", "research", "hospital", "institutional", "academic", "auxiliary",
                                                  "student", "aid", "public_service")),
                         pnp_rev=comp("pnp_rev", ("total", "tuition", "federal", "gifts_grants", "investment", "auxiliary", "hospital")),
                         pnp_exp=comp("pnp_exp", ("total", "instruction", "research", "hospital", "institutional", "academic", "auxiliary",
                                                  "student", "public_service")),
                         enrol_pub=n["enrol_public"][2021] / 1e6, enrol_np=n["enrol_nonprofit"][2021] / 1e6)

    # list against net
    R["listnet"] = dict(np_share=n["aid_inst_share_nonprofit"][2023], np_avg=n["aid_inst_avg_nonprofit"][2023],
                        pub_share=n["aid_inst_share_public"][2023], pub_avg=n["aid_inst_avg_public"][2023],
                        fp_share=n["aid_inst_share_forprofit"][2023], fp_avg=n["aid_inst_avg_forprofit"][2023],
                        np_tuition=n["tuition_nonprofit"][2023], pub_tuition=n["tuition_public"][2023],
                        np_share_path={y: n["aid_inst_share_nonprofit"][y] for y in n["aid_inst_share_nonprofit"]},
                        all_share_path={y: n["aid_inst_share_all"][y] for y in n["aid_inst_share_all"]})

    # why costs rise
    b = university.baumol(40, get("wk52.prod") / 100)
    inst = {y: 100 * n["pub_exp_instruction"][y] / n["pub_exp_total"][y] for y in n["pub_exp_total"]}
    inst_np = {y: 100 * n["pnp_exp_instruction"][y] / n["pnp_exp_total"][y] for y in n["pnp_exp_total"]}
    jobs = {"private educational services": f["CES6561000001"], "state government education": f["CES9092161101"],
            "local government education": f["CES9093161101"]}
    growth = {k: (n[f"pub_exp_{k}"][2010] / 1e6, n[f"pub_exp_{k}"][2022] / 1e6) for k in
              ("instruction", "research", "academic", "student", "institutional", "auxiliary", "hospital", "aid", "total")}
    R["costs"] = dict(baumol=b, inst=inst, inst_np=inst_np, growth=growth, jobs={k: {kk: vv / 1000 for kk, vv in v.items()} for k, v in jobs.items()},
                      real_mult_pub=n["tuition_public_real"][2024] / n["tuition_public_real"][1964],
                      real_mult_np=n["tuition_nonprofit_real"][2024] / n["tuition_nonprofit_real"][2000])

    # who pays
    cpi_y = {int(k): v for k, v in cp.items() if abs(k - int(k) - 0.5) < 0.05}  # mid-year CPI
    sa = {y: 1000 * n["pub_rev_state_approp"][y] / n["enrol_public"][y - 1] for y in n["pub_rev_state_approp"] if (y - 1) in n["enrol_public"]}
    last = max(sa)
    sa_real = {y: v * cpi_y[last - 1] / cpi_y[y - 1] for y, v in sa.items() if (y - 1) in cpi_y}
    loans = {k: v / 1e6 for k, v in f["SLOAS"].items()}
    R["whopays"] = dict(sa=sa, sa_real=sa_real, loans=loans, loan_np=n["aid_loan_share_nonprofit"][2023], loan_np_avg=n["aid_loan_avg_nonprofit"][2023],
                        loan_fp=n["aid_loan_share_forprofit"][2023], loan_fp_avg=n["aid_loan_avg_forprofit"][2023],
                        loan_all=n["aid_loan_share_all"][2023], loan_all19=n["aid_loan_share_all"][2019])

    # the intermission
    R["traffic"] = dict(total={y: v / 1e6 for y, v in n["enrol_total"].items()}, public={y: v / 1e6 for y, v in n["enrol_public"].items()},
                        private={y: v / 1e6 for y, v in n["enrol_private"].items()},
                        inst=n["inst_total"], inst_public=n["inst_public"], inst_private=n["inst_private"])

    # for-profit colleges
    fp = {y: v / 1e6 for y, v in n["enrol_forprofit"].items()}
    R["forprofit"] = dict(enrol=fp, peak=max(fp, key=fp.get), peak_v=max(fp.values()), last=fp[max(fp)], last_y=max(fp),
                          prdo09=sec["PRDO"][2009]["revenue"], prdo25=sec["PRDO"][2025]["revenue"], gcu_share=get("gc52.share"),
                          loan_fp=n["aid_loan_share_forprofit"][2023], loan_np=n["aid_loan_share_nonprofit"][2023],
                          lope=sec["LOPE"][2025]["revenue"], lope_op=sec["LOPE"][2025]["opinc"], ninety=get("law52.ninety"))

    # schools, online learning, China
    k12y = max(n["k12_exp_total"])
    R["schools"] = dict(k12_total=n["k12_exp_total"][k12y] / 1e6, k12_current=n["k12_exp_current"][k12y] / 1e6,
                        k12_instr=n["k12_exp_instruction"][k12y] / 1e6, k12_year=k12y, k12_enrol=n["k12_enrol_total"][k12y - 1] / 1000,
                        per_pupil=n["k12_exp_current"][k12y] / n["k12_enrol_total"][k12y - 1],
                        dau=get("du52.dau"), dau24=get("du52.dau24"), subs=get("du52.subs"), learners=get("co52.learners"),
                        chegg={y: sec["CHGG"][y]["revenue"] for y in sec["CHGG"] if sec["CHGG"][y].get("revenue") and y >= 2018},
                        duol={y: sec["DUOL"][y]["revenue"] for y in sec["DUOL"] if sec["DUOL"][y].get("revenue")},
                        edu={y: sec["EDU"][y]["revenue"] for y in sec["EDU"] if sec["EDU"][y].get("revenue") and y >= 2018},
                        tal={y: sec["TAL"][y]["revenue"] for y in sec["TAL"] if sec["TAL"][y].get("revenue") and y >= 2018},
                        emp21=get("eo52.emp21"), emp22=get("eo52.emp22"))

    # landscape
    comp_ = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(sec.get(tk, {}))
        if not ys:
            continue
        yy = ys[-1]
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys
              if yy - 4 <= y <= yy and sec[tk][y].get("pretax") is not None and sec[tk][y].get("revenue")]
        comp_.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=sec[tk][yy].get("revenue"),
                          margin=(float(np.median(ms)) if len(ms) >= 3 else None)))
    w: dict = collections.defaultdict(dict)
    for r in read("wb_edu"):
        w[(r["indicator"], r["iso3"])][int(r["year"])] = r["value"]

    def latest(ind, c, lo=2015):
        d = {y: v for y, v in w.get((ind, c), {}).items() if y >= lo}
        return (max(d), d[max(d)]) if d else (None, None)
    world = {}
    for c, nm in COUNTRIES.items():
        y1, sp = latest("SE.XPD.TOTL.GD.ZS", c)
        y2, te = latest("SE.TER.ENRR", c)
        world[c] = dict(name=nm, spend=sp, spend_year=y1, tertiary=te, tertiary_year=y2)
    R["landscape"] = dict(companies=comp_, world=world)

    # Called it?
    R["called"] = dict(proj22=get("pj52.proj22") / 1000, proj17=get("pj52.proj17") / 1000, act11=get("pj52.act11") / 1000,
                       growth=get("pj52.growth"), actual={y: v / 1e6 for y, v in n["enrol_total"].items() if y >= 2000},
                       act22=n["enrol_total"][2022] / 1e6, act17=n["enrol_total"][2017] / 1e6, act23=n["enrol_total"][2023] / 1e6,
                       dec={y: (100 * (tu[y + 11 / 12] / tu[y - 1 / 12] - 1), 100 * (cp[y + 11 / 12] / cp[y - 1 / 12] - 1))
                            for y in range(2006, 2026) if (y + 11 / 12) in tu and (y - 1 / 12) in tu},
                       tu26=100 * (tu[2026 + 8 / 12] / tu[2025 + 8 / 12] - 1), cp26=100 * (cp[2026 + 8 / 12] / cp[2025 + 8 / 12] - 1),
                       prob=0.65)
    d = R["called"]["dec"]
    R["called"]["wins"] = sum(1 for a, b in d.values() if a > b)
    R["called"]["years"] = len(d)
    return R


def main():
    R = results()
    print("hook", {k: v for k, v in R["hook"].items() if k not in ("rel", "real_path", "np_real_path")})
    U = R["run"]
    print("run", {k: (round(v["revenue"] / 1e6, 1), round(v["ability"], 2), round(v["poor_share"], 2), round(v["discount"], 2),
                      round(v["paying_list"], 2)) for k, v in U["schemes"].items()}, "best", U["best"])
    print("accounts", {k: v for k, v in R["accounts"].items()})
    print("listnet", {k: v for k, v in R["listnet"].items() if not k.endswith("path")})
    Co = R["costs"]
    print("costs", round(Co["baumol"]["relative"][-1], 2), {y: round(v, 1) for y, v in Co["inst"].items()}, round(Co["real_mult_pub"], 2), round(Co["real_mult_np"], 2))
    W = R["whopays"]
    print("whopays", {y: round(v) for y, v in W["sa"].items()}, {y: round(v) for y, v in W["sa_real"].items()}, round(W["loans"][max(W["loans"])], 3))
    print("forprofit", {k: v for k, v in R["forprofit"].items() if k != "enrol"})
    S = R["schools"]
    print("schools", {k: v for k, v in S.items() if k not in ("chegg", "duol", "edu", "tal")}, S["chegg"], S["edu"])
    print("landscape", [(c["name"], c["fy"], c["revenue"] and round(c["revenue"], 2), c["margin"] and round(c["margin"], 1)) for c in R["landscape"]["companies"]])
    print("  world", {c: (v["spend"] and round(v["spend"], 1), v["tertiary"] and round(v["tertiary"])) for c, v in R["landscape"]["world"].items()})
    Cl = R["called"]
    print("called", {k: v for k, v in Cl.items() if k not in ("actual", "dec")})


if __name__ == "__main__":
    main()

"""Every number in Part 51 of *Industry, Built* ("Health Insurance and the Drug Channel"), from the Register, the Filing Room
and the Works.

    python -m videos.industry.industry51.compute        # prints the film's numbers

Items:
    hook        insulin's list and net prices; Lilly's rebates
    run         the Run it plan: one premium for a town, the buyers it attracts, the spiral and the levers (the Works)
    books       an insurer's books: UnitedHealth; loss ratios by year; the loss-ratio floors; private insurance's overhead
    risk        risk adjustment and coding (the Works; Centene; MedPAC)
    employer    networks and the employer: KFF's premiums; self-funding; UnitedHealthcare's members by funding
    public      Medicare Advantage and Medicaid run by insurers
    traffic     the intermission: Americans by type of coverage since 1987
    pbm         the benefit managers: the FTC's shares; claims; revenue and margins; Part D's rebates
    channel     one pack, link by link (the Works); a generic's spread; specialty generics; drug spending by payer
    stack       one company, every link: segments and eliminations; pharmacies
    landscape   revenue and five-year median pre-tax margins; who pays abroad
    called      the CMS actuary's 2010 projection of coverage in 2019, scored; this series' call
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import healthplan, rx

NAMES = {"UNH": ("UnitedHealth Group", "insurer"), "CVS": ("CVS Health", "insurer"), "CI": ("Cigna", "insurer"),
         "ELV": ("Elevance Health", "insurer"), "CNC": ("Centene", "medicaid"), "HUM": ("Humana", "medicare"),
         "MOH": ("Molina", "medicaid"), "OSCR": ("Oscar Health", "medicaid"), "MCK": ("McKesson", "wholesaler"),
         "COR": ("Cencora", "wholesaler"), "CAH": ("Cardinal Health", "wholesaler")}
COUNTRIES = {"USA": "United States", "DEU": "Germany", "FRA": "France", "JPN": "Japan", "GBR": "United Kingdom", "CAN": "Canada",
             "CHE": "Switzerland", "NLD": "Netherlands", "AUS": "Australia", "KOR": "South Korea", "CHN": "China", "IND": "India",
             "BRA": "Brazil", "MEX": "Mexico"}


def market() -> healthplan.Market:
    return healthplan.Market(mean_cost=get("wk51.mean"), sigma=get("wk51.sigma"), admin=get("wk51.admin"),
                             risk_value=get("wk51.risk"), base_value=get("wk51.base"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_plans"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r
    nhe: dict = collections.defaultdict(dict)
    for r in read("cms_ins"):
        nhe[r["series"]][int(r["year"])] = r["value"]

    # the hook
    gross = get("ly51.rev") + get("ly51.rebates")
    R["hook"] = dict(pen15=get("sf51.pen15"), pen18=get("sf51.pen18"), wac13=get("sf51.wac13"), wac17=get("sf51.wac17"),
                     lantus14=get("sf51.lantus14"), lantus19=get("sf51.lantus19"), partd=get("sf51.partd"),
                     lly_rev=get("ly51.rev"), lly_reb=get("ly51.rebates"), lly_reb24=get("ly51.rebates24"), lly_gross=gross,
                     lly_share=100 * get("ly51.rebates") / gross, pen_wac17=get("sf51.wac17") / 5)

    # Run it
    M = market()
    sub = get("wk51.subsidy")
    prices = [float(p) for p in range(3000, 24001, 500)]
    curves = M.curves(prices)
    pop = M.spiral(years=1)[0]
    plain = M.spiral(years=12)
    helped = M.spiral(years=12, subsidy=sub)
    # a subsidy that ends: start where the subsidized market settled, then reprice without it
    after = M.spiral(start=helped[-1]["premium"], years=8)
    R["run"] = dict(curves=curves, pop=pop, plain=plain, helped=helped, after=after, subsidy=sub, n=M.n, admin=M.admin,
                    mean=M.mean_cost, conc=M.concentration(),
                    levers={"nothing": plain[-1], "subsidy": helped[-1], "mandate penalty $1,000": M.spiral(years=12, penalty=1000.0)[-1],
                            "deductible $2,000": M.spiral(years=12, deductible=2000.0)[-1],
                            "narrow network": M.spiral(years=12, narrow=True)[-1],
                            "narrow network and subsidy": M.spiral(years=12, narrow=True, subsidy=sub)[-1]})

    # an insurer's books
    def mcr(t):
        return {y: 100 * v["claims"] / v["premiums"] for y, v in sec[t].items() if y >= 2017 and v.get("claims") and v.get("premiums")}
    phi = {y: 100 * nhe["phi_nonmedical"][y] / nhe["phi_total"][y] for y in nhe["phi_total"] if y in nhe["phi_nonmedical"]}
    R["books"] = dict(rev=get("uh51.rev"), mcr=get("uh51.mcr"), mcr24=get("uh51.mcr24"), mcr23=get("uh51.mcr23"), ops=get("uh51.ops"),
                      ops24=get("uh51.ops24"), margin=100 * get("uh51.ops") / get("uh51.rev"),
                      premiums=sec["UNH"][2025]["premiums"], claims=sec["UNH"][2025]["claims"],
                      lines={"UnitedHealth": mcr("UNH"), "Elevance": mcr("ELV"), "CVS (Aetna)": mcr("CVS"), "Humana": mcr("HUM")},
                      floors=dict(large=get("law51.large"), small=get("law51.small"), ma=get("law51.ma")), phi_nonmed=phi,
                      phi_total=nhe["phi_total"][2024], phi_benefits=nhe["phi_benefits"][2024], phi_admin=nhe["phi_nonmedical"][2024],
                      others=dict(elv=get("el51.ber"), elv23=get("el51.ber23"), cnc=get("cn51.hbr"), cnc24=get("cn51.hbr24"),
                                  moh=get("mo51.mcr"), moh24=get("mo51.mcr24"), ci=get("ci51.mcr"), ci23=get("ci51.mcr23")))

    # selection and risk adjustment
    ra = healthplan.risk_adjust({"Plan A": (60_000, 5_000.0), "Plan B": (40_000, 9_000.0)})
    ra_code = healthplan.risk_adjust({"Plan A": (60_000, 5_000.0), "Plan B": (40_000, 9_000.0)}, {"Plan A": 0.10})
    R["risk"] = dict(ra=ra, ra_code=ra_code, cnc_cut=get("cn51.ra_cut"), cnc_pay=get("cn51.ra_pay"), cnc_market=get("cn51.market"),
                     coding=get("mp51.coding"), fav=get("mp51.fav"), fav_bn=get("mp51.fav_bn"), over=get("mp51.over"),
                     over_bn=get("mp51.over_bn"))

    # networks and the employer
    R["employer"] = dict(single=get("kf51.single"), family=get("kf51.family"), wsingle=get("kf51.wsingle"), wfamily=get("kf51.wfamily"),
                         self=get("kf51.self"), deduct=get("kf51.deduct"), risk=get("uh51.risk"), fee=get("uh51.fee"),
                         esi=nhe["enr_employer"][2024], phi=nhe["enr_private"][2024])

    # Medicare and Medicaid, run by insurers
    R["public"] = dict(share=get("mp51.share"), share18=get("mp51.share18"), enr=get("mp51.enr"), pay=get("mp51.pay"),
                       orgs=get("mp51.orgs"), over=get("mp51.over"), over_bn=get("mp51.over_bn"), hum=get("hu51.ma"),
                       hum24=get("hu51.ma24"), uhc_ma=get("uh51.ma"), uhc_medicaid=get("uh51.medicaid"),
                       medicaid=nhe["enr_medicaid"], cnc=get("cn51.hbr"), cnc24=get("cn51.hbr24"), moh=get("mo51.mcr"), moh24=get("mo51.mcr24"))

    # the intermission
    R["traffic"] = dict(employer=nhe["enr_employer"], medicare=nhe["enr_medicare"],
                        medicaid={y: v + nhe["enr_chip"].get(y, 0.0) for y, v in nhe["enr_medicaid"].items()},
                        direct=nhe["enr_direct"], marketplace=nhe["enr_marketplace"], uninsured=nhe["enr_uninsured"],
                        sel=get("oe51.sel"), sel25=get("oe51.sel25"), prem=get("oe51.prem"), prem25=get("oe51.prem25"),
                        aptc=get("oe51.aptc"), net=get("oe51.net"))

    # the benefit managers
    R["pbm"] = dict(top3=get("ft51.top3"), rx=get("ft51.rx"), people=get("ft51.people"), top6=get("ft51.top6"),
                    claims={"Express Scripts (Cigna)": get("ci51.claims"), "CVS Caremark": get("cv51.claims"),
                            "Optum Rx (UnitedHealth)": get("uh51.scripts")},
                    margins={"Optum Rx": (get("uh51.rx_rev"), get("uh51.rx_ops")), "CVS Health Services": (get("cv51.hs"), get("cv51.hs_aoi")),
                             "Evernorth": (get("ci51.ev_rev"), get("ci51.ev_inc")),
                             "Express Scripts' benefit services": (get("ci51.pbs_rev"), get("ci51.pbs_inc"))},
                    reb14=get("mp51.reb14"), reb24=get("mp51.reb24"), pd_enr=get("mp51.pd_enr"))

    # the channel
    coins, keep, pp = get("wk51.coins") / 100, get("wk51.keep") / 100, get("wk51.prompt") / 100
    ladder = {rb: rx.same_net(100.0, rb, coinsurance=coins, pbm_keep=keep, prompt_pay=pp) for rb in (0.0, 0.3, 0.5, 0.7)}
    oop = {y: 100 * nhe["drugs_oop"][y] / nhe["drugs_total"][y] for y in nhe["drugs_total"]}
    R["channel"] = dict(pack=rx.pack(300.0, 0.5, coinsurance=coins, pbm_keep=keep, prompt_pay=pp), ladder=ladder, spread=rx.spread(),
                        ftc_rev=get("ft51.rev"), ftc_nadac=get("ft51.nadac"), ftc_excess=get("ft51.excess"),
                        drugs={k: nhe[f"drugs_{k}"][2024] for k in ("total", "oop", "private", "medicare", "medicaid", "other_ins", "other_3p")},
                        oop_share=oop, coins=coins, keep=keep)

    # one company, every link
    R["stack"] = dict(unh={"UnitedHealthcare": get("uh51.uhc_rev"), "Optum Health": get("uh51.health_rev"), "Optum Insight": get("uh51.insight_rev"),
                           "Optum Rx": get("uh51.rx_rev")}, unh_elim=get("uh51.elim") + get("uh51.optum_elim"), unh_rev=get("uh51.rev"),
                      cvs={"Health Care Benefits (Aetna)": get("cv51.hcb"), "Health Services (Caremark)": get("cv51.hs"),
                           "Pharmacy and Consumer Wellness": get("cv51.pcw")}, cvs_elim=get("cv51.elim"),
                      stores=get("cv51.stores"), stores21=get("cv51.stores21"), pbm=get("cv51.pbm"), pbm21=get("cv51.pbm21"),
                      us=get("wg51.us"), close=get("wg51.close"), wba=get("wg51.price"), filled=get("cv51.filled"), retail=get("cv51.retail"),
                      uhc_ops=get("uh51.uhc_ops"), health_ops=get("uh51.health_ops"), rx_ops=get("uh51.rx_ops"),
                      uhc_ops24=get("uh51.uhc_ops24"), health_ops24=get("uh51.health_ops24"), rx_ops24=get("uh51.rx_ops24"))

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(sec.get(tk, {}))
        if not ys:
            continue
        yy = ys[-1]
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys
              if yy - 4 <= y <= yy and sec[tk][y].get("pretax") is not None and sec[tk][y].get("revenue")]
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=sec[tk][yy].get("revenue"),
                         margin=(float(np.median(ms)) if len(ms) >= 3 else None),
                         last=100 * sec[tk][yy]["pretax"] / sec[tk][yy]["revenue"] if sec[tk][yy].get("pretax") is not None else None))
    w: dict = collections.defaultdict(dict)
    for r in read("wb_payers"):
        w[(r["indicator"], r["iso3"])][int(r["year"])] = r["value"]

    def latest(ind, c):
        d = w.get((ind, c), {})
        return d[max(d)] if d else None
    payers = {}
    for c, nm in COUNTRIES.items():
        gov, pvt, oop_ = latest("SH.XPD.GHED.CH.ZS", c), latest("SH.XPD.PVTD.CH.ZS", c), latest("SH.XPD.OOPC.CH.ZS", c)
        if gov is None or pvt is None or oop_ is None:
            continue
        payers[c] = dict(name=nm, gov=gov, oop=oop_, other=max(0.0, pvt - oop_),
                         year=max(w[("SH.XPD.GHED.CH.ZS", c)]))
    R["landscape"] = dict(companies=comp, payers=payers)

    # Called it?
    act = dict(medicare=nhe["enr_medicare"][2019], medicaid=nhe["enr_medicaid"][2019] + nhe["enr_chip"][2019],
               esi=nhe["enr_employer"][2019], indiv=nhe["enr_direct"][2019] - nhe["enr_medigap"][2019],
               marketplace=nhe["enr_marketplace"][2019], unins=nhe["enr_uninsured"][2019])
    R["called"] = dict(proj=dict(medicare=get("oa51.medicare"), medicaid=get("oa51.medicaid"), esi=get("oa51.esi"),
                                 marketplace=get("oa51.exch") + get("oa51.switch"), unins=get("oa51.unins")),
                       indiv=get("oa51.indiv"), prior_unins=get("oa51.unins_prior"), exch=get("oa51.exch"), switch=get("oa51.switch"), act=act,
                       unins=nhe["enr_uninsured"], work=int(get("mo51.work")), call=30.0, prob=0.60)
    return R


def main():
    R = results()
    print("hook", R["hook"])
    U = R["run"]
    print("run pop", round(U["pop"]["premium"]), round(U["pop"]["share"], 3), "conc", {k: round(v, 3) for k, v in U["conc"].items()})
    for k in ("plain", "helped", "after"):
        print("  ", k, [(round(x["premium"]), round(x["share"], 3)) for x in U[k]])
    print("  levers", {k: (round(v["premium"]), round(v["share"], 3)) for k, v in U["levers"].items()})
    B = R["books"]
    print("books", {k: v for k, v in B.items() if k not in ("lines", "phi_nonmed")}, {k: {y: round(x, 1) for y, x in v.items()} for k, v in B["lines"].items()})
    print("  phi nonmedical", {y: round(B["phi_nonmed"][y], 1) for y in (1970, 1990, 2000, 2010, 2019, 2024)})
    print("risk", {k: v for k, v in R["risk"].items() if k not in ("ra", "ra_code")})
    print("   ra", {k: round(v["transfer"] / 1e6, 1) for k, v in R["risk"]["ra"].items()}, {k: round(v["transfer"] / 1e6, 1) for k, v in R["risk"]["ra_code"].items()})
    print("employer", R["employer"])
    print("public", {k: v for k, v in R["public"].items() if k != "medicaid"})
    T = R["traffic"]
    print("traffic 2024", {k: T[k].get(2024) for k in ("employer", "medicare", "medicaid", "direct", "marketplace", "uninsured")})
    print("pbm", R["pbm"])
    C = R["channel"]
    print("channel pack", {k: round(v, 1) for k, v in C["pack"].items()})
    for rb, d in C["ladder"].items():
        print("  ", rb, {k: round(v, 1) for k, v in d.items()})
    print("  drugs", C["drugs"], {y: round(C["oop_share"][y], 1) for y in (1990, 2000, 2010, 2024)})
    print("stack", R["stack"])
    print("landscape", [(c["name"], c["fy"], round(c["revenue"], 1), c["margin"] and round(c["margin"], 1), c["last"] and round(c["last"], 1)) for c in R["landscape"]["companies"]])
    print("  payers", {c: (round(v["gov"]), round(v["oop"]), round(v["other"]), v["year"]) for c, v in R["landscape"]["payers"].items()})
    print("called", {k: v for k, v in R["called"].items() if k != "unins"})


if __name__ == "__main__":
    main()

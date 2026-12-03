"""Every number in Part 53 of *Industry, Built* ("Professional Services"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry53.compute        # prints the film's numbers

Items:
    hook        Clifford Chance's year: revenue, profit for its members, the average member and the top one
    run         the Run it firm: the steady state, five years under other hiring and promotion policies, the tournament
    fee         where a law firm's pound goes; the pyramid of people; Maister's identity on real numbers; Accenture and EY
    levers      margin, rate, utilization and leverage: the Works' factors; producer prices of legal, accounting and consulting
                services against consumer prices; Accenture's utilization
    pyramid     up or out: the odds and the prize; lawyers' and paralegals' pay; Accenture's attrition and promotions
    traffic     the intermission: employment in five professional industries since 2000; their revenue in 2022
    audit       who audits America's listed companies (PCAOB Form AP); the Big Four's mix of work; Andersen
    consult     Accenture's consulting and managed services; Booz Allen and the government; listed consultancies
    law         lawyers' pay from bottom to top; the industry's revenue and prices; what software does to the pyramid (the Works)
    landscape   the Big Four's revenue and people; listed firms' revenue and five-year median pre-tax margins
    called      Frey and Osborne's 2013 probabilities against BLS employment, 2013 to 2025; this series' call
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import partnership

NAMES = {"ACN": ("Accenture", "consulting"), "BAH": ("Booz Allen Hamilton", "consulting"), "FCN": ("FTI Consulting", "consulting"),
         "HURN": ("Huron", "consulting"), "CRAI": ("CRA International", "consulting"), "ICFI": ("ICF", "consulting"),
         "EXPO": ("Exponent", "consulting"), "J": ("Jacobs", "engineering"), "ACM": ("AECOM", "engineering"),
         "TTEK": ("Tetra Tech", "engineering"), "PSN": ("Parsons", "engineering"), "KFY": ("Korn Ferry", "search"),
         "HSII": ("Heidrick & Struggles", "search"), "IT": ("Gartner", "research"), "CBZ": ("CBIZ", "accounting"),
         "HRB": ("H&R Block", "accounting")}
OCC = {"23-1011": "lawyers", "23-2011": "paralegals", "43-6012": "legal secretaries", "13-2011": "accountants and auditors",
       "13-2082": "tax preparers", "43-3031": "bookkeeping clerks", "13-1111": "management analysts", "17-1011": "architects",
       "00-0000": "all jobs"}
FO_KEYS = {"23-1011": "fo53.lawyers", "23-2011": "fo53.paralegals", "43-6012": "fo53.secretaries", "13-2011": "fo53.accountants",
           "13-2082": "fo53.tax", "43-3031": "fo53.clerks", "13-1111": "fo53.analysts", "17-1011": "fo53.architects"}
BIG4 = ("Deloitte", "PwC", "EY", "KPMG")
INDUSTRIES = {"CES6054110001": "legal services", "CES6054120001": "accounting and tax",
              "CES6054130001": "architecture and engineering", "CES6054150001": "computer systems design",
              "CES6054160001": "management consulting"}


def firm() -> partnership.Firm:
    return partnership.Firm(hires=get("wk53.hires"), years=int(get("wk53.years")), stay=get("wk53.stay") / 100,
                            promote=get("wk53.promote") / 100, retire=get("wk53.retire") / 100, hours=get("wk53.hours"),
                            rate0=get("wk53.rate0"), partner_rate=get("wk53.prate"), pay0=get("wk53.pay0"),
                            overhead=get("wk53.overhead"), demand0=get("wk53.demand") / 100, growth=get("wk53.growth") / 100,
                            cap=get("wk53.cap") / 100)


def at(s: dict, k: float):
    """The value of a monthly series at time k (keys are year + (month - 1) / 12)."""
    return next(v for kk, v in s.items() if abs(kk - k) < 1e-6)


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_pro"))

    def yavg(sid, y):
        return float(np.mean([v for k, v in f[sid].items() if y - 1e-6 <= k < y + 1 - 1e-6]))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_pro"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r
    oes: dict = collections.defaultdict(dict)
    for r in read("bls_oes"):
        oes[r["occ"]][int(r["year"])] = r
    ap: dict = collections.defaultdict(lambda: collections.defaultdict(dict))
    for r in read("pcaob_ap"):
        ap[r["measure"]][int(r["fiscal_year"])][r["network"]] = r["value"]

    # the hook: Clifford Chance
    rev, pbt, mem = get("cc53.revenue"), get("cc53.pbt"), get("cc53.members")
    R["hook"] = dict(revenue=rev, revenue24=get("cc53.revenue24"), pbt=pbt, pbt24=get("cc53.pbt24"), members=mem,
                     per_member=pbt / mem, top=get("cc53.top"), people=sum(get(k) for k in ("cc53.partners", "cc53.fee",
                                                                                           "cc53.trainees", "cc53.support")),
                     margin=100 * pbt / rev, growth=100 * (rev / get("cc53.revenue24") - 1))

    # Run it
    F = firm()
    base = F.simulate(5)
    pol = {"as before": dict(), "promote 60%": dict(promote=0.6), "promote 10%": dict(promote=0.10),
           "hire 60 a year": dict(hires=60), "hire 120 a year": dict(hires=120)}
    paths = {k: F.simulate(5, **kw) for k, kw in pol.items()}
    R["run"] = dict(base=base, paths=paths, tour=F.tournament(), levers=F.levers(base[0]), cohorts=F.cohorts(), firm=F,
                    tour_gen=F.tournament(promote=0.6), tour_tight=F.tournament(promote=0.10))

    # where the fee goes
    fee_earners = get("cc53.partners") + get("cc53.fee") + get("cc53.trainees")
    R["fee"] = dict(staff=get("cc53.staff"), other=get("cc53.other") + get("cc53.impair"), pbt=pbt, revenue=rev,
                    finance=rev - get("cc53.staff") - get("cc53.other") - get("cc53.impair") - pbt,
                    partners=get("cc53.partners"), fee=get("cc53.fee"), trainees=get("cc53.trainees"), support=get("cc53.support"),
                    fee_earners=fee_earners, leverage=(get("cc53.fee") + get("cc53.trainees")) / get("cc53.partners"),
                    rev_fee=1000 * rev / fee_earners, fee_per_member=fee_earners / mem,
                    maister=partnership.maister(pbt / rev, 1000 * rev / fee_earners, fee_earners / mem),
                    regions={k: get(f"cc53.{k}") for k in ("europe", "americas", "apac", "mideast")},
                    acn_people=get("acn53.people"), acn_rev=sec["ACN"][2026]["revenue"],
                    acn_per=1e9 * sec["ACN"][2026]["revenue"] / ((get("acn53.people") + get("acn53.people25")) / 2),
                    ey_per=1e9 * get("b453.ey") / get("b453.ey_people"),
                    usdgbp=float(np.mean([v for k, v in f["EXUSUK"].items() if 2024 + 4 / 12 - 1e-6 <= k <= 2025 + 3 / 12 + 1e-6])))

    # the levers
    def path(sid, start):
        s = f[sid]
        k0 = min(k for k in s if k >= start - 1e-6)
        return {k: 100 * v / s[k0] for k, v in s.items() if k >= start - 1e-6}
    cpi = f["CPIAUCNS"]
    def has(sr, k):
        return any(abs(kk - k) < 1e-6 for kk in sr)
    last = max(k for k in f["PCU54115411"] if has(cpi, k) and has(cpi, k - 1) and has(f["PCU54115411"], k - 1))
    R["levers"] = dict(legal=path("PCU54115411", 2006.917), cpa=path("PCU541211541211", 2006.917),
                       consult=path("PCU541610541610", 2006.917), cpi=path("CPIAUCNS", 2006.917),
                       legal96=at(f["PCU54115411"], last) / 100, cpi96=at(cpi, last) / at(cpi, 1996 + 11 / 12), last=last,
                       legal_yoy=100 * (at(f["PCU54115411"], last) / at(f["PCU54115411"], last - 1) - 1),
                       cpi_yoy=100 * (at(cpi, last) / at(cpi, last - 1) - 1), util=get("acn53.util"), works=R["run"]["levers"])

    # up or out
    def w(code, y, k="median_wage"):
        return oes[code][y][k]
    R["pyramid"] = dict(tour=R["run"]["tour"], gen=R["run"]["tour_gen"], tight=R["run"]["tour_tight"], cohorts=F.cohorts(),
                        law_med=w("23-1011", 2025), law_p10=w("23-1011", 2025, "pct10_wage"), law_p90=w("23-1011", 2025, "pct90_wage"),
                        para_med=w("23-2011", 2025), all_med=w("00-0000", 2025), attrition=get("acn53.attrition"),
                        promoted=get("acn53.promoted"), acn_people=get("acn53.people"), cravath=int(get("cr53.system")))

    # the intermission
    emp = {name: {k: v for k, v in f[sid].items() if k >= 2000} for sid, name in INDUSTRIES.items()}
    ann = {name: {y: float(np.mean([v for k, v in s.items() if int(k) == y])) for y in range(2000, 2026)} for name, s in emp.items()}
    rev22 = {"computer systems design": f["REVEF5415TAXABL"][2022] / 1000, "offices of lawyers": f["REVEF54111ALLEST"][2022] / 1000,
             "management consulting": f["REVEF54161TAXABL"][2022] / 1000, "engineering": f["REVEF54133TAXABL"][2022] / 1000,
             "accountants (CPAs)": f["REVEF541211TAXABL"][2022] / 1000, "architects": f["REVEF54131TAXABL"][2022] / 1000}
    rev98 = {"computer systems design": f["REVEF5415TAXABL"][1998] / 1000, "offices of lawyers": f["REVEF54111ALLEST"][1998] / 1000,
             "management consulting": f["REVEF54161TAXABL"][1998] / 1000, "engineering": f["REVEF54133TAXABL"][1998] / 1000,
             "accountants (CPAs)": f["REVEF541211TAXABL"][1998] / 1000, "architects": f["REVEF54131TAXABL"][1998] / 1000}
    total = f["CES6054000001"]
    R["traffic"] = dict(emp=emp, ann=ann, rev22=rev22, rev98=rev98, total_last=total[max(total)] / 1000, total00=at(total, 2000.0) / 1000,
                        last=max(total))

    # audit
    years = sorted(y for y in ap["issuers"] if y <= 2025)
    share = {y: 100 * sum(ap["issuers"][y].get(g, 0) for g in BIG4) / sum(ap["issuers"][y].values()) for y in years}
    rv, bn = ap["revenue_usd_bn"][2024], ap["issuers_revenue_1bn"][2024]
    R["audit"] = dict(issuers=ap["issuers"][2024], n=sum(ap["issuers"][2024].values()),
                      count_share=share[2024], share_path=share,
                      rev_share=100 * sum(rv.get(g, 0) for g in BIG4) / sum(rv.values()), rev_total=sum(rv.values()) / 1000,
                      rev_by={g: 100 * v / sum(rv.values()) for g, v in rv.items()},
                      big_n=sum(bn.values()), big_share=100 * sum(bn.get(g, 0) for g in BIG4) / sum(bn.values()),
                      mix={"EY": (get("b453.ey_ass"), get("b453.ey")), "PwC": (get("b453.pwc_ass"), get("b453.pwc")),
                           "KPMG": (get("b453.kpmg_audit24"), get("b453.kpmg_audit24") + get("b453.kpmg_tax24") + get("b453.kpmg_adv24"))},
                      ey_ass_people=get("b453.ey_ass_people"), ey_people=get("b453.ey_people"),
                      indicted=int(get("aa53.indicted")), reversed=int(get("aa53.reversed")))

    # consulting
    def series(tk, lo=2010):
        return {y: sec[tk][y]["revenue"] for y in sec[tk] if y >= lo and sec[tk][y].get("revenue")}
    R["consult"] = dict(acn=series("ACN"), bah=series("BAH"), consulting=get("acn53.consulting"), managed=get("acn53.managed"),
                        bookings=get("acn53.bookings"), margin=get("acn53.margin"), bah_gov=get("bah53.gov"),
                        bah_people=get("bah53.people"), bah_fall=get("bah53.fall"),
                        bah_rev=sec["BAH"][2026]["revenue"], bah_rev25=sec["BAH"][2025]["revenue"])

    # law, and the machines
    lawyers = {y: oes["23-1011"][y]["employment"] / 1000 for y in oes["23-1011"]}
    para = {y: oes["23-2011"][y]["employment"] / 1000 for y in oes["23-2011"]}
    clerks = {y: oes["43-3031"][y]["employment"] / 1000 for y in oes["43-3031"]}
    auto = {k: partnership.automate(F, 0.3, 5, keep_billing=k)[-1] for k in (False, True)}
    index = {OCC[c]: {y: 100 * oes[c][y]["employment"] / oes[c][2013]["employment"] for y in oes[c]}
             for c in ("23-1011", "23-2011", "43-6012", "43-3031")}
    R["law"] = dict(lawyers=lawyers, para=para, clerks=clerks, index=index, med=w("23-1011", 2025), p10=w("23-1011", 2025, "pct10_wage"),
                    p90=w("23-1011", 2025, "pct90_wage"), mean=w("23-1011", 2025, "mean_wage"),
                    rev22=f["REVEF54111ALLEST"][2022] / 1000, rev98=f["REVEF54111ALLEST"][1998] / 1000,
                    emp=f["CES6054110001"][max(f["CES6054110001"])] / 1000, legal96=R["levers"]["legal96"],
                    auto=auto, base5=base[-1], ey_ai=get("b453.ey_ai"), dtt_inv=get("b453.deloitte_invest"),
                    kpmg_inv=get("b453.kpmg_invest"),
                    price98_22=yavg("PCU54115411", 2022) / yavg("PCU54115411", 1998),
                    jobs98_22=yavg("CES6054110001", 2022) / yavg("CES6054110001", 1998))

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
    b4 = {"Deloitte": (get("b453.deloitte"), get("b453.deloitte_people"), "FY2026, to May"),
          "PwC": (get("b453.pwc"), get("b453.pwc_people"), "FY2026, to June"),
          "EY": (get("b453.ey"), get("b453.ey_people"), "FY2026, to June"),
          "KPMG": (get("b453.kpmg"), get("b453.kpmg_people"), "FY2025, to September")}
    R["landscape"] = dict(companies=comp_, big4=b4, big4_rev=sum(v[0] for v in b4.values()),
                          big4_people=sum(v[1] for v in b4.values()))
    # beyond America: each firm's revenue in dollars at the average of the Federal Reserve's H.10 monthly rates over its
    # fiscal year (the Filing Room's fred_banks extract)
    fx = _monthly(read("fred_banks"))

    def rate(sid, y0, m0, y1, m1):
        v = [x for k, x in fx[sid].items() if y0 + (m0 - 1) / 12 - 1e-6 <= k <= y1 + (m1 - 1) / 12 + 1e-6]
        return float(np.mean(v))

    eur25, jpy26, cny23 = rate("EXUSEU", 2025, 1, 2025, 12), rate("EXJPUS", 2025, 4, 2026, 3), rate("EXCHUS", 2023, 1, 2023, 12)
    acn_rev = sec["ACN"][max(sec["ACN"])]["revenue"]
    world = [("Capgemini (France), 2025", get("cap53.revenue") * eur25 / 1000, "Europe"),
             ("Clifford Chance (UK), to April 2025", get("cc53.revenue") * R["fee"]["usdgbp"] / 1000, "Europe"),
             ("Nomura Research Institute (Japan), to March 2026", get("nri53.revenue") / jpy26 / 1000, "Japan"),
             ("EY Hua Ming (China), 2023", get("cn53.ey") / cny23 / 1000, "China"),
             ("Lixin (China), 2023", get("cn53.lixin") / cny23 / 1000, "China")]
    R["world"] = dict(rows=world, eur25=eur25, jpy26=jpy26, cny23=cny23, cap_vs_acn=world[0][1] / acn_rev,
                      cap_people=get("cap53.people"), cap_offshore=100 * get("cap53.offshore") / get("cap53.people"),
                      nri_margin=get("nri53.margin"), nri_margin24=get("nri53.margin24"),
                      nri_fin=100 * get("nri53.fin") / get("nri53.revenue"),
                      pwc_fine=get("cn53.pwc_csrc") + get("cn53.pwc_mof"))

    # Called it?
    rows = []
    for code, key in FO_KEYS.items():
        e13, e25 = oes[code][2013]["employment"], oes[code][2025]["employment"]
        rows.append(dict(code=code, name=OCC[code], prob=get(key), e13=e13, e25=e25, change=100 * (e25 / e13 - 1)))
    rows.sort(key=lambda d: -d["prob"])
    allc = 100 * (oes["00-0000"][2025]["employment"] / oes["00-0000"][2013]["employment"] - 1)
    R["called"] = dict(rows=rows, all=allc, share=get("fo53.share"), para25=oes["23-2011"][2025]["employment"],
                       para24=oes["23-2011"][2024]["employment"], para19=oes["23-2011"][2019]["employment"],
                       para13=oes["23-2011"][2013]["employment"], prob=0.6, para_path={y: v for y, v in para.items()})
    return R


def main():
    R = results()
    print("hook", R["hook"])
    U = R["run"]
    print("run base", [(a["year"], round(a["partners"]), round(a["associates"]), round(a["util"], 3), round(a["ppp"] / 1e3))
                       for a in U["base"]])
    for k, p in U["paths"].items():
        a = p[-1]
        print("  ", k, round(a["partners"], 1), round(a["associates"]), round(a["util"], 3), round(a["revenue"] / 1e6, 1),
              round(a["ppp"] / 1e3), round(a["leverage"], 2))
    print("  tournament", {k: round(v, 3) for k, v in U["tour"].items()}, "levers", {k: round(v, 2) for k, v in U["levers"].items()})
    print("fee", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in R["fee"].items()})
    L = R["levers"]
    print("levers legal96", round(L["legal96"], 2), "cpi96", round(L["cpi96"], 2), "legal yoy", round(L["legal_yoy"], 1),
          "cpi yoy", round(L["cpi_yoy"], 1), "2006=100 last", round(at(L["legal"], L["last"])), round(L["cpa"][max(L["cpa"])]),
          round(L["consult"][max(L["consult"])]), round(at(L["cpi"], L["last"])))
    print("pyramid", {k: v for k, v in R["pyramid"].items() if k not in ("tour", "gen", "tight", "cohorts")})
    T = R["traffic"]
    print("traffic", {k: (round(v[2000]), round(v[2025])) for k, v in T["ann"].items()}, {k: round(v) for k, v in T["rev22"].items()},
          round(T["total00"], 2), round(T["total_last"], 2))
    A = R["audit"]
    print("audit", A["n"], round(A["count_share"], 1), round(A["rev_share"], 1), round(A["rev_total"], 1), A["big_n"],
          round(A["big_share"], 1), {y: round(v, 1) for y, v in A["share_path"].items()},
          {k: round(100 * a / b) for k, (a, b) in A["mix"].items()})
    C = R["consult"]
    print("consult", {y: round(v, 1) for y, v in C["acn"].items()}, {y: round(v, 2) for y, v in C["bah"].items()})
    W = R["law"]
    print("law", W["med"], W["p10"], W["p90"], round(W["rev22"]), round(W["rev98"]), round(W["emp"], 2),
          {k: (round(a["ppp"] / 1e3), round(a["revenue"] / 1e6), round(a["leverage"], 2)) for k, a in W["auto"].items()},
          round(W["base5"]["ppp"] / 1e3))
    print("landscape", [(c["name"], c["fy"], c["revenue"] and round(c["revenue"], 2), c["margin"] and round(c["margin"], 1))
                        for c in R["landscape"]["companies"]], round(R["landscape"]["big4_rev"], 1), R["landscape"]["big4_people"])
    Cl = R["called"]
    print("called", [(d["name"], d["prob"], round(d["change"])) for d in Cl["rows"]], round(Cl["all"]), Cl["para25"])


if __name__ == "__main__":
    main()

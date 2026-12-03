"""Every number in Part 54 of *Industry, Built* ("Outsourcing and Staffing"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry54.compute        # prints the film's numbers

Items:
    hook        India's exports of computer services; Infosys's year; where Cognizant's people work
    run         the Run it bid: your markup against three rivals, fixed price against time and materials, more bidders
    arbitrage   an American developer's pay against an offshore professional's cost; the rupee; the blended team
    delivery    Infosys's machine: utilization, onsite effort, contract mix, geography; attrition and promotions
    drift       the Works' delivery margin as offshore pay rises, with and without a falling rupee
    visas       the H-1B cap by fiscal year; the 2025 fee
    traffic     the intermission: computer-services exports of India and others since 2000
    bpo         call centres and back offices: business support jobs in America; the listed BPO firms
    staffing    temporary help through three recessions; agencies' gross margins; the Works' agency in a downturn
    platforms   labour platforms and facilities firms: take rates, revenue, margins
    landscape   revenue and five-year median pre-tax margins; exports by country
    called      Blinder's 2007 ranking of offshorable occupations against BLS employment, 2004 to 2025; this series' call
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import services

NAMES = {"INFY": ("Infosys", "it"), "CTSH": ("Cognizant", "it"), "EPAM": ("EPAM", "it"), "KD": ("Kyndryl", "it"),
         "DXC": ("DXC Technology", "it"), "G": ("Genpact", "bpo"), "EXLS": ("EXL", "bpo"), "CNXC": ("Concentrix", "bpo"),
         "TTEC": ("TTEC", "bpo"), "TASK": ("TaskUs", "bpo"), "RHI": ("Robert Half", "staffing"),
         "MAN": ("ManpowerGroup", "staffing"), "KELYA": ("Kelly Services", "staffing"), "KFRC": ("Kforce", "staffing"),
         "TBI": ("TrueBlue", "staffing"), "EFOR": ("Everforth (formerly ASGN)", "staffing"), "NSP": ("Insperity", "staffing"),
         "ARMK": ("Aramark", "facilities"), "ABM": ("ABM Industries", "facilities"), "UBER": ("Uber", "platform"),
         "DASH": ("DoorDash", "platform"), "UPWK": ("Upwork", "platform"), "FVRR": ("Fiverr", "platform")}
COUNTRIES = {"IND": "India", "IRL": "Ireland", "USA": "United States", "CHN": "China", "ISR": "Israel", "POL": "Poland",
             "ROU": "Romania", "PHL": "Philippines", "UKR": "Ukraine", "CRI": "Costa Rica"}
BL_KEYS = {"computer programmers": "bl54.programmers", "data entry keyers": "bl54.dataentry",
           "medical transcriptionists": "bl54.transcription", "telemarketers": "bl54.telemarketers",
           "computer systems analysts": "bl54.analysts", "billing and posting clerks": "bl54.billing",
           "bookkeeping, accounting and auditing clerks": "bl54.bookkeeping", "software developers and testers": "bl54.software",
           "accountants and auditors": "bl54.accountants", "welders, cutters, solderers and brazers": "bl54.welders",
           "bill and account collectors": "bl54.collectors", "machinists": "bl54.machinists"}


def at(s: dict, k: float):
    return next(v for kk, v in s.items() if abs(kk - k) < 1e-6)


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def delivery() -> services.Delivery:
    return services.Delivery(onsite=get("in54.onsite") / 100, offshore_rate=get("wk54.offrate"), onsite_rate=get("wk54.onrate"),
                             offshore_cost=get("wk54.offcost"), onsite_cost=get("wk54.oncost"), utilization=get("in54.util") / 100)


def agency() -> services.Agency:
    return services.Agency(pay=get("wk54.pay"), burden=get("wk54.burden") / 100, markup=get("wk54.markup") / 100,
                           fixed=get("wk54.fixed") * 1e6)


def bid(**kw) -> dict:
    base = dict(rivals=get("wk54.rivals") / 100, sigma=get("wk54.sigma") / 100, bidders=int(get("wk54.bidders")),
                cost=get("wk54.cost"), effort=get("wk54.effort"))
    base.update(kw)
    return services.auction(**base)


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_out"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_out"):
        sec[r["ticker"]][int(str(r["year_end"])[:4])] = r
    wb: dict = collections.defaultdict(dict)
    for r in read("wb_out"):
        wb[(r["indicator"], r["iso3"])][int(r["year"])] = r["value"]
    off = {r["occupation"]: r for r in read("bls_offshore")}
    ict = {c: {y: v / 1e9 for y, v in wb[("BX.GSR.CCIS.CD", c)].items()} for c in COUNTRIES}

    # the hook
    R["hook"] = dict(ind05=ict["IND"][2005], ind25=ict["IND"][2025], ind00=ict["IND"][2000], india=ict["IND"],
                     revenue=get("in54.revenue") / 1000, people=get("in54.people"), ct_people=get("ct54.people"),
                     ct_india=get("ct54.india"), ct_na=get("ct54.na"))

    # Run it
    grid = [0.10, 0.20, 0.30, 0.40, 0.50, 0.60, 0.80]
    by_markup = {m: bid(markup=m) for m in grid}
    by_bidders = {b: bid(markup=0.30, bidders=b) for b in (1, 2, 4, 8)}
    by_sigma = {s: services.best_markup(rivals=get("wk54.rivals") / 100, sigma=s, bidders=int(get("wk54.bidders")))
                for s in (0.10, 0.20, 0.30)}
    rng = np.random.default_rng(11)
    sg = get("wk54.sigma") / 100
    est = get("wk54.effort") * np.exp(rng.normal(-sg ** 2 / 2, sg, int(get("wk54.bidders"))))
    example = [dict(firm=["you", "rival A", "rival B", "rival C"][i], estimate=float(e),
                    bid=float(e * get("wk54.cost") * (1 + (0.30 if i == 0 else get("wk54.rivals") / 100)) / 1e6))
               for i, e in enumerate(est)]
    R["run"] = dict(example=example, by_markup=by_markup, by_bidders=by_bidders, by_sigma=by_sigma, base=bid(markup=0.30),
                    tm=services.time_and_materials(0.30), best=services.best_markup(rivals=get("wk54.rivals") / 100,
                                                                                  sigma=get("wk54.sigma") / 100),
                    sigma=get("wk54.sigma"), rivals=get("wk54.rivals"), bidders=int(get("wk54.bidders")),
                    price=get("wk54.cost") * get("wk54.effort") / 1e6)

    # the arbitrage
    rup = f["EXINUS"]
    y0, y1 = 2006.0, max(k for k in rup if abs(k - round(k)) < 1e-6 or True)
    r06 = float(np.mean([v for k, v in rup.items() if 2006 <= k < 2007]))
    r26 = float(np.mean([v for k, v in rup.items() if 2026 <= k < 2027]))
    us_dev = off["software developers and testers"]["median_wage_2025"]
    cost_off = 1e6 * get("in54.staffcost") / get("in54.delivery")
    D = delivery()
    R["arbitrage"] = dict(us_dev=us_dev, us_all=off["all occupations"]["median_wage_2025"], cost_per=cost_off,
                          blend=services.arbitrage(us_dev, get("wk54.offcost"), get("in54.onsite") / 100, get("wk54.oncost")),
                          rupee={k: v for k, v in rup.items() if k >= 2000}, r06=r06, r26=r26,
                          rupee_rate=100 * ((r26 / r06) ** (1 / 20) - 1), d=D.year(), gdppc_ind=wb[("NY.GDP.PCAP.CD", "IND")][2024],
                          gdppc_usa=wb[("NY.GDP.PCAP.CD", "USA")][2024],
                          ratio05=wb[("NY.GDP.PCAP.CD", "USA")][2005] / wb[("NY.GDP.PCAP.CD", "IND")][2005])
    _ = (y0, y1)

    # the delivery machine
    R["delivery"] = dict(util=get("in54.util"), util_tr=get("in54.util_tr"), onsite=get("in54.onsite"), fixed=get("in54.fixed"),
                         geo={"North America": get("in54.na"), "Europe": get("in54.europe"), "rest of the world": get("in54.row"),
                              "India": get("in54.india")},
                         people=get("in54.people"), delivery=get("in54.delivery"), rev_per=1e6 * get("in54.revenue") / get("in54.people"),
                         margin=100 * get("in54.opprofit") / get("in54.revenue"), cos=100 * get("in54.cos") / get("in54.revenue"),
                         staff=get("in54.staffcost"), subcon=get("in54.subcon"), travel=get("in54.travel"),
                         ct={"India": get("ct54.india"), "North America": get("ct54.na"), "continental Europe": get("ct54.europe"),
                             "United Kingdom": get("ct54.uk"), "elsewhere": get("ct54.other")},
                         ct_attr=get("ct54.attrition"), ct_promoted=get("ct54.promoted"), ct_people=get("ct54.people"),
                         infy_path={y: sec["INFY"][y]["revenue"] for y in sec["INFY"] if sec["INFY"][y].get("revenue")} | {2026: get("in54.revenue") / 1000},
                         ctsh_path={y: sec["CTSH"][y]["revenue"] for y in sec["CTSH"] if sec["CTSH"][y].get("revenue")})

    # margin drift
    R["drift"] = dict(flat=D.drift(10, wage=get("wk54.wage") / 100, rates=get("wk54.rates") / 100, rupee=0.0),
                      rupee=D.drift(10, wage=get("wk54.wage") / 100, rates=get("wk54.rates") / 100,
                                    rupee=R["arbitrage"]["rupee_rate"] / 100),
                      wage=get("wk54.wage"), rates=get("wk54.rates"))

    # visas
    caps = {}
    for fy in range(1992, 2027):
        caps[fy] = get("h154.cap99") if fy in (1999, 2000) else get("h154.cap01") if fy in (2001, 2002, 2003) else get("h154.cap")
    feed = D.with_(onsite_cost=D.onsite_cost + get("in54.fee") / 3).year()
    R["visas"] = dict(fee_margin=feed["margin"], base_margin=D.year()["margin"], fee_cost=feed["cost"], caps=caps, cap=get("h154.cap"), masters=get("h154.masters"), fee=get("in54.fee"),
                      ct_india=get("ct54.india"), ct_people=get("ct54.people"))

    # the intermission
    R["traffic"] = dict(ict=ict, wld=ict.get("WLD") if "WLD" in ict else {y: v / 1e9 for y, v in wb[("BX.GSR.CCIS.CD", "WLD")].items()})

    # BPO
    bs = f["CES6056140001"]
    R["bpo"] = dict(support={k: v / 1000 for k, v in bs.items() if k >= 2000}, s00=at(bs, 2000.0) / 1000, s_last=bs[max(bs)] / 1000,
                    phl=ict["PHL"], firms={tk: {y: sec[tk][y]["revenue"] for y in sec[tk] if sec[tk][y].get("revenue")}
                                           for tk in ("CNXC", "G", "EXLS", "TTEC", "TASK")})

    # staffing
    th, pay = f["TEMPHELPS"], f["PAYEMS"]
    rec = f["USREC"]
    share = {k: 100 * v / pay[k] for k, v in th.items() if k in pay}
    peaks = {}
    for a, b in ((2000.0, 2001.0), (2006.0, 2008.0), (2019.0, 2020.0)):
        k = max((kk for kk in th if a <= kk <= b), key=lambda kk: th[kk])
        peaks[k] = th[k]
    troughs = {}
    for a, b in ((2001.0, 2003.0), (2008.0, 2010.0), (2020.0, 2021.0)):
        k = min((kk for kk in th if a <= kk <= b), key=lambda kk: th[kk])
        troughs[k] = th[k]
    A = agency()
    path = [60e6, 62e6, 57e6, 46e6, 44e6, 50e6, 56e6]
    R["staffing"] = dict(temp={k: v / 1000 for k, v in th.items()}, share=share, rec={k: v for k, v in rec.items() if k >= 1990},
                         peaks=peaks, troughs=troughs, last=th[max(th)] / 1000, peak22=max(v for k, v in th.items() if k >= 2021) / 1000,
                         rh_gm=get("rh54.gm"), rh_sga=get("rh54.sga"), mp_gm=get("mp54.gm"),
                         rhi={y: sec["RHI"][y]["revenue"] for y in sec["RHI"] if y >= 2015 and sec["RHI"][y].get("revenue")},
                         man={y: sec["MAN"][y]["revenue"] for y in sec["MAN"] if y >= 2015 and sec["MAN"][y].get("revenue")},
                         cycle=A.cycle(path), agency=A)

    # platforms and facilities
    def m5(tk):
        ys = sorted(sec.get(tk, {}))
        yy = ys[-1]
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys
              if yy - 4 <= y <= yy and sec[tk][y].get("pretax") is not None and sec[tk][y].get("revenue")]
        return float(np.median(ms)) if len(ms) >= 3 else None
    b2 = f["CES6056170001"]
    R["platforms"] = dict(gsv=get("up54.gsv"), take=get("up54.take"), uber={y: sec["UBER"][y]["revenue"] for y in sec["UBER"] if y >= 2017},
                          dash={y: sec["DASH"][y]["revenue"] for y in sec["DASH"] if y >= 2019},
                          armk=sec["ARMK"][max(sec["ARMK"])]["revenue"], abm=sec["ABM"][max(sec["ABM"])]["revenue"],
                          armk_m=m5("ARMK"), abm_m=m5("ABM"), buildings=b2[max(b2)] / 1000)

    # landscape
    comp_ = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(sec.get(tk, {}))
        if not ys:
            continue
        yy = ys[-1]
        rev = sec[tk][yy].get("revenue")
        if tk == "INFY":
            yy, rev = 2026, get("in54.revenue") / 1000
        comp_.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=rev, margin=m5(tk)))
    R["landscape"] = dict(kd={y: sec["KD"][y]["revenue"] for y in sec["KD"] if sec["KD"][y].get("revenue")},
                          dxc={y: sec["DXC"][y]["revenue"] for y in sec["DXC"] if sec["DXC"][y].get("revenue") and y >= 2018},
                          nsp={y: sec["NSP"][y]["revenue"] for y in sec["NSP"] if sec["NSP"][y].get("revenue")},
                          companies=comp_, wit=get("wi54.revenue") / 1000,
                          exports={c: (COUNTRIES[c], ict[c].get(2025) or ict[c].get(2024)) for c in COUNTRIES})

    # beyond America: the largest staffing, call-centre and IT-services firms abroad, in dollars at the average of the Federal
    # Reserve's H.10 monthly rates over each fiscal year (the Filing Room's fred_banks extract)
    fx = _monthly(read("fred_banks"))

    def rate(sid, y0, m0, y1, m1):
        return float(np.mean([x for k, x in fx[sid].items() if y0 + (m0 - 1) / 12 - 1e-6 <= k <= y1 + (m1 - 1) / 12 + 1e-6]))

    eur25, jpy26, cny25 = rate("EXUSEU", 2025, 1, 2025, 12), rate("EXJPUS", 2025, 4, 2026, 3), rate("EXCHUS", 2025, 1, 2025, 12)
    man = sec["MAN"][max(sec["MAN"])]["revenue"]
    R["world"] = dict(rows=[("Randstad (Netherlands), 2025", get("rand54.revenue") * eur25 / 1000, "Europe"),
                            ("Recruit (Japan), to March 2026", get("rec54.revenue") * 1000 / jpy26 / 1000, "Japan"),
                            ("ManpowerGroup (US), 2025", man, "America"),
                            ("Teleperformance (France), 2025", get("tp54.revenue") * eur25 / 1000, "Europe"),
                            ("Chinasoft International (China), 2025", get("csi54.revenue") / cny25 / 1000, "China")],
                      eur25=eur25, jpy26=jpy26, cny25=cny25, rec_staffing=get("rec54.staffing") * 1000 / jpy26 / 1000,
                      talent=get("rand54.talent"), csi_people=get("csi54.people"), csi_top5=get("csi54.top5"))

    # Called it?
    rows = []
    for name, key in BL_KEYS.items():
        o = off[name]
        rows.append(dict(name=name, index=get(key), e04=o["employment_2004"], e25=o["employment_2025"],
                         change=100 * (o["employment_2025"] / o["employment_2004"] - 1), wage=o["median_wage_2025"]))
    rows.sort(key=lambda d: -d["index"])
    allr = off["all occupations"]
    rpe26, rpe22 = 1e6 * get("in54.revenue") / get("in54.people"), 1e6 * get("in54.revenue22") / get("in54.people22")
    R["extra"] = dict(pay={k: off[k]["median_wage_2025"] for k in ("software developers and testers", "computer systems analysts",
                                                                     "computer programmers", "computer support specialists",
                                                                     "customer service representatives")},
                      cust04=off["customer service representatives"]["employment_2004"],
                      cust25=off["customer service representatives"]["employment_2025"],
                      util_point=1e6 * get("in54.revenue") / get("in54.util"),
                      acn_per=1e9 * (get("acn53.consulting") + get("acn53.managed")) / ((get("acn53.people") + get("acn53.people25")) / 2),
                      ctsh_m=100 * sec["CTSH"][2025]["opinc"] / sec["CTSH"][2025]["revenue"],
                      infy_m=100 * get("in54.opprofit") / get("in54.revenue"),
                      ind_share05=100 * ict["IND"][2005] / wb[("BX.GSR.CCIS.CD", "WLD")][2005] * 1e9,
                      ind_share24=100 * ict["IND"][2024] / wb[("BX.GSR.CCIS.CD", "WLD")][2024] * 1e9,
                      temp_share_peak=max(v for k, v in share.items() if k >= 1990), temp_share_last=share[max(share)],
                      temp_share_peak_at=max((k for k in share if k >= 1990), key=lambda k: share[k]))
    R["called"] = dict(rpe26=rpe26, rpe22=rpe22, rpe_growth=100 * ((rpe26 / rpe22) ** 0.25 - 1),
                       rev_growth=100 * ((get("in54.revenue") / get("in54.revenue22")) ** 0.25 - 1),
                       people_growth=100 * ((get("in54.people") / get("in54.people22")) ** 0.25 - 1), rows=rows, all=100 * (allr["employment_2025"] / allr["employment_2004"] - 1), lo=get("bl54.lo"),
                       hi=get("bl54.hi"), cust=off["customer service representatives"], support=off["computer support specialists"],
                       temp_last=R["staffing"]["last"], prob=0.7)
    return R


def main():
    R = results()
    print("hook", {k: v for k, v in R["hook"].items() if k != "india"})
    U = R["run"]
    print("run", {m: (round(a["win_rate"], 3), round(a["margin_on_wins"], 3), round(a["loss_share"], 3), round(a["profit_per_bid"], 4))
                  for m, a in U["by_markup"].items()})
    print("  bidders", {b: (round(a["win_rate"], 3), round(a["margin_on_wins"], 3), round(a["winner_error"], 3)) for b, a in U["by_bidders"].items()})
    print("  sigma", U["by_sigma"], "tm", U["tm"], "best", U["best"])
    A = R["arbitrage"]
    print("arbitrage", {k: (round(v, 1) if isinstance(v, float) else v) for k, v in A.items() if k not in ("rupee", "blend", "d")}, A["blend"], A["d"])
    D = R["delivery"]
    print("delivery", {k: v for k, v in D.items() if k not in ("infy_path", "ctsh_path")})
    print("drift", [round(a["margin"], 3) for a in R["drift"]["flat"]], [round(a["margin"], 3) for a in R["drift"]["rupee"]])
    print("visas", {k: v for k, v in R["visas"].items() if k != "caps"})
    B = R["bpo"]
    print("bpo", round(B["s00"], 2), round(B["s_last"], 2), {k: {y: round(v, 2) for y, v in d.items() if y >= 2021} for k, d in B["firms"].items()})
    S = R["staffing"]
    print("staffing", {round(k, 2): v for k, v in S["peaks"].items()}, {round(k, 2): v for k, v in S["troughs"].items()}, S["last"], S["peak22"],
          [(round(a["revenue"] / 1e9, 2), round(100 * a["op_margin"], 1)) for a in S["cycle"]])
    print("platforms", {k: v for k, v in R["platforms"].items() if k not in ("uber", "dash")})
    print("landscape", [(c["name"], c["fy"], c["revenue"] and round(c["revenue"], 2), c["margin"] and round(c["margin"], 1))
                        for c in R["landscape"]["companies"]], R["landscape"]["exports"])
    Cl = R["called"]
    print("called", [(d["name"], d["index"], round(d["change"])) for d in Cl["rows"]], round(Cl["all"]))


if __name__ == "__main__":
    main()

"""Every number in Part 58 of *Industry, Built* ("The Giants"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry58.compute        # prints the film's numbers

Items:
    hook        Meta's two segments, 2020-2025: what the apps earned and what Reality Labs lost
    run         the Works' group: five businesses standing alone, and pooled under four rules; outside money's price and
                the head office's knowledge varied
    amazon      Amazon's segments: operating income and additions to long-lived assets, 2020-2025
    discount    the measured diversification discount and the part selection explains (Economics, Built's ``org``)
    berkshire   Berkshire's segments, 2023-2025: pre-tax earnings against capital spending; its float
    tech        Alphabet's, Microsoft's, Alibaba's and Sony's segments; each group's share of profit from its largest
    groups      pyramids: a family's claim and control down a chain of 50% holdings; Samsung's divisions
    capital     what the giants did with their operating cash in their latest year; Apple's buybacks since 2013
    breakups    GE's four businesses before the break-up, Honeywell's before its own, and the spin-offs' dates
    called      GE's 2021 plan and Honeywell's 2025 plan against what happened; this series' call on Reality Labs
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.economics.agora import org
from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import group

NAMES = {"FamilyOfAppsMember": "Family of Apps", "RealityLabsMember": "Reality Labs",
         "NorthAmericaSegmentMember": "North America", "InternationalSegmentMember": "International",
         "AmazonWebServicesSegmentMember": "AWS", "GoogleServicesMember": "Google Services", "GoogleCloudMember": "Google Cloud",
         "AllOtherSegmentsMember": "Other Bets", "ProductivityAndBusinessProcessesMember": "Productivity and Business",
         "IntelligentCloudMember": "Intelligent Cloud", "MorePersonalComputingMember": "Personal Computing",
         "BerkshireHathawayInsuranceGroupMember": "insurance", "BurlingtonNorthernSantaFeCorporationMember": "BNSF railroad",
         "BerkshireHathawayEnergyCompanyMember": "BHE energy", "ManufacturingBusinessesMember": "manufacturing",
         "ServiceAndRetailingBusinessesMember": "service and retailing", "McLaneCompanyMember": "McLane distribution",
         "PilotTravelCentersLLCMember": "Pilot travel centers", "AerospaceSegmentMember": "Aerospace",
         "HealthCareSegment1Member": "HealthCare", "RenewableEnergySegmentMember": "Renewable Energy", "PowerSegmentMember": "Power",
         "AerospaceTechnologiesMember": "Aerospace", "IndustrialAutomationMember": "Industrial Automation",
         "BuildingAutomationMember": "Building Automation", "EnergyAndSustainabilitySolutionsMember": "Energy and Sustainability",
         "GameAndNetworkServicesMember": "games", "MusicMember": "music", "PicturesMember": "pictures",
         "EntertainmentTechnologyAndServicesMember": "TVs, cameras and phones", "ImagingAndSensingSolutionsMember": "image sensors",
         "AlibabaChinaE-CommerceGroupMember": "China e-commerce", "CloudIntelligenceGroupMember": "cloud",
         "AlibabaInternationalDigitalCommerceGroupMember": "international commerce"}


def segments() -> dict:
    """{ticker: {segment name: {item: {year: value}}}}; year is the fiscal year's end year."""
    out: dict = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(dict)))
    for r in read("sec_segments"):
        name = NAMES.get(r["segment"])
        if name is None:
            continue
        if r["ticker"] == "BABA" and name == "Other Bets":
            continue
        out[r["ticker"]][name][r["item"]][int(str(r["year_end"])[:4])] = float(r["value"])
    return out


def giants() -> dict:
    """{ticker: {year: row}} from the SEC company facts, the fiscal year's end year."""
    out: dict = collections.defaultdict(dict)
    for r in read("sec_giants"):
        out[r["ticker"]][int(str(r["year_end"])[:4])] = {k: (float(v) if v not in ("", None) else None) for k, v in r.items()
                                                       if k not in ("ticker", "year_end", "currency")}
    return out


def units():
    """The Works' five businesses with the Register's returns."""
    pick = {"soap brands": "wk58.soap.a", "cloud": "wk58.cloud.a", "steel mill": "wk58.steel.a", "drug lab": "wk58.drug.a",
            "hotels": "wk58.hotel.a"}
    return group.example_group(**{n: {"a": get(k) / 100} for n, k in pick.items()})


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    S, G = segments(), giants()
    yrs = range(2020, 2026)

    # Meta
    foa, rl = S["META"]["Family of Apps"]["opinc"], S["META"]["Reality Labs"]["opinc"]
    R["hook"] = dict(foa={y: foa[y] for y in yrs}, rl={y: rl[y] for y in yrs}, rl_cum=-sum(rl[y] for y in yrs),
                     foa_cum=sum(foa[y] for y in yrs), rl_rev25=S["META"]["Reality Labs"]["revenue"][2025],
                     foa25=foa[2025], rl25=rl[2025], rl20=rl[2020], rl26=get("meta58.rl26"))

    # the Works' group
    U = units()
    r_, w_, h_, n_ = get("wk58.r") / 100, get("wk58.wedge") / 100, get("wk58.head"), get("wk58.noise")
    runs = {k: group.run(U, k, r=r_, wedge=w_, head=h_) for k in ("alone", "pick", "socialist", "empire")}
    R["run"] = dict(units=[dict(name=u.name, capital=u.capital, cash=u.cash_yield * u.capital, a=u.a, s=u.s,
                                best=group.best(u, r_)) for u in U],
                    value={k: v["value"] for k, v in runs.items()}, invested={k: v["invested"] for k, v in runs.items()},
                    by_unit={k: v["by_unit"] for k, v in runs.items()}, paid={k: v["paid_out"] for k, v in runs.items()},
                    borrowed={k: v["borrowed"] for k, v in runs.items()},
                    wedge={w: group.compare(U, r=r_, wedge=w, head=h_) for w in (0.0, 0.02, 0.05, 0.10)},
                    noise={n: group.run(U, "pick", r=r_, wedge=w_, head=h_, noise=n)["value"] for n in (0.0, 0.25, 0.5, 1.0)},
                    noisy=group.run(U, "pick", r=r_, wedge=w_, head=h_, noise=n_)["value"],
                    r=r_, wedge_=w_, head=h_)

    # Amazon
    am = S["AMZN"]
    R["amazon"] = dict(opinc={n: {y: am[n]["opinc"][y] for y in yrs} for n in ("North America", "International", "AWS")},
                       capex={n: {y: am[n]["capex"][y] for y in yrs} for n in ("North America", "International", "AWS")},
                       rev={n: am[n]["revenue"][2025] for n in ("North America", "International", "AWS")})
    a = R["amazon"]
    a["aws_share25"] = 100 * a["opinc"]["AWS"][2025] / sum(a["opinc"][n][2025] for n in a["opinc"])
    a["aws_rev_share25"] = 100 * a["rev"]["AWS"] / sum(a["rev"].values())
    a["aws_capex_share25"] = 100 * a["capex"]["AWS"][2025] / sum(a["capex"][n][2025] for n in a["capex"])
    a["intl_loss22"] = a["opinc"]["International"][2022]

    # the discount: selection against a true effect (Economics, Built Part 62)
    base = org.conglomerates()
    none = org.conglomerates(true_effect=0.0)
    R["discount"] = dict(measured=100 * base["discount"], before=100 * base["before"], true=100 * base["true_effect"],
                         measured_none=100 * none["discount"], share=100 * base["share_diversified"])

    # Berkshire
    b = S["BRK"]
    segs = ("insurance", "BNSF railroad", "BHE energy", "manufacturing", "service and retailing", "Pilot travel centers",
            "McLane distribution")
    R["berkshire"] = dict(pretax={n: b[n]["pretax"].get(2025) for n in segs}, capex={n: b[n]["capex"].get(2025) for n in segs},
                          rev={n: b[n]["revenue"].get(2025) for n in segs}, float25=get("bk45.float25"),
                          people=get("brk58.people"), pretax3={n: sum(b[n]["pretax"].get(y, 0) for y in (2023, 2024, 2025))
                                                               for n in segs},
                          capex3={n: sum(b[n]["capex"].get(y, 0) for y in (2023, 2024, 2025)) for n in segs},
                          ocf25=G["BRK"][2025]["ocf"], capex25=G["BRK"][2025]["capex"])

    # technology groups and two others
    go = S["GOOGL"]
    R["tech"] = dict(goog={n: {y: go[n]["opinc"][y] for y in yrs} for n in ("Google Services", "Google Cloud", "Other Bets")},
                     goog_rev25={n: go[n]["revenue"][2025] for n in ("Google Services", "Google Cloud", "Other Bets")},
                     msft={n: S["MSFT"][n]["opinc"][2026] for n in ("Productivity and Business", "Intelligent Cloud",
                                                                    "Personal Computing")},
                     baba={n: S["BABA"][n]["ebita"][2026] for n in ("China e-commerce", "cloud", "international commerce")},
                     baba_rev={n: S["BABA"][n]["revenue"][2026] for n in ("China e-commerce", "cloud", "international commerce")},
                     sony={n: S["SONY"][n]["opinc"][2026] for n in ("games", "music", "pictures", "TVs, cameras and phones",
                                                                    "image sensors")},
                     sony_rev={n: S["SONY"][n]["revenue"][2026] for n in ("games", "music", "pictures",
                                                                          "TVs, cameras and phones", "image sensors")})
    t = R["tech"]
    t["bets_cum"] = -sum(t["goog"]["Other Bets"][y] for y in yrs)
    baba_other = [float(r["value"]) for r in read("sec_segments") if r["ticker"] == "BABA" and r["segment"] == "AllOtherSegmentsMember"
                  and r["item"] == "ebita" and str(r["year_end"]).startswith("2026")]
    t["baba_other"] = baba_other[0] if baba_other else None

    def top_share(d):
        pos = {k: v for k, v in d.items() if v > 0}
        k = max(pos, key=pos.get)
        return k, 100 * pos[k] / sum(d.values())
    R["shares"] = {"Meta": top_share({"Family of Apps": foa[2025], "Reality Labs": rl[2025]}),
                   "Alphabet": top_share({k: v[2025] for k, v in t["goog"].items()}),
                   "Amazon": top_share({k: v[2025] for k, v in a["opinc"].items()}),
                   "Microsoft": top_share(t["msft"]),
                   "Alibaba": top_share({**t["baba"], "all others": t["baba_other"] or 0.0}),
                   "Sony": top_share(t["sony"]),
                   "Berkshire": top_share({k: v for k, v in R["berkshire"]["pretax"].items() if v is not None})}

    # pyramids
    s_ = get("wk58.stake") / 100
    R["groups"] = dict(levels={k: group.pyramid([s_] * k) for k in (1, 2, 3, 4)}, stake=s_,
                       ds=get("samsung.ds_op.q3_2026"), mx=get("samsung.mx_op.q3_2026"))

    # capital allocation, latest fiscal year
    cap = {}
    for tic in ("AAPL", "MSFT", "GOOGL", "META", "AMZN", "NVDA", "BRK"):
        y = max(G[tic])
        row = G[tic][y]
        cap[tic] = dict(year=y, ocf=row["ocf"], capex=row["capex"] or 0.0, buybacks=row["buybacks"] or 0.0,
                        dividends=row["dividends"] or 0.0, acquisitions=row["acquisitions"] or 0.0)
    aapl = G["AAPL"]
    R["capital"] = dict(latest=cap, aapl_bb={y: aapl[y]["buybacks"] for y in aapl if y >= 2013 and aapl[y]["buybacks"]},
                        brk_bb={y: G["BRK"][y]["buybacks"] for y in G["BRK"] if y >= 2018})
    c = R["capital"]
    c["aapl_bb_cum"] = sum(c["aapl_bb"].values())
    c["aapl_years"] = (min(c["aapl_bb"]), max(c["aapl_bb"]))

    # break-ups
    ge = S["GE"]
    R["breakups"] = dict(ge_rev={n: ge[n]["revenue"][2022] for n in ("Aerospace", "HealthCare", "Renewable Energy", "Power")},
                         hon={n: (S["HON"][n]["revenue"][2025], S["HON"][n]["opinc"][2025])
                              for n in ("Aerospace", "Industrial Automation", "Building Automation", "Energy and Sustainability")},
                         spins=[("Hilton", "Park Hotels & Resorts", 2017),
                                ("Danaher", "Fortive", int(get("dhr58.fortive"))), ("Danaher", "Envista", int(get("dhr58.envista"))),
                                ("GE", "GE HealthCare", int(get("ge.hc"))), ("Danaher", "Veralto", int(get("dhr58.veralto"))),
                                ("GE", "GE Vernova", int(get("ge.vernova"))), ("Holcim", "Amrize", int(get("amrz.spinoff"))),
                                ("Sony", "Sony Financial Group", int(get("sony58.fin"))),
                                ("Honeywell", "Solstice Advanced Materials", int(get("hon58.solstice"))),
                                ("FedEx", "FedEx Freight", 2026), ("Honeywell", "Honeywell Aerospace", int(get("hon58.aero")))])
    R["breakups"]["spins"].sort(key=lambda x: x[2])
    R["breakups"]["ge_total"] = sum(R["breakups"]["ge_rev"].values())

    # Called it?
    R["called"] = dict(ge_plan=(int(get("ge58.plan.hc")), int(get("ge58.plan.power"))), ge_done=("3 January 2023", "2 April 2024"),
                       hon_plan=int(get("hon58.plan")), hon_done="29 June 2026", rl26=get("meta58.rl26"),
                       rl9m=get("meta58.rl9m"), rl25=-rl[2025], rl24=-rl[2024], prob=get("wk58.call") / 100)
    return R


def main():
    R = results()
    H = R["hook"]
    print("hook", {k: v for k, v in H.items() if k not in ("foa", "rl")})
    print("  rl", {y: round(v, 1) for y, v in H["rl"].items()}, "foa", {y: round(v, 1) for y, v in H["foa"].items()})
    U = R["run"]
    print("run", {k: round(v, 1) for k, v in U["value"].items()}, "paid", {k: round(v, 1) for k, v in U["paid"].items()})
    print("  invested", {k: [round(x, 1) for x in v] for k, v in U["invested"].items()})
    print("  wedge", {w: {k: round(v, 1) for k, v in d.items()} for w, d in U["wedge"].items()})
    print("  noise", {n: round(v, 1) for n, v in U["noise"].items()})
    A = R["amazon"]
    print("amazon", {k: round(v, 1) for k, v in A.items() if not isinstance(v, dict)})
    print("  opinc", {n: {y: round(v, 1) for y, v in d.items()} for n, d in A["opinc"].items()})
    print("  capex", {n: {y: round(v, 1) for y, v in d.items()} for n, d in A["capex"].items()})
    print("discount", {k: round(v, 1) for k, v in R["discount"].items()})
    B = R["berkshire"]
    print("berkshire", {k: (round(v, 1) if v else v) for k, v in B["pretax"].items()}, {k: (round(v, 1) if v else v) for k, v in B["capex"].items()})
    print("  3y", {k: (round(B["pretax3"][k], 1), round(B["capex3"][k], 1)) for k in B["pretax3"]}, B["float25"], B["ocf25"], B["capex25"])
    T = R["tech"]
    print("tech goog", {n: {y: round(v, 1) for y, v in d.items()} for n, d in T["goog"].items()}, round(T["bets_cum"], 1))
    print("  msft", T["msft"], "baba", T["baba"], T["baba_other"], "sony", T["sony"])
    print("shares", {k: (n, round(v)) for k, (n, v) in R["shares"].items()})
    print("groups", R["groups"])
    print("capital", {k: {kk: (round(vv, 1) if isinstance(vv, float) else vv) for kk, vv in v.items()} for k, v in R["capital"]["latest"].items()})
    print("  aapl", round(R["capital"]["aapl_bb_cum"]), R["capital"]["aapl_years"], "brk", R["capital"]["brk_bb"])
    print("breakups", {k: round(v, 1) for k, v in R["breakups"]["ge_rev"].items()}, R["breakups"]["hon"])
    print("called", R["called"])


if __name__ == "__main__":
    main()

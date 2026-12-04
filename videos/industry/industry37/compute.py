"""Every number in Part 37 of *Industry, Built* ("Cloud and Data Centres"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry37.compute        # prints the film's numbers; writes .cache/industry37/computed.json

Items:
    hook        AWS from a web-services sideline to most of Amazon's profit; the three clouds now
    run         the Run it region: capacity a year ahead, buffer against profit, lost customers and empty halls (the Works)
    hall        what a megawatt costs and where a cloud dollar goes; server lives
    pooling     why the big get cheaper: many customers' peaks pooled
    clouds      the three hyperscalers' revenue, margins, growth and backlogs
    capex       the spending race: capital expenditure, depreciation and free cash flow
    traffic     the intermission's series: data-centre construction, hosting prices and jobs
    landlords   colocation and wholesale: Equinix and Digital Realty; a landlord's yield
    power       electricity: the forecasts, the estimates, the nuclear deals, CoreWeave
    ai          the AI hall in the Works: dearer servers and rent; margins by the chips' life and by price
    landscape   the companies by revenue and margin
    beyond      the leaders outside America, latest year in dollars (Alibaba Cloud, GDS, Nebius, SAKURA internet, Sify)
    called      the EPA's 2007 and LBNL's 2016 forecasts against the estimates; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import cloud as cw

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry37"

NAMES = {"AMZN": ("Amazon", "cloud"), "GOOGL": ("Alphabet", "cloud"), "MSFT": ("Microsoft", "cloud"), "ORCL": ("Oracle", "cloud"),
         "META": ("Meta", "builder"), "CRWV": ("CoreWeave", "cloud"), "EQIX": ("Equinix", "landlord"), "DLR": ("Digital Realty", "landlord"),
         "IRM": ("Iron Mountain", "landlord"), "APLD": ("Applied Digital", "landlord"), "DELL": ("Dell", "equipment"),
         "SMCI": ("Super Micro", "equipment"), "HPE": ("HPE", "equipment"), "VRT": ("Vertiv", "equipment"), "ANET": ("Arista", "equipment"),
         "CSCO": ("Cisco", "equipment"), "CIEN": ("Ciena", "equipment"), "AKAM": ("Akamai", "network"), "NET": ("Cloudflare", "network"),
         "CEG": ("Constellation", "power"), "VST": ("Vistra", "power")}


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        by[r["series"]][str(r["month"])] = r["value"]
    return by


def _ym(p: str) -> float:
    return int(p[:4]) + (int(p[5:7]) - 0.5) / 12


def _fy(end: str) -> int:
    y, m = int(end[:4]), int(end[5:7])
    return y - 1 if m <= 4 else y


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_cloud"))
    dc = _monthly(read("census_dc"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_cloud"):
        if not r.get("revenue") or r["currency"] != "USD":
            continue
        sec[r["ticker"]][_fy(str(r["year_end"]))] = r
    last = {t: max(d) for t, d in sec.items()}

    def g(t, item, y=None):
        y = last[t] if y is None else y
        return sec[t][y].get(item) if y in sec[t] else None

    # the hook
    R["hook"] = dict(aws={2013: get("am37.aws13"), 2015: get("am37.aws15"), 2023: get("am37.aws23"), 2024: get("am37.aws24"),
                          2025: get("am37.aws25")},
                     awsop={2015: get("am37.awsop15"), 2023: get("am37.awsop23"), 2024: get("am37.awsop24"), 2025: get("am37.awsop25")},
                     seg15=get("am37.seg15"), op25=get("am37.op25"), cloud25=get("go37.cloud25"), azure=get("ms36.azure"),
                     ms_cloud=get("ms36.cloud"), q3=get("am37.q3"), q3op=get("am37.q3op"), amzn15=sec["AMZN"][2015]["revenue"],
                     amzn25=sec["AMZN"][2025]["revenue"])

    # Run it
    Rg = cw.Region(growth=get("wk37.growth"), sigma=get("wk37.sigma"), revenue_mw=get("wk37.rev") * 1e6, hall_mw=get("wk37.hall") * 1e6,
                   servers_mw=get("wk37.servers") * 1e6, opex_mw=get("wk37.opex") * 1e6, power_price=get("wk37.power"),
                   pue=get("wk37.pue"), leave=get("wk37.leave"), max_util=get("wk37.maxutil"))
    sweep = Rg.sweep(paths=400)
    best = max(sweep, key=lambda b: sweep[b]["profit"])
    keep = lambda y: {k: v for k, v in y.items() if k != "one"}  # noqa: E731
    R["run"] = dict(region=dict(demand0=Rg.demand0, capacity0=Rg.capacity0, growth=Rg.growth, sigma=Rg.sigma, rev=Rg.revenue_mw,
                                hall=Rg.hall_mw, servers=Rg.servers_mw, life=Rg.server_life, opex=Rg.opex_mw, power=Rg.power_price,
                                pue=Rg.pue, leave=Rg.leave, max_util=Rg.max_util, years=Rg.years),
                    sweep={b: keep(v) for b, v in sweep.items()}, best=best,
                    paths={b: sweep[b]["one"] for b in (-0.15, best, 0.4)},
                    life={life: keep(Rg.with_(server_life=life).simulate(best, 400)) for life in (4, 5, 6)},
                    dollar=Rg.dollar(0.75))

    # the hall and the dollar
    R["hall"] = dict(dollar=Rg.dollar(0.75), hall=Rg.hall_mw, servers=Rg.servers_mw, life=Rg.server_life,
                     amzn_cost=get("am37.lifecost"), goog_life=get("go37.life"),
                     by_util={u: Rg.dollar(u) for u in (0.5, 0.65, 0.75, 0.9)},
                     margins=dict(aws={2023: get("am37.awsop23") / get("am37.aws23"), 2024: get("am37.awsop24") / get("am37.aws24"),
                                       2025: get("am37.awsop25") / get("am37.aws25")},
                                  gc={2023: get("go37.cop23") / get("go37.cloud23"), 2024: get("go37.cop24") / get("go37.cloud24"),
                                      2025: get("go37.cop25") / get("go37.cloud25")}))

    # pooling
    R["pooling"] = {n: cw.pooling(n) for n in (1, 3, 10, 30, 100, 300, 1000, 3000, 10000)}

    # the clouds
    R["clouds"] = dict(aws={2023: get("am37.aws23"), 2024: get("am37.aws24"), 2025: get("am37.aws25")},
                       awsop={2023: get("am37.awsop23"), 2024: get("am37.awsop24"), 2025: get("am37.awsop25")},
                       gc={2023: get("go37.cloud23"), 2024: get("go37.cloud24"), 2025: get("go37.cloud25")},
                       gcop={2023: get("go37.cop23"), 2024: get("go37.cop24"), 2025: get("go37.cop25")},
                       q3=dict(aws=get("am37.q3"), awsop=get("am37.q3op"), gc=get("go37.q3"), aws_prev=get("am37.q3prev"),
                               awsop_prev=get("am37.q3opprev"), gc_prev=get("go37.q3prev"), gcop=get("go37.q3op"), gcop_prev=get("go37.q3opprev")),
                       backlog=dict(google=get("go37.backlog"), microsoft=get("ms36.rpo"), oracle=get("or36.rpo")),
                       ms_cloud=get("ms36.cloud"), azure=get("ms36.azure"))

    # capital spending
    cap = {}
    for t in ("AMZN", "MSFT", "GOOGL", "META", "ORCL"):
        cap[NAMES[t][0]] = {y: sec[t][y]["capex"] for y in sorted(sec[t]) if y >= 2015 and sec[t][y].get("capex")}
    R["capex"] = dict(by=cap, total={y: sum(v.get(y, 0) for v in cap.values()) for y in range(2015, 2026)},
                      intensity={NAMES[t][0]: dict(ratio=sec[t][last[t]]["capex"] / sec[t][last[t]]["revenue"], fy=last[t])
                                 for t in ("AMZN", "MSFT", "GOOGL", "META", "ORCL")},
                      amzn_cash=dict(c24=get("am37.capex24"), c25=get("am37.capex25"), fcf25=get("am37.fcf25")),
                      fcf={NAMES[t][0]: {y: (sec[t][y].get("ocf") or 0) - (sec[t][y].get("capex") or 0) for y in sorted(sec[t]) if y >= 2019}
                           for t in ("AMZN", "GOOGL", "META", "MSFT")})

    # the intermission
    dcm = {_ym(m): v / 1e3 for m, v in dc["data_center"].items()}
    off = {_ym(m): v / 1e3 for m, v in dc["office"].items() if m >= "2014-01"}
    R["traffic"] = dict(dc=dcm, office=off, ppi={_ym(m): v for m, v in f["PCU518210518210"].items()},
                        cpi={_ym(m): 100 * v / f["CPIAUCNS"]["2000-12"] for m, v in f["CPIAUCNS"].items() if m >= "2000-12"},
                        jobs={_ym(m): v for m, v in f["CES5051800001"].items()},
                        elec={_ym(m): v for m, v in f["APU000072610"].items() if m >= "2000-01"})

    # landlords
    R["landlords"] = dict(ibx=get("eq37.ibx"), ix=get("eq37.ix"), eq_rev=g("EQIX", "revenue"), eq_op=g("EQIX", "operating_income"),
                          dlr=get("dl37.dcs"), small=(get("dl37.small.sf"), get("dl37.small.rent")), big=(get("dl37.big.sf"), get("dl37.big.rent")),
                          pipe=get("dl37.pipe"), dl_rev=g("DLR", "revenue"),
                          colo=cw.colo(cost_mw=get("wk37.hall") * 1e6, rent_kw_month=get("wk37.rent"), occupancy=get("wk37.occ"),
                                       opex_share=get("wk37.opexshare")),
                          colo_by_rent={k: cw.colo(cost_mw=get("wk37.hall") * 1e6, rent_kw_month=k, occupancy=get("wk37.occ"),
                                                   opex_share=get("wk37.opexshare"))["yield_"] for k in (120, 150, 180, 240)})

    # power
    R["power"] = dict(epa06=get("ep37.kwh06"), epa11=get("ep37.kwh11"), lb14=get("lb37.kwh14"), lb20=get("lb37.kwh20"), lb17=get("lb37.twh17"),
                      lb24=get("lb37.twh24"), share24=get("lb37.share24"), lb28=get("lb37.twh28"), lb30=get("lb37.twh30"),
                      share06=get("ep37.share06"), share14=get("lb37.share14"), share30=get("lb37.share30"), lo30=get("lb37.lo30"),
                      hi30=get("lb37.hi30"), cw={2023: get("cw37.mw23"), 2024: get("cw37.mw24"), 2025: get("cw37.mw25")}, cw_contract=get("cw37.contracted"),
                      cw_msft=get("cw37.msft"), cw_rev=g("CRWV", "revenue"), cw_ni=g("CRWV", "profit"), cw_debt=g("CRWV", "debt"),
                      cw_capex=g("CRWV", "capex"), ceg_rev=g("CEG", "revenue"),
                      price={p: Rg.with_(power_price=p).simulate(best, 400)["margin"] for p in (40, 80, 160)})

    # the AI hall: dearer servers, dearer rent; profit hangs on how long the chips earn
    ai = Rg.with_(servers_mw=get("wk37.ai_servers") * 1e6, revenue_mw=get("wk37.ai_rev") * 1e6, opex_mw=get("wk37.ai_opex") * 1e6)
    R["ai"] = dict(base=dict(margin=sweep[best]["margin"], cap=(Rg.hall_mw + Rg.servers_mw) / 1e6, dollar=Rg.dollar(0.75)),
                   hall=dict(cap=(ai.hall_mw + ai.servers_mw) / 1e6, servers=ai.servers_mw, rev=ai.revenue_mw, opex=ai.opex_mw,
                             dollar=ai.dollar(0.75)),
                   life={life: ai.with_(server_life=life).simulate(best, 400)["margin"] for life in (3, 4, 5, 6)},
                   cut={cut: ai.with_(revenue_mw=ai.revenue_mw * (1 - cut)).simulate(best, 400)["margin"] for cut in (0.0, 0.1, 0.2, 0.3)})

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec:
            continue
        ys = sorted(sec[tk])
        yy = ys[-1]
        mm = [sec[tk][k]["operating_income"] / sec[tk][k]["revenue"] for k in ys if yy - 4 <= k <= yy and sec[tk][k].get("operating_income") is not None]
        if not mm:
            continue
        comp.append(dict(name=nm, group=grp, rev=sec[tk][yy]["revenue"], margin=float(np.median(mm)), fy=yy, tk=tk,
                         capex=(sec[tk][yy].get("capex") or 0) / sec[tk][yy]["revenue"]))
    comp = [c for c in comp if c["tk"] not in ("AMZN", "GOOGL")]
    aws_m = [get("am37.awsop23") / get("am37.aws23"), get("am37.awsop24") / get("am37.aws24"), get("am37.awsop25") / get("am37.aws25")]
    gc_m = [get("go37.cop23") / get("go37.cloud23"), get("go37.cop24") / get("go37.cloud24"), get("go37.cop25") / get("go37.cloud25")]
    comp += [dict(name="AWS", group="cloud", rev=get("am37.aws25"), margin=float(np.median(aws_m)), fy=2025, tk="AWS", capex=None),
             dict(name="Google Cloud", group="cloud", rev=get("go37.cloud25"), margin=float(np.median(gc_m)), fy=2025, tk="GCP", capex=None)]
    R["landscape"] = dict(companies=comp, amzn_capex=sec["AMZN"][2025]["capex"] / sec["AMZN"][2025]["revenue"],
                          googl_capex=sec["GOOGL"][2025]["capex"] / sec["GOOGL"][2025]["revenue"])

    # beyond America: the latest year, in dollars, from each company's own filing
    cny26, cny25, jpy, inr = get("fx37.cny.fy26"), get("fx34.cny.2025"), get("fx34.jpy.fy25"), get("fx34.inr.fy26")
    beyond = [("Alibaba Cloud", "China", "cloud", get("ba37.cloud") / cny26, get("ba37.ebita") / get("ba37.cloud"), "cloud"),
              ("GDS", "China", "landlord", get("gd37.rev") / cny25, get("gd37.op") / get("gd37.rev"), "landlord"),
              ("Nebius", "Netherlands", "AI cloud", get("nb37.rev"), get("nb37.op") / get("nb37.rev"), "ai"),
              ("SAKURA internet", "Japan", "cloud", get("sk37.sales") / jpy, get("sk37.op") / get("sk37.sales"), "cloud"),
              ("Sify", "India", "landlord and network", get("sf37.rev") / inr, get("sf37.op") / get("sf37.rev"), "landlord")]
    R["beyond"] = [dict(name=n, home=h, what=w, rev=float(rv), margin=float(m_), group=gp) for n, h, w, rv, m_, gp in beyond]
    R["beyond_x"] = dict(gds_impair=get("gd37.impair") / cny25, nb_capex=get("nb37.capex") / get("nb37.rev"), nb_msft=get("nb37.msft"),
                         sk_invest=get("sk37.invest") / get("sk37.sales"), sf_dc=get("sf37.dc") / get("sf37.rev"),
                         sf_mw=get("sf37.mw"), sf_mwop=get("sf37.mwop"),
                         ali_growth=get("ba37.cloud") / get("ba37.cloud25") - 1)

    # Called it?
    dlast = max(dc["data_center"])
    yago = f"{int(dlast[:4]) - 1}{dlast[4:]}"
    R["called"] = dict(epa06=get("ep37.kwh06"), epa11=get("ep37.kwh11"), lb14=get("lb37.kwh14"), lb20=get("lb37.kwh20"),
                       lb17=get("lb37.twh17"), lb24=get("lb37.twh24"), dc_last=dc["data_center"][dlast] / 1e3, dc_month=dlast,
                       dc_yago=dc["data_center"][yago] / 1e3, dc_hist={m: v / 1e3 for m, v in dc["data_center"].items() if m.endswith("-09")},
                       target=125.0, prob=0.6)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    print("sweep", {b: (round(v["profit"] / 1e9, 2), round(v["utilization"], 3), round(v["lost"], 3), round(v["margin"], 3)) for b, v in U["sweep"].items()})
    print("best", U["best"], "life", {k: round(v["margin"], 3) for k, v in U["life"].items()})
    print("dollar", {k: round(v / 1e6, 2) for k, v in U["dollar"].items()})
    print("pooling", {n: round(v["util_pooled"], 3) for n, v in R["pooling"].items()})
    print("clouds", {k: v for k, v in R["clouds"].items()})
    print("capex", {k: {y: round(x, 1) for y, x in v.items()} for k, v in R["capex"]["by"].items()}, {y: round(v, 1) for y, v in R["capex"]["total"].items()})
    print("fcf", {k: {y: round(x, 1) for y, x in v.items()} for k, v in R["capex"]["fcf"].items()})
    T = R["traffic"]
    print("dc", round(T["dc"][max(T["dc"])], 1), "ppi", T["ppi"][max(T["ppi"])], "cpi", round(T["cpi"][max(T["cpi"])], 1), "jobs", T["jobs"][max(T["jobs"])], "elec", T["elec"][max(T["elec"])])
    print("ai", {k: (v if k != "life" and k != "cut" else {a: round(b, 3) for a, b in v.items()}) for k, v in R["ai"].items()})
    print("landlords", R["landlords"])
    print("power", R["power"])
    print("called", R["called"])
    print("beyond", [(b["name"], round(b["rev"], 2), round(100 * b["margin"], 1)) for b in R["beyond"]],
          {k: round(v, 3) for k, v in R["beyond_x"].items()})
    print("landscape", sorted([(c["name"], round(c["rev"], 1), round(100 * c["margin"], 1), round(100 * (c["capex"] or 0)), c["fy"]) for c in R["landscape"]["companies"]], key=lambda t: -t[1]))


if __name__ == "__main__":
    main()

"""Every number in Part 42 of *Industry, Built* ("Artificial Intelligence"), from the Register, the Filing Room and the
Works.

    python -m videos.industry.industry42.compute        # prints the film's numbers; writes .cache/industry42/computed.json

Items:
    hook        2012's two graphics cards; Nvidia's data-centre revenue since
    run         the Run it model: price an API against a training bill and a cheaper rival (the Works)
    prices      the price of a million tokens, 2023 to 2026, from the companies' own announcements and price lists
    chips       Nvidia's revenue, margins and customers; memory; the other chip makers
    capex       the clouds' capital spending; the revenue it needs (the Works)
    cluster     a GPU cluster's year and its depreciation; useful lives
    deals       the labs and the clouds: commitments, stakes and revenue round trips; the backlogs
    traffic     the intermission's series: computer investment, imports, jobs
    data        paying for data: licensing revenue
    china       export controls
    making      what a token is; training compute from 2017 to 2024; DeepSeek-V3's bill; the people who make models
    serving     DeepSeek's published day of serving; Alphabet's tokens a minute
    power       an accelerator's power, a gigawatt, the cluster's power bill; US data centres' electricity (LBNL)
    open        open-weight licences; Meta's advertising
    law         the copyright settlement; export-control rules; the EU's AI Act; China's filings; India's mission
    landscape   the companies by revenue and margin; the leaders beyond America, converted at H.10 averages
    called      Nvidia's revenue outlooks against its results; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get, span
from explainer.industry.works import lab

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry42"

NAMES = {"NVDA": ("Nvidia", "chips"), "AMD": ("AMD", "chips"), "AVGO": ("Broadcom", "chips"), "MU": ("Micron", "chips"),
         "MRVL": ("Marvell", "chips"), "ANET": ("Arista", "kit"), "SMCI": ("Super Micro", "kit"), "DELL": ("Dell", "kit"),
         "VRT": ("Vertiv", "kit"), "MSFT": ("Microsoft", "cloud"), "GOOGL": ("Alphabet", "cloud"), "AMZN": ("Amazon", "cloud"),
         "META": ("Meta", "cloud"), "ORCL": ("Oracle", "cloud"), "CRWV": ("CoreWeave", "neocloud"), "NBIS": ("Nebius", "neocloud"),
         "PLTR": ("Palantir", "apps")}


def _fy(end: str, tk: str) -> int:
    """Fiscal years are named by the calendar year in which they end, as the companies name them."""
    return int(end[:4])


def _quarterly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _quarterly(read("fred_ai"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_ai"):
        if not r.get("revenue"):
            continue
        sec[r["ticker"]][_fy(str(r["year_end"]), r["ticker"])] = r

    dc = {2021: get("nv42.dc21"), 2022: get("nv42.dc22"), 2023: get("nv42.dc23"), 2024: get("nv42.dc24"), 2025: get("nv42.dc25"),
          2026: get("nv42.dc26")}
    R["hook"] = dict(days=get("ax42.days"), err=get("ax42.err"), err2=get("ax42.err2"), dc=dc, q3dc=get("nv42.q3dc"), q3=get("nv42.q3"))

    # Run it
    M = lab.Model(train=get("wk42.train"), serve=get("wk42.serve"), rival=get("wk42.rival"), half_life=get("wk42.half_life"),
                  tokens0=get("wk42.tokens"))
    sw = M.sweep()
    best, bv = M.best()
    keep = lambda d: {k: v for k, v in d.items()}  # noqa: E731
    R["run"] = dict(model=dict(train=M.train, serve=M.serve, rival=M.rival, lead=M.lead, floor=M.floor, half_life=M.half_life,
                               tokens0=M.tokens0, growth=M.growth, elasticity=M.elasticity, months=M.months, people=M.people),
                    sweep={p: keep(v) for p, v in sw.items()}, best=best, bv=keep(bv),
                    cost=M.run(M.serve * 1.2),
                    lives={h: M.with_(half_life=h).best() for h in (span("wk42.half_life")[0], M.half_life, span("wk42.half_life")[1])},
                    rivals={rv: M.with_(rival=rv).best() for rv in (span("wk42.rival")[0], M.rival, span("wk42.rival")[1])},
                    trains={t: M.with_(train=t).best() for t in (span("wk42.train")[0], M.train, span("wk42.train")[1])})

    # prices
    R["prices"] = dict(turbo35=get("oa42.turbo35"), gpt4_in=get("oa42.gpt4_in"), gpt4_out=get("oa42.gpt4_out"), turbo_in=get("oa42.turbo_in"),
                       mini_in=get("oa42.mini_in"), mini_out=get("oa42.mini_out"), flag_in=get("oa42.flag_in"), flag_out=get("oa42.flag_out"),
                       luna_in=get("oa42.luna_in"), opus4_in=get("an42.opus4_in"), opus_in=get("an42.opus_in"), haiku_in=get("an42.haiku_in"),
                       ds_in=get("ds42.pro_in"), ds_out=get("ds42.pro_out"), dsf_in=get("ds42.flash_in"))
    P = R["prices"]
    R["prices"]["frontier"] = {2023.2: P["gpt4_in"], 2023.85: P["turbo_in"], 2026.9: P["flag_in"]}
    R["prices"]["gpt4level"] = {2023.2: P["gpt4_in"], 2024.55: P["mini_in"], 2026.9: P["luna_in"]}

    # chips
    nv = {y: dict(rev=sec["NVDA"][y]["revenue"], gm=1 - sec["NVDA"][y]["cost"] / sec["NVDA"][y]["revenue"],
                  oi=sec["NVDA"][y]["operating_income"]) for y in sorted(sec["NVDA"]) if y >= 2015 and sec["NVDA"][y].get("cost")}
    R["chips"] = dict(nv=nv, custA=get("nv42.custA"), custB=get("nv42.custB"), compute=get("nv42.compute26"), dc26=get("nv42.dc26"),
                      rev26=get("nv42.rev26"), q3gm=get("nv42.q3gm"), q3oi=get("nv42.q3oi"), q3hyper=get("nv42.q3hyper"), q3cloud=get("nv42.q3cloud"),
                      mu=get("mu42.rev26"), mu25=get("mu42.rev25"), cmbu=get("mu42.cmbu"), cmbu24=get("mu42.cmbu24"),
                      others={tk: sec[tk][max(sec[tk])]["revenue"] for tk in ("AMD", "AVGO", "MRVL")})

    # capex: twelve months to about September 2026
    ttm = {"Microsoft": get("ms42.capex26") + get("ms42.capexq") - get("ms42.capexqp"),
           "Alphabet": sec["GOOGL"][2025]["capex"] + get("gg42.capex9") - get("gg42.capex9p"),
           "Amazon": get("am42.capex"),
           "Meta": sec["META"][2025]["capex"] + get("mt42.capex9") - get("mt42.capex9p"),
           "Oracle": get("or42.capex26") + get("or42.capexq") - get("or42.capexqp")}
    hist = {}
    for tk, nm in (("MSFT", "Microsoft"), ("GOOGL", "Alphabet"), ("AMZN", "Amazon"), ("META", "Meta"), ("ORCL", "Oracle")):
        hist[nm] = {y: sec[tk][y]["capex"] for y in sorted(sec[tk]) if y >= 2015 and sec[tk][y].get("capex")}
    tot = sum(ttm.values())
    need = {life: lab.needed_revenue(tot, life=life, rate=get("wk42.wacc"), margin=get("wk42.margin")) for life in (3, 5, 7)}
    R["capex"] = dict(ttm=ttm, total=tot, hist=hist, need=need, wacc=get("wk42.wacc"), margin=get("wk42.margin"),
                      sum_by_year={y: sum(h.get(y, 0) for h in hist.values()) for y in range(2015, 2026)},
                      nv_dc_ttm=get("nv42.q3dc") + get("nv42.q2dc") + get("nv42.q1dc") + get("nv42.q4dc"))

    # a cluster
    cl = lab.Cluster(cost=get("wk42.gpu"), rent=get("wk42.rent"), life=get("wk42.life"))
    R["cluster"] = dict(base=cl.year(), gpus=cl.gpus, cost=cl.cost, building=cl.building, life=cl.life, rent=cl.rent, util=cl.utilization,
                        lives={L: cl.__class__(cost=cl.cost, rent=cl.rent, life=L).year() for L in (3.0, 5.0, 6.0)},
                        rents={x: cl.__class__(cost=cl.cost, rent=x, life=cl.life).year() for x in (1.5, 2.0, 2.5, 3.0)},
                        ms_life=get("ms42.servers"), cw_life=get("cw42.life"), aws_dep=get("am42.aws_dep"), aws_depp=get("am42.aws_depp"))

    # the labs and the clouds
    R["deals"] = dict(oa_rev=get("ms42.oa_rev"), oa_stake=get("ms42.oa_stake"), oa_commit=get("ms42.oa_commit"), oa_loss=get("ms42.oa_loss"),
                      aws_openai=get("am42.openai"), aws_openai0=get("am42.openai0"), aws_anth=get("am42.anthropic"), anth_gain=get("am42.anth_gain"),
                      backlog={"Microsoft": get("ms42.rpo"), "Oracle": get("or42.rpo"), "Amazon (AWS)": get("am42.rpo"), "Google Cloud": get("gg42.backlog")},
                      or_rpo=(get("or42.rpo25"), get("or42.rpo_p"), get("or42.rpo")), or12=get("or42.rpo_12m"),
                      cloud=dict(g=(get("gg42.cloudp"), get("gg42.cloud")), g_oi=(get("gg42.cloud_oip"), get("gg42.cloud_oi")),
                                 a=(get("am42.awsp"), get("am42.aws")), a_oi=(get("am42.aws_oip"), get("am42.aws_oi")), azure=get("ms42.azure")),
                      cw=(get("cw42.q3p"), get("cw42.q3")), cw_top2=get("cw42.top2"))
    R["deals"]["backlog_total"] = sum(R["deals"]["backlog"].values())

    # the intermission
    gdp = f["GDP"]
    comp = f["B935RC1Q027SBEA"]
    R["traffic"] = dict(comp={k: v for k, v in comp.items() if k >= 2010}, imports={k: v for k, v in f["B852RC1Q027SBEA"].items() if k >= 2010},
                        jobs={k: v for k, v in f["CES5051800001"].items() if k >= 2010},
                        share={k: 100 * comp[k] / gdp[k] for k in comp if k in gdp and k >= 2010})

    # data and China
    R["data"] = dict(rd=get("rd42.lic"), rd23=get("rd42.lic23"), wy=get("wy41.ai_r") + get("wy41.ai_l"))
    R["china"] = dict(h20=get("nv42.h20"), h20rev=get("nv42.h20rev"), ds_in=get("ds42.pro_in"), ds_out=get("ds42.pro_out"),
                      flag_in=get("oa42.flag_in"), flag_out=get("oa42.flag_out"), thead=get("ba42.thead"))

    # what a token is, and making a model
    R["making"] = dict(words=get("oa42.words_per_token"), pages=get("oa42.pages"), tf_days=get("tf42.days"),
                       g3_flops=get("g342.flops"), g3_tokens=get("g342.tokens"), l3_flops=get("l342.flops"), l3_tokens=get("l342.tokens"),
                       l3_hours=get("l342.hours"), v3_hours=get("ds42.v3_hours"), v3_cost=get("ds42.v3_cost"), v3_tokens=get("ds42.v3_tokens"),
                       labelers=get("ig42.labelers"), small=get("ig42.small"), staff=get("nv42.staff"), staff_rd=get("nv42.staff_rd"),
                       infy_staff=get("in42.staff"))
    Mk = R["making"]
    Mk["flops_x"] = Mk["l3_flops"] / Mk["g3_flops"]
    Mk["tokens_x"] = Mk["l3_tokens"] / Mk["g3_tokens"]
    Mk["l3_at2"] = Mk["l3_hours"] * get("ds42.v3_cost") / get("ds42.v3_hours")  # Llama's GPU-hours at DeepSeek's $2 an hour
    Mk["hours_x"] = Mk["l3_hours"] / Mk["v3_hours"]
    Mk["words_per_m"] = 1e6 * Mk["words"]
    Mk["tf_flops"] = get("tf42.flops")
    Mk["since17"] = Mk["l3_flops"] / Mk["tf_flops"]
    Mk["nv_per"] = 1e9 * get("nv42.rev26") / Mk["staff"]
    Mk["infy_per"] = 1e9 * get("in42.rev") / Mk["infy_staff"]

    # serving: DeepSeek's published day, and Alphabet's tokens a minute
    gpu_h = get("ds42.nodes") * 8 * 24
    tok = get("ds42.in_tokens") + get("ds42.out_tokens")
    R["serving"] = dict(nodes=get("ds42.nodes"), gpu_hours=gpu_h, cost=get("ds42.day_cost"), tin=get("ds42.in_tokens"),
                        cache=get("ds42.cache"), tout=get("ds42.out_tokens"), rev=get("ds42.day_rev"), r1_out=get("ds42.r1_out"),
                        per_m=1e6 * get("ds42.day_cost") / tok, per_m_out=1e6 * get("ds42.day_cost") / get("ds42.out_tokens"),
                        per_gpu_h=tok / gpu_h, margin=get("ds42.day_rev") / get("ds42.day_cost") - 1,
                        train_days=get("ds42.v3_cost") / get("ds42.day_cost"),
                        tpm={2025.75: get("gg42.tpm_q325"), 2026.0: get("gg42.tpm_q425"), 2026.25: get("gg42.tpm_q126"),
                             2026.5: get("gg42.tpm_q226"), 2026.75: get("gg42.tpm_q326")},
                        app=get("gg42.app_users"), app_p=get("gg42.app_users_p"))
    Sv = R["serving"]
    Sv["per_day"] = Sv["tpm"][2026.75] * 60 * 24
    Sv["tpm_x"] = Sv["tpm"][2026.75] / Sv["tpm"][2025.75]

    # power
    kw = get("l342.tdp") * get("lb42.pue")
    Cl = R["cluster"]
    R["power"] = dict(tdp=get("l342.tdp"), pue=get("lb42.pue"), kw=kw, per_gw=1e6 / kw, cluster_mw=Cl["gpus"] * kw / 1e3,
                      price=get("ei42.ind"), per_hour=kw * get("ei42.ind") / 100, dep_hour=Cl["cost"] / (Cl["life"] * 8760),
                      rent=Cl["rent"], train_gwh=get("l342.hours") * get("l342.tdp") / 1e6, home=get("ei42.home"),
                      twh24=get("lb42.twh24"), share24=get("lb42.share24"), twh30=get("lb42.twh30"), share30=get("lb42.share30"),
                      span30=span("lb42.twh30"), gw30=get("lb42.gw30"), ai30=get("lb42.ai30"))
    Pw = R["power"]
    Pw["train_homes"] = Pw["train_gwh"] * 1e6 / Pw["home"]
    Pw["homes24"] = Pw["twh24"] * 1e9 / Pw["home"]
    Pw["cluster_bill"] = Pw["cluster_mw"] * 1e3 * 8760 * Pw["price"] / 100  # a year at full power, dollars

    # open weights
    R["open"] = dict(mau=get("ml42.mau"), ads=get("mt42.ads"), meta_rev=get("mt42.rev25"), share=get("mt42.ads") / get("mt42.rev25"))

    # the rules
    R["law"] = dict(settle=get("us42.settle"), works=get("us42.works"), per_work=get("us42.per_work"), fine=get("eu42.fine"),
                    eu_flops=get("eu42.flops"), g3_flops=get("g342.flops"), l3_flops=get("l342.flops"), cn=get("cn42.filed"),
                    india=get("ia42.outlay"), india_gpus=get("ia42.gpus"),
                    rules=[(2022.78, "chips"), (2023.81, "widened"), (2025.04, "diffusion"), (2026.88, "remote")])

    # beyond America: the Federal Reserve's H.10 monthly averages over each company's fiscal year
    fxm: dict = collections.defaultdict(dict)
    for r in read("fred_ai"):
        if str(r["series"]).startswith("EX"):
            fxm[r["series"]][str(r["month"])[:7]] = r["value"]

    def fx(series, start, end):
        v = [x for m, x in fxm[series].items() if start <= m <= end]
        if len(v) != 12:
            raise ValueError(f"{series}: {len(v)} months from {start} to {end}")
        return float(np.mean(v))

    cny26, cny25 = fx("EXCHUS", "2025-04", "2026-03"), fx("EXCHUS", "2025-01", "2025-12")
    eur25, krw25, inr24 = fx("EXUSEU", "2025-01", "2025-12"), fx("EXKOUS", "2025-01", "2025-12"), fx("EXINUS", "2024-01", "2024-12")
    ba, bd, asml, sap, infy = sec["BABA"][2026], sec["BIDU"][2025], sec["ASML"][2025], sec["SAP"][2025], sec["INFY"]
    world = [
        dict(name="Alibaba", region="China", what="shops, and China's largest cloud", fy="FY to Mar 2026", rev=ba["revenue"] / cny26,
             margin=ba["operating_income"] / ba["revenue"]),
        dict(name="Tencent", region="China", what="games, social apps, cloud", fy="2025", rev=get("tc42.rev") / cny25,
             margin=get("tc42.op") / get("tc42.rev")),
        dict(name="Baidu", region="China", what="search, cloud, its Ernie models", fy="2025", rev=bd["revenue"] / cny25,
             margin=bd["operating_income"] / bd["revenue"]),
        dict(name="ASML", region="Europe", what="the machines that print chips", fy="2025", rev=asml["revenue"] * eur25,
             margin=asml["operating_income"] / asml["revenue"]),
        dict(name="SAP", region="Europe", what="business software", fy="2025", rev=sap["revenue"] * eur25,
             margin=sap["operating_income"] / sap["revenue"]),
        dict(name="Samsung Electronics", region="Korea", what="memory, phones, a foundry", fy="2025", rev=1e3 * get("ss42.rev") / krw25,
             margin=get("ss42.op") / get("ss42.rev")),
        dict(name="SK hynix", region="Korea", what="memory, high-bandwidth memory", fy="2025", rev=1e3 * get("sk42.rev") / krw25,
             margin=get("sk42.op") / get("sk42.rev")),
        dict(name="Infosys", region="India", what="IT services", fy="FY to Mar 2026", rev=get("in42.rev"), margin=get("in42.op") / get("in42.rev")),
    ]
    R["regions"] = dict(world=world, fx=dict(cny26=cny26, cny25=cny25, eur25=eur25, krw25=krw25, inr24=inr24),
                        ba_cloud=get("ba42.cloud") / cny26, ba_cloud_g=get("ba42.cloud") / get("ba42.cloud_p") - 1,
                        ba_capex=get("ba42.capex") / cny26, ba_capex24=get("ba42.capex24"), ba_capex_x=get("ba42.capex") / get("ba42.capex24"),
                        tc_capex=get("tc42.capex") / cny25, ba_rank=get("ba42.cn_rank"), bd_impair=get("bd42.impair") / cny25,
                        sk_g=get("sk42.rev") / get("sk42.rev24") - 1, india=get("ia42.outlay") * 1e7 / inr24 / 1e9,
                        india_gpus=get("ia42.gpus"), infy_staff=get("in42.staff"), infy_rev=[(y, infy[y]["revenue"]) for y in sorted(infy)])

    # landscape
    comp_ = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec:
            continue
        ys = sorted(sec[tk])
        yy = ys[-1]
        if sec[tk][yy]["currency"] != "USD":
            continue
        mm = [sec[tk][k]["operating_income"] / sec[tk][k]["revenue"] for k in ys if yy - 4 <= k <= yy and sec[tk][k].get("operating_income") is not None]
        if not mm:
            continue
        comp_.append(dict(name=nm, group=grp, rev=sec[tk][yy]["revenue"], margin=float(np.median(mm)), fy=yy, tk=tk,
                          last=sec[tk][yy]["operating_income"] / sec[tk][yy]["revenue"] if sec[tk][yy].get("operating_income") is not None else None))
    R["landscape"] = dict(companies=comp_)

    # Called it?
    G = [("Q3 FY26", get("nv42.g1"), get("nv42.a1")), ("Q4 FY26", get("nv42.g2"), get("nv42.a2")), ("Q1 FY27", get("nv42.g3"), get("nv42.a3")),
         ("Q2 FY27", get("nv42.g4"), get("nv42.a4")), ("Q3 FY27", get("nv42.g5"), get("nv42.a5"))]
    fy27 = get("nv42.a3") + get("nv42.a4") + get("nv42.a5") + get("nv42.g6")
    R["called"] = dict(guide=G, g6=get("nv42.g6"), fy27=fy27, fy26=get("nv42.rev26"), target=560.0, prob=0.6,
                       flat=4 * get("nv42.g6") * 13 / 14)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    print("run best", U["best"], round(U["bv"]["profit"] / 1e9, 2), U["bv"]["payback"], round(U["bv"]["gross_margin"], 2),
          {p: round(v["profit"] / 1e9, 2) for p, v in U["sweep"].items()})
    print(" cost-plus", round(U["cost"]["profit"] / 1e9, 2), "lives", {k: (v[0], round(v[1]["profit"] / 1e9, 2), v[1]["payback"]) for k, v in U["lives"].items()})
    print(" rivals", {k: (v[0], round(v[1]["profit"] / 1e9, 2)) for k, v in U["rivals"].items()}, "trains", {k / 1e9: (v[0], round(v[1]["profit"] / 1e9, 2)) for k, v in U["trains"].items()})
    print("prices", R["prices"])
    Ch = R["chips"]
    print("chips nv", {y: (round(v["rev"], 1), round(100 * v["gm"], 1)) for y, v in Ch["nv"].items()}, Ch["others"])
    Cx = R["capex"]
    print("capex ttm", {k: round(v, 1) for k, v in Cx["ttm"].items()}, round(Cx["total"], 1), "need", {k: round(v, 0) for k, v in Cx["need"].items()},
          "by year", {y: round(v, 1) for y, v in Cx["sum_by_year"].items()}, "nv dc ttm", Cx["nv_dc_ttm"])
    Cl = R["cluster"]
    print("cluster", {k: round(v / 1e9, 2) if abs(v) > 1000 else round(v, 2) for k, v in Cl["base"].items()},
          {L: round(v["profit"] / 1e9, 2) for L, v in Cl["lives"].items()}, {x: round(v["profit"] / 1e9, 2) for x, v in Cl["rents"].items()})
    print("deals", R["deals"])
    T = R["traffic"]
    print("traffic comp", round(T["comp"][min(T["comp"])], 1), round(T["comp"][max(T["comp"])], 1), "share", round(T["share"][max(T["share"])], 2),
          "imports", round(T["imports"][max(T["imports"])], 1), "jobs", round(T["jobs"][min(T["jobs"])], 1), round(T["jobs"][max(T["jobs"])], 1))
    print("data", R["data"], "china", R["china"])
    print("landscape", sorted([(c["name"], round(c["rev"], 1), round(100 * c["margin"], 1), c["fy"]) for c in R["landscape"]["companies"]], key=lambda t: -t[1]))
    print("called", R["called"])
    print("making", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in R["making"].items()})
    print("serving", {k: v for k, v in R["serving"].items()})
    print("power", {k: v for k, v in R["power"].items()})
    print("open", R["open"])
    print("law", R["law"])
    Rg = R["regions"]
    print("regions", Rg["fx"], [(w["name"], round(w["rev"], 1), round(100 * w["margin"], 1)) for w in Rg["world"]],
          {k: v for k, v in Rg.items() if k not in ("world", "fx")})


if __name__ == "__main__":
    main()

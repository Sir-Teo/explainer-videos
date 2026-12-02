"""Every number in Part 64 of *Industry, Built* ("The Report"), on death care, from the Register, the Filing Room and
the Works.

    python -m videos.industry.industry64.compute        # prints the film's numbers

Items:
    sweep      the report's sources, by kind, and the Register's rows for the part
    deaths     America's deaths by year (Census estimates) and the Bureau's projections of 2017 and 2023
    revenue    funeral homes' and cemeteries' revenue (Census Services Annual Survey), nominal and real
    prices     the consumer price index for funeral expenses against all items
    structure  firms and establishments by size (SUSB 2022); the largest operator's share of deaths
    labour     funeral occupations (BLS, May 2025)
    sci        Service Corporation International's revenue, margins and returns
    home       the model funeral home, against SCI
    board      the ten rows of the Board for death care
    report     the checklist's coverage
    called     the Census Bureau's 2017 projection of deaths against the estimates; this series' calls
"""

from __future__ import annotations

import functools
import statistics

from explainer.industry.calls import calls
from explainer.industry.data.fetch import JOBS, read
from explainer.industry.data.tables import TABLES
from explainer.industry.register import get, rows as register_rows
from explainer.industry.works import report as W

CHAPTERS = {"the product and its segments": 2, "five dates": 2, "the process": 2, "unit economics": 4,
            "cost structure": 4, "demand": 3, "pricing": 5, "the chain and the Dollar": 4, "structure and returns": 6,
            "the state": 7, "the cycle and the risks": 7, "the landscape, dated": 6, "labour": 4,
            "what is changing": 8, "how to read it": 8}


def deaths() -> dict:
    out: dict = {}
    for r in read("census_deaths"):
        out.setdefault(r["series"], {})[int(r["year"])] = int(r["deaths"])
    return out


def sci() -> dict:
    out = {}
    for r in read("sec_deathcare"):
        if r["ticker"] == "SCI":
            out[int(r["year_end"][:4])] = {k: (float(r[k]) if r[k] not in ("", None) else None)
                                          for k in ("revenue", "gross_profit", "opinc", "net_income", "equity", "debt", "assets")}
    return out


def home_model() -> W.Home:
    return W.Home(calls=get("sci64.services") / get("sci64.homes"), cremation=get("sci64.cremation") / 100,
                  price_burial=get("wk64.burial"), price_cremation=get("wk64.cremation_price"),
                  merchandise=get("wk64.merch") / 100, staff=get("wk64.staff"), wage=get("wk64.wage"),
                  fixed=get("wk64.fixed"))


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    D = deaths()
    est = {**D["estimate V2020"], **D["estimate V2024"]}
    R["deaths"] = dict(est=est, jump=100 * (est[2021] / est[2019] - 1), trend=100 * ((est[2019] / est[2012]) ** (1 / 7) - 1), p2017=D["projection 2017"], p2023=D["projection 2023"],
                       peak_year=max(D["projection 2023"], key=D["projection 2023"].get),
                       peak=max(D["projection 2023"].values()), y2030=D["projection 2023"][2030],
                       y2040=D["projection 2023"][2040], growth=100 * ((D["projection 2023"][2040] / est[2024]) ** (1 / 16) - 1))

    # revenue (Census SAS, $bn) and real growth
    sas = {}
    for r in read("fred_deathcare"):
        sas.setdefault(r["series"], {})[int(r["month"][:4])] = float(r["value"]) / 1000
    fh, cem = sas["REVEF81221ALLEST"], sas["REVEF81222ALLEST"]
    cpi = {}
    occ = {}
    for r in read("bls_funeral"):
        if r["kind"] == "cpi":
            cpi.setdefault(r["series"], {})[int(float(r["year"]))] = float(r["value"])
        else:
            occ[r["series"]] = dict(employment=float(r["value"]), median=float(r["median_wage"]))
    fun, alli = cpi["CUUR0000SEGD02"], cpi["CUUR0000SA0"]
    real = {y: fh[y] / fun[y] * fun[2022] for y in fh if y in fun}
    per_death = {y: real[y] * 1e9 / est[y] for y in real if y in est}
    R["revenue"] = dict(funeral=fh, cemetery=cem, total22=fh[2022] + cem[2022], real=real, per_death=per_death,
                        per_death_change=100 * (per_death[2019] / per_death[2012] - 1),
                        per_death_rate=100 * ((per_death[2019] / per_death[2012]) ** (1 / 7) - 1),
                        real_fall=100 * (real[2019] / real[1998] - 1),
                        real_growth=100 * ((real[2022] / real[2012]) ** 0.1 - 1),
                        nominal_growth=100 * ((fh[2022] / fh[2012]) ** 0.1 - 1))
    base = min(fun)
    R["prices"] = dict(funeral={y: 100 * v / fun[base] for y, v in fun.items()}, all={y: 100 * v / alli[base] for y, v in alli.items() if y >= base},
                       base=base, last=max(fun), fun_growth=100 * ((fun[max(fun)] / fun[base]) ** (1 / (max(fun) - base)) - 1),
                       all_growth=100 * ((alli[max(fun)] / alli[base]) ** (1 / (max(fun) - base)) - 1))

    # structure (SUSB 2022)
    S = {}
    for r in read("census_deathcare"):
        S[(str(int(r["naics"])), r["size"][:2])] = dict(name=r["industry"], firms=int(r["firms"]), estab=int(r["establishments"]),
                                                       emp=int(r["employment"]), payroll=int(r["payroll_k"]) / 1e6,
                                                       receipts=int(r["receipts_k"]) / 1e6)
    fh_t, fh_big, fh_small = S[("812210", "01")], S[("812210", "09")], S[("812210", "02")]
    cem_t = S[("812220", "01")]
    dc = S[("8122", "01")]
    sci_share = 100 * get("sci64.services") / est[max(est)]
    R["structure"] = dict(funeral=fh_t, big=fh_big, small=fh_small, cemetery=cem_t, deathcare=dc,
                          big_share=100 * fh_big["receipts"] / fh_t["receipts"], big_estab=100 * fh_big["estab"] / fh_t["estab"],
                          small_firms=100 * fh_small["firms"] / fh_t["firms"], sci_share=sci_share,
                          per_home=fh_t["receipts"] * 1000 / fh_t["estab"], payroll_share=100 * dc["payroll"] / dc["receipts"],
                          cem_big=S[("812220", "09")], cem_big_share=100 * S[("812220", "09")]["receipts"] / cem_t["receipts"],
                          sizes=[(k[1], v) for k, v in S.items() if k[0] == "812210" and k[1] in ("02", "03", "04", "06", "07", "09")],
                          calls_per_home=est[2024] / fh_t["estab"], sci_calls=get("sci64.services") / get("sci64.homes"))
    R["labour"] = occ

    # SCI
    Sx = sci()
    roic = {y: (v["opinc"] * 0.75) / (v["debt"] + v["equity"]) for y, v in Sx.items() if v["opinc"] and v["debt"] and v["equity"]}
    last = max(Sx)
    ten = [roic[y] for y in sorted(roic)[-10:]]
    R["sci"] = dict(years=Sx, roic=roic, roic_median=100 * statistics.median(ten),
                    gm=100 * Sx[last]["gross_profit"] / Sx[last]["revenue"], om=100 * Sx[last]["opinc"] / Sx[last]["revenue"],
                    intensity=(Sx[last]["debt"] + Sx[last]["equity"]) / Sx[last]["revenue"],
                    funeral_gm=100 * get("sci64.funeral_gp") / get("sci64.funeral_rev"),
                    rev_fall=100 * (Sx[2022]["revenue"] / Sx[2021]["revenue"] - 1),
                    gp_fall=100 * (Sx[2022]["gross_profit"] / Sx[2021]["gross_profit"] - 1),
                    rev_jump=100 * (Sx[2021]["revenue"] / Sx[2019]["revenue"] - 1),
                    last=last, revenue=Sx[last]["revenue"], backlog_growth=get("sci64.backlog") - get("sci64.backlog24"))

    # the model funeral home
    h = home_model()
    hm = W.home(h)
    R["home"] = dict(model=h, year=hm, mix=1000 * W.mix(h), volume=100 * W.volume_needed(h, 0.01),
                     sci_arps=get("sci64.arps"), sci_gm=R["sci"]["gm"])

    # the Board
    st, rv, sc = R["structure"], R["revenue"], R["sci"]
    rep = W.blank("death care")
    rep.checklist = {k: f"chapter {v}" for k, v in CHAPTERS.items()}
    rep.board = {
        "revenue pool": (f"${rv['total22']:.1f}bn (US, 2022)", "Census Services Annual Survey: funeral homes plus cemeteries"),
        "value added and share of the economy": (None, "not published for the industry; payroll was "
                                                       f"${st['deathcare']['payroll']:.1f}bn"),
        "employment": (f"{st['deathcare']['emp'] / 1000:.0f}k (2022)", "Census SUSB, death care services"),
        "gross margin": (f"{sc['gm']:.0f}% (SCI, {sc['last']})", "the one large listed operator"),
        "capital intensity": (f"${sc['intensity']:.2f} per $ of revenue (SCI)", "debt plus equity"),
        "return on invested capital": (f"{sc['roic_median']:.0f}% (SCI, ten-year median)", "operating income after a 25% tax"),
        "concentration": (f"largest: {st['sci_share']:.0f}% of deaths (SCI)", "top four not published; 9 firms of 500+ staff "
                                                                              f"take {st['big_share']:.0f}% of receipts"),
        "cyclicality": (f"revenue {sc['rev_fall']:+.1f}%, gross profit {sc['gp_fall']:+.0f}% (SCI, 2022)",
                        "the fall after the pandemic's deaths; deaths, not recessions, drive it"),
        "growth (ten-year, real)": (f"{rv['real_growth']:+.1f}% a year (2012-2022)", "funeral homes' revenue, deflated by "
                                                                                      "funeral prices"),
        "research and development": ("none reported", "SCI reports no research and development"),
    }
    R["board"] = dict(report=rep, rows=W.board_rows(rep), gaps=W.gaps(rep), coverage=W.coverage(rep))

    # the sweep
    srcs = [W.Source("SCI, Form 10-K", "sec.gov", "filing"), W.Source("Carriage Services, Form 10-K", "sec.gov", "filing"),
            W.Source("Matthews International, Form 10-K", "sec.gov", "filing"),
            W.Source("SCI, Carriage, Matthews: company facts", "data.sec.gov", "filing"),
            W.Source("Census Bureau, population estimates", "census.gov", "official"),
            W.Source("Census Bureau, projections of 2017 and 2023", "census.gov", "official"),
            W.Source("Census Bureau, Services Annual Survey", "fred.stlouisfed.org", "official"),
            W.Source("Census Bureau, Statistics of US Businesses", "census.gov", "official"),
            W.Source("BLS, consumer price index", "bls.gov", "official"), W.Source("BLS, occupational employment", "bls.gov", "official"),
            W.Source("FTC Funeral Rule, eCFR", "ecfr.gov", "official"), W.Source("Federal Register, FTC notices", "federalregister.gov", "official")]
    rep.sources = srcs
    R["sweep"] = dict(sources=srcs, kinds=W.sources_by_kind(rep), rows=len(register_rows(64)),
                      jobs=5, total_rows=len(register_rows()), extracts=len(JOBS), tables=len(TABLES))

    # Called it?
    p17 = D["projection 2017"]
    R["called"] = dict(p17={y: p17[y] for y in (2021, 2022, 2023, 2024)}, est={y: est[y] for y in (2021, 2022, 2023, 2024)},
                       miss={y: 100 * (p17[y] / est[y] - 1) for y in range(2017, 2025)},
                       p23_2024=D["projection 2023"][2024], p23_2027=D["projection 2023"][2027],
                       p23_miss=100 * (D["projection 2023"][2024] / est[2024] - 1),
                       ours=len(calls(ours=True)), theirs=len(calls(ours=False)),
                       first_due=min(c.due for c in calls(ours=True) if c.due))
    return R


def main():
    R = results()
    Dd = R["deaths"]
    print("deaths", {y: Dd["est"][y] for y in (2011, 2019, 2021, 2024)}, "peak", Dd["peak_year"], Dd["peak"], "2030", Dd["y2030"],
          "2040", Dd["y2040"], "growth", round(Dd["growth"], 2))
    rv = R["revenue"]
    print("revenue 2022", round(rv["funeral"][2022], 2), round(rv["cemetery"][2022], 2), "real growth", round(rv["real_growth"], 2),
          "nominal", round(rv["nominal_growth"], 2))
    pr = R["prices"]
    print("prices since", pr["base"], round(pr["funeral"][pr["last"]]), round(pr["all"][pr["last"]]), round(pr["fun_growth"], 2),
          round(pr["all_growth"], 2))
    st = R["structure"]
    print("structure", st["funeral"]["firms"], st["funeral"]["estab"], round(st["big_share"], 1), round(st["big_estab"], 1),
          round(st["small_firms"], 1), round(st["sci_share"], 1), round(st["per_home"], 2), round(st["payroll_share"], 1))
    print("labour", R["labour"])
    sc = R["sci"]
    print("sci", round(sc["roic_median"], 1), round(sc["gm"], 1), round(sc["om"], 1), round(sc["intensity"], 2), round(sc["funeral_gm"], 1),
          round(sc["rev_fall"], 1), round(sc["gp_fall"], 1), round(sc["rev_jump"], 1))
    hm = R["home"]
    print("home", {k: round(v, 2) for k, v in hm["year"].items()}, round(hm["mix"]), round(hm["volume"], 2))
    for row in R["board"]["rows"]:
        print("  board", row)
    print("gaps", R["board"]["gaps"], "coverage", R["board"]["coverage"])
    print("sweep", R["sweep"]["kinds"], R["sweep"]["rows"])
    print("called", R["called"])


if __name__ == "__main__":
    main()

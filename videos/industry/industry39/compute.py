"""Every number in Part 39 of *Industry, Built* ("Media and Streaming"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry39.compute        # prints the film's numbers; writes .cache/industry39/computed.json

Items:
    hook        the bundle's reach then and now; Netflix's members; 2026's deals
    run         the Run it studio: a slate of ten from thirty pitches, or five (the Works)
    windows     a film sold five times, and amortized against its forecast revenue
    bundle      why selling channels together raised revenue (the Works), and what is left of it
    netflix     the streamer: members, revenue, margins, content spending, the sharing crackdown
    others      Disney, Comcast, Charter and Paramount: the old groups in the new business
    traffic     the intermission's series: cable prices, film jobs, broadcast prices
    cinema      the box office, the split of a ticket, the popcorn
    deals       Netflix, Paramount Skydance and Warner Bros.; Fox and Roku
    landscape   the companies by revenue and margin
    called      Netflix's 2022 forecasts; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import studio

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry39"

NAMES = {"NFLX": ("Netflix", "streamer"), "DIS": ("Disney", "group"), "CMCSA": ("Comcast", "group"), "WBD": ("Warner Bros. Discovery", "group"),
         "PARA": ("Paramount", "group"), "FOXA": ("Fox", "group"), "CHTR": ("Charter", "pipe"), "ROKU": ("Roku", "pipe"),
         "SIRI": ("SiriusXM", "audio"), "AMC": ("AMC Entertainment", "cinema"), "CNK": ("Cinemark", "cinema"), "IMAX": ("IMAX", "cinema"),
         "LION": ("Lionsgate", "studio"), "NXST": ("Nexstar", "broadcast"), "SBGI": ("Sinclair", "broadcast"), "GTN": ("Gray", "broadcast"),
         "AMCX": ("AMC Networks", "group"), "FUBO": ("Fubo", "pipe"), "IQ": ("iQiyi (China)", "streamer")}
# foreign filers in the landscape, converted at the Federal Reserve's H.10 annual average for the fiscal year (Filing Room:
# fred_auto holds AEXCHUS); margins need no conversion
FX = {"CNY": "AEXCHUS"}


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


def _rebase(s: dict, start: str) -> dict:
    b = s[start]
    return {_ym(m): 100 * v / b for m, v in s.items() if m >= start}


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_media"))
    fx = {s_: {int(m[:4]): v for m, v in d.items()} for s_, d in _monthly(read("fred_auto")).items() if s_ in FX.values()}
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_media"):
        if not r.get("revenue"):
            continue
        sec[r["ticker"]][_fy(str(r["year_end"]))] = r
    last = {t: max(d) for t, d in sec.items()}

    def g(t, item, y=None):
        y = last[t] if y is None else y
        return sec[t][y].get(item) if y in sec[t] else None

    mem = {2011: get("nf39.m11"), 2012: get("nf39.m12"), 2013: get("nf39.m13"), 2014: get("nf39.m14"), 2015: get("nf39.m15"),
           2016: get("nf39.m16"), 2017: get("nf39.m17"), 2018: get("nf39.m18"), 2019: get("nf39.m19"), 2020: get("nf39.m20"),
           2021: get("nf39.m21"), 2022: get("nf39.m22"), 2023: get("nf39.m23"), 2024: get("nf39.m24")}

    # the hook
    R["hook"] = dict(espn13=get("di39.espn13"), subs26=get("di39.subs26"), mem=mem, nf_rev=get("nf39.rev"), wbd=get("wb39.close"),
                     fee=get("nf39.fee"))

    # Run it
    S = studio.Slate(pitches=int(get("wk39.pitches")), slate=int(get("wk39.slate")), budget=get("wk39.budget") * 1e6,
                     mu=get("wk39.mu"), sigma=get("wk39.sigma"), noise=get("wk39.noise"))
    rules = {k: S.run(k) for k in ("random", "judgment", "perfect")}
    R["run"] = dict(slate=dict(pitches=S.pitches, n=S.slate, budget=S.budget, mu=S.mu, sigma=S.sigma, noise=S.noise,
                               median=S.median_multiple(), mean=S.mean_multiple()),
                    rules=rules, noise={nz: S.with_(noise=nz).run("judgment") for nz in (0.5, 1.0, 2.0, 3.0, 5.0)},
                    dist=_dist(S), half=S.with_(slate=S.slate // 2).run("judgment"))

    # windows and amortization
    w = studio.windows(300.0)
    rev_by_year = [0.0] * 6
    for _, t, v in w:
        rev_by_year[min(int(t), 5)] += v
    R["windows"] = dict(windows=w, amort=studio.amortize(200.0, rev_by_year), cost=200.0, years=list(range(6)))

    # the bundle
    R["bundle"] = dict(by={n: studio.bundle(n, zero=get("wk39.zero")) for n in (2, 5, 10, 20, 40, 60)},
                       espn13=get("di39.espn13"), subs26=get("di39.subs26"), chtr={2023: get("ch39.video23"), 2025: get("ch39.video25")},
                       prog=(get("ch39.prog24"), get("ch39.prog25")), cmcsa=get("cm39.video"))

    # Netflix
    nf = {y: (sec["NFLX"][y]["revenue"], sec["NFLX"][y].get("operating_income")) for y in sorted(sec["NFLX"]) if y >= 2010}
    R["netflix"] = dict(mem=mem, hist=nf, rev=get("nf39.rev"), margin=get("nf39.margin"), amort=get("nf39.amort"), adds=get("nf39.adds"),
                        staff=get("nf39.staff"), q3=get("nf39.q3"), q3p=get("nf39.q3prev"), q3m=get("nf39.q3margin"),
                        sharing=get("nf39.sharing"), ytd=get("nf39.ytd"), ytdp=get("nf39.ytdprev"))

    # a subscriber's arithmetic
    ad, chn, pr = get("wk39.adds") * 1e6, get("wk39.churn"), get("wk39.price")
    R["subscriber"] = dict(adds=ad, churn=chn, price=pr, steady={c: studio.steady(ad, c) for c in (0.015, 0.02, 0.025, 0.035, 0.05)},
                           life={c: studio.lifetime(pr, c) for c in (0.015, 0.025, 0.05)},
                           arm24=nf[2024][0] * 1e9 / ((mem[2023] + mem[2024]) / 2 * 1e6) / 12)

    # the old groups
    R["others"] = dict(dis=dict(rev=get("di39.rev"), ent=get("di39.ent"), sports=get("di39.sports"), exp=get("di39.exp"),
                                segop=get("di39.segop"), segop25=get("di39.segop25")),
                       media=get("cm39.media"), media24=get("cm39.media24"), paramount=get("ps39.subs"))

    # the intermission
    R["traffic"] = dict(cable=_rebase(f["CUUR0000SERA02"], "2000-01"), cpi=_rebase(f["CPIAUCNS"], "2000-01"),
                        jobs={int(m[:4]): v for m, v in f["IPUJN5121W200000000"].items()},
                        tv=_rebase(f["PCU515120515120"], "2001-06"), cpi01=_rebase(f["CPIAUCNS"], "2001-06"))

    # cinema
    box = {2016: get("am39.box16"), 2019: get("am39.box19"), 2020: get("am39.box20"), 2021: get("am39.box21"), 2022: get("am39.box22"),
           2023: get("am39.box23"), 2024: get("am39.box24")}
    R["cinema"] = dict(box=box, att19=get("am39.att19"), att24=get("am39.att24"), adm=get("am39.adm"), film=get("am39.film"), fb=get("am39.fb"),
                       fbcost=get("am39.fbcost"), perpatron=get("am39.perpatron"), ticket=get("am39.ticket"), top3=get("am39.top3"),
                       imax=get("am39.imax"), imax_rev=g("IMAX", "revenue"), imax_op=g("IMAX", "operating_income"),
                       amc_op={y: sec["AMC"][y].get("operating_income") for y in sorted(sec["AMC"]) if y >= 2015},
                       amc_rev={y: sec["AMC"][y]["revenue"] for y in sorted(sec["AMC"]) if y >= 2015})

    # deals
    R["deals"] = dict(wbd=get("wb39.close"), fee=get("nf39.fee"), wbd_rev=g("WBD", "revenue"), roku_rev=g("ROKU", "revenue"),
                      fox_rev=g("FOXA", "revenue"))

    # landscape
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec:
            continue
        ys = sorted(sec[tk])
        yy = ys[-1]
        mm = [sec[tk][k]["operating_income"] / sec[tk][k]["revenue"] for k in ys if yy - 4 <= k <= yy and sec[tk][k].get("operating_income") is not None]
        cur = sec[tk][yy]["currency"]
        if not mm or (cur != "USD" and cur not in FX):
            continue
        rate = 1.0 if cur == "USD" else fx[FX[cur]][yy]
        comp.append(dict(name=nm, group=grp, rev=sec[tk][yy]["revenue"] / rate, margin=float(np.median(mm)), fy=yy, tk=tk,
                         currency=cur, rate=rate))
    R["landscape"] = dict(companies=comp)

    # Called it?
    q4_25 = get("nf39.rev") - get("nf39.ytdprev")
    est26 = get("nf39.ytd") + q4_25 * get("nf39.q3") / get("nf39.q3prev")
    R["called"] = dict(fc1=get("nf39.fc1"), ac1=get("nf39.ac1"), fc2=get("nf39.fc2"), ac2=get("nf39.ac2"), sharing=get("nf39.sharing"),
                       m21=mem[2021], m24=mem[2024], rev25=get("nf39.rev"), q3=get("nf39.q3"), q3p=get("nf39.q3prev"), q4_25=q4_25,
                       est26=est26, target=57.0, prob=0.5, need=57.0 / est26 - 1, g25=get("nf39.rev") / nf[2024][0] - 1,
                       g_ytd=get("nf39.ytd") / get("nf39.ytdprev") - 1, g_q3=get("nf39.q3") / get("nf39.q3prev") - 1)
    return R


def _dist(S: studio.Slate) -> dict:
    """The spread of one title's revenue multiple: shares of titles by band."""
    rng = np.random.default_rng(S.seed)
    m = np.exp(S.mu + S.sigma * rng.standard_normal(200000))
    bands = [(0, 0.5), (0.5, 1), (1, 2), (2, 5), (5, 1e9)]
    return {f"{a}-{b}": float(((m >= a) & (m < b)).mean()) for a, b in bands} | dict(
        top10_share=float(np.sort(m)[::-1][:20000].sum() / m.sum()))


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", {k: v for k, v in R["hook"].items() if k != "mem"})
    U = R["run"]
    print("slate", U["slate"])
    for k, v in U["rules"].items():
        print(k, round(v["ret"], 3), round(v["p_loss"], 3), round(v["top_share"], 3), round(v["losers"], 3), round(v["profit"] / 1e6), [round(x, 2) for x in v["avg_sorted"]])
    h = U["half"]
    print("half", round(h["ret"], 3), round(h["p_loss"], 3), round(h["top_share"], 3), round(h["profit"] / 1e6), [round(x, 2) for x in h["avg_sorted"]])
    print("noise", {k: (round(v["ret"], 3), round(v["p_loss"], 3)) for k, v in U["noise"].items()})
    print("dist", {k: round(v, 3) for k, v in U["dist"].items()})
    print("windows", R["windows"])
    print("bundle", {k: (round(v["separate"], 2), round(v["bundle"], 2), round(v["served"], 3), round(v["value"], 2)) for k, v in R["bundle"]["by"].items()})
    N = R["netflix"]
    print("netflix", {k: v for k, v in N.items() if k not in ("mem", "hist")}, {y: (round(a, 2), round(b or 0, 2)) for y, (a, b) in N["hist"].items()})
    print("others", R["others"])
    T = R["traffic"]
    print("cable", round(T["cable"][max(T["cable"])], 1), "cpi", round(T["cpi"][max(T["cpi"])], 1), "jobs", T["jobs"][min(T["jobs"])], T["jobs"][max(T["jobs"])],
          "tv", round(T["tv"][max(T["tv"])], 1), "cpi01", round(T["cpi01"][max(T["cpi01"])], 1))
    print("cinema", {k: v for k, v in R["cinema"].items() if k not in ("amc_op", "amc_rev")}, R["cinema"]["amc_op"])
    print("deals", R["deals"])
    print("called", R["called"])
    print("landscape", sorted([(c["name"], round(c["rev"], 2), round(100 * c["margin"], 1), c["fy"]) for c in R["landscape"]["companies"]], key=lambda t: -t[1]))


if __name__ == "__main__":
    main()

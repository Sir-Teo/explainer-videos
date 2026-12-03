"""Every number in Part 40 of *Industry, Built* ("Video Games"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry40.compute        # prints the film's numbers; writes .cache/industry40/computed.json

Items:
    hook        Grand Theft Auto VI's first day; the industry's buyers
    run         the Run it console: hardware price and fee against a rival (the Works)
    store       a game's dollar; the app stores' 30% and the court
    live        live services: the game that never ends
    f2p         free to play: Roblox's users, payers and creators
    platforms   Sony's, Microsoft's and Nintendo's game businesses
    traffic     the intermission's series: game prices, toys, the shop that sold discs
    deals       Activision Blizzard and Electronic Arts
    landscape   the companies by revenue and margin, in five regions; the giants' games revenue in dollars; India
    called      Take-Two's release dates for Grand Theft Auto VI; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get, span
from explainer.industry.works import console, studio

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry40"

NAMES = {"TTWO": ("Take-Two", "publisher"), "EA": ("Electronic Arts", "publisher"), "ATVI": ("Activision Blizzard", "publisher"),
         "RBLX": ("Roblox", "platform"), "U": ("Unity", "tools"), "PLTK": ("Playtika", "mobile"), "GME": ("GameStop", "retail"),
         "CRSR": ("Corsair", "hardware"), "LOGI": ("Logitech", "hardware"), "NTES": ("NetEase (China)", "publisher")}
FX = {"CNY": "AEXCHUS", "JPY": "AEXJPUS", "KRW": "AEXKOUS", "EUR": "AEXUSEU"}   # FRED's annual averages of the Fed's H.10 rates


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
    f = _monthly(read("fred_games"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_games"):
        if not r.get("revenue"):
            continue
        sec[r["ticker"]][_fy(str(r["year_end"]))] = r
    last = {t: max(d) for t, d in sec.items()}

    def g(t, item, y=None):
        y = last[t] if y is None else y
        return sec[t][y].get(item) if y in sec[t] else None

    R["hook"] = dict(series=get("tt40.series"), dayone=get("tt40.dayone"), pre=get("tt40.prerelease"), gta5=get("tt40.gta5"), ea=get("ea40.price"),
                     atvi=get("at40.price"), msft=get("ms40.total"), nb26=get("tt40.nb26"))

    # Run it
    G = console.Generation(households=get("wk40.households"), cost=get("wk40.cost"), spend=get("wk40.spend"),
                           rival_price=get("wk40.rival"), rival_fee=get("wk40.fee"), dev_cost=get("wk40.devcost"),
                           elasticity=get("wk40.elasticity"))
    fee = get("wk40.fee")
    prices = list(range(299, 700, 25))
    sweep = {p: G.run(p, fee) for p in prices}
    best = max(sweep, key=lambda p: sweep[p]["profit"])
    fees = {f_: G.run(best, f_) for f_ in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7)}
    keep = lambda d: {k: v for k, v in d.items()}  # noqa: E731
    R["run"] = dict(gen=dict(households=G.households, cost=G.cost, cost_fall=G.cost_fall, spend=G.spend, rival_price=G.rival_price,
                             rival_fee=G.rival_fee, years=G.years, dev_cost=G.dev_cost),
                    sweep={p: keep(v) for p, v in sweep.items()}, best=best, fees=fees,
                    even=G.run(G.rival_price, fee), under=G.run(G.rival_price - 50, fee), over=G.run(G.rival_price + 50, fee))
    by_spend = {}
    for sp in (span("wk40.spend")[0], G.spend, span("wk40.spend")[1]):
        Gs = G.with_(spend=sp)
        sw_ = {p: Gs.run(p, fee) for p in prices}
        bp = max(sw_, key=lambda p: sw_[p]["profit"])
        by_spend[sp] = dict(best=bp, profit=sw_[bp]["profit"], share=sw_[bp]["final_share"], hw0=sw_[bp]["hw"][0])
    R["run"]["by_spend"] = by_spend
    joint = max(((G.run(p, f_)["profit"], p, f_) for f_ in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9) for p in range(199, 700, 25)))
    jr = G.run(joint[1], joint[2])
    R["run"]["joint"] = dict(profit=joint[0], price=joint[1], fee=joint[2], share=jr["final_share"], titles=jr["final_titles"],
                             rival_titles=jr["rival_titles"])

    # sequels as insurance: the same slate with a narrower spread of outcomes (the Works' studio from Part 39)
    base = studio.Slate()
    R["sequel"] = dict(original=base.run("judgment"), sequel=base.with_(sigma=get("wk40.sigma_seq"), mu=get("wk40.mu_seq")).run("judgment"),
                       sigma=base.sigma, sigma_seq=get("wk40.sigma_seq"), median=base.median_multiple(),
                       median_seq=base.with_(mu=get("wk40.mu_seq")).median_multiple())

    # a game's dollar and the stores
    R["store"] = dict(console=console.store_split(70.0, get("ep40.cut") / 100, 0.0, 0.15),
                      epic=console.store_split(70.0, get("ep40.egs") / 100, 0.0, 0.15), cut=get("ep40.cut"), games=get("ep40.games"),
                      margin=get("ep40.margin"), egs=get("ep40.egs"), link=get("ep40.link"), card=get("wk40.card"),
                      budgets=(span("wk40.devcost")[0], get("wk40.devcost"), span("wk40.devcost")[1]),
                      ten=[("pay inside the app, 2024", 10 * get("ep40.cut") / 100, 0.0),
                           ("follow a link out, 2024 rules", 10 * get("ep40.link") / 100, 10 * get("wk40.card")),
                           ("follow a link out, after April 2025", 0.0, 10 * get("wk40.card"))])

    # live services
    R["live"] = dict(ea=get("ea40.live"), rcs=get("tt40.rcs"), mobile=get("tt40.mobile"), ea_nb=get("ea40.nb26"), ea_rev=get("ea40.rev26"),
                     tt_nb=get("tt40.nb26"), tt_nb25=get("tt40.nb25"))

    # free to play
    R["f2p"] = dict(console.f2p(get("rb40.dau") * 1e6, get("rb40.payers") / get("rb40.dau"), get("rb40.perpayer")), dau=get("rb40.dau"),
                    payers=get("rb40.payers"), perdau=get("rb40.perdau"), perpayer=get("rb40.perpayer"), top50=get("rb40.top50"),
                    q3=get("rb40.q3"), q3p=get("rb40.q3prev"), devex=get("rb40.devex"), rb_rev=g("RBLX", "revenue"),
                    rb_op=g("RBLX", "operating_income"))

    # platforms
    R["platforms"] = dict(sony=dict(sw=(get("so40.sw23"), get("so40.sw")), net=(get("so40.net23"), get("so40.net")),
                                    hw=(get("so40.hw23"), get("so40.hw")), op={2023: get("so40.op23"), 2024: get("so40.op24"), 2025: get("so40.op")},
                                    sales=get("so40.sales")),
                          xbox={2024: get("ms40.xbox24"), 2025: get("ms40.xbox25"), 2026: get("ms40.xbox26")},
                          nintendo={2025: dict(sales=get("ni40.sales25"), gp=get("ni40.gp25"), op=get("ni40.op25")),
                                    2026: dict(sales=get("ni40.sales"), gp=get("ni40.gp"), op=get("ni40.op"))}, sw2=get("ni40.sw2"))

    # the intermission
    gme = {y: sec["GME"][y]["revenue"] for y in sorted(sec["GME"])}
    R["traffic"] = dict(ppi=_rebase(f["PCU5112105112107"], "2013-12"), cpi=_rebase(f["CPIAUCNS"], "2013-12"),
                        toys=_rebase(f["CUUR0000SERE01"], "2000-01"), cpi00=_rebase(f["CPIAUCNS"], "2000-01"), gme=gme)

    # deals
    R["deals"] = dict(atvi=get("at40.price"), msft=get("ms40.total"), ea=get("ea40.price"), atvi_rev=g("ATVI", "revenue"),
                      ea_rev=g("EA", "revenue"), ea_op=g("EA", "operating_income"), atvi_op=g("ATVI", "operating_income"),
                      hist={k: {y: sec[k][y]["revenue"] for y in sorted(sec[k]) if y >= 2009} for k in ("EA", "ATVI", "TTWO")})

    # landscape: US filers and NetEase's Form 20-F from the SEC's company facts; Krafton and CD Projekt from their own reports
    fxr: dict = collections.defaultdict(dict)
    for name in ("fred_auto", "fred_elec"):
        for s_, d in _monthly(read(name)).items():
            if s_ in FX.values():
                fxr[s_].update({int(m[:4]): v for m, v in d.items()})
    rate = lambda cur, y: 1.0 if cur == "USD" else (1 / fxr["AEXUSEU"][y] if cur == "EUR" else fxr[FX[cur]][y])  # noqa: E731
    inr = {int(m[:4]): v for m, v in _monthly(read("fred_out"))["EXINUS"].items()}
    inr24 = float(np.mean([v for m, v in _monthly(read("fred_out"))["EXINUS"].items() if m.startswith("2024")]))
    pln = get("ecb40.pln") / fxr["AEXUSEU"][2025]   # zloty per dollar: the ECB's zloty per euro over the Fed's dollars per euro
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec or tk == "ATVI":
            continue
        ys = sorted(sec[tk])
        yy = ys[-1]
        mm = [sec[tk][k]["operating_income"] / sec[tk][k]["revenue"] for k in ys if yy - 4 <= k <= yy and sec[tk][k].get("operating_income") is not None]
        cur = sec[tk][yy]["currency"]
        if not mm or (cur != "USD" and cur not in FX):
            continue
        comp.append(dict(name=nm, group=grp, rev=sec[tk][yy]["revenue"] / rate(cur, yy), margin=float(np.median(mm)), fy=yy, tk=tk,
                         currency=cur))
    own = {"Krafton (Korea)": ("kr40.rev", "kr40.op", 1 / fxr["AEXKOUS"][2025], "KRW"),
           "CD Projekt (Poland)": ("cd40.rev", "cd40.ebit", 1 / 1e3 / pln, "PLN")}
    for nm, (rk, ok, to_bn, cur) in own.items():
        ys = range(2021, 2026)
        mm = [get(f"{ok}{y % 100}") / get(f"{rk}{y % 100}") for y in ys]
        comp.append(dict(name=nm, group="publisher", rev=get(f"{rk}25") * to_bn, margin=float(np.median(mm)), fy=2025, tk=nm, currency=cur,
                         last=mm[-1]))
    usd = lambda v, cur, y=2025: v / rate(cur, y)  # noqa: E731
    giants = [("Tencent (China)", usd(get("tc40.domestic") + get("tc40.intl"), "CNY"), "games revenue, 2025"),
              ("Sony (Japan)", usd(get("so40.sales"), "JPY"), "Game & Network Services sales, year to March 2026"),
              ("Microsoft (US)", get("ms40.xbox26"), "XBOX revenue, year to June 2026"),
              ("Nintendo (Japan)", usd(get("ni40.sales"), "JPY"), "net sales, year to March 2026"),
              ("NetEase (China)", usd(get("ne40.games"), "CNY"), "games and related services, 2025"),
              ("Electronic Arts (US)", get("ea40.rev26"), "net revenue, year to March 2026"),
              ("Take-Two (US)", g("TTWO", "revenue"), "net revenue, year to March 2026"),
              ("Roblox (US)", g("RBLX", "revenue"), "revenue, 2025"),
              ("Krafton (Korea)", get("kr40.rev25") / fxr["AEXKOUS"][2025], "revenue, 2025"),
              ("CD Projekt (Poland)", get("cd40.rev25") / 1e3 / pln, "sales revenues, 2025")]
    R["landscape"] = dict(companies=comp, xbox=get("ms40.xbox26"), giants=giants,
                          tencent=dict(domestic=get("tc40.domestic"), intl=get("tc40.intl")),
                          india=dict(inr=get("in40.market"), usd=get("in40.market") / inr24, money=get("in40.money"), rate=inr24,
                                     last_rate=inr[max(inr)]),
                          rates=dict(cny=fxr["AEXCHUS"][2025], jpy=fxr["AEXJPUS"][2025], krw=fxr["AEXKOUS"][2025], pln=pln))

    # Called it?
    R["called"] = dict(lo=get("tt40.guide_lo"), hi=get("tt40.guide_hi"), h1=get("tt40.h1"), q2=get("tt40.q2"), q2p=get("tt40.q2prev"),
                       nb26=get("tt40.nb26"),
                       target=8.2, prob=0.6, dayone=get("tt40.dayone"), pre=get("tt40.prerelease"))
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    print("hook", R["hook"])
    U = R["run"]
    print("best", U["best"], {p: (round(v["profit"] / 1e9, 2), round(v["hw_total"] / 1e9, 2), round(v["sw_total"] / 1e9, 2), round(v["final_share"], 2))
                              for p, v in U["sweep"].items()})
    print("fees", {f_: (round(v["profit"] / 1e9, 2), round(v["final_share"], 2), round(v["final_titles"]), round(v["rival_titles"])) for f_, v in U["fees"].items()})
    for k in ("even", "under", "over"):
        v = U[k]
        print(k, round(v["final_share"], 2), round(v["final_titles"]), round(v["rival_titles"]), round(v["profit"] / 1e9, 2))
    print("store", R["store"])
    print("live", R["live"])
    print("f2p", R["f2p"])
    print("platforms", R["platforms"])
    T = R["traffic"]
    print("ppi", round(T["ppi"][max(T["ppi"])], 1), "cpi", round(T["cpi"][max(T["cpi"])], 1), "toys", round(T["toys"][max(T["toys"])], 1),
          "cpi00", round(T["cpi00"][max(T["cpi00"])], 1), "gme", {y: round(v, 2) for y, v in T["gme"].items()})
    print("deals", R["deals"])
    print("called", R["called"])
    print("giants", [(n, round(v, 2)) for n, v, _ in R["landscape"]["giants"]], "india", R["landscape"]["india"], R["landscape"]["rates"])
    print("nintendo", R["platforms"]["nintendo"])
    print("landscape", sorted([(c["name"], round(c["rev"], 2), round(100 * c["margin"], 1), c["fy"]) for c in R["landscape"]["companies"]], key=lambda t: -t[1]))


if __name__ == "__main__":
    main()

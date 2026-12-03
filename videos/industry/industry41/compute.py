"""Every number in Part 41 of *Industry, Built* ("Music, Books and Creators"), from the Register, the Filing Room and
the Works.

    python -m videos.industry.industry41.compute        # prints the film's numbers; writes .cache/industry41/computed.json

Items:
    hook        the record business's fall and return; Spotify's users
    run         the Run it pool: a month's streaming money under two rules (the Works)
    dollar      a subscription's split; Spotify's margin over time; the per-stream value
    rights      two copyrights: Warner Music's revenue by kind; the Copyright Royalty Board's rates; Sony's streaming
    label       the label as an investor: A&R, a deal's recoupment, the majors' share
    streamer    Spotify's users, revenue, profit and ARPU
    traffic     the intermission's series: the Census Bureau's revenues, concert and book prices
    catalogue   a catalogue valued as an annuity; Reservoir; Warner's fund; music publishers' revenue
    live        Live Nation's segments; a ticket's split; the antitrust case
    books       HarperCollins, Wiley, book publishers' revenue and book prices; creators and the long tail
    landscape   the companies by revenue and margin, Tencent Music (China) and Pearson (UK) among them
    called      Spotify's 2026 guidance against its results; this series' call
"""

from __future__ import annotations

import collections
import functools
import json
from pathlib import Path

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get, span
from explainer.industry.works import catalogue

OUT = Path(__file__).resolve().parents[3] / ".cache" / "industry41"

NAMES = {"SPOT": ("Spotify", "streaming"), "WMG": ("Warner Music", "label"), "LYV": ("Live Nation", "live"),
         "RSVR": ("Reservoir", "label"), "SIRI": ("SiriusXM", "radio"), "IHRT": ("iHeartMedia", "radio"),
         "MSGE": ("MSG Entertainment", "live"), "SPHR": ("Sphere", "live"), "EB": ("Eventbrite", "live"),
         "SCHL": ("Scholastic", "books"), "WLY": ("Wiley", "books"), "BNED": ("B&N Education", "books"),
         "TME": ("Tencent Music (China)", "streaming"), "PSO": ("Pearson (UK)", "books")}


def _annual(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        by[r["series"]][int(str(r["month"])[:4])] = r["value"]
    return by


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
    fa = _annual(read("fred_music"))
    fm = _monthly(read("fred_music"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_music"):
        if not r.get("revenue"):
            continue
        sec[r["ticker"]][_fy(str(r["year_end"]))] = r

    rec = fa["REVEF51222ALLEST"]
    R["hook"] = dict(rec=rec, rec02=rec[2002], rec_low=min(rec.values()), rec_low_y=min(rec, key=rec.get), rec22=rec[2022],
                     mau=get("sp41.mau2025"), subs=get("sp41.subs2025"), q3mau=get("sp41.q3mau"), q3subs=get("sp41.q3subs"))

    # Run it: the streaming pool
    pool = catalogue.Pool(price=get("wk41.price"))
    rules = {k: pool.payouts(k) for k in ("pro_rata", "user_centric")}
    st = pool.streams()
    loops = {}
    for share in (0.0, 0.002, 0.005, 0.01, 0.02):
        g = dict(pool.groups)
        h = g["loop"]
        g["loop"] = (share, h[1], h[2])
        g["casual"] = (0.55 + 0.002 - share, *g["casual"][1:])
        pl = pool.with_(groups=g)
        loops[share] = dict(pro=pl.payouts("pro_rata"), uc=pl.payouts("user_centric"))
    R["run"] = dict(groups={k: dict(share=v[0], streams=v[1], mix=v[2]) for k, v in pool.groups.items()}, accounts=pool.accounts,
                    price=pool.price, rights=pool.rights, money=pool.accounts * pool.price * pool.rights, streams=st,
                    per_stream=pool.per_stream(), rules=rules, by_group={k: pool.by_group(k) for k in rules}, loops=loops)
    # option C: pro rata, but no account's plays count beyond a monthly cap
    cap = get("wk41.cap")
    capped = pool.with_(groups={k: (v[0], min(v[1], cap), v[2]) for k, v in pool.groups.items()})
    R["run"]["capped"] = dict(cap=cap, pay=capped.payouts("pro_rata"), per_stream=capped.per_stream())

    # a stream's dollar
    gm = {y: 1 - sec["SPOT"][y]["cost"] / sec["SPOT"][y]["revenue"] for y in sorted(sec["SPOT"]) if sec["SPOT"][y].get("cost")}
    sp = catalogue.split(price=get("wk41.price"), service=get("sp41.gm") / 100, songs=get("cr41.rate2026") / 100,
                         artist_royalty=get("wk41.royalty"), writer_share=get("wk41.writer"))
    streams_month = sum(v["share"] * v["streams"] for k, v in R["run"]["groups"].items() if k != "loop")
    R["dollar"] = dict(split=sp, gm=gm, rate26=get("cr41.rate2026"), gm25=get("sp41.gm"), royalty=get("wk41.royalty"),
                       writer=get("wk41.writer"), price=get("wk41.price"), per_stream=pool.per_stream(),
                       artist_per_stream=pool.per_stream() * (1 - get("cr41.rate2026") / 100 / pool.rights) * get("wk41.royalty"),
                       streams_month=streams_month)

    # two copyrights
    R["rights"] = dict(rec=get("wm41.rec"), pub=get("wm41.pub"), digital=get("wm41.digital"), physical=get("wm41.physical"),
                       services=get("wm41.services"), licensing=get("wm41.licensing"), pubdigital=get("wm41.pubdigital"),
                       perf=get("wm41.perf"), mech=get("wm41.mech"), sync=get("wm41.sync"), recoi=get("wm41.recoi"),
                       puboi=get("wm41.puboi"),
                       crb={2023: get("cr41.rate2023"), 2024: get("cr41.rate2024"), 2025: get("cr41.rate2025"),
                            2026: get("cr41.rate2026"), 2027: get("cr41.rate2027")},
                       sony=dict(stream=get("so41.stream"), stream23=get("so41.stream23"), pub=get("so41.pub"), sales=get("so41.sales"),
                                 op=get("so41.op")))

    # the label
    deal = catalogue.Deal(royalty=get("wk41.royalty"))
    wm = {y: dict(rev=sec["WMG"][y]["revenue"], oi=sec["WMG"][y]["operating_income"]) for y in sorted(sec["WMG"])
          if sec["WMG"][y].get("operating_income") is not None}
    R["label"] = dict(ar=get("wm41.ar"), product=get("wm41.product"), rev=get("wm41.rec") + get("wm41.pub") - 0.005, top3=get("wm41.top3"),
                      majors=get("sp41.majors"), deal=dict(advance=deal.advance, recording=deal.recording, royalty=deal.royalty,
                                                           per_stream=deal.per_stream, streams0=deal.streams0, decay=deal.decay,
                                                           **deal.path()),
                      deal_hi=catalogue.Deal(royalty=span("wk41.royalty")[1]).path(), wmg=wm)

    # the streamer
    years = list(range(2016, 2026))
    mau = {2016: get("sp41.mau2016"), 2017: get("sp41.mau2017"), 2018: get("sp41.mau2018"), 2019: get("sp41.mau2019"),
           2020: get("sp41.mau2020"), 2021: get("sp41.mau2021"), 2022: get("sp41.mau2022"), 2023: get("sp41.mau2023"),
           2024: get("sp41.mau2024"), 2025: get("sp41.mau2025")}
    subs = {2016: get("sp41.subs2016"), 2017: get("sp41.subs2017"), 2018: get("sp41.subs2018"), 2019: get("sp41.subs2019"),
            2020: get("sp41.subs2020"), 2021: get("sp41.subs2021"), 2022: get("sp41.subs2022"), 2023: get("sp41.subs2023"),
            2024: get("sp41.subs2024"), 2025: get("sp41.subs2025")}
    spot = {y: dict(rev=sec["SPOT"][y]["revenue"], oi=sec["SPOT"][y]["operating_income"]) for y in years}
    R["streamer"] = dict(mau=mau, subs=subs, spot=spot, arpu=get("sp41.arpu"), arpu24=get("sp41.arpu24"), premium=get("sp41.premium"),
                         q3rev=get("sp41.q3rev"), q3rev25=get("sp41.q3rev25"), q3oi=get("sp41.q3oi"), q3gm=get("sp41.q3gm"))

    # the intermission
    def pub_rev():
        out = {y: v / 1e3 for y, v in fa["REVEF51223ALLEST"].items()}
        out.update({y: v / 1e6 for y, v in fa["AIES51223RCT00US"].items() if y > 2022})
        return out

    def books_rev():
        out = {y: v / 1e3 for y, v in fa["REVEF51113ALLEST"].items()}
        out.update({y: v / 1e6 for y, v in fa["AIES51113RCT00US"].items() if y > 2022})
        return out

    def live_rev():
        out = {y: v / 1e3 for y, v in fa["REVEF7113ALLEST"].items()}
        out.update({y: v / 1e6 for y, v in fa["AIES7113RCT00US"].items() if y > 2022})
        return out

    base = "1997-12"
    reb = lambda s: {_ym(m): 100 * v / s[base] for m, v in s.items() if m >= base}  # noqa: E731
    R["traffic"] = dict(rec={y: v / 1e3 for y, v in rec.items()}, pub=pub_rev(), books=books_rev(), live=live_rev(),
                        concerts=reb(fm["CUUR0000SS62031"]), bookcpi=reb(fm["CUUR0000SERG02"]), cpi=reb(fm["CPIAUCNS"]))

    # catalogues
    cat = catalogue.Catalogue()
    R["catalogue"] = dict(flows=list(cat.flows()[:20]), revenue=cat.revenue, floor=cat.floor, decay=cat.decay, growth=cat.growth,
                          multiples={r_: cat.multiple(r_) for r_ in (0.05, 0.06, 0.07, 0.08, 0.09, 0.10, 0.11)},
                          rate=get("wk41.rate"), buy=get("rs41.buy"), intang=get("rs41.intang"), jv=get("wm41.jv"),
                          pub02=R["traffic"]["pub"][2002], pub24=R["traffic"]["pub"][max(R["traffic"]["pub"])],
                          pub_last=max(R["traffic"]["pub"]))

    # live
    lv = {y: dict(rev=sec["LYV"][y]["revenue"], oi=sec["LYV"][y]["operating_income"]) for y in sorted(sec["LYV"])}
    R["live"] = dict(seg={"Concerts": (get("ln41.concerts"), get("ln41.concerts_aoi")),
                          "Ticketing": (get("ln41.ticketing"), get("ln41.ticketing_aoi")),
                          "Sponsorship & Advertising": (get("ln41.sponsor"), get("ln41.sponsor_aoi"))},
                     concerts23=(get("ln41.concerts23"), get("ln41.concerts_aoi23")), fans=get("ln41.fans"), tickets=get("ln41.tickets"),
                     venues=get("ln41.venues"), settle=get("ln41.settle"), hist=lv,
                     ticket=catalogue.ticket(fee=get("wk41.fee")))

    # books and creators
    lt = catalogue.long_tail(exponent=get("wk41.zipf"))
    lts = {e: catalogue.long_tail(exponent=e) for e in (span("wk41.zipf")[0], get("wk41.zipf"), span("wk41.zipf")[1])}
    R["books"] = dict(hc=get("hc41.rev"), hc25=get("hc41.rev25"), ebitda=get("hc41.ebitda"), digital=get("hc41.digital"),
                      titles=get("hc41.titles"), nyt=get("hc41.nyt"), research=get("wy41.research"), wmargin=get("wy41.margin"),
                      ai_r=get("wy41.ai_r"), ai_l=get("wy41.ai_l"), oa=get("wy41.oa"),
                      books02=R["traffic"]["books"][2002], books_last=R["traffic"]["books"][max(R["traffic"]["books"])],
                      books_y=max(R["traffic"]["books"]),
                      tail={k: v for k, v in lt.items() if k != "pay"}, tail_curve=[float(x) for x in lt["pay"][[0, 9, 99, 999, 9999, 99999, 199999]]],
                      tails={e: {k: v for k, v in d.items() if k != "pay"} for e, d in lts.items()},
                      yt=get("yt41.ads"), yt24=get("yt41.ads24"), ytq3=get("yt41.q3"))

    # landscape; Tencent Music's 2025 from its Form 20-F (the extract ends at 2024); yuan and pounds at FRED's 2025 averages
    fx = get("sp41.fx")
    if "TME" in sec and 2025 not in sec["TME"]:
        sec["TME"][2025] = dict(ticker="TME", year_end="2025-12-31", currency="CNY", revenue=get("tm41.rev25"),
                                operating_income=get("tm41.op25"))
    cny = {int(str(r["month"])[:4]): r["value"] for r in read("fred_auto") if r["series"] == "AEXCHUS"}
    gbp = float(np.mean([r["value"] for r in read("fred_pro") if r["series"] == "EXUSUK" and str(r["month"]).startswith("2025")]))
    comp = []
    for tk, (nm, grp) in NAMES.items():
        if tk not in sec:
            continue
        ys = sorted(sec[tk])
        yy = ys[-1]
        mm = [sec[tk][k]["operating_income"] / sec[tk][k]["revenue"] for k in ys
              if yy - 4 <= k <= yy and sec[tk][k].get("operating_income") is not None]
        if not mm:
            continue
        cur = sec[tk][yy]["currency"]
        if cur not in ("USD", "EUR", "CNY", "GBP"):
            continue
        rev = sec[tk][yy]["revenue"] * {"USD": 1.0, "EUR": 1 / fx, "CNY": 1 / cny.get(yy, cny[max(cny)]), "GBP": gbp}[cur]
        comp.append(dict(name=nm, group=grp, rev=rev, margin=float(np.median(mm)), fy=yy, tk=tk))
    R["landscape"] = dict(companies=comp, fx=fx, hc=get("hc41.rev"), hc_m=get("hc41.ebitda") / get("hc41.rev"),
                          sony=get("so41.sales"), sony_op=get("so41.op"), tme_music=get("tm41.music25"),
                          rates=dict(cny=cny[2025], gbp=gbp))

    # Called it?
    G = {}
    for q, keys in ((1, ("sp41.mau1a", "sp41.mau1g", "sp41.subs1a", "sp41.subs1g", "sp41.rev1a", "sp41.rev1g", "sp41.gm1a",
                         "sp41.gm1g", "sp41.oi1a", "sp41.oi1g")),
                    (2, ("sp41.mau2a", "sp41.mau2g", "sp41.subs2a", "sp41.subs2g", "sp41.rev2a", "sp41.rev2g", "sp41.gm2a",
                         "sp41.gm2g", "sp41.oi2a", "sp41.oi2g")),
                    (3, ("sp41.mau3a", "sp41.mau3g", "sp41.subs3a", "sp41.subs3g", "sp41.rev3a", "sp41.rev3g", "sp41.gm3a",
                         "sp41.gm3g", "sp41.oi3a", "sp41.oi3g"))):
        v = [get(k) for k in keys]
        G[q] = {m: (v[2 * i], v[2 * i + 1]) for i, m in enumerate(("mau", "subs", "rev", "gm", "oi"))}
    est26 = get("sp41.q1rev") + get("sp41.q2rev") + get("sp41.q3rev") + get("sp41.g4rev")
    gm26 = (get("sp41.q1gm") * get("sp41.q1rev") + get("sp41.q2gm") * get("sp41.q2rev") + get("sp41.q3gm") * get("sp41.q3rev")
            + get("sp41.g4gm") * get("sp41.g4rev")) / est26
    R["called"] = dict(guide=G, est26=est26, gm26=gm26, gm25=get("sp41.gm"), gm23=get("sp41.gm23"), g4gm=get("sp41.g4gm"),
                       g4subs=get("sp41.g4subs"), g4rev=get("sp41.g4rev"), target=34.5, prob=0.55)
    return R


def main():
    R = results()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "computed.json").write_text(json.dumps(R, default=str, indent=1))
    H = R["hook"]
    print("hook", {k: v for k, v in H.items() if k != "rec"})
    U = R["run"]
    print("run per stream", round(U["per_stream"], 5), "money", U["money"])
    for k, v in U["rules"].items():
        print(" ", k, {a: round(x / 1e6, 3) for a, x in v.items()})
    print("loops", {s: (round(v["pro"]["farm"] / 1e6, 3), round(v["uc"]["farm"] / 1e6, 3), round(v["pro"]["jazz"] / 1e6, 3)) for s, v in U["loops"].items()})
    D = R["dollar"]
    print("split", [(n, round(x, 2)) for n, x in D["split"]], "gm", {y: round(100 * v, 1) for y, v in D["gm"].items()},
          "artist per stream", round(D["artist_per_stream"], 5))
    print("rights", R["rights"])
    L = R["label"]
    print("label", L["ar"], L["rev"], L["top3"], L["majors"], "deal owed", [round(x / 1e3) for x in L["deal"]["owed"]],
          "label cum", [round(x / 1e3) for x in L["deal"]["label_cum"]], "hi", L["deal_hi"]["recouped"], round(L["deal_hi"]["artist_total"] / 1e3))
    S = R["streamer"]
    print("streamer", {y: (round(v["rev"], 2), round(v["oi"], 3)) for y, v in S["spot"].items()})
    T = R["traffic"]
    print("traffic rec", T["rec"][2002], min(T["rec"].values()), T["rec"][2022], "pub", round(T["pub"][2002], 2), round(T["pub"][max(T["pub"])], 2),
          "books", round(T["books"][2002], 1), round(T["books"][max(T["books"])], 1), "live", round(T["live"][1998], 1), round(T["live"][max(T["live"])], 1),
          "cpi concerts", round(T["concerts"][max(T["concerts"])], 1), "books", round(T["bookcpi"][max(T["bookcpi"])], 1), "all", round(T["cpi"][max(T["cpi"])], 1))
    Ca = R["catalogue"]
    print("catalogue", {r_: round(m, 1) for r_, m in Ca["multiples"].items()}, Ca["buy"], Ca["intang"], Ca["jv"])
    Lv = R["live"]
    print("live", Lv["seg"], Lv["ticket"], {y: (round(v["rev"], 2), round(v["oi"], 3)) for y, v in Lv["hist"].items() if y >= 2018})
    B = R["books"]
    print("books", {k: v for k, v in B.items() if k not in ("tails",)})
    print("tails", B["tails"])
    print("landscape", sorted([(c["name"], round(c["rev"], 2), round(100 * c["margin"], 1), c["fy"]) for c in R["landscape"]["companies"]], key=lambda t: -t[1]))
    print("called", R["called"])


if __name__ == "__main__":
    main()

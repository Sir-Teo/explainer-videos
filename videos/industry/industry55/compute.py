"""Every number in Part 55 of *Industry, Built* ("Sports and Live Entertainment"), from the Register, the Filing Room and the
Works.

    python -m videos.industry.industry55.compute        # prints the film's numbers

Items:
    hook        the Packers' year; the Sports Broadcasting Act; the revenue of America's sports teams since 1998
    run         the Works' league under each set of rules a commissioner can choose; the draft over forty seasons
    rivals      winning is relative: talent against winning percentage; luck's spread and the league's
    rights      where a club's money comes from: Manchester United, the Braves, Formula One, the UFC and WWE
    cartel      revenue sharing, the luxury tax and the competitive balance tax; the Works' sharing and cap
    leagues     closed against open: the Packers against Manchester United; Formula One's prize fund; the Works' open league
    tickets     the intermission: sports tickets' prices against all prices; jobs in spectator sports
    players     the luxury tax schedule; Manchester United's wage bill; the players' share under each rule
    stadiums    Truist Park's bill; the Works' economic-impact study against the net
    live        Live Nation's three businesses; TKO's two; promoters' and teams' revenue
    landscape   listed clubs, leagues' owners, promoters, ticket sellers, bookmakers and data firms
    world       beyond America and Europe: the IPL's media rights, HYBE's concerts, Damai's live business
    called      Minnesota's 2012 forecast of the stadium's gambling taxes against the receipts; our own call
"""

from __future__ import annotations

import collections
import functools

import numpy as np

from explainer.industry.data.fetch import read
from explainer.industry.register import get
from explainer.industry.works import league

NAMES = {"MANU": ("Manchester United", "club"), "MSGS": ("MSG Sports (Knicks, Rangers)", "club"),
         "BATRA": ("Atlanta Braves Holdings", "club"), "TKO": ("TKO (UFC, WWE)", "league"),
         "LMCA": ("Liberty Media (Formula 1, MotoGP)", "league"), "LYV": ("Live Nation", "live"), "SPHR": ("Sphere Entertainment", "live"),
         "MSGE": ("MSG Entertainment", "live"), "SEAT": ("Vivid Seats", "tickets"), "EB": ("Eventbrite", "tickets"),
         "DKNG": ("DraftKings", "betting"), "FLUT": ("Flutter (FanDuel)", "betting"), "CHDN": ("Churchill Downs", "betting"),
         "SRAD": ("Sportradar", "data"), "GENI": ("Genius Sports", "data")}
MN_YEARS = range(2013, 2021)


def at(s: dict, k: float):
    return next(v for kk, v in s.items() if abs(kk - k) < 1e-6)


def _monthly(rows: list) -> dict:
    by: dict = collections.defaultdict(dict)
    for r in rows:
        s = str(r["month"])
        by[r["series"]][int(s[:4]) + (int(s[5:7]) - 1) / 12] = r["value"]
    return by


def base_league(**kw) -> league.League:
    n = int(get("wk55.clubs"))
    lg = league.League(markets=league.markets(n, median=get("wk55.median"), spread=get("wk55.spread")), tv=n * get("wk55.tv"),
                       pull=get("wk55.pull"), ops=get("wk55.ops"), games=int(get("wk55.games")))
    return lg.with_(**kw)


RULES = {"none": {}, "share": {"share": None}, "merit": {"tv_equal": 0.5}, "cap": {"cap": None, "floor": None},
         "wins": {"goal": "wins"}, "open": {"relegation": None, "drop": None, "goal": "wins", "tv_equal": 0.5},
         "patron": {"relegation": None, "drop": None, "goal": "wins", "tv_equal": 0.5, "patron": None}}


def rule(name: str) -> dict:
    vals = {"share": get("wk55.share") / 100, "cap": get("wk55.cap"), "floor": get("wk55.floor"),
            "relegation": get("wk55.relegation"), "drop": int(get("wk55.drop")), "patron": get("wk55.patron")}
    return {k: (vals[k] if v is None else v) for k, v in RULES[name].items()}


def _slim(r: dict) -> dict:
    return {k: (v.tolist() if isinstance(v, np.ndarray) else v) for k, v in r.items()}


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    f = _monthly(read("fred_sport"))
    sec: dict = collections.defaultdict(dict)
    for r in read("sec_sport"):
        sec[r["ticker"]][str(r["year_end"])[:7]] = r

    def yearly(tk, start=2015):
        return {int(k[:4]): v["revenue"] for k, v in sorted(sec[tk].items()) if v.get("revenue") and int(k[:4]) >= start}

    teams = {int(k): v / 1000 for k, v in f["REVEF711211TAXABL"].items()}
    promo = {int(k): v / 1000 for k, v in f["REVEF7113TAXABL"].items()}
    arts = {int(k): v / 1000 for k, v in f["REVEF7111TAXABL"].items()}

    # the hook
    R["hook"] = dict(national=get("gb55.national"), net=get("gb55.net"), reserve=get("gb55.reserve"), law=int(get("law55.sba")),
                     teams=teams, t98=teams[1998], t22=teams[2022], clubs=32, league_national=32 * get("gb55.national") / 1000)

    # Run it: the commissioner's rules
    reports = {k: _slim(base_league(**rule(k)).report()) for k in RULES}
    lg = base_league()
    seas = {"draft": lg.seasons(40, draft=True, rookies=get("wk55.rookies") / 100),
            "free": lg.seasons(40, draft=False, rookies=get("wk55.rookies") / 100)}
    R["run"] = dict(reports=reports, seasons=seas, markets=list(lg.markets), luck=0.5 / np.sqrt(lg.games),
                    share=get("wk55.share"), cap=get("wk55.cap"), floor=get("wk55.floor"), tv=get("wk55.tv"),
                    relegation=get("wk55.relegation"), drop=int(get("wk55.drop")), patron=get("wk55.patron"), median=get("wk55.median"))

    # winning is relative
    n = 8
    t = np.ones(n)
    curve = []
    for x in np.linspace(0.25, 4.0, 31):
        tt = t.copy()
        tt[0] = x
        w = league.win_pct(tt)[0]
        curve.append(dict(talent=float(x), w=float(w), revenue=float(100 * (2 * w) ** get("wk55.pull"))))
    rng = np.random.default_rng(5)
    luck_season = rng.binomial(82, 0.5, size=30) / 82
    R["rivals"] = dict(curve=curve, luck=float(0.5 / np.sqrt(82)), luck_sd=float(np.std(luck_season)), luck_season=luck_season.tolist(),
                       base_w=reports["none"]["w"], ns=reports["none"]["noll_scully"])

    # media rights and the money
    R["rights"] = dict(mu={"broadcasting": get("mu55.broadcast"), "commercial": get("mu55.commercial"), "matchday": get("mu55.matchday")},
                       mu_rev=get("mu55.revenue"), pl=get("mu55.pl_rights"),
                       braves={"tickets and games": get("br55.event"), "broadcasting": get("br55.broadcast"),
                               "retail and licensing": get("br55.retail"), "other": get("br55.other")},
                       f1={"media rights": get("f155.media"), "race promotion": get("f155.promo"), "sponsorship": get("f155.spons"),
                           "other": 100 - get("f155.media") - get("f155.promo") - get("f155.spons")},
                       ufc={"media": get("tko55.ufc_media"), "live events": get("tko55.ufc_live"),
                            "partnerships": get("tko55.ufc_partner"), "consumer": get("tko55.ufc_consumer")},
                       wwe={"media": get("tko55.wwe_media"), "live events": get("tko55.wwe_live"),
                            "partnerships": get("tko55.wwe_partner"), "consumer": get("tko55.wwe_consumer")},
                       national=get("gb55.national"), national_up=get("gb55.national_up"), national_up25=get("gb55.national_up25"),
                       f1_rev=get("f155.revenue"))

    # the cartel's rules
    R["cartel"] = dict(sharing=get("msg55.sharing"), lux=get("msg55.lux"), bracket=get("msg55.bracket"), cbt=get("br55.cbt"),
                       cbt_rates=[get("br55.cbt1"), get("br55.cbt2"), get("br55.cbt3")], law=int(get("law55.sba")),
                       none=reports["none"], share=reports["share"], cap=reports["cap"], merit=reports["merit"])

    # closed and open leagues
    mu_cost = get("mu55.staff") + get("mu55.amort")
    R["leagues"] = dict(mu_cost=mu_cost, mu_ratio=100 * mu_cost / get("mu55.revenue"), mu_staff=100 * get("mu55.staff") / get("mu55.revenue"),
                        mu_loss=get("mu55.loss"), mu_rev=get("mu55.revenue"), mu_staff_abs=get("mu55.staff"), mu_amort=get("mu55.amort"),
                        uefa=get("mu55.uefa_scr"), green=get("mu55.pl_green"), red=get("mu55.pl_red"),
                        gb_op25=get("gb55.op25"), gb_op=get("gb55.oploss"), gb_net=get("gb55.net"),
                        f1_teams=get("f155.teams"), f1_rev=get("f155.revenue"), f1_share=100 * get("f155.teams") / get("f155.revenue"),
                        manu={y: v for y, v in yearly("MANU", 2013).items()},
                        manu_pre={int(k[:4]): v["pretax"] for k, v in sorted(sec["MANU"].items()) if v.get("pretax") is not None},
                        wins=reports["wins"], open=reports["open"], patron=reports["patron"], none=reports["none"])

    # the intermission: tickets and jobs
    sp, cp = f["CUUR0000SS62031"], f["CPIAUCNS"]
    k0 = 1997 + 11 / 12
    last = max(k for k in sp if k in cp)
    idx_sp = {k: 100 * v / sp[k0] for k, v in sp.items() if k >= k0}
    idx_cp = {k: 100 * v / cp[k0] for k, v in cp.items() if k >= k0}
    dec = {y: (100 * (at(sp, y + 11 / 12) / at(sp, y - 1 / 12) - 1), 100 * (at(cp, y + 11 / 12) / at(cp, y - 1 / 12) - 1))
           for y in range(1999, 2026)}
    emp = f["CES7071100001"]
    R["tickets"] = dict(sp=idx_sp, cp=idx_cp, last=last, sp_last=idx_sp[last], cp_last=idx_cp[last], dec=dec,
                        faster=sum(1 for a, b in dec.values() if a > b + 1e-9), years=len(dec),
                        emp={k: v for k, v in emp.items() if k >= 1990}, e90=at(emp, 1990.0), e_last=emp[max(emp)],
                        e19=at(emp, 2019 + 11 / 12), e20=min(v for k, v in emp.items() if 2020 <= k < 2021),
                        rec={k: v for k, v in f["USREC"].items() if k >= 1990})

    # players
    br = get("msg55.bracket")
    R["players"] = dict(bracket=br, rate_lo=get("msg55.rate_lo"), rate_hi=get("msg55.rate_hi"), lux=get("msg55.lux"),
                        first=br * get("msg55.rate_lo"), mu_staff={2024: get("mu55.staff24"), 2025: get("mu55.staff25"), 2026: get("mu55.staff")},
                        shares={k: 100 * reports[k]["players_share"] for k in ("none", "share", "merit", "cap", "wins", "open")},
                        cbt=get("br55.cbt"), cbt_rates=[get("br55.cbt1"), get("br55.cbt2"), get("br55.cbt3")],
                        cbt_example={n: 0.01 * r * 20 for n, r in zip((1, 2, 3), (get("br55.cbt1"), get("br55.cbt2"), get("br55.cbt3")))})

    # stadiums
    public = get("br55.public")
    s = league.stadium(100.0, local_share=get("wk55.local") / 100, leak=get("wk55.leak") / 100, multiplier=get("wk55.mult"))
    R["stadiums"] = dict(park=get("br55.park"), public=public, private=get("br55.private"), lease=int(get("br55.lease")),
                         annual=league.annuity(public, get("wk55.rate") / 100, int(get("br55.lease"))), rate=get("wk55.rate"),
                         mixed=get("br55.mixed"), study=s, studies=int(get("bch55.studies")),
                         lambeau=get("gb55.lambeau"), local=get("wk55.local"), leak=get("wk55.leak"), mult=get("wk55.mult"))

    # live entertainment
    R["live"] = dict(seg={"concerts": (get("lyv55.concerts"), get("lyv55.c_opinc")), "ticketing": (get("lyv55.ticketing"), get("lyv55.t_opinc")),
                          "sponsorship": (get("lyv55.sponsor"), get("lyv55.s_opinc"))},
                     direct=get("lyv55.c_direct"), tickets=get("lyv55.tickets"), gtv=get("lyv55.gtv"), fans=get("lyv55.fans"),
                     venues=get("lyv55.venues"), lyv=yearly("LYV", 2015),
                     ufc=(get("tko55.ufc"), get("tko55.ufc_ebitda")), wwe=(get("tko55.wwe"), get("tko55.wwe_ebitda")),
                     promo=promo, teams=teams, arts=arts)

    # the landscape
    def m3(tk):
        ys = sorted(sec.get(tk, {}))[-3:]
        ms = [100 * sec[tk][y]["pretax"] / sec[tk][y]["revenue"] for y in ys
              if sec[tk][y].get("pretax") is not None and sec[tk][y].get("revenue")]
        return float(np.median(ms)) if len(ms) >= 2 else None
    comp = []
    for tk, (nm, grp) in NAMES.items():
        ys = sorted(k for k, v in sec.get(tk, {}).items() if v.get("revenue"))
        if not ys:
            continue
        yy = ys[-1]
        rev = sec[tk][yy]["revenue"]
        cur = sec[tk][yy]["currency"]
        if tk == "MANU":                                   # fiscal 2026 from the 20-F text, not yet in company facts
            yy, rev = "2026-06", get("mu55.revenue") / 1000
        comp.append(dict(ticker=tk, name=nm, group=grp, fy=yy, revenue=rev, currency=cur, margin=m3(tk)))
    R["landscape"] = dict(companies=comp, dkng=yearly("DKNG", 2020), flut=yearly("FLUT", 2022), chdn=yearly("CHDN", 2015),
                          murphy=int(get("law55.murphy")))

    # beyond America and Europe: cricket's rights, a Korean company's concerts, China's ticket seller; dollars at the average of
    # the H.10 monthly rates over the year named (the Filing Room's fred_banks extract)
    fx = _monthly(read("fred_banks"))

    def rate(sid, y0, m0, y1, m1):
        v = [x for k, x in fx[sid].items() if y0 + (m0 - 1) / 12 - 1e-6 <= k <= y1 + (m1 - 1) / 12 + 1e-6]
        return float(np.mean(v))

    inr22, gbp25, krw25, cny26 = (rate("EXINUS", 2022, 1, 2022, 12), rate("EXUSUK", 2025, 1, 2025, 12),
                                  rate("EXKOUS", 2025, 1, 2025, 12), rate("EXCHUS", 2025, 4, 2026, 3))
    ipl = get("ipl55.rights") * 10 / inr22 / 1000 / get("ipl55.seasons")          # crore = 10 million rupees; US$ bn a season
    pl = get("mu55.pl_rights") / 4 * gbp25
    R["world"] = dict(rows=[("Premier League rights, a season (UK)", pl, "Europe"),
                            ("IPL media rights, a season (India)", ipl, "India"),
                            ("HYBE concerts and fan meetings, 2025 (Korea)", get("hybe55.concerts") / krw25 / 1000, "Korea"),
                            ("Damai live business, year to March 2026 (China)", get("damai55.live") / cny26 / 1000, "China")],
                      inr22=inr22, gbp25=gbp25, krw25=krw25, cny26=cny26, ipl=ipl, pl=pl, ipl_vs_pl=ipl / pl,
                      hybe_vs_music=get("hybe55.concerts") / get("hybe55.music"),
                      hybe_growth=get("hybe55.concerts") / get("hybe55.concerts23"),
                      hybe_share=100 * get("hybe55.concerts") / get("hybe55.revenue"),
                      damai_margin=100 * get("damai55.live_result") / get("damai55.live"), damai_owner=get("damai55.alibaba"),
                      tm_margin=100 * get("lyv55.t_opinc") / get("lyv55.ticketing"))

    # Called it?
    actual = {y: get(f"mn55.a{y % 100}") for y in MN_YEARS}
    base = get("mn55.base")
    fc = {2013: base + get("mn55.f13"), 2014: base + get("mn55.f14"), 2015: base + get("mn55.f14"), 2016: get("mn55.target")}
    # the latest month with both indices a year apart (October 2025 was never published)
    yo = max(k for k in sp if k in cp and any(abs(kk - (k - 1)) < 1e-6 for kk in sp) and any(abs(kk - (k - 1)) < 1e-6 for kk in cp))
    sp_yoy = 100 * (sp[yo] / at(sp, yo - 1) - 1)
    cp_yoy = 100 * (cp[yo] / at(cp, yo - 1) - 1)
    R["called"] = dict(actual=actual, forecast=fc, base=base, rise13=get("mn55.f13"), rise14=get("mn55.f14"), target=get("mn55.target"),
                       s13=get("mn55.s13"), hit16=100 * actual[2016] / fc[2016], first_above=next((y for y in MN_YEARS if actual[y] >= fc[2016]), None),
                       short=sum(fc[y] - actual[y] for y in fc), faster=R["tickets"]["faster"], years=R["tickets"]["years"],
                       dec25=dec[2025], sp_yoy=sp_yoy, cp_yoy=cp_yoy, last=last, yoy_month=yo, prob=0.55)
    return R


def main():
    R = results()
    print("hook", {k: v for k, v in R["hook"].items() if k != "teams"})
    for k, r in R["run"]["reports"].items():
        print("run", k, "NS %.2f" % r["noll_scully"], "payroll %.0f" % r["payroll"], "profit %.0f" % r["profit"],
              "share %.2f" % r["players_share"], "losers", r["losers"], {a: round(b, 1) for a, b in r["big"].items()},
              {a: round(b, 1) for a, b in r["small"].items()})
    print("seasons", {k: (v["distinct"], v["big5"], round(v["noll_scully"], 2)) for k, v in R["run"]["seasons"].items()})
    print("rivals", R["rivals"]["luck"], R["rivals"]["luck_sd"], [round(c["w"], 3) for c in R["rivals"]["curve"][::6]])
    print("rights", {k: v for k, v in R["rights"].items()})
    print("cartel", {k: v for k, v in R["cartel"].items() if k not in ("none", "share", "cap", "merit")})
    L = R["leagues"]
    print("leagues", {k: v for k, v in L.items() if k not in ("wins", "open", "patron", "none")})
    T = R["tickets"]
    print("tickets", T["last"], round(T["sp_last"], 1), round(T["cp_last"], 1), T["faster"], T["years"], T["e90"], T["e_last"], T["e19"], T["e20"])
    print("players", R["players"])
    print("stadiums", {k: v for k, v in R["stadiums"].items()})
    print("live", {k: v for k, v in R["live"].items() if k not in ("promo", "teams", "arts")})
    print("landscape", [(c["name"], c["fy"], round(c["revenue"], 2), c["currency"], c["margin"] and round(c["margin"], 1))
                        for c in R["landscape"]["companies"]])
    print("world", R["world"])
    print("called", {k: v for k, v in R["called"].items()})


if __name__ == "__main__":
    main()

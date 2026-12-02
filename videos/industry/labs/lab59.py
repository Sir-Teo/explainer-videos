"""Lab 59: the Works' new industry, from its first producer to its shakeout; Run it's twenty entrants and what entry
timing is worth; survival by cohort over forty industries; young American firms in the Business Dynamics Statistics;
orbital launch in GCAT, by year, organization and SpaceX's share; the newborns' accounts; a robotaxi's mile; and two
companies' own dates against what happened."""

from dataclasses import replace

from explainer.industry.works import lifecycle as L
from videos.coursekit import labs
from videos.industry.industry59.compute import market, results, run_entrants

TITLE = "Birth: a crowd rushes in, and a few stay"
GOAL = ("Run a new industry from its first year and see why producers rush in and then shake out; find what an early "
        "entry is worth against a low cost; measure how long young American firms last; read the rush into orbital launch "
        "and the newborns' losses; and cost a robotaxi's mile against a driven one.")
TASKS = [
    "With L.industry(replace(market(), learn=x), seed=s) for x from 0 to 0.06 and forty seeds, plot the average peak "
    "number of producers and the average number left at year 60. What does process improvement that rewards size do to "
    "the shakeout, and why does the industry still concentrate when learn is zero?",
    "With L.cohort on run_entrants(), move entrant S (the lowest starting cost) to every entry year from 0 to 13. In which "
    "years does it survive fifty years, and what share does it end with? How much lower would its cost have to be for it "
    "to survive entering in year 13?",
    "With L.per_mile, find the vehicle price at which a robotaxi's mile costs the same as a driven one ($1.65), with one "
    "remote helper for every 5, 20 and 40 cars. Which assumption matters more, and what does that say about where the "
    "robotaxi companies spend?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()
    m = market()

    H = R["hook"]
    lab_.row(f"{H['year']}: organizations trying for orbit / orbital attempts", f"{H['orgs']} / {H['att']}")
    lab_.row(f"SpaceX: launches in 2015 / share of launches and of payload mass, {H['year']}",
             f"{H['spx15']} of {H['att15']} / {H['spx_share']:.0f}% and {H['spx_pay']:.0f}%")
    U = R["run"]
    lab_.row("Run it: still producing at year 30 / at year 50", f"{', '.join(U['at30'])} / {', '.join(U['survivors'])}")
    W = U["what_if"]
    lab_.row("S moved to year 2: share at year 50", f"{100 * W['S_early']['share']:.0f}%")
    lab_.row("F moved to year 12: leaves in year", W["F_late"]["exit"])
    C = R["cycle"]
    lab_.row("the Works' industry: entrants / peak producers (year) / left at year 60",
             f"{C['entrants']} / {C['peak']} ({C['peak_year']}) / {C['survivors']}")
    lab_.row("top four's share of output at year 60", f"{C['top4']:.0f}%")
    lab_.row("still producing at year 60, by entry years 0-4 / 5-9 / 10-14 / 15-19 (forty runs)",
             " / ".join(f"{v:.1f}%" for v in C["survival"].values()))
    F = R["flat"]
    lab_.row("with no process improvement: peak / left / top four", f"{F['peak']} / {F['survivors']} / {F['top4']:.0f}%")
    Y = R["young"]
    lab_.row(f"new American employer firms, {Y['last_year']}", f"{Y['births']:,}")
    lab_.row(f"firms born in {Y['path_year']} still in business at ages 1-5",
             " / ".join(f"{Y['path'][k]:.0f}%" for k in range(1, 6)))
    lab_.row("five-year survival of new firms, average of 1980-2018 cohorts", f"{Y['mean5']:.1f}%")
    A = R["adoption"]["cost"]
    lab_.row("launch cost per kg to low orbit, by first-launch year",
             "; ".join(f"{k} ({A[k][0]}) ${A[k][1]:,.0f}" for k in ("Space Shuttle", "Atlas V", "Electron", "Falcon 9", "Falcon Heavy")))
    M = R["money"]
    for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY", "PL"):
        lab_.row(f"{M[t]['name']}, 2020-25: revenue / operating income",
                 f"${M[t]['revenue']:.2f}bn / {'-' if M[t]['opinc'] < 0 else ''}${abs(M[t]['opinc']):.2f}bn")
    Au = R["autonomy"]
    lab_.row("robotaxi mile in the Works: middle / dear / cheap; driven", f"${Au['robotaxi']['total']:.2f} / ${Au['dear']:.2f} / "
             f"${Au['cheap']:.2f}; ${Au['driven']:.2f}")
    O = R["others"]
    lab_.row("Eli Lilly 2025: Mounjaro / Zepbound / share of revenue",
             f"${O['mounjaro'][2025]:.1f}bn / ${O['zepbound'][2025]:.1f}bn / {O['share']:.0f}%")
    Cl = R["called"]
    lab_.row("Rocket Lab's Neutron: first launch targeted / now expected", f"{Cl['neutron26']} / {Cl['neutron27']}")
    lab_.row("Joby: first passengers targeted (Feb 2024) / still targeted (Nov 2026)", f"{Cl['joby25']} / {Cl['joby26']}")
    lab_.row(f"this series' call: SpaceX over {Cl['threshold']}% of payload mass in 2027", f"probability {100 * Cl['prob']:.0f}%")
    assert C["peak"] > 3 * C["survivors"]
    assert list(C["survival"].values())[0] > list(C["survival"].values())[2]

    fig, (ax1, ax2) = labs.figure(2)
    for k, x in enumerate((0.0, 0.03, 0.06)):
        r = L.industry(replace(m, learn=x), seed=59)
        ax1.plot(range(len(r["firms"])), r["firms"], color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.8, label=f"learn = {x}")
    ax1.set_title("Producers in the Works' industry, by year")
    ax1.legend(fontsize=8)
    S = R["space"]
    ys = [y for y in sorted(S["att"]) if y >= 2000]
    ax2.plot(ys, [S["att"][y] for y in ys], color=labs.CYCLE[0], lw=1.8, label="all orbital attempts")
    ax2.plot(ys, [S["spx"][y] for y in ys], color=labs.CYCLE[1], lw=1.8, label="SpaceX")
    ax2.set_title(f"Orbital launch attempts a year (GCAT; {S['last']} to 30 November)")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("A new industry draws a crowd while its price is high and its methods are still being found; the firms "
                 "that grow first get cheaper fastest, and the door closes behind them. Most of the crowd is paid for by "
                 "investors, and most of it leaves. Launch, in 2026, looks like an industry in its rush, with one firm far "
                 "ahead. Run it's entrants: " + ", ".join(n for n, *_ in run_entrants()) + ".")
    return lab_

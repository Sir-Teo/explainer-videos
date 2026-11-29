"""Lab 38: the Works' publisher by ad load; the generalized second-price auction with quality scores, competition and a
reserve; targeting on and off; the open web's chain of takes; the platforms' revenue, prices and traffic costs; the
courts' findings; eBay's experiment; newspaper jobs and advertising prices; and this series' call."""

from explainer.industry.works import ads
from videos.coursekit import labs
from videos.industry.industry38.compute import results

TITLE = "Advertising: attention, sold by auction"
GOAL = ("Run an app that lives on ads and find the ad load that earns the most over five years; price one auction by hand; "
        "see what competition, a reserve and targeting do to revenue; follow a dollar through the open web; read the "
        "platforms' revenue, prices and traffic costs; weigh an experiment against the usual estimate; and state a dated call.")
TASKS = [
    "With ads.Publisher(annoy=a).sweep(), find the ad load that earns the most over five years when each slot drives away "
    "1% of users a year, and when it drives away 5%. Why might a platform with few rivals carry more ads than one with many?",
    "With ads.gsp(scores, quality, ctr, reserve), build an auction of four advertisers in which the highest bidder comes "
    "last. Then find the reserve that maximizes revenue when only two advertisers bid: ads.Market(advertisers=2).page(1, r).",
    "With ads.chain(agency=a, dsp=d, data=x, exchange=e), find what reaches the publisher if the buying platform took 10% "
    "and the exchange 10%. How much more would a publisher earn per $100m of open-web spending?",
]


def run(seed=0):
    lab = labs.Lab()
    R = results()

    H = R["hook"]
    lab.row("advertising revenue 2025: Google; Meta; Amazon, $bn", f"{H['google']:.1f}; {H['meta']:.1f}; {H['amazon']:.1f}")
    lab.row("Meta: daily people (Dec 2025); revenue per daily person over 2025", f"{H['dap']}bn; ${H['arpp']}")
    U = R["run"]
    for k in (0, 1, 2, 3, 4, 6, 8):
        v = U["sweep"][k]
        lab.row(f"the Works' app, {k} slots: first-year revenue; five-year revenue; users after five years",
                f"${v['first'] / 1e6:.0f}m; ${v['total'] / 1e9:.2f}bn; {v['last_users'] / 1e6:.1f}m")
    assert U["first_best"] > U["best"]
    A = R["auction"]
    E = A["example"]
    lab.row("example auction: winners in order; prices per click", f"{', '.join(E['names'][i] for i in E['wins'])}; "
            + ", ".join(f"${p:.2f}" for p in E["price"]))
    lab.row("revenue per 1,000 pages by bidders 2 / 4 / 10 / 20", " / ".join(f"${1000 * v:.0f}" for v in A["competition"].values()))
    lab.row("thin market, reserve 0 / 0.3 / 0.6 / 0.9 / 1.5: revenue per 1,000 pages (share empty)",
            " / ".join(f"${1000 * v['revenue']:.1f} ({100 * v['empty']:.0f}%)" for v in A["reserve"].values()))
    P = R["privacy"]
    lab.row("targeting off: change in advertisers' value; in the publisher's revenue", f"{100 * P['value']:.0f}%; {100 * P['rev']:.1f}%")
    O = R["openweb"]
    lab.row("the open web's dollar: agency, buying platform, data, exchange, publisher (cents)", ", ".join(f"{100 * v:.0f}" for _, v in O["chain"]))
    S = R["search"]
    lab.row("Google Search & other 2023 / 2024 / 2025, $bn", " / ".join(f"{v:.1f}" for v in S["rev"].values()))
    lab.row("traffic acquisition costs 2025; TAC rate; defaults 2021; Apple 2022", f"${S['tac']:.1f}bn; {S['tacrate']}%; ${S['tac21']}bn; ~${S['apple']}bn")
    So = R["social"]
    lab.row("Meta 2025: ad impressions; price per ad; Family of Apps operating income", f"+{So['impr']}%; +{So['price']}%; ${So['foa']:.1f}bn")
    T = R["traffic"]
    lab.row("newspaper publishers' employees 1987 / 2025, thousands", f"{T['news'][min(T['news'])]:.0f} / {T['news'][max(T['news'])]:.0f}")
    M = R["measure"]
    lab.row("eBay: brand clicks recovered; ROI by OLS; by experiment", f"{M['brand']}%; +{M['ols']:,}%; {M['roi']}%")
    C = R["called"]
    lab.row(f"this series' call: Google Search & other at least ${C['target']:.0f}bn in 2027",
            f"2026 near ${C['est26']:.0f}bn; needs {100 * C['need']:.1f}%; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    ks = sorted(U["sweep"])
    ax1.plot(ks, [U["sweep"][k]["first"] / 1e6 for k in ks], color=labs.GREEN, lw=1.8, label="first year, $m")
    ax1.plot(ks, [U["sweep"][k]["total"] / 1e7 for k in ks], color=labs.BLUE, lw=1.8, label="five years, $10m")
    ax1.set_xlabel("ad slots per page")
    ax1.legend(fontsize=8)
    ax1.set_title("The Works' app: revenue by ad load")
    n = T["news"]
    ax2.plot(sorted(n), [n[y] for y in sorted(n)], color=labs.BLUE, lw=1.6)
    ax2.set_title("US newspaper publishers' employees, thousands")
    lab.fig = fig
    lab.note = ("Attention is sold by auction, ranked by bid and quality; more ads earn more now and cost users later; search "
                "sells intent and feeds sell identity; on the open web middlemen take close to half; and budgets follow "
                "whoever can prove an ad worked.")
    _ = ads
    return lab

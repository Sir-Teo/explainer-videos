"""Lab 60: a shrinking business harvested, reinvested or sold, with the speed of decline, the successor's odds and the
liabilities due at closure varied; who leaves a shrinking market first; and the record of decline: Altria's cigarettes
and dividends, newspapers' circulation and advertising, Kodak, department stores, Blockbuster, landlines, coal, and the
EIA's coal outlooks against what happened."""

from explainer.industry.works import decline as D
from videos.coursekit import labs
from videos.industry.industry60.compute import GN_A0, GN_DECLINE, GN_FIRMS, business, options, results

TITLE = "Decline: what a shrinking business is worth, and to whom"
GOAL = ("Value a business whose market shrinks every year under four choices; find when a bet on a successor beats "
        "harvesting and why a consolidator pays most; see how debts due at closure keep businesses open; work out who "
        "should leave a shrinking market first; and read the record of eight declines and the forecasts that missed one.")
TASKS = [
    "With D.choices(D.replace(business(), decline=d), **options()), find the speed of decline at which the successor bet "
    "first beats harvesting, for chances of 20%, 35% and 50% that the successor works. Why does a faster decline favour "
    "the bet?",
    "With D.harvest(D.replace(business(), liability=L, salvage=0)), find the liability at which the harvested business "
    "is worth nothing. Then work out how many dollars of yearly operating losses the owner would accept to put off a "
    "$1bn bill for one more year at 8%.",
    "With D.exit_order(firms, a0=30, decline=0.03), give the largest firm a lower unit cost and capacity cost step by "
    "step. At what cost advantage does it stop being the first to leave? Compare with Ghemawat and Nalebuff's remark that "
    "the required advantage 'may be surprisingly substantial'.",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()
    b, kw = business(), options()

    H = R["hook"]
    lab_.row("Altria, US cigarette shipments 2015 / 2020 / 2025 (billions)", f"{H['ship15']:.1f} / {H['ship20']:.1f} / {H['ship25']:.1f}")
    lab_.row("Altria, operating income 2015 / 2025; dividends 2015 / 2025 ($bn)",
             f"{H['op15']:.2f} / {H['op25']:.2f}; {H['div15']:.2f} / {H['div25']:.2f}")
    lab_.row("Altria, dividends paid 2015-2025", f"${H['div_sum']:.1f}bn")
    U = R["run"]
    for k, v in U["choices"].items():
        lab_.row(f"Run it: {k}", f"${v:.3f}bn")
    lab_.row("harvest: closes in year / cash collected / years of this year's cash", f"{U['harvest']['close']} / "
             f"${U['harvest']['cash']:.2f}bn / {U['years_cash']:.1f}")
    lab_.row("reinvest: if it works / if it fails", f"${U['reinvest']['win']:.2f}bn / ${U['reinvest']['lose']:.2f}bn")
    lab_.row("sell: to the buyer / the gain / the price", f"${U['sell']['buyer_value']:.2f}bn / ${U['sell']['synergy']:.2f}bn / "
             f"${U['sell']['price']:.2f}bn")
    for d, c in U["sens"].items():
        lab_.row(f"falling {100 * d:.0f}% a year: harvest / reinvest / sell", " / ".join(f"${c[k]:.2f}bn" for k in ("harvest", "reinvest", "sell")))
    lab_.row("harvest value with $0 / $0.5bn / $1bn / $1.5bn due at closure", " / ".join(f"${v:.2f}bn" for v in U["liab"].values()))
    lab_.row("against the peak: cigarettes / newspaper ads (real) / department stores (real) / coal",
             " / ".join(f"{s['peak']} -{s['fall']:.0f}%" for s in R["shapes"].values()))
    N = R["newspapers"]
    lab_.row("daily newspapers sold on a weekday: peak / 2022", f"{N['weekday'][N['circ_peak']]:.1f}m ({N['circ_peak']}) / "
             f"{N['weekday'][2022]:.1f}m")
    lab_.row("Kodak's sales, as reported: 2000 / 2005 / 2008 / 2011 / 2017 / 2025",
             " / ".join(f"${v:.2f}bn" for v in R["film"]["sales"].values()))
    C = R["coal"]
    lab_.row("US coal production: peak / 2025 (million short tons)", f"{C['production'][C['peak']]:.0f} ({C['peak']}) / "
             f"{C['production'][2025]:.0f}")
    lab_.row("EIA outlooks' 2025 coal production, by edition", "; ".join(f"{ed}: {v:.0f}" for ed, v in R["called"]["proj25"].items()))
    E = R["endgame"]
    lab_.row("exit order, equal costs: order / years", f"{', '.join(E['gn']['order'])} / "
             f"{', '.join(str(E['gn']['exit'][n]) for n in E['gn']['order'])}")
    lab_.row("total discounted profit: largest first / smallest first", f"{E['total_gn']:.0f} / {E['total_small']:.0f}")
    lab_.row("this series' call: US coal production in 2027 below 2025's", f"probability {100 * R['called']['prob']:.0f}%")
    assert U["choices"]["sell"] > U["choices"]["harvest"] > U["choices"]["as usual"]
    assert E["gn"]["order"][0] == GN_FIRMS[0][0]

    fig, (ax1, ax2) = labs.figure(2)
    for k, (name, col) in enumerate((("harvest", 0), ("reinvest", 1), ("sell", 2))):
        ds = sorted(U["sens"])
        ax1.plot([100 * d for d in ds], [U["sens"][d][name] for d in ds], color=labs.CYCLE[col], lw=1.8, label=name)
    ax1.set_title("Value today ($bn) against the yearly fall in revenue (%)")
    ax1.legend(fontsize=8)
    ys = sorted(C["production"])
    ax2.plot(ys, [C["production"][y] for y in ys], color="black", lw=2.0, label="what happened")
    for k, (ed, p) in enumerate(sorted(C["proj"].items())):
        xs = [y for y in sorted(p) if y >= ed]
        ax2.plot(xs, [p[y] for y in xs], color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.2, label=f"outlook {ed}")
    ax2.set_xlim(2000, 2035)
    ax2.set_title("US coal production (million short tons) and the EIA's outlooks")
    ax2.legend(fontsize=7)
    lab_.fig = fig
    lab_.note = ("A shrinking business is worth least run as usual and most to whoever can run it most cheaply; a bet on a "
                 "successor pays best when the old business is dying fast. Debts due at closure keep capacity in a dying "
                 "industry too long. With equal costs the largest firm should leave first (the Works' example: "
                 f"{GN_A0:.0f}-unit market shrinking {100 * GN_DECLINE:.0f}% a year).")
    return lab_

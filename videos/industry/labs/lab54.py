"""Lab 54: the Works' fixed-price bid and its winner's curse; the arbitrage between American and offshore pay; Infosys's
delivery machine; the Works' delivery margin as offshore pay rises; the H-1B cap; India's computer-services exports;
call centres and back offices; temporary help through recessions and the Works' agency; platforms and facilities; and
Blinder's 2007 ranking of offshorable jobs scored, with this series' call."""

from explainer.industry.works import services
from videos.coursekit import labs
from videos.industry.industry54.compute import agency, bid, delivery, results

TITLE = "Outsourcing and staffing: selling other people's hours"
GOAL = ("Bid a fixed price for work you cannot measure exactly and see the winner's curse; price a blended onsite and "
        "offshore team; watch a delivery margin erode as offshore pay rises; run a staffing agency through a recession; and "
        "score a famous ranking of which American jobs could move abroad.")
TASKS = [
    "With bid(markup=m, bidders=b), find your most profitable markup for b = 2, 4 and 8 rivals in all. How does the winner's "
    "curse change your answer, and what share of the contracts you win still lose money?",
    "With delivery().drift(10, wage=w, rates=r, rupee=x), find the rate rise r that keeps the gross margin flat when offshore "
    "pay rises 8% a year in rupees and the rupee falls 3.7% a year. What if the rupee stops falling?",
    "With agency().cycle(path), make your own recession: how far can hours fall before the agency loses money, and how much "
    "lower would the break-even be if half of its fixed costs could be cut in a downturn (use agency().with_(fixed=...))?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("India's computer-services exports 2000 / 2005 / 2025", f"${H['ind00']:.1f}bn / ${H['ind05']:.1f}bn / ${H['ind25']:.1f}bn")
    U = R["run"]
    for m, a in U["by_markup"].items():
        lab_.row(f"the Works' bid, your markup {100 * m:.0f}%", f"win {100 * a['win_rate']:.0f}%; margin on wins "
                 f"{100 * a['margin_on_wins']:+.1f}%; wins losing money {100 * a['loss_share']:.0f}%")
    lab_.row("winner's margin with 1 / 2 / 4 / 8 bidders", " / ".join(f"{100 * a['margin_on_wins']:+.1f}%" for a in U["by_bidders"].values()))
    lab_.row("time and materials at 30%; best fixed-price markup", f"{100 * U['tm']['margin']:.0f}%; {100 * U['best'][0]:.0f}%")
    A = R["arbitrage"]
    lab_.row("American developer median; Infosys staff cost per delivery person", f"${A['us_dev']:,.0f}; ${A['cost_per']:,.0f}")
    lab_.row("rupees per dollar 2006 / 2026; average fall a year", f"{A['r06']:.1f} / {A['r26']:.1f}; {A['rupee_rate']:.1f}%")
    D = R["delivery"]
    lab_.row("Infosys: people; utilization; onsite effort; fixed price", f"{D['people']:,.0f}; {D['util']}%; {D['onsite']}%; {D['fixed']}%")
    lab_.row("Cognizant: people; in India; voluntary attrition", f"{D['ct_people']:,.0f}; {D['ct']['India']:,.0f}; {D['ct_attr']}%")
    Dr = R["drift"]
    lab_.row("the Works' margin now / in 10 years, rupee steady / falling", f"{100 * Dr['flat'][0]['margin']:.0f}% / "
             f"{100 * Dr['flat'][-1]['margin']:.0f}% / {100 * Dr['rupee'][-1]['margin']:.0f}%")
    V = R["visas"]
    lab_.row("H-1B cap now; plus master's; the 2025 fee", f"{V['cap']:,.0f}; {V['masters']:,.0f}; ${V['fee']:,.0f}")
    S = R["staffing"]
    lab_.row("temporary help: 2022 peak; October 2026", f"{S['peak22']:.2f}m; {S['last']:.2f}m")
    lab_.row("Robert Half contract gross margin; ManpowerGroup gross margin", f"{S['rh_gm']}%; {S['mp_gm']}%")
    lab_.row("the Works' agency, operating margin by year", "; ".join(f"{100 * a['op_margin']:+.1f}%" for a in S["cycle"]))
    P = R["platforms"]
    lab_.row("Upwork GSV and take rate", f"${P['gsv']:,.0f}m; {P['take']}%")
    Cl = R["called"]
    for d in Cl["rows"]:
        lab_.row(f"Blinder {d['name']} ({d['index']:.0f}): change 2004-25", f"{d['change']:+.0f}%")
    lab_.row("this series' call: Infosys revenue per employee FY2027 > FY2026", f"${Cl['rpe26']:,.0f}; probability {100 * Cl['prob']:.0f}%")
    assert U["by_bidders"][8]["margin_on_wins"] < U["by_bidders"][1]["margin_on_wins"]

    fig, (ax1, ax2) = labs.figure(2)
    ms = sorted(U["by_markup"])
    ax1.plot([100 * m for m in ms], [100 * U["by_markup"][m]["win_rate"] for m in ms], color=labs.CYCLE[0], lw=1.8, marker="o", label="win rate %")
    ax1.plot([100 * m for m in ms], [100 * U["by_markup"][m]["margin_on_wins"] for m in ms], color=labs.CYCLE[1], lw=1.8, marker="o",
             label="margin on wins %")
    ax1.axhline(0, color="grey", lw=1)
    ax1.set_title("The Works' bid against three rivals at 30%")
    ax1.legend(fontsize=8)
    xs = [d["index"] for d in Cl["rows"]]
    ys = [d["change"] for d in Cl["rows"]]
    ax2.scatter(xs, ys, color=labs.CYCLE[2])
    for d, x, y in zip(Cl["rows"], xs, ys):
        ax2.annotate(d["name"], (x, y), fontsize=6)
    ax2.axhline(Cl["all"], color="grey", lw=1)
    ax2.set_title("Blinder's index against employment change, 2004-2025 (%)")
    lab_.fig = fig
    lab_.note = ("An hour offshore costs a quarter of one in America; firms sell billed person-months and win fixed-price work "
                 "by bidding, where the lowest guess wins and pays for it; agencies sell a spread on a wage and swing with the "
                 "cycle; and a business priced by the head must learn to price outcomes.")
    _ = (services, agency, bid, delivery)
    return lab_

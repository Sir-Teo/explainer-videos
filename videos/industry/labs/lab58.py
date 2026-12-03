"""Lab 58: the Works' group under four rules, with outside money's price and the head office's knowledge varied; Meta's,
Amazon's, Alphabet's, Microsoft's, Berkshire's, Sony's and Alibaba's segments; the diversification discount and
selection; pyramids; the giants' uses of cash and Apple's buybacks; GE's and Honeywell's break-ups and their dates, with
this series' call on Reality Labs."""

from explainer.industry.works import group
from videos.coursekit import labs
from videos.industry.industry58.compute import results, units

TITLE = "The giants: one pool of cash, and who decides"
GOAL = ("Allocate a group's cash among five businesses under four rules and against each standing alone; find when a head "
        "office adds value and when it subtracts it; read real groups' segment accounts for who funds whom; work out a "
        "family's control and claim down a pyramid; and score two break-ups against their announced dates.")
TASKS = [
    "With group.compare(units(), wedge=w, head=h), find the premium on outside money at which the group's winner-picking "
    "just matches the businesses standing alone, for a head office costing $0.2bn and $1bn a year. What does the answer "
    "say about where conglomerates should thrive?",
    "With group.run(units(), 'pick', noise=n), find the noise at which picking winners does no better than standing alone. "
    "Then give the cloud business twice the scale of opportunities (group.example_group(cloud={'s': 8.0})): does a better "
    "set of projects make the head office's knowledge matter more or less?",
    "With group.pyramid([s] * k), find the smallest number of steps at which a family controlling every company holds less "
    "than 5% of the last one's profits, for stakes of 51% and 60%. How much does it gain from moving a dollar of profit "
    "out of that company?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Meta 2025: Family of Apps / Reality Labs operating income", f"${H['foa25']:.1f}bn / ${H['rl25']:.1f}bn")
    lab_.row("Meta 2020-2025: apps earned / Reality Labs lost", f"${H['foa_cum']:.0f}bn / ${H['rl_cum']:.1f}bn")
    U = R["run"]
    for k in ("alone", "pick", "empire", "socialist"):
        lab_.row(f"the Works, ten years: {k}", f"value ${U['value'][k]:.1f}bn; paid out ${U['paid'][k]:.0f}bn; "
                 f"invested {', '.join(f'{x:.0f}' for x in U['invested'][k])}")
    for w, d in U["wedge"].items():
        lab_.row(f"outside premium {100 * w:.0f} points: alone / pick", f"${d['alone']:.1f}bn / ${d['pick']:.1f}bn")
    lab_.row("picking winners with noise 0 / 0.25 / 0.5 / 1", " / ".join(f"${v:.1f}bn" for v in U["noise"].values()))
    A = R["amazon"]
    lab_.row("Amazon 2025: AWS share of segment profit / sales / long-lived additions",
             f"{A['aws_share25']:.0f}% / {A['aws_rev_share25']:.0f}% / {A['aws_capex_share25']:.0f}%")
    D = R["discount"]
    lab_.row("simulated discount: measured / before diversifying / true effect / with no true effect",
             f"{D['measured']:.1f}% / {D['before']:.1f}% / {D['true']:.1f}% / {D['measured_none']:.1f}%")
    B = R["berkshire"]
    lab_.row("Berkshire 2023-25: insurance earned / spent; BHE earned / spent",
             f"${B['pretax3']['insurance']:.1f}bn / ${B['capex3']['insurance']:.1f}bn; ${B['pretax3']['BHE energy']:.1f}bn / "
             f"${B['capex3']['BHE energy']:.1f}bn")
    T = R["tech"]
    lab_.row("Alphabet 2025: Services / Cloud / Other Bets", " / ".join(f"${v[2025]:.1f}bn" for v in T["goog"].values()))
    lab_.row("largest segment's share of segment profit", "; ".join(f"{g_} {v:.0f}%" for g_, (n, v) in R["shares"].items()))
    L = R["groups"]["levels"]
    lab_.row(f"pyramid of {100 * R['groups']['stake']:.0f}% stakes: claim 1-4 steps down", " / ".join(f"{100 * L[k]['claim']:.1f}%" for k in L))
    C = R["capital"]
    for k, d in C["latest"].items():
        lab_.row(f"{k} ({d['year']}): capital spending / buybacks / dividends, share of operating cash",
                 f"{100 * d['capex'] / d['ocf']:.0f}% / {100 * d['buybacks'] / d['ocf']:.0f}% / {100 * d['dividends'] / d['ocf']:.0f}%")
    lab_.row("Apple's buybacks, 2013-2026", f"${C['aapl_bb_cum']:.0f}bn")
    Cl = R["called"]
    lab_.row("GE: promised early 2023 / early 2024; done", f"{Cl['ge_done'][0]} / {Cl['ge_done'][1]}")
    lab_.row("Honeywell: promised second half of 2026; done", Cl["hon_done"])
    lab_.row("this series' call: Reality Labs loses less in 2027 than 2026", f"probability {100 * Cl['prob']:.0f}%")
    assert U["value"]["pick"] > U["value"]["alone"] > U["value"]["socialist"]

    fig, (ax1, ax2) = labs.figure(2)
    G = units()
    ws = [x / 100 for x in range(0, 13)]
    for k, rule in enumerate(("alone", "pick", "empire", "socialist")):
        ax1.plot([100 * w for w in ws], [group.compare(G, wedge=w, head=U["head"])[rule] for w in ws],
                 color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.8, label=rule)
    ax1.set_title("Value created ($bn) against outside money's premium (points)")
    ax1.legend(fontsize=8)
    ys = sorted(H["foa"])
    ax2.bar([y - 0.2 for y in ys], [H["foa"][y] for y in ys], width=0.4, color=labs.CYCLE[0], label="Family of Apps")
    ax2.bar([y + 0.2 for y in ys], [H["rl"][y] for y in ys], width=0.4, color=labs.CYCLE[1], label="Reality Labs")
    ax2.axhline(0, color="grey", lw=0.8)
    ax2.set_title("Meta's operating income by segment ($bn)")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("A giant is, among other things, an investor that need not ask anyone: worth having when it knows more than "
                 "the market and outside money is dear, costly when it spends for size or shares for peace. Today's giants "
                 "are one great business funding bets; the old portfolios are breaking up, on time and by choice.")
    return lab_

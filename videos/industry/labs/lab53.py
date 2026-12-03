"""Lab 53: the Works' partnership, its pyramid, policies and tournament; Clifford Chance's pound and Maister's identity;
the four levers and the producer prices of legal, accounting and consulting services; lawyers' pay; who audits America's
listed companies; Accenture and Booz Allen; lawyers' offices and jobs since 2013; what software does to the pyramid; the
landscape; and Frey and Osborne's 2013 probabilities scored, with this series' call."""

from explainer.industry.works import partnership
from videos.coursekit import labs
from videos.industry.industry53.compute import firm, results

TITLE = "Professional services: the pyramid that makes partners rich"
GOAL = ("Staff a firm's pyramid and see how hiring, promotion, utilization and leverage set profit per partner; check "
        "Maister's identity on a real law firm's accounts; count who audits America's listed companies; read the largest "
        "consultancies' books; and score a famous forecast of which professional jobs computers would take.")
TASKS = [
    "With firm().simulate(10, hires=h, promote=p), find the combination of hires a year (40 to 140) and promotion rate (10% "
    "to 60%) that maximizes profit per partner in year 10. Then compute firm().tournament(promote=p) for your answer: what "
    "are a new hire's odds, and would you join?",
    "Use partnership.maister(margin, revenue per lawyer, lawyers per partner) with Clifford Chance's numbers from this lab. "
    "How much would profit per member change if leverage fell by one lawyer per partner? If margin fell by five points?",
    "With partnership.automate(firm(), cut, 5, keep_billing=k), vary the share of junior work software does (cut from 0.1 "
    "to 0.6) under hourly billing and fixed fees. At what cut does profit per partner under hourly billing fall below its "
    "level today, and how much does the fixed-fee firm gain?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Clifford Chance FY2025: revenue; profit for members; members; per member", f"£{H['revenue']:,.0f}m; £{H['pbt']:,.0f}m; "
             f"{H['members']:.0f}; £{H['per_member']:.2f}m")
    U = R["run"]
    b = U["base"][0]
    lab_.row("the Works' firm: partners; associates; revenue; profit per partner", f"{b['partners']:.0f}; {b['associates']:.0f}; "
             f"${b['revenue'] / 1e6:.0f}m; ${b['ppp'] / 1e6:.2f}m")
    for k, p in U["paths"].items():
        a = p[-1]
        lab_.row(f"  five years, {k}", f"{a['partners']:.0f} partners; utilization {100 * a['util']:.0f}%; per partner "
                 f"${a['ppp'] / 1e6:.2f}m")
    lab_.row("the tournament: reach year eight; made partner; the prize", f"{100 * U['tour']['reach']:.0f}%; {100 * U['tour']['odds']:.1f}%; "
             f"${U['tour']['prize'] / 1e6:.2f}m a year")
    F = R["fee"]
    lab_.row("Clifford Chance's pound: staff; other costs; members", f"{100 * F['staff'] / F['revenue']:.0f}p; "
             f"{100 * F['other'] / F['revenue']:.0f}p; {100 * F['pbt'] / F['revenue']:.0f}p")
    lab_.row("Maister on Clifford Chance: margin x revenue per fee earner x fee earners per member",
             f"{100 * F['pbt'] / F['revenue']:.1f}% x £{F['rev_fee']:,.0f}k x {F['fee_per_member']:.2f} = £{F['maister'] / 1000:.2f}m")
    lab_.row("revenue per person: Accenture; EY", f"${F['acn_per'] / 1000:,.0f}k; ${F['ey_per'] / 1000:,.0f}k")
    L = R["levers"]
    lab_.row("legal services' prices since Dec 1996; consumer prices", f"{L['legal96']:.2f}x; {L['cpi96']:.2f}x")
    P = R["pyramid"]
    lab_.row("lawyers' pay May 2025: 10th pct; median; 90th pct", f"${P['law_p10']:,.0f}; ${P['law_med']:,.0f}; ${P['law_p90']:,.0f}")
    A = R["audit"]
    lab_.row("FY2024 audits: companies; Big Four share by count / revenue / $1bn+", f"{A['n']:,.0f}; {A['count_share']:.0f}% / "
             f"{A['rev_share']:.0f}% / {A['big_share']:.0f}%")
    C = R["consult"]
    lab_.row("Accenture FY2026: consulting; managed services; bookings", f"${C['consulting']}bn; ${C['managed']}bn; ${C['bookings']}bn")
    lab_.row("Booz Allen: revenue FY2025 / FY2026; US government share", f"${C['bah_rev25']:.2f}bn / ${C['bah_rev']:.2f}bn; {C['bah_gov']:.0f}%")
    W = R["law"]
    lab_.row("offices of lawyers' revenue 1998 / 2022", f"${W['rev98']:.0f}bn / ${W['rev22']:.0f}bn")
    lab_.row("software does 30% of junior work: per partner, hourly / fixed fee", f"${W['auto'][False]['ppp'] / 1e6:.2f}m / "
             f"${W['auto'][True]['ppp'] / 1e6:.2f}m (as before ${W['base5']['ppp'] / 1e6:.2f}m)")
    Ls = R["landscape"]
    lab_.row("the Big Four: revenue; people", f"${Ls['big4_rev']:.1f}bn; {Ls['big4_people']:,.0f}")
    Cl = R["called"]
    for d in Cl["rows"]:
        lab_.row(f"Frey-Osborne {d['name']}: probability; employment change 2013-25", f"{100 * d['prob']:.1f}%; {d['change']:+.0f}%")
    lab_.row("this series' call: paralegals in May 2027 > May 2025", f"{Cl['para25']:,.0f}; probability {100 * Cl['prob']:.0f}%")
    assert U["paths"]["promote 60%"][-1]["ppp"] < U["paths"]["as before"][-1]["ppp"]

    fig, (ax1, ax2) = labs.figure(2)
    for i, (k, p) in enumerate(U["paths"].items()):
        ax1.plot([a["year"] for a in p], [a["ppp"] / 1e6 for a in p], color=labs.CYCLE[i], lw=1.8, label=k)
    ax1.set_title("The Works' firm: profit per partner ($m)")
    ax1.legend(fontsize=7)
    xs = [100 * d["prob"] for d in Cl["rows"]]
    ys = [d["change"] for d in Cl["rows"]]
    ax2.scatter(xs, ys, color=labs.CYCLE[1])
    for d, x, y in zip(Cl["rows"], xs, ys):
        ax2.annotate(d["name"], (x, y), fontsize=7)
    ax2.axhline(Cl["all"], color="grey", lw=1)
    ax2.set_title("Frey-Osborne probability (%) against employment change 2013-25 (%)")
    lab_.fig = fig
    lab_.note = ("A professional firm's costs are people; its partners keep what is left. Profit per partner is margin times "
                 "rate times utilization times leverage, so hiring, promotion and idle time decide it. And when software "
                 "does juniors' work, the firm that bills by the hour hands the saving to its clients.")
    _ = (partnership, firm)
    return lab_

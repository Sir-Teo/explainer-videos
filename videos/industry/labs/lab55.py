"""Lab 55: the Works' league under each set of rules a commissioner can choose; winning as a relative good and luck's
spread; where clubs' money comes from (Manchester United, the Braves, Formula One, the UFC and WWE); the leagues' taxes
on payrolls; closed against open leagues; the price of a seat; Truist Park's public money and the Works' economic-impact
study; Live Nation's three businesses; and Minnesota's 2012 forecast of the stadium's gambling taxes scored, with this
series' call."""

from explainer.industry.works import league
from videos.coursekit import labs
from videos.industry.industry55.compute import base_league, results, rule

TITLE = "Sports and live entertainment: rivals who share"
GOAL = ("Run a league as its commissioner: share the money, cap the payrolls, hold a draft or open the league to relegation, "
        "and watch balance, players' pay and owners' profits move; then price a stadium's public money and test the forecast "
        "that paid for one.")
TASKS = [
    "With base_league(share=s).report(), try s = 0, 0.2, 0.4 and 0.6. Show that the Noll-Scully ratio barely moves while the "
    "league's payroll falls. Then try base_league(tv_equal=e) for e = 1, 0.5 and 0: why does paying by results do the "
    "opposite?",
    "Find the narrowest cap and the highest floor (base_league(cap=c, floor=f)) at which every club still makes a profit. "
    "What players' share of revenue does that league pay, and how balanced is it?",
    "With league.stadium(gross, local_share, leak, multiplier), find the local share at which the net effect is half the "
    "study's claim, with leak = 0.3. Then use league.annuity to compare Truist Park's public money with that net effect.",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("the Packers: national revenue; net income; reserve", f"${H['national']:.1f}m; ${H['net']:.1f}m; ${H['reserve']:.0f}m")
    lab_.row("America's sports teams' revenue 1998 / 2022", f"${H['t98']:.1f}bn / ${H['t22']:.1f}bn")
    for k, r in R["run"]["reports"].items():
        lab_.row(f"the Works' league: {k}", f"Noll-Scully {r['noll_scully']:.2f}; payroll ${r['payroll']:,.0f}m "
                 f"({100 * r['players_share']:.0f}% of revenue); profit ${r['profit']:,.0f}m; clubs expecting a loss {r['losers']}")
    S = R["run"]["seasons"]
    lab_.row("forty seasons: champions without / with a draft", f"{S['free']['distinct']} / {S['draft']['distinct']}; "
             f"five biggest markets' share {100 * S['free']['big5']:.0f}% / {100 * S['draft']['big5']:.0f}%")
    lab_.row("luck's spread of winning percentage in 82 games", f"{100 * R['rivals']['luck']:.1f} points")
    G = R["rights"]
    lab_.row("Manchester United revenue: commercial / broadcasting / matchday", " / ".join(f"£{v:.1f}m" for v in G["mu"].values()))
    lab_.row("Formula 1 revenue shares: media / promotion / sponsorship / other", " / ".join(f"{v:.1f}%" for v in G["f1"].values()))
    C = R["cartel"]
    lab_.row("MSG Sports revenue sharing; luxury tax", f"${C['sharing']:.1f}m; ${C['lux']:.1f}m")
    lab_.row("MLB competitive balance tax: threshold; rates", f"${C['cbt']:.0f}m; " + " / ".join(f"{r:.0f}%" for r in C["cbt_rates"]))
    L = R["leagues"]
    lab_.row("Manchester United: staff and amortization over revenue; loss", f"{L['mu_ratio']:.0f}%; £{-L['mu_loss']:.1f}m")
    lab_.row("Formula 1 team payments; share of revenue", f"${L['f1_teams']:,.0f}m; {L['f1_share']:.0f}%")
    T = R["tickets"]
    lab_.row("sports admission CPI / all items, Dec 1997 = 100", f"{T['sp_last']:.0f} / {T['cp_last']:.0f}; faster in {T['faster']} of {T['years']} years")
    St = R["stadiums"]
    lab_.row("Truist Park: cost; public; a year at 5% over 30 years", f"${St['park']:.0f}m; ${St['public']:.0f}m; ${St['annual']:.1f}m")
    lab_.row("the Works' impact study: claim / net", f"${St['study']['claim']:.0f}m / ${St['study']['net']:.0f}m")
    Lv = R["live"]["seg"]
    for k, (rev, op) in Lv.items():
        lab_.row(f"Live Nation {k}: revenue; operating income", f"${rev:,.0f}m; ${op:,.0f}m ({100 * op / rev:.1f}%)")
    Cl = R["called"]
    for y, v in Cl["actual"].items():
        f = Cl["forecast"].get(y)
        lab_.row(f"Minnesota lawful gambling taxes FY{y}", f"${v:.1f}m" + (f" (forecast ${f:.1f}m)" if f else ""))
    lab_.row("this series' call: sports tickets beat the CPI over 2027", f"probability {100 * Cl['prob']:.0f}%")
    assert abs(R["run"]["reports"]["share"]["noll_scully"] - R["run"]["reports"]["none"]["noll_scully"]) < 0.1

    fig, (ax1, ax2) = labs.figure(2)
    for k, col in (("none", 0), ("share", 1), ("cap", 2), ("open", 3)):
        w = R["run"]["reports"][k]["w"]
        ax1.plot(range(1, len(w) + 1), w, color=labs.CYCLE[col], lw=1.8, marker="o", ms=3, label=k)
    ax1.axhline(0.5, color="grey", lw=1)
    ax1.set_title("The Works' league: winning percentage by market size")
    ax1.set_xlabel("club, biggest market first")
    ax1.legend(fontsize=8)
    ys = sorted(Cl["actual"])
    ax2.plot(ys, [Cl["actual"][y] for y in ys], color=labs.CYCLE[0], lw=1.8, marker="o", label="receipts")
    fy = sorted(Cl["forecast"])
    ax2.plot(fy, [Cl["forecast"][y] for y in fy], color=labs.CYCLE[1], lw=1.8, marker="o", label="2012 forecast")
    ax2.set_title("Minnesota's lawful gambling taxes, $m")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("A league sells a contest that rivals must make together, so they agree rules no other industry could; "
                 "sharing money moves it to owners without evening the table, caps and drafts even it, open leagues push "
                 "clubs to spend, and the public pays for stadiums whose measured effects are small.")
    _ = (league, base_league, rule)
    return lab_

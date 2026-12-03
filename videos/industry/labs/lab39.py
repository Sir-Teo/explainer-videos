"""Lab 39: the Works' slate by judgment and by chance; the spread of a title's returns; windows and amortization; the
bundle by number of channels; a subscriber's arithmetic; Netflix's members, margins and content spending; the bundle's
reach; the cinema's ticket and popcorn; 2026's deals; Netflix's 2022 forecasts; and this series' call."""

from explainer.industry.works import studio
from videos.coursekit import labs
from videos.industry.industry39.compute import results

TITLE = "Media and streaming: paid for by the hit"
GOAL = ("Green-light a slate of ten from thirty pitches and see how much judgment is worth; sell a film window by window and "
        "amortize it; bundle channels; find where a streamer settles and what a subscriber is worth; read Netflix's members "
        "and margins, the bundle's shrinking reach, a cinema's ticket and popcorn, and 2026's deals; and state a dated call.")
TASKS = [
    "With studio.Slate(sigma=s).run('judgment'), make hits more predictable (a spread of 0.6) and less (1.6). How do the "
    "slate's return, its chance of a losing year and the biggest title's share change, and why do studios prefer sequels?",
    "With studio.Slate(pitches=p).run('judgment'), double the pitches to sixty for the same ten titles. How much is a wider "
    "choice worth, and what does that say about the value of being the studio every producer calls first?",
    "With studio.bundle(n, zero=z), make viewers care about more channels (zero=0.4) and fewer (0.9). When does a bundle "
    "add the most, and what happens to it when the channels viewers want most leave for their own streaming services?",
]


def run(seed=0):
    lab = labs.Lab()
    R = results()

    U = R["run"]
    Sl = U["slate"]
    lab.row("a title's revenue multiple: median; mean", f"{Sl['median']:.2f}x; {Sl['mean']:.2f}x")
    for k, v in U["rules"].items():
        lab.row(f"slate picked {k}: return a year; losing years; titles that lose; biggest title's share",
                f"{100 * v['ret']:+.0f}%; {100 * v['p_loss']:.0f}%; {100 * v['losers']:.0f}%; {100 * v['top_share']:.0f}%")
    assert U["rules"]["random"]["ret"] < U["rules"]["judgment"]["ret"] < U["rules"]["perfect"]["ret"]
    lab.row("return by judgment error 0.5 / 1 / 2 / 3 / 5", " / ".join(f"{100 * v['ret']:+.0f}%" for v in U["noise"].values()))
    W = R["windows"]
    lab.row("the Works' film by window, $m", ", ".join(f"{n} {v:.0f}" for n, _, v in W["windows"]))
    B = R["bundle"]["by"]
    lab.row("bundle against separate sale, revenue per viewer: 2 / 20 / 60 channels",
            " / ".join(f"{B[n]['bundle'] / B[n]['separate']:.2f}x" for n in (2, 20, 60)))
    S = R["subscriber"]
    lab.row("steady subscribers at 1.5 / 2.5 / 5% churn with 2m adds a month", " / ".join(f"{S['steady'][c] / 1e6:.0f}m" for c in (0.015, 0.025, 0.05)))
    lab.row("lifetime revenue at $15 a month: 1.5 / 2.5 / 5% churn", " / ".join(f"${S['life'][c]:,.0f}" for c in (0.015, 0.025, 0.05)))
    N = R["netflix"]
    lab.row("Netflix: members 2012 / 2018 / 2024, millions", f"{N['mem'][2012]:.1f} / {N['mem'][2018]:.1f} / {N['mem'][2024]:.1f}")
    lab.row("Netflix 2025: revenue; operating margin; content added; content amortized", f"${N['rev']:.1f}bn; {N['margin']}%; ${N['adds']:.1f}bn; ${N['amort']:.1f}bn")
    Bd = R["bundle"]
    lab.row("homes: ESPN 2013; each main Disney channel 2026; Comcast's video customers 2025", f"{Bd['espn13']}m; about {Bd['subs26']}m; {Bd['cmcsa']}m")
    Cn = R["cinema"]
    lab.row("AMC 2025: film rent share of tickets; food cost per dollar; ticket; food per visitor",
            f"{100 * Cn['film'] / Cn['adm']:.0f}%; {100 * Cn['fbcost'] / Cn['fb']:.0f}c; ${Cn['ticket']}; ${Cn['perpatron']}")
    D = R["deals"]
    lab.row("Warner Bros. Discovery: price per share; fee paid to Netflix", f"${D['wbd']:.2f}; ${D['fee']}bn")
    C = R["called"]
    lab.row("Netflix's forecasts, Q1 / Q2 2022: forecast against actual net adds", f"+{C['fc1']}m vs {C['ac1']}m; {C['fc2']}m vs {C['ac2']}m")
    lab.row(f"this series' call: Netflix's 2027 revenue at least ${C['target']:.0f}bn",
            f"2026 near ${C['est26']:.1f}bn; needs {100 * C['need']:.1f}%; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    k = range(1, len(U["rules"]["judgment"]["avg_sorted"]) + 1)
    ax1.bar([x - 0.2 for x in k], U["rules"]["random"]["avg_sorted"], width=0.4, color=labs.CYCLE[1], label="random")
    ax1.bar([x + 0.2 for x in k], U["rules"]["judgment"]["avg_sorted"], width=0.4, color=labs.CYCLE[0], label="judgment")
    ax1.axhline(1.0, color="grey", lw=0.8, ls="--")
    ax1.legend(fontsize=8)
    ax1.set_title("The slate, best to worst: revenue / cost")
    m = N["mem"]
    ax2.plot(list(m), list(m.values()), color=labs.BLUE, lw=1.8)
    ax2.set_title("Netflix's paid members, millions")
    lab.fig = fig
    lab.note = ("A studio sells a portfolio carried by a few hits; a film is sold window by window; the bundle charged every home "
                "for every channel until streaming let homes choose; streaming pays only at scale, and churn decides the scale.")
    _ = studio
    return lab

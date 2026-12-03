"""Lab 40: the Works' console generation by price and by fee; the richer the games, the cheaper the box; both levers at
once; a game's dollar and its break-even copies; live services; free to play; the platforms; the deals; the app store's
link; Take-Two's dates for Grand Theft Auto VI; and this series' call."""

from explainer.industry.works import console
from videos.coursekit import labs
from videos.industry.industry40.compute import results

TITLE = "Video games: paid for by the players who stay"
GOAL = ("Launch a console against a rival and find its best price and fee; see why richer games mean cheaper boxes; split a "
        "game's price and count the copies it must sell; read live services, free to play, the console makers' segments and "
        "the deals in the filings; do the arithmetic of the app store's link; score a publisher's release dates; and state a "
        "dated call.")
TASKS = [
    "With console.Generation(rival_price=r).run(p, 0.30), make the rival cheaper ($399) and dearer ($599). Find your best "
    "price each time across $299 to $699. Does a cheaper rival push your price down one for one, and what happens to your "
    "share of owners?",
    "With console.Generation(elasticity=e), make developers follow the money weakly (1.0) and strongly (5.0). At a $449 box, "
    "find the most profitable fee between 0% and 70% each time. Why does the fee a platform can charge depend on how freely "
    "developers move?",
    "With console.Generation().run(p, f) for every price from $199 to $699 and every fee from 0% to 90%, find the most "
    "profitable pair. The Works prefers a cheap box and a large fee; name two things it leaves out that keep real console "
    "fees near 30%.",
]


def run(seed=0):
    lab = labs.Lab()
    R = results()

    U = R["run"]
    g = U["gen"]
    lab.row("the Works: households; launch cost; cost fall a year; owners' spending; rival", f"{g['households'] / 1e6:.0f}m; ${g['cost']:.0f}; "
            f"{100 * g['cost_fall']:.0f}%; ${g['spend']:.0f} a year; ${g['rival_price']:.0f} at {100 * g['rival_fee']:.0f}%")
    b = U["best"]
    v = U["sweep"][b]
    lab.row("best price at a 30% fee; profit = boxes + games", f"${b}; ${v['profit'] / 1e9:.2f}bn = ${v['hw_total'] / 1e9:.2f}bn + ${v['sw_total'] / 1e9:.2f}bn")
    lab.row("first-year profit on boxes at the best price", f"{'-' if v['hw'][0] < 0 else ''}${abs(v['hw'][0]) / 1e9:.2f}bn")
    assert v["hw"][0] < 0 < v["profit"] and b < g["cost"]
    for k, nm in (("under", "$50 under the rival"), ("even", "the rival's price"), ("over", "$50 over the rival")):
        x = U[k]
        lab.row(f"{nm}: share of owners; games yours/rival's; profit",
                f"{100 * x['final_share']:.0f}%; {x['final_titles']:.0f}/{x['rival_titles']:.0f}; ${x['profit'] / 1e9:.2f}bn")
    lab.row("profit by fee at the best price: 0 / 30 / 40 / 70%", " / ".join(f"${U['fees'][f]['profit'] / 1e9:.2f}bn" for f in (0.0, 0.3, 0.4, 0.7)))
    lab.row("best price by owners' spending $30 / $60 / $150", " / ".join(f"${x['best']}" for x in U["by_spend"].values()))
    J = U["joint"]
    lab.row("both levers at once: price; fee; profit; share of owners", f"${J['price']}; {100 * J['fee']:.0f}%; ${J['profit'] / 1e9:.2f}bn; {100 * J['share']:.0f}%")
    S = R["store"]
    keep = S["console"][3][1]
    lab.row("a $70 game: store; marketing; publisher and developer", "; ".join(f"${x:.2f}" for _, x in S["console"] if x))
    lab.row("break-even copies for a $5m / $30m / $300m game", " / ".join(f"{b_ / keep / 1e6:.2f}m" for b_ in S["budgets"]))
    lab.row("a $10 purchase: Apple in the app; Apple + card via a link (2024); card only (after April 2025)",
            "; ".join(f"${a + c:.2f}" for _, a, c in S["ten"]))
    L = R["live"]
    lab.row("live services: EA's share; Take-Two's recurrent spending; Take-Two's mobile", f"{L['ea']}%; {L['rcs']}%; {L['mobile']}%")
    lab.row("EA fiscal 2026: net bookings; net revenue", f"${L['ea_nb']:.2f}bn; ${L['ea_rev']:.2f}bn")
    F = R["f2p"]
    lab.row("Roblox, Q3 2026: daily players; payers; a day per player; a day per payer", f"{F['dau']}m; {F['payers']}m; ${F['perdau']}; ${F['perpayer']}")
    P = R["platforms"]
    lab.row("Sony: network services, yen bn, FY2023 -> FY2025; Xbox revenue FY2024 / 25 / 26",
            f"{P['sony']['net'][0]:,.0f} -> {P['sony']['net'][1]:,.0f}; " + " / ".join(f"${P['xbox'][y]:.1f}bn" for y in (2024, 2025, 2026)))
    D = R["deals"]
    lab.row("Activision Blizzard: price; times revenue; times operating income", f"${D['msft']}bn; {D['msft'] / D['atvi_rev']:.1f}x; {D['msft'] / D['atvi_op']:.0f}x")
    C = R["called"]
    lab.row("Grand Theft Auto VI: day one; copies before release", f"${C['dayone']}bn; {C['pre']}m")
    lab.row(f"this series' call: Take-Two's fiscal 2027 net bookings at least ${C['target']:.1f}bn",
            f"first half ${C['h1']:.2f}bn; second half needs ${C['target'] - C['h1']:.2f}bn; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    ps = sorted(U["sweep"])
    ax1.plot(ps, [U["sweep"][p]["profit"] / 1e9 for p in ps], color=labs.CYCLE[0], lw=1.8, label="30% fee")
    ax1.axvline(g["cost"], color="grey", lw=0.8, ls="--")
    ax1.set_title("Profit over the generation by price, $bn")
    ax1.legend(fontsize=8)
    ys = range(1, len(v["titles"]) + 1)
    ax2.plot(list(ys), v["titles"], color=labs.CYCLE[0], lw=1.8, label="yours")
    ax2.set_title("Games on your console at the best price")
    ax2.legend(fontsize=8)
    lab.fig = fig
    lab.note = ("A console is sold near or below cost and the games pay; players and developers follow each other, so the "
                "market tips; the stores take 30% of copies that cost nothing to deliver; and publishers now earn most from "
                "the players who stay.")
    _ = console
    return lab

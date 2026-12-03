"""Lab 46: the Works' fund family in a fee war with an index rival; the investor's side of the same fee; BlackRock's and T.
Rowe Price's assets bridged; operating leverage in 2022; Sharpe's arithmetic and T. Rowe Price's own scorecard; luck; index
funds' share and fees; ETFs against mutual funds; Schwab and Morgan Stanley; two and twenty; funds' share of American
shares; and Bogle's and Buffett's calls, with this series' own."""

from explainer.industry.works import fund
from videos.coursekit import labs
from videos.industry.industry46.compute import results

TITLE = "Asset management: a small fee on a large sum"
GOAL = ("Run an active manager through an index rival's fee cut; see why the fee is kept; bridge a manager's assets into "
        "clients' money and markets; read operating leverage, Sharpe's arithmetic, a manager's own scorecard, index funds' "
        "rise, the ETF, distribution, hedge fund fees and ownership in real data; and state a dated call.")
TASKS = [
    "With fund.Family(sensitivity=s).outcome(fee, 20), raise how quickly customers leave (s) from 12 to 40. At what s does "
    "trimming the fee to 0.45% first earn more over twenty years than keeping 0.60%, if ever? What does that say about how "
    "awake fund customers would have to be?",
    "With fund.Family(fixed=0.05, variable=0.0001, aum0=A).lowest_fee(), find the assets A at which an index fund with $50m "
    "of fixed costs and 0.01% of variable costs breaks even at a fee of 0.03%. Compare A with the average index equity fund "
    "(ICI: $13.6bn) and say what that implies about who can sell index funds at that price.",
    "With fund.luck(n, years), run 5,000 managers for 15 years. How many beat the market in ten years running, and how does "
    "that compare with n / 2 ** 10? How many years in a row would you need before a record told you anything?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Vanguard's first index fund: raised vs target; $10,000 by July 2026", f"${H['raised']}m vs ${H['target']}m; ${H['grew']:,.0f}")
    lab_.row("BlackRock: AUM end-2025 / Sept 2026; revenue; margin (GAAP / adjusted)",
             f"${H['aum25']:.2f}tn / ${H['aum26']:.2f}tn; ${H['rev']}bn; {H['margin']}% / {H['margin_adj']}%")
    U = R["run"]
    for y in (10, 20):
        lab_.row(f"the Works: profit over {y} years at 0.60% / 0.45% / 0.30%",
                 " / ".join(f"${U['outs'][y][fe]['profit']:.2f}bn" for fe in U["fees"]))
        lab_.row(f"the Works: assets after {y} years", " / ".join(f"${U['outs'][y][fe]['aum']:.0f}bn" for fe in U["fees"]))
    assert U["outs"][20][0.0060]["profit"] > U["outs"][20][0.0030]["profit"]
    lab_.row("lowest fee covering costs at $100bn; with a 30% crash, ten-year profit", f"{100 * U['lowest']:.2f}%; "
             + " / ".join(f"${v['profit']:.2f}bn" for v in U["crash"]["outs"].values()))
    lab_.row("$10,000 for 30 years at 6%: no fee / 0.05% / 0.60%", " / ".join(f"${v:,.0f}" for v in U["investor"].values()))
    A = R["arith"]
    b = A["blk"]
    lab_.row("BlackRock 2025: flows / markets / FX / acquisitions ($bn)", f"{b['flows']:.0f} / {b['market']:.0f} / {b['fx']:.0f} / {b['acq']:.0f}")
    t = A["trow"]
    lab_.row("T. Rowe Price 2025: flows / markets ($bn); fee rate; operating margin",
             f"{t['flows']} / {t['market']}; {t['fee']}bp; {100 * t['opinc'] / t['rev']:.0f}%")
    c = A["crash"]
    lab_.row("T. Rowe Price 2021 -> 2022: assets / revenue / operating income",
             f"{100 * (c['aum22'] / c['aum21'] - 1):.0f}% / {100 * (c['rev22'] / c['rev21'] - 1):.0f}% / {100 * (c['op22'] / c['op21'] - 1):.0f}%")
    B = R["beat"]
    lab_.row("Sharpe: index / active net of average fees at 6%", f"{100 * B['sharpe']['index']:.2f}% / {100 * B['sharpe']['active']:.2f}%")
    lab_.row("T. Rowe equity funds beating the passive median, 1/3/5/10 years", " / ".join(f"{v}%" for v in B["score"]["passive_eq"].values()))
    lab_.row("1,000 coin-toss managers: beating the market 1 / 5 / 9 years running", f"{B['luck']['streak'][1]} / {B['luck']['streak'][5]} / {B['luck']['streak'][9]}")
    I = R["index"]
    lab_.row("index funds' share of long-term fund assets 2010 / 2024", f"{I['share'][2010]}% / {I['share'][2024]}%")
    lab_.row("BlackRock fee per dollar (bp): institutional index / ETFs / institutional active / retail",
             " / ".join(f"{I['channel_bp'][k]:.0f}" for k in ("institutional index", "ETFs", "institutional active", "retail")))
    E = R["etf"]
    lab_.row("mutual funds vs ETFs, end-2025 ($tn, Z.1)", f"{E['mf'][2025]:.1f} vs {E['etf'][2025]:.1f}")
    D = R["dist"]
    nii = D["sw"]["mix"]["interest on clients' cash"]
    lab_.row("Schwab: client assets; share of revenue from interest", f"${D['sw']['assets']}tn; {100 * nii / D['sw']['rev']:.0f}%")
    lab_.row("Morgan Stanley WM: fee rate on fee-based assets; pay share; pre-tax margin",
             f"{D['ms']['fee_rate']:.2f}%; {100 * D['ms']['comp'] / D['ms']['rev']:.0f}%; {100 * D['ms']['pretax'] / D['ms']['rev']:.0f}%")
    Hd = R["hedge"]
    lab_.row("2 and 20 on 8%: investor keeps; after a fund-of-funds layer", f"{100 * Hd['net']:.1f}%; {100 * Hd['fof']:.1f}%")
    lab_.row("Form PF hedge funds: number; net / gross assets", f"{Hd['n']:,}; ${Hd['nav']:.1f}tn / ${Hd['gav']:.1f}tn")
    O = R["owners"]
    lab_.row("funds' share of corporate shares (Z.1), mid-2026", f"{O['now']:.1f}%")
    C = R["called"]
    lab_.row("Buffett's bet: index fund vs best / worst fund of funds", f"+{C['bet']['final']['S&P']}% vs +{C['bet']['final']['C']}% / +{C['bet']['final']['D']}%")
    lab_.row("this series' call: T. Rowe Price net outflows in 2027", f"2022-2025 {list(C['flows'].values())}; 9M 2026 {C['flows26']}; "
             f"probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    for k, fe in enumerate(U["fees"]):
        p = U["runs"][20][fe]
        ax1.plot(range(1, 21), 1000 * p["profit"], color=labs.CYCLE[k], lw=1.8, label=f"{100 * fe:.2f}%")
    ax1.axhline(0, color="grey", lw=0.8)
    ax1.set_title("The Works: profit a year ($m)")
    ax1.legend(fontsize=8)
    for k, key in enumerate(("S&P", "C", "A", "D")):
        d = C["paths"][key]
        ax2.plot(list(d), list(d.values()), color=labs.CYCLE[k], lw=1.8, label=key)
    ax2.set_title("Buffett's bet: 100 at the end of 2007")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("An asset manager's revenue is a small fee on a large sum; markets do most of the growing; costs barely grow with "
                 "assets; customers move slowly, so fees are kept; and the margin moves to the dear products and to whoever owns "
                 "the client.")
    _ = fund
    return lab_

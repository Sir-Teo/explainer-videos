"""Lab 44: the Works' block trade (a bid against rivals, a seller who may know more, the unwind); Goldman Sachs from its 1999
prospectus to 2025; the IPO fee and first-day pop; advisory fees through the cycle and the boutiques; markets, VaR and Virtu;
Archegos; leverage, returns and pay; the 2003 research settlement and AOL's advisers; and this series' call."""

from explainer.industry.works import dealer
from videos.coursekit import labs
from videos.industry.industry44.compute import results

TITLE = "Investment banks and markets: what the fees are for"
GOAL = ("Bid for a block of shares against rivals and sellers who may know more; read Goldman Sachs's and Morgan Stanley's "
        "revenue by business; measure what an IPO costs in fees and in first-day jumps; follow advisory fees through the cycle; "
        "read value-at-risk, prime brokerage and Archegos; compare leverage, returns and pay before and after 2008; and state "
        "a dated call.")
TASKS = [
    "With dealer.Block(informed=q).best(), raise the share of sellers who know bad news from 30% to 50%. How much wider must "
    "the best discount be, and what happens to the chance of winning?",
    "With dealer.Block().outcome(d, p), compare selling at 5%, 20% and 100% of each day's volume at the best discount. Which "
    "pace minimises the expected cost, which minimises the risk, and which would you choose if your desk's risk limit were "
    "a standard deviation of 3%?",
    "With the Ritter tables (tables.table('ri44.left'), 'ri44.proceeds', 'ri44.spread_pw'), compute for every year since 1990 "
    "the ratio of money left on the table to fees. In how many years did the first-day jump cost issuers more than the fee?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Goldman 1998: assets; partners' capital; leverage; pre-tax return",
             f"${H['assets98']:.0f}bn; ${H['capital98']:.1f}bn; {H['lev98']:.0f} to 1; {H['roc98']}%")
    lab_.row("IPO, May 1999: price; underwriting fee", f"${H['price']:.2f}; ${H['fee']:.2f} ({H['fee_pct']:.1f}%)")
    U = R["run"]
    b = U["best"]
    lab_.row("the Works' block: best discount; chance of winning", f"{100 * b['discount']:.1f}%; {100 * b['win']:.0f}%")
    lab_.row("if won: expected profit; standard deviation; chance of a loss",
             f"${b['mean_if_win_m']:.1f}m; ${b['sd_m']:.0f}m; {100 * b['lose']:.0f}%")
    lab_.row("expected profit per call at 1% / 3% / 5%",
             " / ".join(f"${U['by_bid'][d]['expected_m']:.1f}m" for d in (0.01, 0.03, 0.05)) + f" (best {b['expected_m']:.1f})")
    lab_.row("unwind at 5% / 20% / 100% of volume: cost; risk",
             "; ".join(f"{100 * o['cost']:.2f}%, {100 * o['sd_mkt']:.1f}%" for p, o in U["speed"].items() if p in (0.05, 0.2, 1.0)))
    assert U["by_bid"][0.01]["expected"] < 0 < b["expected"]
    T = R["three"]
    lab_.row("Goldman 2025: advice and underwriting; markets; of net revenues",
             f"{T['ib_share25']:.0f}%; {T['mk_share25']:.0f}%; ${T['nr25']:.1f}bn (deals {T['ib_share98']:.0f}% in 1998)")
    lab_.row("Morgan Stanley 2025: institutional securities; wealth", f"${T['ms']['isg']:.1f}bn; ${T['ms']['wm']:.1f}bn")
    F = R["fee"]
    lab_.row("IPOs at exactly 7%: 1980; 1999; mid-sized deals 2001-2025", f"{F['seven'][1980]}%; {F['seven'][1999]}%; {F['mid_seven']}%")
    lab_.row("first-day jump 1999 / 2025; left on the table 1999 vs fees",
             f"{F['first_day'][1999]}% / {F['first_day'][2025]}%; ${F['pop_vs_fee'][1999][0]:.1f}bn vs ${F['pop_vs_fee'][1999][1]:.1f}bn")
    A = R["advice"]
    lab_.row("Goldman IB fees 2021 / 2023 / 2025; 9 months 2026",
             f"${A['ibfees'][2021]:.1f}bn / ${A['ibfees'][2023]:.1f}bn / ${A['ibfees'][2025]:.1f}bn; ${A['ib9m26']:.1f}bn")
    lab_.row("pay over revenue", "; ".join(f"{f_['name']} {f_['ratio']:.0f}%" for f_ in A["firms"] if f_["ratio"]))
    M = R["market"]
    lab_.row("Goldman VaR; exceptions; Virtu losing days", f"${M['var']}m; {M['var_exc']}; {M['vt_losing']} in {M['vt_days']:,}")
    lab_.row("revenue per employee", "; ".join(f"{k} ${v:.2f}m" for k, v in M["per_head"].items()))
    P = R["prime"]
    lab_.row("Archegos: positions; equity; CS revenue 2020; CS loss", f"${P['gross']}bn; ${P['equity']}bn; ${P['rev20']}m; ${P['loss']}bn")
    Af = R["after"]
    lab_.row("Goldman leverage 1998 / 2007 / 2025", " / ".join(f"{v:.1f}" for v in Af["lev"].values()))
    lab_.row("Goldman pay ratio 1998 / 2007 / 2025", " / ".join(f"{v:.1f}%" for v in Af["comp"].values()))
    Cn = R["conflicts"]
    lab_.row("2003 settlement: firms; total; AOL adviser's fee on completion", f"{Cn['firms']:.0f}; ${Cn['total']}bn; ${Cn['ssb_done']}m of ${Cn['ssb']}m")
    Lg = {c["name"]: c for c in R["landscape"]["companies"]}
    lab_.row("revenue in dollars: Deutsche Bank; Nomura; CITIC Securities",
             "; ".join(f"${Lg[n]['usd']:.1f}bn" for n in ("Deutsche Bank", "Nomura", "CITIC Securities")))
    ct = Lg["CITIC Securities"]
    lab_.row("CITIC Securities 2025: pay; pre-tax margin; revenue growth",
             f"{100 * ct['comp_ratio']:.0f}%; {100 * ct['margin']:.0f}%; {100 * ct['growth']:.0f}%")
    C = R["called"]
    lab_.row("AOL Time Warner: promised EBITDA; 2001; 2002; 2002 net loss",
             f"${C['ebitda_proj']}bn; ${C['ebitda01']:.1f}bn; ${C['ebitda02']:.1f}bn; ${C['loss02']:.1f}bn")
    lab_.row(f"our call: Goldman 2027 IB fees at least ${C['target']:.0f}bn",
             f"2026 near ${C['est26']:.1f}bn; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    sw = U["sweep"]
    ax1.plot([100 * d for d in sw], list(sw.values()), color=labs.CYCLE[0], lw=1.8)
    ax1.axhline(0, color="grey", lw=0.8, ls="--")
    ax1.set_title("Expected profit per call by discount, $m")
    fd = F["first_day"]
    ax2.plot(list(fd), list(fd.values()), color=labs.CYCLE[1])
    ax2.set_title("Average first-day IPO return, %")
    lab_.fig = fig
    lab_.note = ("Advice is paid mostly when deals close; underwriting costs a mid-sized issuer seven per cent and usually more "
                 "in the first-day jump; a dealer sells immediacy and carries the risk of what it is left holding; financing "
                 "is steady until a client fails; and since 2008 the firms borrow less, earn less on equity and pay less of "
                 "their revenue to their people.")
    _ = dealer
    return lab_

"""Lab 43: the Works' bank grown through a boom; the balance sheet of all American banks; deposits created by lending;
the spread and the deposit beta; fees; charge-offs and provisions; return on equity taken apart; a bond's price as rates
rise; Silicon Valley Bank's losses and run; capital ratios; the safety net (failures, the insurance fund, the stress test);
banking systems compared; the largest banks of five regions at H.10 exchange rates; and this series' call on the
industry's profit."""

from explainer.industry.works import bank
from videos.coursekit import labs
from videos.industry.industry43.compute import results

TITLE = "Banks: other people's money"
GOAL = ("Grow a bank through a boom and meet the losses later; read the balance sheet, spread, credit losses and return on "
        "equity of all American banks; price a bond as rates rise; follow Silicon Valley Bank from its unrealized losses to "
        "its run; read capital ratios; and state a dated call.")
TASKS = [
    "With bank.Bank(severity=s).run(g), raise the recession's multiplier from 3 to 5. Which boom growth now earns the most "
    "over ten years, and at what growth does the bank first breach the 4.5% minimum?",
    "With bank.Bank(beta=b).run(0.10), let depositors demand 70% of the policy rate instead of 40%. How much of the bank's "
    "return on equity in the boom does a less loyal deposit base cost it?",
    "With bank.bond_value(0.015, n, r), price a 1.5% bond with 2, 5 and 30 years left at 4.5%. Which bank would have been "
    "hurt most by 2022: one holding two-year Treasuries or one holding thirty-year mortgage bonds, and why?",
    "In results()['landscape'], each company keeps its assets and profit in its own currency (assets_local, profit_local). "
    "Convert every bank's assets at its year's average rate (fx_avg, local currency per dollar) instead of the year-end rate "
    "(fx, which quotes the euro and the pound in dollars and the rest per dollar): does any bank in the top fifteen change "
    "rank, and why does return on assets not change at all?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Silicon Valley Bank's assets 2019 -> 2021; at failure", f"${H['svb_hist'][2019]:.0f}bn -> ${H['svb_hist'][2021]:.0f}bn; ${H['assets']}bn")
    lab_.row("9 March 2023: deposits withdrawn; expected the next day", f"over ${H['outflow']}bn; ${H['expected']}bn")
    U = R["run"]
    lab_.row("the Works: lifetime loss of a vintage at 0% / 10% / 20% / 30% growth",
             " / ".join(f"{100 * U['vintage'][g]:.1f}%" for g in (0.0, 0.10, 0.20, 0.30)))
    lab_.row("ten years' profit to the owners by boom growth", "; ".join(f"{100 * g:.0f}% -> {r['cum_profit']:.1f}" for g, r in U["runs"].items()))
    lab_.row("the best growth; the bank that is closed", f"{100 * U['best']:.0f}%; 30% in year {U['runs'][0.30]['failed_at'] + 1}")
    assert U["runs"][0.30]["failed_at"] is not None and U["runs"][U["best"]]["failed_at"] is None
    S = R["sheet"]
    lab_.row("all FDIC-insured banks: assets; equity; leverage", f"${S['assets']:.1f}tn; ${S['equity']:.2f}tn; {S['assets'] / S['equity']:.1f}x")
    lab_.row("commercial banks: deposits; loans", f"${S['deposits']:.1f}tn; ${S['loans']:.1f}tn")
    lab_.row("insured institutions 1984 -> now", f"{S['inst0']:,.0f} -> {S['inst_last']:,.0f}")
    Sp = R["spread"]
    lab_.row("net interest margin: latest; low", f"{Sp['nim'][max(Sp['nim'])]:.2f}%; {min(Sp['nim'].values()):.2f}%")
    lab_.row("JPMorgan: deposit rate 2025; fed funds average; beta", f"{Sp['jpm_rate']:.2f}%; {Sp['ff_avg25']:.2f}%; {Sp['beta_jpm']:.2f}")
    Cr = R["credit"]
    lab_.row("charge-off rate: peak; latest", f"{Cr['co_peak']:.2f}% ({Cr['co_peak_t']:.2f}); {Cr['co_last']:.2f}%")
    lab_.row("JPMorgan 2025: charge-off rate; cards", f"{Cr['nco_rate']:.2f}%; {Cr['card']:.2f}%")
    Ro = R["roe"]
    P = Ro["parts"]
    lab_.row("last four quarters, $bn: interest; fees; costs; provisions; other; net",
             f"{P['nii']:.0f}; {P['fees']:.0f}; {P['costs']:.0f}; {P['provisions']:.0f}; {P['other']:.0f}; {P['net']:.0f}")
    lab_.row("return on assets x leverage = return on equity", f"{Ro['roa']:.2f}% x {Ro['leverage']:.1f} = {Ro['roe']:.1f}%")
    Ra = R["rates"]
    lab_.row("a 1.5% ten-year bond at 1.5% / 2.5% / 3.5% / 4.5% / 5.5%", " / ".join(f"{v:.1f}" for v in Ra["prices"].values()))
    lab_.row("SVB: unrealized loss on HTM bonds 2021 -> 2022; equity", f"${Ra['htm_loss21']:.1f}bn -> ${Ra['htm_loss']:.1f}bn; ${Ra['equity']:.1f}bn")
    Q = R["runs"]
    lab_.row("the Works' run: share paid to each of twenty depositors in line", " ".join(f"{100 * x:.0f}" for x in Q["queue"]))
    Cp = R["capital"]
    lab_.row("CET1: minimum; JPMorgan's requirement; JPMorgan; SVB", f"{Cp['minimum']}%; {Cp['req']}%; {Cp['cet1']}%; {Cp['svb']}%")
    lab_.row("JPMorgan's capital above its requirement", f"${Cp['excess']:.0f}bn")
    L = sorted(R["landscape"]["companies"], key=lambda c: -c["assets"])
    lab_.row("largest by assets, US$ at H.10 rates (ROA, latest year, own currency)",
             "; ".join(f"{c['name']} ${c['assets']:.0f}bn ({100 * c['roa']:.2f}%)" for c in L[:6]))
    G = R["landscape"]["regions"]
    lab_.row("return on assets by region (profit / assets, summed)", "; ".join(f"{k} {100 * v['roa']:.2f}%" for k, v in G.items()))
    X = R["create"]
    lab_.row("deposits at commercial banks vs notes and coins", f"${X['dep_last']:.1f}tn vs ${X['cur_last']:.1f}tn ({X['ratio']:.1f}x)")
    F = R["fees"]
    lab_.row(f"noninterest income, share of revenue: {F['y0']}; peak; latest",
             f"{F['share0']:.1f}%; {F['share_peak']:.1f}% ({F['share_peak_y']}); {F['share_last']:.1f}%")
    N = R["net"]
    lab_.row("bank failures: peak year; deposit insurance fund; reserve ratio",
             f"{N['peak']:.0f} in {N['peak_y']:.0f}; ${N['dif']:.1f}bn; {N['ratio']:.2f}%")
    W = R["world"]
    lab_.row(f"banks' share of credit to the private non-financial sector, {W['quarter']} (BIS)",
             "; ".join(f"{k} {v:.0f}%" for k, v in W["bank_share"].items()))
    C = R["called"]
    lab_.row("SVB's forecast for +200bp: end-2021; end-2022", f"+{C['nii200_21']}%; +{C['nii200']}%")
    lab_.row(f"this series' call: 2027 net income at least ${C['target']:.0f}bn",
             f"2025 ${C['ni25']:.0f}bn; 2026 to September ${C['ytd26']:.0f}bn; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    ys = list(range(1, U["bank"]["years"] + 1))
    for k, g in enumerate((0.05, 0.15, 0.30)):
        r = U["runs"][g]
        ax1.plot(ys, [100 * x for x in r["capital"]], color=labs.CYCLE[k], lw=1.8, label=f"grow {100 * g:.0f}%")
    ax1.axhline(4.5, color="grey", lw=0.8, ls="--")
    ax1.set_title("Capital ratio by boom growth, %")
    ax1.legend(fontsize=8)
    co = Cr["co"]
    ax2.plot(list(co), list(co.values()), color=labs.CYCLE[3])
    ax2.set_title("Charge-offs, % of loans a year")
    lab_.fig = fig
    lab_.note = ("A bank's loans create deposits that can leave any day, while the loans run for years; it earns a thin "
                 "spread and fees, multiplied by leverage; its losses arrive years after the loans are made; rising rates sink "
                 "the value of long bonds; and doubt becomes a run unless deposits are insured and the central bank lends.")
    _ = bank
    return lab_

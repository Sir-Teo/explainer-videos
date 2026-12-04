"""Lab 45: the Works' insurer through a soft and a hard market; pooling with and without a shared catastrophe; a premium and
adverse selection; Progressive's claims triangle and the chain ladder; the combined ratio and the float; Allstate's and
RenaissanceRe's cycle; a reinsurance layer; a life insurer's balance sheet; China's, Germany's, India's and Japan's giants in
dollars; and Progressive's goal and our call."""

from explainer.industry.works import insurer
from videos.coursekit import labs
from videos.industry.industry45.compute import results

TITLE = "Insurance: paid first, paying later"
GOAL = ("Run an insurer through a soft market and a catastrophe; see why pooling works and where it fails; build a premium; "
        "forecast a reserve from a triangle; read the combined ratio, the float, the cycle and a reinsurance layer in real "
        "filings; and state a dated call.")
TASKS = [
    "With insurer.Cycle(cat=c).run(d), raise the catastrophe from 20 to 35 points of premium. Does the best share of the gap "
    "to keep in the soft market rise or fall, and how many years is the follower held back by capital?",
    "With insurer.pool(n, shared=s), find the pool size beyond which adding drivers no longer cuts the swing of the average by "
    "more than one point when the shared loss is 5%, and when it is 20%.",
    "With insurer.chain_ladder on Progressive's paid triangle (tables 'pg45.paid2021' ... 'pg45.paid2025'), drop the oldest "
    "accident year from the factors. How much does the reserve change, and why are the youngest years the most uncertain?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Berkshire: float 2020 -> 2025; underwriting profit 2025; investment income", f"${H['float20']}bn -> ${H['float25']}bn; ${H['uw25']}bn; ${H['inv25']}bn")
    U = R["run"]
    lab_.row("the Works' cycle: ten years' profit by share of the gap kept", "; ".join(f"{100 * d:.0f}% -> {v:.0f}" for d, v in U["sweep"].items()
                                                                                    if round(100 * d) % 25 == 0 or d == U["best"]))
    r0 = U["runs"][0.0]
    lab_.row("follower: lowest capital; years held back by capital", f"{min(r0['capital']):.0f}; {sum(r0['constrained'])}")
    assert U["sweep"][U["best"]] > U["sweep"][0.0] and U["sweep"][U["best"]] >= U["sweep"][1.0]
    P = R["pool"]
    lab_.row("swing of the average: 1 / 100 / 10,000 / 1,000,000 drivers", " / ".join(f"{100 * P['by_n'][n]['cv']:.1f}%" for n in (1, 100, 10_000, 1_000_000)))
    lab_.row("with a 10% shared loss, at 1,000,000 drivers", f"{100 * P['shared'][1_000_000]['cv']:.1f}%")
    Pr = R["price"]
    lab_.row("pure premium; premium at a 72% loss ratio", f"${Pr['pure']:.0f}; ${Pr['premium']:.0f}")
    lab_.row("premiums since Jan 2022: car; home; CPI", f"+{Pr['auto_jump']:.1f}%; +{Pr['home_jump']:.1f}%; +{Pr['cpi_jump']:.1f}%")
    Rs = R["reserves"]
    lab_.row("chain-ladder factors; reserve; Progressive's liability", f"{', '.join(f'{x:.3f}' for x in Rs['chain']['factors'])}; "
             f"${sum(Rs['chain']['reserve']) / 1000:.1f}bn; ${Rs['reserve']:.1f}bn")
    lab_.row("first estimates moved, accident years 2021-2024", "; ".join(f"{ay} {v:+.1f}%" for ay, v in Rs["change"].items()))
    F = R["float"]
    lab_.row("GEICO 2025: loss ratio; expense ratio; combined", f"{F['geico']['lr']}; {F['geico']['er']}; {F['geico']['cr']}")
    Cy = R["cycle"]
    lab_.row("Allstate combined ratio 2023 / 2024 / 2025", " / ".join(f"{v}" for v in Cy["all_cr"].values()))
    lab_.row("RenaissanceRe combined ratio 2021-2025", " / ".join(f"{v}" for v in Cy["rnr"].values()))
    Ct = R["cat"]
    lab_.row("a $500m-xs-$500m layer pays on 300 / 600 / 900 / 1,200", " / ".join(f"{v:.0f}" for k, v in Ct["layer"]["losses"].items() if k <= 1200))
    Lf = R["life"]
    lab_.row("MetLife: assets; equity; leverage; investment income", f"${Lf['assets']:.0f}bn; ${Lf['equity']:.1f}bn; {Lf['lev']:.0f}x; ${Lf['nii']:.1f}bn")
    for w in R["landscape"]["world"]:
        lab_.row(f"{w['name']} ({w['country']}): {w['what']}, {w['year']}", f"${w['usd']:.1f}bn; {w['note']}")
    rt = R["landscape"]["rates"]
    lab_.row("exchange rates used: EUR in $; CNY, JPY and INR per $", f"{rt['eur']:.4f}; {rt['cny']:.4f}; {rt['jpy']:.2f}; {rt['inr']:.2f}")
    C = R["called"]
    lab_.row("Progressive's 96 goal met, 1996-2025", f"{C['met']} of {C['years']} (missed {', '.join(str(y) for y in C['missed'])})")
    lab_.row(f"our call: Progressive 2027 combined ratio {C['target']:.0f} or higher",
             f"2025 {C['cr25']:.1f}; 10 months of 2026 {C['cr10m']}; October {C['cr_oct']}; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    ys = list(range(1, 11))
    for k, d in enumerate((0.0, U["best"], 1.0)):
        ax1.plot(ys, U["runs"][d]["capital"], color=labs.CYCLE[k], lw=1.8, label=f"keep {100 * d:.0f}%")
    ax1.set_title("Capital through the cycle")
    ax1.legend(fontsize=8)
    cr = F["pgr_cr"]
    ax2.bar(list(cr), list(cr.values()), color=labs.CYCLE[3])
    ax2.axhline(96, color="grey", lw=0.8, ls="--")
    ax2.set_ylim(80, 106)
    ax2.set_title("Progressive's combined ratio")
    lab_.fig = fig
    lab_.note = ("Pooling turns one person's wild risk into a tame average, except for shared catastrophes; a premium prices the "
                 "chance and size of claims; the reserve is a forecast; the float is paid in first and invested; and discipline "
                 "in a soft market keeps the capital to grow when prices turn.")
    _ = insurer
    return lab_

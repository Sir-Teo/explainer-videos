"""Lab 51: the Works' health plan, its spiral and its levers; insulin's list and net prices and Lilly's rebates; insurers'
books and loss ratios; the loss-ratio floors; private insurance's overhead; risk adjustment and coding; employers' premiums
and self-funding; Medicare Advantage and Medicaid; who covers America; the benefit managers; one pack through the channel;
the integrated groups; the landscape; and the CMS actuary's 2010 forecast scored, with this series' call."""

from explainer.industry.works import healthplan, rx
from videos.coursekit import labs
from videos.industry.industry51.compute import market, results

TITLE = "Health insurance and the drug channel: between the premium and the pill"
GOAL = ("Price a health plan that must charge everyone the same and watch who buys; see how subsidies, penalties, deductibles "
        "and networks change the pool; read insurers' loss ratios and benefit managers' margins; follow one pack of a drug from "
        "list price to net; and score a forecast of insurance coverage.")
TASKS = [
    "With market().spiral(years=20, subsidy=s), find the smallest subsidy s that keeps at least 60% of the town insured. Then "
    "try penalty=p instead of a subsidy: how large a penalty does the same job? Which costs the government more?",
    "With market().with_(sigma=x), make people know less (x = 0.4) or more (x = 1.0) about their own costs. What happens to "
    "where the market settles, and why is private information the engine of adverse selection?",
    "With rx.same_net(100, r, coinsurance=c), compare a patient who pays 25% coinsurance with one who pays a flat $30 copay "
    "(set coinsurance to 0 and add 30 to the patient's cost) as the rebate r rises from 0 to 70%. Who bears the high list price "
    "in each case?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Lilly's average net price for a Humalog KwikPen, 2015 / 2018", f"${H['pen15']} / ${H['pen18']}")
    lab_.row("Humalog Mix pens, box of five, list 2013 / 2017", f"${H['wac13']:.2f} / ${H['wac17']:.2f}")
    lab_.row("Lilly 2025: revenue; rebates, discounts, returns; share of list sales", f"${H['lly_rev']:.1f}bn; ${H['lly_reb']:.1f}bn; {H['lly_share']:.0f}%")
    U = R["run"]
    lab_.row("the Works' town: costliest 1% / 5% / cheapest half of claims",
             " / ".join(f"{100 * U['conc'][k]:.0f}%" for k in ("top1", "top5", "bottom50")))
    lab_.row("first premium; share who buy; their average cost", f"${U['pop']['premium']:,.0f}; {100 * U['pop']['share']:.0f}%; ${U['pop']['avg_cost']:,.0f}")
    lab_.row("where the market settles: premium, share insured, by lever",
             "; ".join(f"{k} ${v['premium']:,.0f} {100 * v['share']:.0f}%" for k, v in U["levers"].items()))
    lab_.row("the subsidy ends: share and premium", f"{100 * U['helped'][-1]['share']:.0f}% to {100 * U['after'][-1]['share']:.0f}%; "
             f"${U['helped'][-1]['premium']:,.0f} to ${U['after'][-1]['premium']:,.0f}")
    assert U["levers"]["subsidy"]["share"] > U["levers"]["nothing"]["share"]
    B = R["books"]
    lab_.row("UnitedHealth 2025: premiums; medical costs; MCR; operating margin",
             f"${B['premiums']:.1f}bn; ${B['claims']:.1f}bn; {B['mcr']}% (2023: {B['mcr23']}%); {B['margin']:.1f}%")
    lab_.row("loss-ratio floors: individual and small group / large group / Medicare Advantage",
             f"{B['floors']['small']}% / {B['floors']['large']}% / {B['floors']['ma']}%")
    lab_.row("private insurance 2024: premiums; benefits; administration and profit", f"${B['phi_total']:,.0f}bn; ${B['phi_benefits']:,.0f}bn; "
             f"${B['phi_admin']:.0f}bn ({B['phi_nonmed'][2024]:.1f}%)")
    K = R["risk"]
    lab_.row("risk adjustment (Works): A pays B; with 10% more coding at A", f"${-K['ra']['Plan A']['transfer'] / 1e6:.0f}m; ${-K['ra_code']['Plan A']['transfer'] / 1e6:.0f}m")
    lab_.row("MedPAC: MA coding intensity; favourable selection; MA over traditional Medicare",
             f"{K['coding']}%; {K['fav']}% (${K['fav_bn']}bn); {K['over']}% (${K['over_bn']}bn)")
    E = R["employer"]
    lab_.row("employer premium 2025, single / family; worker pays; self-funded share",
             f"${E['single']:,} / ${E['family']:,}; ${E['wsingle']:,} / ${E['wfamily']:,}; {E['self']}%")
    P = R["public"]
    lab_.row("Medicare Advantage: share of eligible 2018 / 2025; members; paid", f"{P['share18']}% / {P['share']}%; {P['enr']}m; ${P['pay']}bn")
    T = R["traffic"]
    lab_.row("2024 coverage: employer / Medicare / Medicaid and CHIP / direct / uninsured (m)",
             " / ".join(f"{T[k][2024]:.1f}" for k in ("employer", "medicare", "medicaid", "direct", "uninsured")))
    lab_.row("Marketplace 2026: sign-ups; premium; credit; after credit", f"{T['sel']}m; ${T['prem']}; ${T['aptc']}; ${T['net']} a month")
    Pb = R["pbm"]
    lab_.row("benefit managers: top three's share of prescriptions; claims (m)", f"nearly {Pb['top3']}%; " +
             "; ".join(f"{k} {v:,.0f}" for k, v in Pb["claims"].items()))
    lab_.row("benefit managers' margins", "; ".join(f"{k} {100 * i / r:.1f}%" for k, (r, i) in Pb["margins"].items()))
    lab_.row("Part D rebates 2014 / 2024", f"${Pb['reb14']}bn / ${Pb['reb24']}bn")
    C = R["channel"]
    lab_.row("same $100 net, rebate 0% / 70%: list; patient; benefit manager; plan net",
             f"${C['ladder'][0.0]['list']:.0f} / ${C['ladder'][0.7]['list']:.0f}; ${C['ladder'][0.0]['patient']:.0f} / ${C['ladder'][0.7]['patient']:.0f}; "
             f"${C['ladder'][0.0]['pbm']:.0f} / ${C['ladder'][0.7]['pbm']:.0f}; ${C['ladder'][0.0]['plan_net']:.0f} / ${C['ladder'][0.7]['plan_net']:.0f}")
    lab_.row("FTC: specialty generics, paid / at NADAC / excess", f"${C['ftc_rev']}bn / ${C['ftc_nadac']}bn / ${C['ftc_excess']}bn")
    lab_.row("patients' share of retail drug spending 1970 / 2024", f"{C['oop_share'][1970]:.0f}% / {C['oop_share'][2024]:.0f}%")
    S = R["stack"]
    lab_.row("UnitedHealth: revenue between its own businesses; CVS: the same", f"${S['unh_elim']:.0f}bn; ${S['cvs_elim']:.0f}bn")
    Cl = R["called"]
    lab_.row("CMS actuary 2010 for 2019 vs actual: Exchanges; uninsured", f"{Cl['proj']['marketplace']}m vs {Cl['act']['marketplace']}m; "
             f"{Cl['proj']['unins']}m vs {Cl['act']['unins']}m")
    lab_.row("this series' call: uninsured 2026 >= 30m", f"2024 {Cl['unins'][2024]}m; probability {100 * Cl['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    cv = U["curves"]
    xs = [100 * r["share"] for r in cv.values() if r["avg_cost"]]
    ax1.plot([100 * r["share"] for r in cv.values()], [p / 1000 for p in cv], color=labs.CYCLE[0], lw=1.8, label="demand")
    ax1.plot(xs, [r["avg_cost"] / 1000 for r in cv.values() if r["avg_cost"]], color=labs.CYCLE[1], lw=1.8, label="average cost of buyers")
    ax1.set_title("The Works' market ($ thousand against % who buy)")
    ax1.legend(fontsize=8)
    rbs = sorted(C["ladder"])
    for i, k in enumerate(("patient", "pbm", "plan_net")):
        ax2.plot([100 * r for r in rbs], [C["ladder"][r][k] for r in rbs], color=labs.CYCLE[i + 2], lw=1.8, marker="o", label=k)
    ax2.set_title("Same net price, rising rebate: $ a pack")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("A health plan that must charge everyone the same attracts those who expect to need it, so premiums follow the "
                 "sick unless subsidies or penalties hold the healthy in. And a drug's list price is a starting point for rebates "
                 "that flow back up the channel: the higher the list, the more each link takes, and the more a patient who pays "
                 "a share of list pays.")
    _ = (healthplan, rx, market)
    return lab_

"""Lab 50: the Works' hospital and its budget; who pays for American hospital care, 1970-2024; paying by the day, the case,
the service and the head; HCA's charges against its costs and payments; MedPAC's margins by payer; health spending, hospital
jobs and two indexes of hospital prices; HCA's costs per bed and per case; doctors, surgery centres and dialysis; other
countries; the listed operators; and CMS's 2016 projection scored, with this series' call."""

from explainer.industry.works import hospital
from videos.coursekit import labs
from videos.industry.industry50.compute import results, works

TITLE = "Hospitals and doctors: paid by someone else"
GOAL = ("Balance a hospital's budget against rising wages and public prices that rise more slowly; see who pays for American "
        "hospital care and at what price; read a hospital company's charges, costs and payer mix; compare how paying by the day, "
        "the case, the service or the head changes what a hospital does; and score a ten-year forecast of health spending.")
TASKS = [
    "With works().budget(r, wages=w), find the best yearly rise in private prices r when wages grow 3%, 5% and 7% a year. Above "
    "what wage growth can no yearly rise keep the margin positive after five years? Try tolerance=0.04 (insurers who steer "
    "patients sooner).",
    "With works().year(mix=m), move five points of patients from private insurers to Medicaid, then from Medicaid to Medicare. "
    "Which move costs the hospital more, and why? Compare with closing the maternity line (close_line=True).",
    "With works().incentive(system, alos), find for each way of paying the length of stay between 2.5 and 8 days that the "
    "hospital would prefer. Which system leaves the choice to medicine? What would a hospital paid by the head do to admissions?",
]


def _usd(v):
    return ("-" if v < 0 else "") + f"${abs(v):,.0f}"


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("Baylor's plan, 1929: price; days of care; teachers who joined", f"{H['cents']} cents a month; {H['days']} days; {H['enrolled']}%")
    lab_.row("US health spending 2024: total; a person; share of GDP", f"${H['nhe'] / 1000:.2f}tn; ${H['pc']:,}; {H['share']:.1f}%")
    lab_.row("hospital bills paid by patients: 1970 / 2024", f"{H['oop70']:.1f}% / {H['oop_share']:.1f}%")
    U = R["run"]
    b, ln = U["base"], U["line"]
    lab_.row("the Works' hospital: admissions; cost a case; margin", f"{b['cases']:,.0f}; ${b['cost_case']:,.0f}; {100 * b['margin']:.1f}%")
    lab_.row("profit or loss by payer ($m)", "; ".join(f"{k} {v['margin'] / 1e6:+.1f}" for k, v in b["by_payer"].items()))
    lab_.row("maternity: revenue; costs it alone causes; margin without it",
             f"${ln['revenue'] / 1e6:.1f}m; ${ln['cost'] / 1e6:.1f}m; {100 * U['closed']['margin']:.1f}%")
    lab_.row("margin after five years: nothing / +3% / best / +10% / close maternity",
             " / ".join(f"{100 * U['paths'][k][-1]['margin'] + 0.0:.1f}%".replace("-0.0%", "0.0%") for k in ("nothing", "3%", "best", "10%", "close")))
    lab_.row("best yearly private price rise", f"{100 * U['best']:.1f}%")
    assert U["paths"]["best"][-1]["margin"] >= U["paths"]["10%"][-1]["margin"]
    T = R["triangle"]
    lab_.row("hospital care 2024 by payer: private / Medicare / Medicaid / patients ($bn)",
             " / ".join(f"{T['y2024'][k]:.0f}" for k in ("hosp_private", "hosp_medicare", "hosp_medicaid", "hosp_oop")))
    P = R["paid"]["curves"]
    lab_.row("profit a case at 3 / 6 days: by the day; by the case", f"{_usd(P['per day'][3.0])} / {_usd(P['per day'][6.0])}; "
             f"{_usd(P['per case'][3.0])} / {_usd(P['per case'][6.0])}")
    Pr = R["prices"]
    lab_.row("HCA 2025: charges (costs over the cost-to-charges ratio); revenue; collected",
             f"about ${Pr['charges']:.0f}bn; ${Pr['rev']}bn; {Pr['collected']:.1f}%")
    lab_.row("uncompensated care at charges / at cost", f"${Pr['uncomp']:.1f}bn / ${Pr['uncomp_cost']:.1f}bn")
    M = R["mix"]
    lab_.row("MedPAC fiscal 2024: all-payer margin; traditional Medicare; efficient hospitals", f"{M['allpayer']}%; {M['ffs']}%; {M['efficient']}%")
    lab_.row("DaVita: commercial share of patients / revenue; ratio", f"{M['dv_pat']}% / {M['dv_rev']}%; {M['dv_ratio']:.2f}x")
    Tr = R["traffic"]
    lab_.row("hospital prices (CPI) since 1978 / all prices; jobs: hospitals / ambulatory",
             f"{Tr['hosp_price_ratio']:.1f}x / {Tr['all_price_ratio']:.1f}x; {Tr['jobs'][max(Tr['jobs'])]:.2f}m / {Tr['amb'][max(Tr['amb'])]:.2f}m")
    two = Tr["two"]
    lab_.row("hospital prices since December 1992: consumer index / producer index (every payer)",
             f"{two['cpi'][max(two['cpi'])] / 100:.2f}x / {two['ppi'][max(two['ppi'])] / 100:.2f}x")
    C = R["costs"]
    per = C["staff"] / (C["beds"] * C["occupancy"] / 100)
    lab_.row("HCA: employees per filled bed; revenue and cost per equivalent admission",
             f"{per:.1f}; ${1000 * C['rev'] / C['eqadm']:,.0f} and ${1000 * (C['rev'] - C['pretax']) / C['eqadm']:,.0f}")
    O = R["outside"]
    lab_.row("2024: doctors and clinics; drugs; Tenet's surgery centres 2025", f"${O['phys']:.0f}bn; ${O['drugs']:.0f}bn; ${O['tn_amb']}bn")
    W = R["world"]["countries"]
    lab_.row("a person / life expectancy: US; Germany; Japan",
             "; ".join(f"${W[c]['pc']:,.0f} / {W[c]['life']:.1f}" for c in ("USA", "DEU", "JPN")))
    L = R["landscape"]
    lab_.row("pay bill over revenue, 2025 (lowest / highest)", f"{min(L['pay'].values()):.0f}% / {max(L['pay'].values()):.0f}%")
    Cl = R["called"]
    lab_.row("CMS 2016: growth a year / 2025 share; actual 2014-24 growth / 2024 share",
             f"{Cl['growth']}% / {Cl['share25']}%; {Cl['g_actual']:.2f}% / {Cl['share24']:.1f}%")
    lab_.row("this series' call: hospital care 2026 >= $1.9tn", f"2024 ${Cl['hosp'][2024]:,.0f}bn; probability {100 * Cl['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    for i, k in enumerate(("nothing", "3%", "best", "10%", "close")):
        p = U["paths"][k]
        ax1.plot([x["year"] for x in p], [100 * x["margin"] for x in p], color=labs.CYCLE[i], lw=1.8, label=k)
    ax1.axhline(0, color="grey", lw=0.8)
    ax1.set_title("The Works' hospital: operating margin (%)")
    ax1.legend(fontsize=8)
    for i, (k, nm) in enumerate((("cpi", "consumer index"), ("ppi", "producer index"))):
        ks = sorted(two[k])
        ax2.plot(ks, [two[k][x] for x in ks], color=labs.CYCLE[i + 3], lw=1.2, label=nm)
    ax2.set_title("Hospital prices, December 1992 = 100")
    ax2.legend(fontsize=8)
    lab_.fig = fig
    lab_.note = ("A hospital's costs are mostly people and buildings, and rise with wages; its prices are set by whoever pays. "
                 "Public payers set theirs below the average cost, private insurers negotiate theirs above it, and the hospital "
                 "lives on the mix. That is why a stay has as many prices as there are payers.")
    _ = (hospital, works)
    return lab_

"""Lab 61: one steel industry under five rule books (the Works' regimes), with the cost of capital, layoffs, entry,
subsidies and exit varied; crude steel by country since 1992; how six economies finance and organize industry; incomes
converging; and a deal's date and a demand forecast against what happened."""

from dataclasses import replace

from explainer.industry.works import regimes as G
from videos.coursekit import labs
from videos.industry.industry61.compute import COUNTRIES, results, rulebooks

TITLE = "One industry, five countries: the same furnace under different rules"
GOAL = ("Run one steel industry under five rule books and see what cheap capital, layoff rules, entry, subsidies and "
        "exit do to capacity, prices, jobs and a company's profit; read the five countries' steel output and the ways they "
        "finance and organize industry; and score a deal's date and a demand forecast.")
TASKS = [
    "With G.run(replace(rulebooks()[3], state_push=x)) for x from 0 to 0.12, find the push from local governments at which "
    "China's rules first leave idle capacity after the boom (utilization below 95%). What does the company's profit do?",
    "With G.run(replace(rulebooks()[0], fire=f)) for f from 0 to 0.9, plot the share of jobs cut in the slump and the "
    "company's profit. Who pays for job security under each setting?",
    "Lift the licences: compare G.run(rulebooks()[4]) with G.run(replace(rulebooks()[4], entry='free', exit=True)). "
    "How much more capacity, how much lower a price, and how much less profit for the incumbent? Who gains and who "
    "loses?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("crude steel 2025: China / India / America / Japan / Korea / Germany (mt)",
             f"{H['china25']:.0f} / {H['india25']:.0f} / {H['us25']:.0f} / {H['japan25']:.0f} / {H['korea25']:.0f} / {H['germany25']:.0f}")
    lab_.row("China: 1992 / peak (year) / 2025; share of the world, 2025",
             f"{H['china92']:.0f} / {H['china_peak']:.0f} ({H['china_peak_year']}) / {H['china25']:.0f}; {H['share25']:.0f}%")
    for k, r in R["run"]["res"].items():
        lab_.row(f"Run it, {k}: capacity/demand, utilization, price, jobs cut, profit, share",
                 f"{r['overcapacity']:.2f}, {100 * r['util_after']:.0f}%, {r['price_after']:.2f}, {r['slump_job_cut']:.0f}%, "
                 f"{r['pv']:+.0f}, {100 * r['own_share_end']:.0f}%")
    F = R["finance"]
    for k in ("us", "germany", "japan", "korea", "china", "india"):
        lab_.row(f"{COUNTRIES[k]}: credit / manufacturing / exports (% of GDP); industry jobs 1991 → latest",
                 f"{F[k]['credit'][1]:.0f} / {F[k]['manuf'][1]:.1f} / {F[k]['exports'][1]:.0f}; {F[k]['jobs91']:.0f}% → "
                 f"{F[k]['jobs'][1]:.0f}%")
    C = R["converge"]
    lab_.row("GDP per person against America's, 1990 → 2025 (PPP)",
             "; ".join(f"{COUNTRIES[k]} {C[k]['r90']:.0f}% → {C[k]['r25']:.0f}%" for k in ("germany", "japan", "korea", "china", "india")))
    A = R["america"]
    lab_.row("American steel from electric furnaces", "; ".join(f"{y}: {v:.0f}%" for y, v in sorted(A["eaf"].items())))
    Cl = R["called"]
    lab_.row("Nippon Steel and U. S. Steel: expected close / closed", f"Q2-Q3 {Cl['expected']} / June {Cl['closed']}")
    lab_.row("worldsteel's India forecast / actual growth 2024, 2025", f"{Cl['sro']:.1f}% / {Cl['growth24']:.1f}%, {Cl['growth25']:.1f}%")
    lab_.row(f"this series' call: India above {Cl['threshold']} mt of crude steel in 2027", f"probability {100 * Cl['prob']:.0f}%")
    res = R["run"]["res"]
    assert res["China"]["overcapacity"] > res["America"]["overcapacity"]

    fig, (ax1, ax2) = labs.figure(2)
    for k, (name, r) in enumerate(res.items()):
        ax1.plot(range(len(r["capacity"])), r["capacity"], color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.8, label=name)
    ax1.plot(range(len(R["run"]["demand"])), R["run"]["demand"], color="black", lw=1.2, ls="--", label="demand at cost")
    ax1.set_title("The industry's capacity under five rule books")
    ax1.legend(fontsize=7)
    S = R["steel"]["series"]
    for k, key in enumerate(("china", "india", "japan", "us", "korea", "germany")):
        ys = sorted(S[key])
        ax2.plot(ys, [S[key][y] for y in ys], color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.6, label=COUNTRIES[key])
    ax2.set_yscale("log")
    ax2.set_title("Crude steel by country (million tonnes, log scale)")
    ax2.legend(fontsize=7)
    lab_.fig = fig
    lab_.note = ("The same furnace sits inside different rule books: cheap capital and no exit build capacity rather than "
                 "profit, subsidized entry builds more steel than buyers want, licences make it scarce, and the layoff rules "
                 "decide who carries the slump. Incomes converge; the rule books do not. Rule books: "
                 + ", ".join(b.name for b in rulebooks()) + ".")
    return lab_

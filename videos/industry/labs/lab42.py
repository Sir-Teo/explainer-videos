"""Lab 42: the Works' model lab priced against a cheaper rival; the decaying lead; the price of a token since 2023; Nvidia's
revenue and margins; memory; the clouds' capital spending and the revenue it needs; a GPU cluster under different lives
and rents; the clouds' backlogs and the labs' deals; Nvidia's forecasts and this series' call."""

from explainer.industry.works import lab
from videos.coursekit import labs
from videos.industry.industry42.compute import results

TITLE = "Artificial intelligence: who is earning it back"
GOAL = ("Price a model against its training bill and a cheaper rival; see how fast its lead must last; follow the price of a "
        "token; read Nvidia's, Micron's and the clouds' filings; work out the revenue a year of capital spending needs and what "
        "a GPU cluster earns under different lives; and state a dated call.")
TASKS = [
    "With lab.Model(train=t).best(), raise the training bill to $10bn and to $20bn. At what training cost does the model stop "
    "paying back within eighteen months, and what does that say about why labs keep raising money?",
    "With lab.Model(growth=g).best(), let the market grow 2% a month instead of 5%, and then 8%. How much of the model's profit "
    "comes from growth in demand rather than from its lead?",
    "With lab.Cluster(rent=x, life=n).year(), find the hourly rent at which a cluster written off over three years breaks "
    "even. If newer chips push the rent for old ones down by a third, which assumed life still shows a profit?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()

    H = R["hook"]
    lab_.row("2012: days of training; error against the runner-up", f"5-{H['days']} days on two GPUs; {H['err']}% vs {H['err2']}%")
    lab_.row("Nvidia data-centre revenue FY2021 / FY2023 / FY2026; one quarter to Oct 2026",
             f"${H['dc'][2021]:.1f}bn / ${H['dc'][2023]:.1f}bn / ${H['dc'][2026]:.1f}bn; ${H['q3dc']:.1f}bn")
    U = R["run"]
    bv = U["bv"]
    lab_.row("the Works' model: best price; 18-month profit; payback; gross margin",
             f"${U['best']}; ${bv['profit'] / 1e9:.2f}bn; month {bv['payback']}; {100 * bv['gross_margin']:.0f}%")
    lab_.row("cost plus 20%: price; profit", f"${U['cost']['price']:.2f}; ${U['cost']['profit'] / 1e9:.2f}bn")
    assert U["cost"]["profit"] < 0 < bv["profit"]
    lab_.row("lead halving every 3 / 6 / 12 months: best profit", " / ".join(f"${v[1]['profit'] / 1e9:.2f}bn" for v in U["lives"].values()))
    lab_.row("rival at $0.10 / $0.50 / $2.00: best price and profit", " / ".join(f"${v[0]} -> ${v[1]['profit'] / 1e9:.1f}bn" for v in U["rivals"].values()))
    P = R["prices"]
    lab_.row("OpenAI input price per million tokens: GPT-4 2023; GPT-4 Turbo; flagship Nov 2026", f"${P['gpt4_in']}; ${P['turbo_in']}; ${P['flag_in']}")
    lab_.row("GPT-4-level ability: 2023; GPT-4o mini 2024; cheapest Nov 2026", f"${P['gpt4_in']}; ${P['mini_in']}; ${P['luna_in']}")
    Ch = R["chips"]
    lab_.row("Nvidia gross margin FY2016 / FY2025 / FY2026", " / ".join(f"{100 * Ch['nv'][y]['gm']:.0f}%" for y in (2016, 2025, 2026)))
    lab_.row("Nvidia's two largest direct customers, FY2026", f"{Ch['custA']}% and {Ch['custB']}%")
    lab_.row("Micron: cloud memory FY2024 -> FY2026; total FY2025 -> FY2026", f"${Ch['cmbu24']}bn -> ${Ch['cmbu']}bn; ${Ch['mu25']:.1f}bn -> ${Ch['mu']:.1f}bn")
    Cx = R["capex"]
    lab_.row("capital spending, last twelve months", "; ".join(f"{k} ${v:.0f}bn" for k, v in Cx["ttm"].items()) + f"; total ${Cx['total']:.0f}bn")
    lab_.row("revenue needed a year to repay it, life 3 / 5 / 7 years", " / ".join(f"${v:.0f}bn" for v in Cx["need"].values()))
    Cl = R["cluster"]
    lab_.row("a 100,000-GPU cluster: revenue; depreciation; profit; break-even rent",
             f"${Cl['base']['revenue'] / 1e9:.2f}bn; ${Cl['base']['depreciation'] / 1e9:.2f}bn; ${Cl['base']['profit'] / 1e9:.2f}bn; ${Cl['base']['breakeven_rent']:.2f}/h")
    lab_.row("its profit with chips written off over 3 / 5 / 6 years", " / ".join(f"${v['profit'] / 1e9:.2f}bn" for v in Cl["lives"].values()))
    D = R["deals"]
    lab_.row("contracted revenue not yet earned", "; ".join(f"{k} ${v:.0f}bn" for k, v in D["backlog"].items()) + f"; total ${D['backlog_total']:.0f}bn")
    lab_.row("Microsoft and OpenAI: stake; commitments; revenue in a quarter", f"{D['oa_stake']}%; ${D['oa_commit']}bn; ${D['oa_rev']}bn")
    C = R["called"]
    lab_.row("Nvidia's outlooks against results", "; ".join(f"{q} ${g:.0f}bn -> ${a:.1f}bn" for q, g, a in C["guide"]))
    lab_.row(f"this series' call: Nvidia FY2028 revenue at least ${C['target']:.0f}bn", f"FY2027 near ${C['fy27']:.0f}bn; probability {100 * C['prob']:.0f}%")

    fig, (ax1, ax2) = labs.figure(2)
    sw = U["sweep"]
    ps = sorted(sw)
    ax1.plot(ps, [sw[p]["profit"] / 1e9 for p in ps], color=labs.CYCLE[0], lw=1.8)
    ax1.axhline(0, color="grey", lw=0.8, ls="--")
    ax1.set_xscale("log")
    ax1.set_title("The model's 18-month profit by price, $bn")
    hist = Cx["sum_by_year"]
    ax2.bar(list(hist), list(hist.values()), color=labs.CYCLE[1])
    ax2.set_title("Five companies' capital spending, $bn")
    lab_.fig = fig
    lab_.note = ("The chip makers are earning it back now; the clouds earn on renting the machines with trillions promised; the "
                 "labs sell tokens whose price their rivals pull down; depreciation is the bill; and the customers at the top of "
                 "the stack decide whether it is all repaid.")
    _ = lab
    return lab_

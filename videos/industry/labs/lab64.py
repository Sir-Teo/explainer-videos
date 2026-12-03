"""Lab 64: the report, run on death care: deaths from the Census Bureau's estimates and projections, the industry's
revenue per death at constant funeral prices, firms by size, the largest operator's margins and returns, a model funeral
home with its break-even and the arithmetic of cremation, the Board's ten rows with its one gap, and the Bureau's 2017
projection scored against what happened."""

from dataclasses import replace

from explainer.industry.works import report as W
from videos.coursekit import labs
from videos.industry.industry64.compute import home_model, results

TITLE = "The report: death care from a blank page"
GOAL = ("Run the series' whole method on an industry it never covered: count the customers from the Census Bureau's "
        "deaths, divide the industry's revenue by them at constant funeral prices, read the market's structure from the "
        "business counts, build a model funeral home beside the largest operator's filing, fill the Board, and score a "
        "published forecast.")
TASKS = [
    "Make cremation cheaper still: with W.home(replace(home_model(), price_cremation=p)) for p from 2.5 to 5.0 ($k), find "
    "the margin and the break-even number of funerals. At what cremation price does the model home lose money at its "
    "current volume?",
    "Run the race to 2040: take the 2023 projection's growth in deaths (results()['deaths']['growth']) and, for cremation "
    "rising 0 to 2 points a year, compute the model's revenue growth at today's prices with W.volume_needed. Above what "
    "pace of cremation does revenue shrink although deaths rise?",
    "Fill a blank report for another industry: W.blank('your industry'); set three checklist items and two Board rows "
    "with figures you can source, and print W.coverage and W.gaps. Which Board row would be hardest to fill, and why?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()
    Dd = R["deaths"]
    lab_.row("deaths, year to June: 2011, 2019, 2021, 2022, 2024",
             ", ".join(f"{Dd['est'][y] / 1e6:.2f}m" for y in (2011, 2019, 2021, 2022, 2024)))
    lab_.row("the 2023 projection: 2030, 2040; growth from 2024", f"{Dd['y2030'] / 1e6:.2f}m, {Dd['y2040'] / 1e6:.2f}m; "
             f"{Dd['growth']:.2f}% a year")
    rv = R["revenue"]
    lab_.row("revenue, 2022: funeral homes, cemeteries, total", f"${rv['funeral'][2022]:.2f}bn, ${rv['cemetery'][2022]:.2f}bn, "
             f"${rv['total22']:.1f}bn")
    lab_.row("funeral homes' revenue per death at 2022 funeral prices: 2012, 2019, 2022; change 2012-19",
             f"${rv['per_death'][2012]:,.0f}, ${rv['per_death'][2019]:,.0f}, ${rv['per_death'][2022]:,.0f}; "
             f"{rv['per_death_change']:.1f}%")
    p = R["prices"]
    lab_.row(f"CPI since {p['base']}: funeral expenses, all items (a year)", f"{p['fun_growth']:.2f}%, {p['all_growth']:.2f}%")
    st = R["structure"]
    lab_.row("funeral homes 2022: firms, homes; firms under 5 staff; 9 firms of 500+: homes, receipts",
             f"{st['funeral']['firms']:,}, {st['funeral']['estab']:,}; {st['small_firms']:.0f}%; {st['big_estab']:.1f}%, "
             f"{st['big_share']:.1f}%")
    lab_.row("SCI: share of deaths; funerals per home; ten-year median return on capital",
             f"{st['sci_share']:.1f}%; {st['sci_calls']:.0f}; {R['sci']['roic_median']:.1f}%")
    hm = R["home"]
    y = hm["year"]
    lab_.row("model home: revenue, per funeral, margin, fixed share of costs, break-even",
             f"${y['revenue'] / 1000:.2f}m, ${1000 * y['per_call']:,.0f}, {100 * y['margin']:.0f}%, "
             f"{100 * y['fixed_share']:.0f}%, {y['break_even']:.0f} funerals")
    lab_.row("one point of cremation share: dollars per funeral; extra funerals to stay level",
             f"{hm['mix']:.0f}; {hm['volume']:.2f}%")
    for row, fig_, note in R["board"]["rows"]:
        lab_.row(f"Board: {row}", f"{fig_} ({note})")
    C = R["called"]
    lab_.row("the 2017 projection's miss: 2019, 2021, 2024", f"{C['miss'][2019]:.1f}%, {C['miss'][2021]:.1f}%, "
             f"{C['miss'][2024]:.1f}%")

    # the model home's profit as volume and the cremation share change
    h = home_model()
    assert abs(W.home(replace(h, calls=y["break_even"]))["profit"]) < 1e-6
    assert W.coverage(R["board"]["report"]) == 1.0 and R["board"]["gaps"]["board"] == ["value added and share of the economy"]

    fig, (ax1, ax2) = labs.figure(2)
    est, p23, p17 = Dd["est"], Dd["p2023"], Dd["p2017"]
    ax1.plot(sorted(est), [est[k] / 1e6 for k in sorted(est)], color="black", lw=1.8, label="estimates")
    ks = [k for k in sorted(p23) if 2023 <= k <= 2060]
    ax1.plot(ks, [p23[k] / 1e6 for k in ks], color=labs.CYCLE[0], lw=1.6, label="projection, 2023")
    ks = [k for k in sorted(p17) if 2017 <= k <= 2060]
    ax1.plot(ks, [p17[k] / 1e6 for k in ks], color=labs.CYCLE[1], lw=1.4, ls="--", label="projection, 2017")
    ax1.set_title("America's deaths a year, millions")
    ax1.legend(fontsize=7)
    for k, share in enumerate((0.5, 0.644, 0.8)):
        calls = list(range(100, 341, 10))
        ax2.plot(calls, [W.home(replace(h, calls=c, cremation=share))["profit"] / 1000 for c in calls],
                 color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.8, label=f"cremation {100 * share:.0f}%")
    ax2.axhline(0, color="black", lw=1)
    ax2.set_title("The model funeral home's profit, $m, by funerals a year")
    ax2.legend(fontsize=7)
    lab_.fig = fig
    lab_.note = ("Deaths can be counted years ahead; what each death brings in cannot. Cremation and simpler funerals have "
                 "cut revenue per death at constant prices, and a home with mostly fixed costs lives on volume. The Board's "
                 "one gap is marked and bounded rather than guessed.")
    return lab_

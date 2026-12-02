"""Lab 62: a company's quarter forecast three ways (the filings alone, public data alone, both) and scored on quarters the
forecasters never saw; the ragged-edge nowcast; ranges and their calibration; the same forecasters on a second
retailer; a driver model of a retailer's year with scenarios; and the jobs, the law and the record of analysts' calls."""

from dataclasses import replace

from explainer.industry.works import analyst as A
from videos.coursekit import labs
from videos.industry.industry62.compute import company, monthly, results

TITLE = "The analyst: forecast a quarter, and score the forecaster"
GOAL = ("Forecast The Home Depot's quarterly sales from its filings and the Census Bureau's sales at building-material "
        "stores, score three forecasters on quarters they never saw, see why ranges built from the past are too narrow, "
        "run the same forecasters on Lowe's, and build a retailer's year from transactions and ticket.")
TASKS = [
    "Run the three forecasters on Lowe's: A.backtest(company('LOW', store), f) for each f in A.FORECASTERS.values(), with "
    "store = {m: v / 1000 for m, v in monthly('MRTSSM444USN').items()}. Compare the average misses with The Home Depot's. "
    "Which quarters are worst for the data alone, and what in Lowe's filings (sales of businesses, extra weeks) explains "
    "them?",
    "Drop the calendar: replace every Home Depot quarter's weeks with 13 (dataclasses.replace) and run A.backtest(qs, "
    "A.drift) again. Which quarters get worse, by how much, and what does the 10-K say happened in them?",
    "With A.scenarios(base, ...) on fiscal 2025's retailer (results()['model']['base']), hold transactions flat and other "
    "sales at +25%, and find the growth in the average ticket that reproduces the company's November guidance of about "
    "4.5% total growth. Is that a plausible rise in prices and mix?",
]


def run(seed=0):
    lab_ = labs.Lab()
    R = results()
    U = R["run"]
    for k, s in U["scores"].items():
        lab_.row(f"The Home Depot, {k}: average miss, bias, worst quarter ({s['n']} quarters since 2015)",
                 f"{s['mae']:.2f}%, {s['bias']:+.2f}%, {s['worst']['error']:+.1f}% ({s['worst']['end']})")
    for k, s in R["low"]["scores"].items():
        lab_.row(f"Lowe's, {k}: average miss", f"{s['mae']:.2f}%")
    lab_.row(f"nowcast of the quarter ended {U['now_end']} on the data of {U['vintage']} (months missing: "
             f"{', '.join(U['missing'])})", f"${U['nowcast']:.2f}bn against ${U['now_actual']:.2f}bn reported; naive "
                                            f"${U['naive_now']:.2f}bn")
    lo, hi = R["scoring"]["band"]
    lab_.row("80% range of past misses; how often such ranges held later",
             f"{lo:+.1f}% to {hi:+.1f}%; {100 * R['scoring']['coverage']:.0f}%")
    lab_.row("typical miss with the quarter's data / a quarter ahead (RMSE)",
             f"{U['scores']['drift']['rmse']:.1f}% / {U['sd2']:.1f}%")
    lab_.row("fourth quarter of fiscal 2026: forecast, guidance-implied, probability above it",
             f"${U['q4']:.2f}bn, ${U['implied']:.2f}bn, {100 * U['prob']:.0f}%")
    for k, s in R["model"]["scenarios"].items():
        lab_.row(f"fiscal 2026, {k} case: sales, growth, operating income",
                 f"${s['sales']:.1f}bn, {s['growth']:+.1f}%, ${s['operating_income']:.1f}bn")
    J = R["jobs"]
    lab_.row("financial and investment analysts / management analysts, May 2025 (employment, median wage)",
             f"{J['13-2051']['employment']:,.0f} (${J['13-2051']['median']:,.0f}) / {J['13-1111']['employment']:,.0f} "
             f"(${J['13-1111']['median']:,.0f})")
    lab_.row("this series' own calls so far; first due", f"{R['scoring']['n_ours']}; {R['scoring']['first_due']}")

    # the week count matters: drop it and the extra-week quarters miss
    qs = U["qs"]
    flat = [replace(q, weeks=13) for q in qs]
    lab_.row("average miss of the data and the filings with every quarter set to 13 weeks",
             f"{A.score(A.backtest(flat, A.drift))['mae']:.2f}% (with the calendar: {U['scores']['drift']['mae']:.2f}%)")
    assert U["scores"]["drift"]["mae"] < U["scores"]["naive"]["mae"]
    assert monthly("MRTSSM444USN")

    fig, (ax1, ax2) = labs.figure(2)
    T = U["tests"]
    for k, (name, col) in enumerate((("naive", "the filings alone"), ("ratio", "the data"), ("drift", "the data and the filings"))):
        ys = [r["error"] for r in T[name]]
        ax1.plot(range(len(ys)), ys, color=labs.CYCLE[k % len(labs.CYCLE)], lw=1.6, label=col)
    ax1.axhline(0, color="black", lw=0.8)
    ax1.set_title("Forecast less actual, % (one-quarter-ahead, since 2015)")
    ax1.legend(fontsize=7)
    d = T["drift"]
    ax2.plot(range(len(d)), [r["actual"] for r in d], color="black", lw=1.6, label="reported")
    ax2.plot(range(len(d)), [r["forecast"] for r in d], color=labs.CYCLE[1], lw=1.4, ls="--", label="forecast")
    ax2.set_title("The Home Depot's quarterly net sales, $bn")
    ax2.legend(fontsize=7)
    lab_.fig = fig
    lab_.note = ("Public data tell you a retailer's quarter within a few per cent; the filings tell you what the data "
                 "cannot see (an extra week, a company bought); together they beat either alone. Ranges built from a calm "
                 "past are too narrow, and the further ahead, the wider the miss. Forecasts are worth what their scored "
                 "record says.")
    return lab_

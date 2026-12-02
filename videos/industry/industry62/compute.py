"""Every number in Part 62 of *Industry, Built* ("The Analyst"), from the Register, the Filing Room and the Works.

    python -m videos.industry.industry62.compute        # prints the film's numbers

Items:
    run        Run it: The Home Depot's quarters forecast three ways and scored on quarters never seen; the ragged-edge
               nowcast of the third quarter of fiscal 2026; the fourth quarter's forecast and this series' call
    low        the same forecasters on Lowe's
    guidance   The Home Depot's own sales guidance against what happened, fiscal 2023-2026
    jobs       the occupations that analyse companies and industries (BLS, May 2025)
    model      the company model: customer transactions times the average ticket, and fiscal 2026 scenarios
    alt        alternative data: Indeed's job postings against the official job openings (JOLTS)
    scoring    the forecasters' errors, ranges and coverage; this series' own calls, counted
    called     Hindenburg on Nikola; the call
"""

from __future__ import annotations

import collections
import functools
import math
import re

from explainer.industry.calls import calls
from explainer.industry.data.fetch import read
from explainer.industry.data.tables import table
from explainer.industry.register import get, rows as register_rows
from explainer.industry.works import analyst as A

DRIVER = "MRTSSM444USN"
VINTAGE = "2026-11-16"                                  # the day before the third quarter was reported


def monthly(series: str) -> dict[str, float]:
    return {r["month"]: float(r["value"]) for r in read("fred_analyst") if r["series"] == series}


def company(tic: str, store: dict[str, float]) -> list[A.Quarter]:
    rows = [(r["quarter_start"], r["quarter_end"], int(r["weeks"]), float(r["revenue"]))
            for r in read("sec_analyst") if r["ticker"] == tic and r["revenue"]]
    return A.quarters(rows, store)


def fiscal(tic: str) -> dict[str, dict]:
    """Quarter rows by end date: sales, gross profit, operating income."""
    return {r["quarter_end"]: dict(sales=float(r["revenue"]), gp=float(r["gross_profit"] or "nan"),
                                   oi=float(r["operating_income"] or "nan"), weeks=int(r["weeks"]))
            for r in read("sec_analyst") if r["ticker"] == tic}


def ahead_errors(qs: list[A.Quarter], store: dict[str, float], start: str = "2015-01-01") -> list[float]:
    """Errors of the two-step forecast: the quarter's driver itself forecast from the months available two months
    before the quarter starts, then the drift forecaster."""
    def back(m, k):
        y, mm = int(m[:4]), int(m[5:]) - k
        while mm <= 0:
            mm += 12
            y -= 1
        return f"{y}-{mm:02d}"
    out = []
    for i, q in enumerate(qs):
        if q.end < start or i < 5 or q.driver is None:
            continue
        ms = A.months(q.start, q.end)
        d = A.driver_ahead(store, ms, back(ms[0], 2))
        f = A.drift(qs[:i], A.Quarter(q.start, q.end, q.weeks, q.sales, d))
        out.append(100 * (f / q.sales - 1))
    return out


@functools.lru_cache(maxsize=None)
def results() -> dict:
    R: dict = {}
    store = {m: v / 1000 for m, v in monthly(DRIVER).items()}            # billions of dollars a month
    hd = company("HD", store)

    # Run it: the back-test
    tests = {k: A.backtest(hd, f) for k, f in A.FORECASTERS.items()}
    scores = {k: A.score(v) for k, v in tests.items()}
    recent = {k: A.score(A.backtest(hd, f, "2022-01-01")) for k, f in A.FORECASTERS.items()}
    # the nowcast of the latest quarter, on the data as published the day before the company reported
    vint = {m: v / 1000 for m, v in monthly(DRIVER + "@" + VINTAGE).items()}
    hd_v = company("HD", vint)
    last = hd_v[-1]
    ms = A.months(last.start, last.end)
    missing = [m for m in ms if m not in vint]
    filled_v = dict(vint)
    for m in missing:
        filled_v[m] = A.fill_ragged(filled_v, m)
    now_q = A.Quarter(last.start, last.end, last.weeks, last.sales, sum(filled_v[m] for m in ms))
    nowcast = A.drift(hd_v[:-1], now_q)
    naive_now = A.naive(hd_v[:-1], last)
    # today's data: the same quarter's months as now published, and October still missing
    filled = dict(store)
    for m in [m for m in ms if m not in store]:
        filled[m] = A.fill_ragged(filled, m)
    now_today = A.Quarter(last.start, last.end, last.weeks, last.sales, sum(filled[m] for m in ms))
    # the fourth quarter of fiscal 2026, none of whose months is out yet
    q4_months = ["2026-11", "2026-12", "2027-01"]
    avail = max(filled)
    q4 = A.Quarter("2026-11-02", "2027-01-31", 13, float("nan"), A.driver_ahead(filled, q4_months, avail))
    hist = hd[:-1] + [now_today]
    q4_fc = A.drift(hist, q4)
    errs2 = ahead_errors(hd, store)
    sd2 = math.sqrt(sum(e * e for e in errs2) / len(errs2))
    F = fiscal("HD")
    ends = sorted(F)
    fy25 = [e for e in ends if "2025-02-03" <= e <= "2026-02-01"]
    fy26_q123 = [e for e in ends if "2026-02-02" <= e <= "2026-11-01"]
    sales25 = sum(F[e]["sales"] for e in fy25)
    q123 = sum(F[e]["sales"] for e in fy26_q123)
    implied = sales25 * (1 + get("hd62.g26_nov") / 100) - q123
    threshold = round(implied, 1)
    R["run"] = dict(qs=hd, tests=tests, scores=scores, recent=recent, nowcast=nowcast, naive_now=naive_now,
                    now_actual=last.sales, now_end=last.end, missing=missing, now_months=ms, vintage=VINTAGE,
                    now_known={m: vint[m] for m in ms if m in vint}, now_filled={m: filled_v[m] for m in missing},
                    now_today=A.drift(hd[:-1], now_today), today_missing=[m for m in ms if m not in store], q4=q4_fc, q4_driver=q4.driver,
                    q4_ly=F[fy25[-1]]["sales"], sd2=sd2, errs2=errs2, implied=implied, threshold=threshold,
                    prob=A.prob_above(q4_fc, threshold, sd2), sales25=sales25, q123=q123, avail=avail,
                    share=100 * sales25 / sum(v for m, v in store.items() if "2025-02" <= m <= "2026-01"))
    low = company("LOW", store)
    R["low"] = dict(scores={k: A.score(A.backtest(low, f)) for k, f in A.FORECASTERS.items()})

    # the company's guidance against what happened
    R["guidance"] = [dict(year=2023, said=get("hd62.g23"), did=get("hd62.a23")),
                     dict(year=2024, said=get("hd62.g24"), did=get("hd62.a24")),
                     dict(year=2025, said=get("hd62.g25"), did=get("hd62.a25")),
                     dict(year=2026, said=get("hd62.g26_nov"), did=None, lo=get("hd62.g26_lo"), hi=get("hd62.g26_hi"))]

    # the jobs
    jobs = {r["occ"]: r for r in read("bls_analysts") if int(float(r["year"])) == 2025}
    R["jobs"] = {k: dict(name=v["name"], employment=float(v["employment"]), median=float(v["median_wage"]),
                        p90=float(v["pct90_wage"]) if v["pct90_wage"] else None)
                 for k, v in jobs.items()}

    # the company model
    tx, tk = table("hd.transactions"), table("hd.ticket")
    store_sales = {y: tx[y] * tk[y] / 1000 for y in tx}
    gp25 = sum(F[e]["gp"] for e in fy25)
    oi25 = sum(F[e]["oi"] for e in fy25)
    base = A.Retailer(transactions=tx[2025], ticket=tk[2025], other=sales25 - store_sales[2025], gross_margin=gp25 / sales25,
                      opex_ratio=(gp25 - oi25) / sales25)
    cases = {"bear": dict(transactions=get("wk62.tx_lo") / 100, ticket=get("wk62.tk_lo") / 100,
                          other=get("wk62.other_lo") / 100),
             "base": dict(transactions=get("wk62.tx") / 100, ticket=get("wk62.tk") / 100, other=get("wk62.other") / 100),
             "bull": dict(transactions=get("wk62.tx_hi") / 100, ticket=get("wk62.tk_hi") / 100,
                          other=get("wk62.other_hi") / 100)}
    R["model"] = dict(tx=tx, ticket=tk, store_sales=store_sales, base=base, scenarios=A.scenarios(base, cases), cases=cases,
                      sales25=sales25, gm25=100 * gp25 / sales25, om25=100 * oi25 / sales25)

    # alternative data: Indeed's postings against JOLTS openings, both as February 2020 = 100
    ind, jol = monthly("IHLIDXUS"), monthly("JTSJOL")
    jol_idx = {m: 100 * v / jol["2020-02"] for m, v in jol.items() if m >= "2020-02"}
    ind_idx = {m: v for m, v in ind.items() if m >= "2020-02"}
    common = sorted(set(jol_idx) & set(ind_idx))
    xs = [ind_idx[m] for m in common]
    ys = [jol_idx[m] for m in common]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    corr = (sum((a - mx) * (b - my) for a, b in zip(xs, ys))
            / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys)))
    R["alt"] = dict(indeed=ind_idx, jolts=jol_idx, corr=corr, indeed_last=max(ind_idx), jolts_last=max(jol_idx),
                    peak_ind=max(ind_idx.values()), peak_jol=max(jol_idx.values()),
                    ind_now=ind_idx[max(ind_idx)], jol_now=jol_idx[max(jol_idx)])

    # scoring: ranges and coverage; this series' own calls
    drift_errs = [r["error"] for r in tests["drift"]]
    ours = calls(ours=True)
    probs = [int(m.group(1)) for c in ours for m in [re.search(r"Probability:? (\d+)%", c.claim + " " + c.rule)] if m]
    due = collections.Counter(c.due[:4] for c in ours if c.due)
    theirs = calls(ours=False)
    R["scoring"] = dict(band=A.band(drift_errs), coverage=A.coverage(tests["drift"]), n_ours=len(ours), probs=probs,
                        due=dict(sorted(due.items())), n_theirs=len(theirs),
                        scored_theirs=sum(1 for c in theirs if c.outcome), first_due=min(c.due for c in ours if c.due))

    # the Register: this part's rows and the series' total
    R["register"] = dict(part=len(register_rows(62)), total=len(register_rows()),
                         parts=len({p for r in register_rows() for p in (r.parts or ())}))

    # Called it?
    recent = [m for m in sorted(store)][-2:]
    ly_ = [f"{int(m[:4]) - 1}{m[4:]}" for m in recent]
    R["called"] = dict(threshold=threshold, forecast=q4_fc, prob=R["run"]["prob"], ly=R["run"]["q4_ly"], sd=sd2,
                       recent=recent, store_growth=100 * (sum(store[m] for m in recent) / sum(store[m] for m in ly_) - 1))
    return R


def main():
    R = results()
    U = R["run"]
    for k, s in U["scores"].items():
        print("backtest", k, {kk: round(v, 2) for kk, v in s.items() if kk != "worst"}, s["worst"]["end"],
              round(s["worst"]["error"], 1), "since 2022", round(U["recent"][k]["mae"], 2))
    print("nowcast", U["now_end"], round(U["nowcast"], 2), "naive", round(U["naive_now"], 2), "actual", U["now_actual"],
          "missing", U["missing"])
    print("q4", round(U["q4"], 2), "ly", U["q4_ly"], "implied", round(U["implied"], 2), "sd2", round(U["sd2"], 2),
          "prob", round(U["prob"], 3), "share of NAICS 444", round(U["share"], 1))
    print("low", {k: round(v["mae"], 2) for k, v in R["low"]["scores"].items()})
    print("guidance", R["guidance"])
    print("jobs", {v["name"]: (v["employment"], v["median"]) for v in R["jobs"].values()})
    M = R["model"]
    print("model", {y: round(v, 1) for y, v in M["store_sales"].items()}, round(M["gm25"], 1), round(M["om25"], 1), M["base"])
    for k, v in M["scenarios"].items():
        print(" ", k, {kk: round(vv, 2) for kk, vv in v.items()})
    a = R["alt"]
    print("alt corr", round(a["corr"], 3), a["indeed_last"], a["jolts_last"], round(a["ind_now"], 1), round(a["jol_now"], 1))
    print("scoring", {k: v for k, v in R["scoring"].items()})


if __name__ == "__main__":
    main()

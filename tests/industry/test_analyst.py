"""The Works' analyst: quarter forecasts from filings and public data, scored on quarters never seen; ranges; a
retailer's driver model."""

import math
import re

from explainer.industry.calls import calls
from explainer.industry.works import analyst as A


def synthetic(n=20, ratio=0.3, growth=0.02):
    """Quarters whose sales are a fixed share of a driver growing steadily, with a seasonal pattern."""
    season = [1.0, 1.2, 1.05, 0.9]
    out = []
    for i in range(n):
        d = 100 * (1 + growth) ** (i / 4) * season[i % 4]
        out.append(A.Quarter(f"{2010 + i // 4}-{1 + 3 * (i % 4):02d}-01", f"{2010 + i // 4}-{3 + 3 * (i % 4):02d}-28", 13,
                             ratio * d, d))
    return out


def test_months_picks_the_months_a_quarter_mostly_covers():
    assert A.months("2026-08-03", "2026-11-01") == ["2026-08", "2026-09", "2026-10"]
    assert A.months("2024-10-28", "2025-02-02") == ["2024-11", "2024-12", "2025-01"]


def test_quarters_leave_the_driver_blank_when_a_month_is_missing():
    m = {"2026-08": 1.0, "2026-09": 2.0}
    q = A.quarters([("2026-08-03", "2026-11-01", 13, 5.0)], m)[0]
    assert q.driver is None
    q = A.quarters([("2026-08-03", "2026-11-01", 13, 5.0)], {**m, "2026-10": 3.0})[0]
    assert q.driver == 6.0


def test_data_forecasters_are_exact_when_the_ratio_is_fixed():
    qs = synthetic()
    for f in (A.ratio, A.drift):
        res = A.backtest(qs, f, start="2000-01-01")
        assert res and all(abs(r["error"]) < 1e-9 for r in res)


def test_naive_is_exact_when_growth_is_steady_and_misses_when_it_is_not():
    qs = synthetic()
    assert all(abs(r["error"]) < 1e-9 for r in A.backtest(qs, A.naive, start="2000-01-01"))
    bent = qs[:12] + [A.Quarter(q.start, q.end, q.weeks, q.sales * 1.1, q.driver) for q in qs[12:]]
    assert max(abs(r["error"]) for r in A.backtest(bent, A.naive, start="2000-01-01")) > 5


def test_a_forecast_never_sees_its_own_quarter():
    qs = synthetic()
    changed = qs[:-1] + [A.Quarter(qs[-1].start, qs[-1].end, 13, qs[-1].sales * 2, qs[-1].driver)]
    a, b = A.backtest(qs, A.drift, "2000-01-01")[-1], A.backtest(changed, A.drift, "2000-01-01")[-1]
    assert math.isclose(a["forecast"], b["forecast"])
    assert b["actual"] == 2 * a["actual"]


def test_an_extra_week_is_counted():
    qs = synthetic()
    last = qs[-1]
    long_q = A.Quarter(last.start, last.end, 14, last.sales * 14 / 13, last.driver)
    f = A.drift(qs[:-1], long_q)
    assert math.isclose(f, long_q.sales)


def test_band_and_probability():
    e = list(range(-10, 11))
    lo, hi = A.band(e, 0.8)
    assert lo == -8 and hi == 8
    assert math.isclose(A.prob_above(100, 100, 5), 0.5)
    assert A.prob_above(100, 95, 5) > A.prob_above(100, 100, 5) > A.prob_above(100, 105, 5)


def test_fill_ragged_uses_last_years_month_to_month_change():
    m = {"2025-08": 10.0, "2025-09": 12.0, "2026-08": 11.0}
    assert math.isclose(A.fill_ragged(m, "2026-09"), 11.0 * 12 / 10)


def test_retailer_model_adds_up():
    r = A.Retailer(transactions=1600, ticket=90, other=20, gross_margin=0.33, opex_ratio=0.2)
    assert math.isclose(r.store_sales, 144.0)
    assert math.isclose(r.sales, 164.0)
    assert math.isclose(r.operating_income, 164.0 * 0.13)
    s = A.scenarios(r, {"flat": {}, "up": dict(ticket=0.1)})
    assert math.isclose(s["flat"]["growth"], 0.0, abs_tol=1e-12)
    assert math.isclose(s["up"]["sales"], 144 * 1.1 + 20)


def test_the_film_numbers():
    from videos.industry.industry62.compute import results
    R = results()
    S = R["run"]["scores"]
    assert S["drift"]["mae"] < S["ratio"]["mae"] and S["drift"]["mae"] < S["naive"]["mae"]
    assert abs(S["drift"]["bias"]) < 0.5 and S["ratio"]["bias"] < 0
    assert R["run"]["missing"] == ["2026-09", "2026-10"]
    ours = [c for c in calls(62) if c.ours][0]
    stated = int(re.search(r"Probability: (\d+)%", ours.claim).group(1))
    assert abs(stated - 100 * R["run"]["prob"]) < 5
    assert f"${R['run']['threshold']:.1f} billion" in ours.claim

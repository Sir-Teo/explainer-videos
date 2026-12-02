"""The Works' analyst: a company's quarter forecast from its filings and a public data series, scored on quarters the
forecaster never saw; a forecast's range from its own past errors; and a driver model of a retailer's year with
scenarios (Part 62, *The Analyst*).

    >>> qs = [Quarter("2023-01-30", "2023-04-30", 13, 10.0, 40.0), Quarter("2023-05-01", "2023-07-30", 13, 12.0, 50.0)]
    >>> round(qs[1].ratio, 3)
    0.24

A quarter carries the company's sales and the *driver*: the public series summed over the calendar months the quarter
mostly covers (for a home-improvement retailer, the Census Bureau's monthly sales at building-material dealers).  Three
forecasters, each told only what was public before the quarter was reported:

* ``naive``  -- the filings alone: sales a year earlier, grown at the latest quarter's year-on-year rate;
* ``ratio``  -- the data: a year earlier's ratio of sales to the driver, per week, times this quarter's driver;
* ``drift``  -- the data and the filings: the ratio times the latest year-on-year change in it (which picks up an
  acquisition one quarter after it closes), with the weeks counted from the filings' calendar.

``backtest`` runs a forecaster over every quarter from a start, ``score`` summarizes the errors, ``band`` turns past
errors into a range, ``prob_above`` turns a forecast and its errors into a probability, and ``fill_ragged`` fills a
driver's missing last month (the ragged edge) from the same month's ratio a year earlier.  ``Retailer`` is a year's
driver model (transactions, ticket, other sales, margins) with ``scenarios``.
"""

from __future__ import annotations

import datetime as dt
import math
from dataclasses import dataclass, replace
from statistics import NormalDist


@dataclass(frozen=True)
class Quarter:
    start: str
    end: str
    weeks: int
    sales: float
    driver: float | None = None

    @property
    def ratio(self) -> float:
        """Sales per unit of the driver, scaled to a thirteen-week quarter."""
        return self.sales / self.driver * 13 / self.weeks


def months(start: str, end: str, n: int = 3) -> list[str]:
    """The ``n`` calendar months ('YYYY-MM') a period overlaps most, in order."""
    a, b = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    days: dict[str, int] = {}
    d = a
    while d <= b:
        k = f"{d.year}-{d.month:02d}"
        days[k] = days.get(k, 0) + 1
        d += dt.timedelta(days=1)
    return sorted(sorted(days, key=lambda k: (-days[k], k))[:n])


def quarters(rows: list[tuple], monthly: dict[str, float]) -> list[Quarter]:
    """Quarters from (start, end, weeks, sales) rows, each with the driver summed over its three main months (None if
    any month is missing)."""
    out = []
    for start, end, weeks, sales in rows:
        ms = months(start, end)
        drv = sum(monthly[m] for m in ms) if all(m in monthly for m in ms) else None
        out.append(Quarter(start, end, int(weeks), float(sales), drv))
    return out


def naive(hist: list[Quarter], q: Quarter) -> float:
    """Sales a year earlier, per week, grown at the latest quarter's year-on-year rate, times this quarter's weeks."""
    last, last_ly, ly = hist[-1], hist[-5], hist[-4]
    g = (last.sales / last.weeks) / (last_ly.sales / last_ly.weeks)
    return ly.sales / ly.weeks * g * q.weeks


def ratio(hist: list[Quarter], q: Quarter) -> float:
    """A year earlier's ratio of sales to the driver, times this quarter's driver and weeks."""
    return hist[-4].ratio * q.driver * q.weeks / 13


def drift(hist: list[Quarter], q: Quarter) -> float:
    """The year-earlier ratio times the latest quarter's year-on-year change in the ratio."""
    return hist[-4].ratio * (hist[-1].ratio / hist[-5].ratio) * q.driver * q.weeks / 13


FORECASTERS = {"naive": naive, "ratio": ratio, "drift": drift}


def backtest(qs: list[Quarter], how=drift, start: str = "2015-01-01") -> list[dict]:
    """One-quarter-ahead forecasts for every quarter ending on or after ``start``, each using only earlier quarters
    (and, for the data forecasters, the quarter's own driver, published before the company reports)."""
    out = []
    for i, q in enumerate(qs):
        if q.end < start or i < 5 or q.driver is None or any(x.driver is None for x in qs[i - 5:i]):
            continue
        f = how(qs[:i], q)
        out.append(dict(end=q.end, actual=q.sales, forecast=f, error=100 * (f / q.sales - 1)))
    return out


def score(results: list[dict]) -> dict:
    """Mean absolute and root-mean-square percentage error, the mean error (bias), the count and the worst quarter."""
    e = [r["error"] for r in results]
    worst = max(results, key=lambda r: abs(r["error"]))
    return dict(mae=sum(abs(x) for x in e) / len(e), rmse=math.sqrt(sum(x * x for x in e) / len(e)),
                bias=sum(e) / len(e), n=len(e), worst=worst)


def band(errors: list[float], level: float = 0.8) -> tuple[float, float]:
    """The empirical range of percentage errors holding ``level`` of the past ones (lower and upper quantiles)."""
    s = sorted(errors)
    lo_q, hi_q = (1 - level) / 2, 1 - (1 - level) / 2

    def q(p):
        x = p * (len(s) - 1)
        i = int(math.floor(x))
        return s[i] + (s[min(i + 1, len(s) - 1)] - s[i]) * (x - i)
    return q(lo_q), q(hi_q)


def coverage(results: list[dict], level: float = 0.8, window: int = 20) -> float:
    """Share of quarters whose actual fell inside the range built from the ``window`` errors before it."""
    hit = n = 0
    for i in range(window, len(results)):
        lo, hi = band([r["error"] for r in results[i - window:i]], level)
        f, a = results[i]["forecast"], results[i]["actual"]
        # an error e = f / a - 1 within [lo, hi] means a within [f / (1 + hi), f / (1 + lo)]
        hit += f / (1 + hi / 100) <= a <= f / (1 + lo / 100)
        n += 1
    return hit / n if n else float("nan")


def prob_above(forecast: float, threshold: float, sd_pct: float) -> float:
    """Probability that the outcome beats ``threshold`` when it is the forecast with a normal error of ``sd_pct``
    per cent of the forecast."""
    return 1 - NormalDist(forecast, forecast * sd_pct / 100).cdf(threshold)


def fill_ragged(monthly: dict[str, float], month: str) -> float:
    """A missing month estimated as the latest available month times the same two months' ratio a year earlier."""
    y, m = int(month[:4]), int(month[5:])
    prev = f"{y}-{m - 1:02d}" if m > 1 else f"{y - 1}-12"
    ly, ly_prev = f"{y - 1}-{m:02d}", (f"{y - 1}-{m - 1:02d}" if m > 1 else f"{y - 2}-12")
    return monthly[prev] * monthly[ly] / monthly[ly_prev]


def driver_ahead(monthly: dict[str, float], months_: list[str], last: str, lookback: int = 3) -> float:
    """A future quarter's driver: the same months a year earlier, grown at the year-on-year rate of the ``lookback``
    latest months available up to ``last``."""
    def back(m, k):
        y, mm = int(m[:4]), int(m[5:]) - k
        while mm <= 0:
            mm += 12
            y -= 1
        return f"{y}-{mm:02d}"
    recent = [back(last, k) for k in range(lookback)]
    g = sum(monthly[m] for m in recent) / sum(monthly[back(m, 12)] for m in recent)
    return sum(monthly[back(m, 12)] for m in months_) * g


@dataclass(frozen=True)
class Retailer:
    """A home-improvement retailer's year: store sales are customer transactions times the average ticket; other
    sales (a distribution arm, acquisitions) are added; costs are a gross margin and an operating-expense ratio."""
    transactions: float      # millions
    ticket: float            # dollars
    other: float             # billions of dollars of sales outside the stores' transactions
    gross_margin: float
    opex_ratio: float

    @property
    def store_sales(self) -> float:
        return self.transactions * self.ticket / 1000

    @property
    def sales(self) -> float:
        return self.store_sales + self.other

    @property
    def operating_income(self) -> float:
        return self.sales * (self.gross_margin - self.opex_ratio)


def grow(r: Retailer, transactions: float = 0.0, ticket: float = 0.0, other: float = 0.0, margin: float = 0.0) -> Retailer:
    """Next year's retailer, with growth rates for transactions, ticket and other sales, and a change in the operating
    margin (points, taken from the expense ratio)."""
    return replace(r, transactions=r.transactions * (1 + transactions), ticket=r.ticket * (1 + ticket),
                   other=r.other * (1 + other), opex_ratio=r.opex_ratio - margin)


def scenarios(r: Retailer, cases: dict[str, dict]) -> dict[str, dict]:
    """Each named case's sales, growth over the base year, operating income and margin."""
    out = {}
    for name, kw in cases.items():
        n = grow(r, **kw)
        out[name] = dict(sales=n.sales, growth=100 * (n.sales / r.sales - 1), operating_income=n.operating_income,
                         margin=100 * n.operating_income / n.sales, store_sales=n.store_sales, other=n.other)
    return out

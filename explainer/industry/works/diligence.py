"""The Works' diligence: a target company built from planted facts, the seller's presentation generated from it, the
checks that find what the presentation leaves out, the model with its debt, and the memo's numbers (Part 63, *Due
Diligence*).

The target sells practice-management software to dental offices by subscription.  The truth (:class:`Truth`) is a
book of yearly cohorts of offices, each with a first-year retention and a common retention after that, a price rise for
offices that stay, and one large customer, a dental service organization (DSO), whose contract ends in 2026.  Costs are
a gross margin, a cost of winning each office, development (part of it capitalized), overheads, and 'one-off' costs that
come every year.  Receivables grow faster than revenue.

    >>> t = Truth()
    >>> b = book(t)
    >>> round(b["revenue"][-1], 1) > round(b["revenue"][0], 1)
    True

``deck`` builds the seller's presentation from the truth with flattering but defensible definitions; the checks
(``concentration``, ``cohorts``, ``qoe``, ``cash``, ``unit``) rebuild the numbers from the ledger; ``project`` runs the
next five years in a base case and a downside; ``lbo`` puts debt on the deal and finds the equity's return, the
covenant's headroom and the highest price that earns a hurdle rate.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace


@dataclass(frozen=True)
class Truth:
    years: tuple = (2021, 2022, 2023, 2024, 2025)
    legacy: float = 6000                                   # offices that were customers before 2021
    new_offices: tuple = (1200, 1300, 1400, 1500, 1600)   # offices won in each year
    arpa: float = 6.0                                      # $k a year from an office in its first year
    price_up: float = 0.04                                 # yearly price rise for offices that stay
    first_retain: tuple = (0.92, 0.90, 0.86, 0.82, 0.78)   # share of each cohort still a customer after a year
    later_retain: float = 0.95                             # yearly retention after the first year
    dso: tuple = (4.0, 7.0, 10.0, 14.0, 20.0)              # $m a year from one dental service organization
    dso_contract_end: int = 2026
    dso_margin: float = 0.70                               # EBITDA on the DSO's revenue: no sales cost, little support
    gross_margin: float = 0.70
    cac: float = 9.0                                       # $k of sales and marketing per office won
    rd_ratio: float = 0.18                                 # development spending, share of revenue
    rd_capitalized: float = 0.6                            # share of development capitalized, out of EBITDA
    ga_ratio: float = 0.08
    one_offs: tuple = (2.0, 2.4, 2.2, 2.6, 2.8)             # $m a year of 'non-recurring' costs
    receivable_days: tuple = (45, 50, 58, 66, 74)
    list_price: float = 12.0                               # $k a year: the deck's price for its market size


def _alive(t: Truth, c: int, age: int) -> float:
    """Share of cohort ``c`` (index) still a customer at ``age`` years."""
    if age < 0:
        return 0.0
    if age == 0:
        return 1.0
    return t.first_retain[c] * t.later_retain ** (age - 1)


def book(t: Truth) -> dict:
    """The ledger, year by year: offices and revenue by cohort, the DSO, costs, EBITDA three ways, receivables, cash."""
    n = len(t.years)
    offices = [[t.new_offices[c] * _alive(t, c, k - c) for c in range(n)] for k in range(n)]
    office_rev = [[offices[k][c] * t.arpa * (1 + t.price_up) ** (k - c) / 1000 if k >= c else 0.0 for c in range(n)]
                  for k in range(n)]
    legacy = [t.legacy * t.later_retain ** k for k in range(n)]
    legacy_rev = [legacy[k] * t.arpa * (1 + t.price_up) ** (k + 1) / 1000 for k in range(n)]
    revenue = [sum(office_rev[k]) + legacy_rev[k] + t.dso[k] for k in range(n)]
    cogs = [(1 - t.gross_margin) * r for r in revenue]
    sm = [t.cac * t.new_offices[k] / 1000 for k in range(n)]
    rd = [t.rd_ratio * r for r in revenue]
    rd_cap = [t.rd_capitalized * x for x in rd]
    ga = [t.ga_ratio * r for r in revenue]
    reported = [revenue[k] - cogs[k] - sm[k] - (rd[k] - rd_cap[k]) - ga[k] - t.one_offs[k] for k in range(n)]
    adjusted = [reported[k] + t.one_offs[k] for k in range(n)]               # the deck adds the one-offs back
    cash_ebitda = [reported[k] - rd_cap[k] for k in range(n)]                 # what the business really earns in cash
    receivables = [revenue[k] * t.receivable_days[k] / 365 for k in range(n)]
    d_rec = [receivables[0] * 0.9] + receivables[:-1]
    operating_cash = [cash_ebitda[k] - (receivables[k] - d_rec[k]) for k in range(n)]
    return dict(years=list(t.years), offices=offices, office_rev=office_rev, legacy=legacy, legacy_rev=legacy_rev,
                revenue=revenue, cogs=cogs, sm=sm, rd=rd, rd_cap=rd_cap, ga=ga, reported=reported, adjusted=adjusted,
                cash_ebitda=cash_ebitda, receivables=receivables, operating_cash=operating_cash,
                active=[sum(o) + legacy[k] for k, o in enumerate(offices)], dso=list(t.dso))


def deck(t: Truth, establishments_all: float) -> dict:
    """The seller's presentation: each figure true under a definition chosen to flatter."""
    b = book(t)
    n = len(t.years)
    # net revenue retention, pooled: this year's revenue from last year's customers (the DSO included) over theirs
    old_now = sum(b["office_rev"][-1][c] for c in range(n - 1)) + b["legacy_rev"][-1] + t.dso[-1]
    old_then = sum(b["office_rev"][-2][c] for c in range(n - 1)) + b["legacy_rev"][-2] + t.dso[-2]
    # logo churn, pooled across every office a year ago
    lost = sum(b["offices"][-2][c] - b["offices"][-1][c] for c in range(n - 1)) + b["legacy"][-2] - b["legacy"][-1]
    churn = lost / (sum(b["offices"][-2][c] for c in range(n - 1)) + b["legacy"][-2])
    return dict(revenue=b["revenue"][-1], growth=100 * (b["revenue"][-1] / b["revenue"][-2] - 1),
                cagr=100 * ((b["revenue"][-1] / b["revenue"][0]) ** (1 / (n - 1)) - 1),
                adjusted_ebitda=b["adjusted"][-1], adjusted_margin=100 * b["adjusted"][-1] / b["revenue"][-1],
                nrr=100 * old_now / old_then, churn=100 * churn, practices=b["active"][-1],
                market=establishments_all * t.list_price / 1e6)


def concentration(t: Truth) -> dict:
    """The largest customer's share of revenue, and when its contract ends."""
    b = book(t)
    return dict(top=100 * t.dso[-1] / b["revenue"][-1], top_then=100 * t.dso[0] / b["revenue"][0],
                ends=t.dso_contract_end, offices=b["active"][-1])


def cohorts(t: Truth) -> dict:
    """Each cohort's share still a customer, by age: the newer cohorts leave faster."""
    n = len(t.years)
    return {t.years[c]: [_alive(t, c, a) for a in range(n - c)] for c in range(n)}


def qoe(t: Truth) -> dict:
    """The quality-of-earnings bridge for the latest year: the deck's adjusted EBITDA, less the 'one-offs' that recur,
    less the development capitalized, gives the cash EBITDA."""
    b = book(t)
    return dict(adjusted=b["adjusted"][-1], one_offs=t.one_offs[-1], reported=b["reported"][-1],
                capitalized=b["rd_cap"][-1], cash=b["cash_ebitda"][-1], one_off_years=sum(1 for x in t.one_offs if x > 0))


def cash(t: Truth) -> dict:
    """Receivable days and the share of EBITDA that became operating cash."""
    b = book(t)
    return dict(days=list(t.receivable_days), conversion=[100 * o / a for o, a in zip(b["operating_cash"], b["adjusted"])])


def unit(t: Truth, churn: float) -> dict:
    """An office's lifetime value against the cost of winning it, at a given yearly churn (a share)."""
    margin = t.arpa * t.gross_margin
    life = 1 / churn
    ltv = margin * life
    return dict(cac=t.cac, ltv=ltv, ratio=ltv / t.cac, life=life, payback=t.cac / margin)


def market(establishments: float, spend: float) -> float:
    """A market from the count of places that could buy, times what each spends a year ($k): $bn."""
    return establishments * spend / 1e6


@dataclass(frozen=True)
class Case:
    """Five years ahead: new offices a year, the first-year retention of new cohorts, price rises, the DSO's revenue
    after its contract ends (0 if it leaves; None if it renews and keeps growing) and receivable days."""
    name: str = "base"
    new_offices: float = 1600
    new_growth: float = 0.0              # yearly growth in offices won
    first_retain: float = 0.78
    price_up: float = 0.03
    dso_after: float | None = None       # None: the DSO renews and grows at dso_growth; a number: its revenue after 2026
    dso_growth: float = 0.0
    days: float = 74
    years: int = 5


def project(t: Truth, case: Case) -> dict:
    """Revenue, adjusted EBITDA and the cash items for the next ``case.years`` years, from the truth's last year.  The
    offices' adjusted margin is the last year's; the DSO's revenue carries its own margin; development is capitalized
    and the 'one-offs' recur, as they have every year."""
    b = book(t)
    n = len(t.years)
    office_now = sum(b["office_rev"][-1]) + b["legacy_rev"][-1]
    m_office = (b["adjusted"][-1] - t.dso_margin * t.dso[-1]) / office_now
    rows = []
    rec = b["receivables"][-1]
    for k in range(1, case.years + 1):
        old = b["legacy"][-1] * t.later_retain ** k * t.arpa * (1 + t.price_up) ** n * (1 + case.price_up) ** k / 1000
        for c in range(n):
            age = n - 1 - c + k
            old += t.new_offices[c] * _alive(t, c, age) * t.arpa * (1 + t.price_up) ** (n - 1 - c) * (1 + case.price_up) ** k / 1000
        new = 0.0
        for j in range(1, k + 1):
            age = k - j
            alive = 1.0 if age == 0 else case.first_retain * t.later_retain ** (age - 1)
            new += case.new_offices * (1 + case.new_growth) ** (j - 1) * alive * t.arpa * (1 + case.price_up) ** (k - 1) / 1000
        year = t.years[-1] + k
        grown = t.dso[-1] * (1 + case.dso_growth) ** k
        dso = grown if (year <= t.dso_contract_end or case.dso_after is None) else case.dso_after
        revenue = old + new + dso
        adj = m_office * (old + new) + t.dso_margin * dso
        cap = t.rd_ratio * t.rd_capitalized * revenue
        receivables = revenue * case.days / 365
        rows.append(dict(year=year, offices_rev=old + new, dso=dso, revenue=revenue, adjusted=adj, capitalized=cap,
                         one_offs=t.one_offs[-1], d_receivables=receivables - rec,
                         cash_ebitda=adj - t.one_offs[-1] - cap))
        rec = receivables
    return dict(rows=rows, m_office=m_office)


def irr(flows: list[float]) -> float:
    """The internal rate of return of yearly flows (the first negative), by bisection."""
    def npv(r):
        return sum(f / (1 + r) ** i for i, f in enumerate(flows))
    lo, hi = -0.99, 5.0
    if npv(lo) * npv(hi) > 0:
        return float("nan")
    for _ in range(200):
        mid = (lo + hi) / 2
        if npv(lo) * npv(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def lbo(t: Truth, case: Case, price: float, leverage: float = 6.0, rate: float = 0.09, exit_multiple: float = 14.0,
        covenant: float = 7.0, tax: float = 0.25) -> dict:
    """Buy at ``price`` ($m) with debt of ``leverage`` times the deck's adjusted EBITDA, as lenders size it; run the
    case; pay interest and tax, fund the capitalized development, the recurring one-offs and the receivables, and sweep
    what is left into the debt (or borrow what is short); sell at ``exit_multiple`` times the last year's adjusted
    EBITDA.  Returns the equity's IRR and the worst ratio of debt to adjusted EBITDA against the covenant."""
    b = book(t)
    debt0 = min(leverage * b["adjusted"][-1], 0.9 * price)
    debt = debt0
    equity = price - debt
    p = project(t, case)
    worst = 0.0
    for r in p["rows"]:
        interest = rate * debt
        taxes = max(0.0, tax * (r["cash_ebitda"] - interest))
        free = r["cash_ebitda"] - r["d_receivables"] - interest - taxes
        r.update(interest=interest, taxes=taxes, free=free)
        debt = max(0.0, debt - free)
        r["debt"] = debt
        r["leverage"] = debt / r["adjusted"] if r["adjusted"] > 0 else float("inf")
        worst = max(worst, r["leverage"])
    exit_value = exit_multiple * p["rows"][-1]["adjusted"]
    proceeds = max(0.0, exit_value - debt)
    flows = [-equity] + [0.0] * (case.years - 1) + [proceeds]
    return dict(price=price, debt0=debt0, equity=equity, rows=p["rows"], irr=irr(flows) if proceeds > 0 else -1.0,
                worst=worst, breach=worst > covenant, covenant=covenant, exit_value=exit_value, proceeds=proceeds,
                multiple=proceeds / equity if equity > 0 else float("nan"), opening=debt0 / b["adjusted"][-1])


def max_price(t: Truth, case: Case, hurdle: float = 0.20, **kw) -> float:
    """The highest price ($m) at which the equity still earns ``hurdle`` in ``case``."""
    lo, hi = 1.0, 5000.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if lbo(t, case, mid, **kw)["irr"] >= hurdle:
            lo = mid
        else:
            hi = mid
    return lo


def implied_growth(t: Truth, price: float, exit_multiple: float = 14.0, hurdle: float = 0.20, years: int = 5) -> float:
    """What must be true: the yearly growth in adjusted EBITDA for five years that makes ``price``, paid all in equity,
    earn ``hurdle`` when the business is sold at ``exit_multiple`` times adjusted EBITDA (ignoring the cash it makes on
    the way)."""
    b = book(t)
    need = price * (1 + hurdle) ** years / exit_multiple
    return (need / b["adjusted"][-1]) ** (1 / years) - 1


def safe_leverage(t: Truth, case: Case, price: float, **kw) -> float:
    """The most debt, in times the deck's adjusted EBITDA, that the case can carry without breaching the covenant."""
    lo, hi = 0.0, 9.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if lbo(t, case, price, leverage=mid, **kw)["breach"]:
            hi = mid
        else:
            lo = mid
    return lo

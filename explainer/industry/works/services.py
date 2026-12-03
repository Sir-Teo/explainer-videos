"""The Works' services firms (Part 54): a fixed-price bid on work nobody can measure, an offshore delivery model, and a
staffing agency through a recession.  No manim.

**Bidding.**  A client asks several firms for a fixed price for a project.  The true effort is unknown; each firm estimates
it with an error (lognormal, spread ``sigma``) and bids its estimate times its cost per person-month times one plus a
markup.  The lowest bid wins and must deliver the true effort.  The winner is, more often than not, the firm that
underestimated most: the winner's curse.  ``auction`` simulates many such contracts on common random numbers.

**Delivery.**  An offshore firm staffs a project with people onsite at the client and offshore, bills each hour at a rate
and pays each person a cost; some of its people sit on the bench between projects.  ``Delivery.year`` gives revenue, cost
and gross margin per billed person; ``Delivery.drift`` shows how offshore wage inflation erodes the margin unless rates
rise or the rupee falls.

**Agency.**  A staffing agency bills a client the worker's pay plus a markup and keeps the spread; its offices and
recruiters cost about the same whatever the volume.  ``Agency.cycle`` runs it through a path of hours billed.

    >>> a = auction()
    >>> a["margin_on_wins"] < time_and_materials()["margin"] and a["winner_error"] < 0
    True
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np


def auction(markup: float = 0.30, rivals: float = 0.30, sigma: float = 0.20, bidders: int = 4, cost: float = 5_000.0,
            effort: float = 1_000.0, n: int = 20_000, seed: int = 54) -> dict:
    """Simulate ``n`` fixed-price contracts.  You mark up your estimate by ``markup``; each of your ``bidders - 1`` rivals
    marks up its own by ``rivals``.  Every estimate is unbiased on average (lognormal error with spread ``sigma``).  Returns
    your share of contracts won, your average margin on wins, the share of your wins that lose money, your expected profit
    per bid (a share of the true cost), and the average error of the winning estimate whoever wins (negative: the winner
    underestimated)."""
    rng = np.random.default_rng(seed)
    err = rng.normal(-sigma ** 2 / 2, sigma, size=(n, bidders))      # unbiased in level: E[exp(err)] = 1
    ups = np.array([markup] + [rivals] * (bidders - 1))
    bids = effort * np.exp(err) * cost * (1 + ups)
    win = bids.argmin(axis=1)
    true_cost = effort * cost
    price = bids[np.arange(n), win]
    margin = (price - true_cost) / price
    mine = win == 0
    profit = np.where(mine, price - true_cost, 0.0)
    return {"markup": markup, "rivals": rivals, "sigma": sigma, "bidders": bidders, "win_rate": float(mine.mean()),
            "margin_on_wins": float(margin[mine].mean()) if mine.any() else 0.0,
            "loss_share": float((margin[mine] < 0).mean()) if mine.any() else 0.0,
            "profit_per_bid": float(profit.mean() / true_cost),
            "winner_error": float(np.exp(err[np.arange(n), win]).mean() - 1), "true_cost": true_cost}


def time_and_materials(markup: float = 0.30) -> dict:
    """The same project billed by the hour at cost times one plus the markup: the client bears the scope risk, and the
    firm's margin is the markup's share of the price whatever the effort turns out to be."""
    return {"margin": markup / (1 + markup)}


def best_markup(rivals: float = 0.30, sigma: float = 0.20, bidders: int = 4, grid=None, **kw) -> tuple:
    """Your markup that maximizes expected profit per bid against rivals who all use ``rivals``."""
    grid = grid if grid is not None else [round(0.05 * k, 2) for k in range(0, 21)]
    res = [(m, auction(markup=m, rivals=rivals, sigma=sigma, bidders=bidders, **kw)["profit_per_bid"]) for m in grid]
    return max(res, key=lambda t: t[1])


@dataclass(frozen=True)
class Delivery:
    onsite: float = 0.23               # share of billed effort delivered at the client's site
    offshore_rate: float = 30.0        # US$ an hour billed for offshore work
    onsite_rate: float = 90.0          # US$ an hour billed for onsite work
    offshore_cost: float = 30_000.0    # US$ a year: an offshore professional's pay and benefits
    onsite_cost: float = 110_000.0     # US$ a year: an onsite professional's pay, benefits, visa and travel
    hours: float = 1_800.0             # billable hours in a year
    utilization: float = 0.84          # share of delivery people billed (the rest are on the bench or in training)

    def with_(self, **kw) -> "Delivery":
        return replace(self, **kw)

    def year(self) -> dict:
        """Per delivery professional: revenue, cost and gross margin."""
        rev = self.utilization * self.hours * (self.onsite * self.onsite_rate + (1 - self.onsite) * self.offshore_rate)
        cost = self.onsite * self.onsite_cost + (1 - self.onsite) * self.offshore_cost
        return {"revenue": rev, "cost": cost, "margin": (rev - cost) / rev if rev else 0.0,
                "rate": rev / (self.utilization * self.hours)}

    def drift(self, years: int = 10, wage: float = 0.08, rates: float = 0.02, rupee: float = 0.0) -> list:
        """Gross margin each year when offshore pay rises ``wage`` a year in rupees, billing rates rise ``rates`` a year
        and the rupee falls ``rupee`` a year against the dollar (onsite pay rises with rates)."""
        out = []
        for t in range(years + 1):
            d = self.with_(offshore_cost=self.offshore_cost * ((1 + wage) / (1 + rupee)) ** t,
                           onsite_cost=self.onsite_cost * (1 + rates) ** t,
                           offshore_rate=self.offshore_rate * (1 + rates) ** t, onsite_rate=self.onsite_rate * (1 + rates) ** t)
            out.append(dict(d.year(), year=t))
        return out


@dataclass(frozen=True)
class Agency:
    pay: float = 40.0          # US$ an hour paid to the worker
    burden: float = 0.12       # payroll taxes and benefits as a share of pay
    markup: float = 0.65       # bill rate over pay, before the burden
    fixed: float = 0.85e9      # offices, recruiters and systems a year (US$), roughly fixed in the short run
    variable: float = 0.15     # sales commissions and other costs as a share of gross profit

    def with_(self, **kw) -> "Agency":
        return replace(self, **kw)

    def year(self, hours: float) -> dict:
        bill = self.pay * (1 + self.markup)
        revenue = hours * bill
        gross = revenue - hours * self.pay * (1 + self.burden)
        op = gross * (1 - self.variable) - self.fixed
        return {"hours": hours, "revenue": revenue, "gross": gross, "gross_margin": gross / revenue if revenue else 0.0,
                "operating": op, "op_margin": op / revenue if revenue else 0.0}

    def cycle(self, hours_path) -> list:
        return [dict(self.year(h), t=i) for i, h in enumerate(hours_path)]


def arbitrage(us_wage: float, offshore_cost: float, onsite_share: float = 0.23, onsite_cost: float = 110_000.0) -> dict:
    """What a blended team costs against an all-American one."""
    blend = onsite_share * onsite_cost + (1 - onsite_share) * offshore_cost
    return {"blend": blend, "us": us_wage, "saving": 1 - blend / us_wage}

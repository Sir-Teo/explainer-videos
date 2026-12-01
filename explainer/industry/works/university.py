"""The Works' college (Part 52): a class of applicants, a list price, and the aid that turns it into many prices.  No manim.

Each applicant has an ability (normal) and a family income (lognormal).  What a year at the college is worth to them, in
dollars, rises with both: abler students expect more from the degree and richer families can pay more.  The college sets
a list price and two kinds of aid: need-based aid that brings the price down to what a family can be expected to pay (a
share of its income), and merit aid that rewards ability.  An applicant enrols when the net price is no more than the
year is worth to them; when more want to come than there are seats, the college takes the ablest.  ``admit`` gives the
class, the net tuition it brings in, its average ability (what rankings reward) and how many come from poorer families.
``frontier`` traces revenue against the class's ability as a single price moves, and the aid schemes sit above it.
``baumol`` shows why a service whose productivity does not grow gets dearer relative to goods whose productivity does.

    >>> c = College()
    >>> flat, aid = c.admit(30_000.0), c.admit(70_000.0, need=1.0, merit=4_000.0)
    >>> aid["revenue"] > flat["revenue"] and aid["ability"] > flat["ability"]
    True
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class College:
    n: int = 6_000                  # applicants
    seats: int = 1_000
    median_income: float = 90_000.0  # applicants' families' median income ($ a year)
    income_sigma: float = 0.75
    value0: float = 32_000.0         # what a year is worth to a median applicant of median income ($)
    ability_lift: float = 0.30       # value rises by this share for each standard deviation of ability
    income_power: float = 0.55       # value rises with income to this power
    efc_share: float = 0.50          # expected family contribution: this share of family income
    cost: float = 38_000.0           # the college's cost of educating a student a year ($)
    poor: float = 60_000.0           # families below this income count as lower-income
    seed: int = 21

    def with_(self, **kw) -> "College":
        return replace(self, **kw)

    def applicants(self):
        rng = np.random.default_rng(self.seed)
        z = rng.standard_normal(self.n)
        y = self.median_income * np.exp(self.income_sigma * rng.standard_normal(self.n))
        w = self.value0 * np.exp(self.ability_lift * z) * (y / self.median_income) ** self.income_power
        return z, y, w

    def net_prices(self, list_price: float, need: float = 0.0, merit: float = 0.0):
        """Each applicant's price: list, less need-based aid (``need`` x the gap between list and the expected family
        contribution) and merit aid (``merit`` dollars per standard deviation of ability above the mean), never below zero."""
        z, y, w = self.applicants()
        efc = self.efc_share * y
        need_aid = need * np.maximum(0.0, list_price - efc)
        merit_aid = merit * np.maximum(0.0, z)
        return np.maximum(0.0, list_price - need_aid - merit_aid), z, y, w

    def admit(self, list_price: float, need: float = 0.0, merit: float = 0.0) -> dict:
        """The class at these prices: the ablest of those willing to pay, up to the seats."""
        net, z, y, w = self.net_prices(list_price, need, merit)
        willing = np.flatnonzero(w >= net)
        chosen = willing[np.argsort(-z[willing])][: self.seats]
        k = len(chosen)
        rev = float(net[chosen].sum())
        return {"list": list_price, "enrolled": k, "willing": len(willing), "revenue": rev,
                "net_avg": rev / k if k else 0.0, "ability": float(z[chosen].mean()) if k else 0.0,
                "poor_share": float((y[chosen] < self.poor).mean()) if k else 0.0,
                "discount": 1 - rev / (k * list_price) if k and list_price else 0.0,
                "paying_list": float((net[chosen] >= list_price - 1).mean()) if k else 0.0,
                "surplus": rev - k * self.cost}

    def frontier(self, prices=None) -> list:
        """(price, ability, revenue) for a single price charged to all, from cheap to dear."""
        prices = list(prices) if prices is not None else [float(p) for p in range(15_000, 60_001, 2_500)]
        return [(p, self.admit(p)["ability"], self.admit(p)["revenue"]) for p in prices]

    def best_flat(self, prices=None) -> float:
        prices = list(prices) if prices is not None else [float(p) for p in range(10_000, 80_001, 1_000)]
        return max(prices, key=lambda p: self.admit(p)["revenue"])


def baumol(years: int = 40, productivity: float = 0.02, wages: float | None = None) -> dict:
    """Two sectors pay the same wages.  Goods get ``productivity`` more output per worker each year; teaching does not (a
    class still needs its teacher).  Wages rise with productivity in goods, so the cost of a year of teaching, relative to
    goods, rises by the same rate.  Returns the relative price of a year of teaching, starting at 1."""
    wages = productivity if wages is None else wages
    t = np.arange(years + 1)
    goods = (1 + wages) ** t / (1 + productivity) ** t
    teaching = (1 + wages) ** t
    return {"years": t.tolist(), "relative": (teaching / goods).tolist()}

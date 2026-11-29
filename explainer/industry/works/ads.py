"""The Works' advertising (Part 38): a page view sold by a quality-scored auction, and a publisher choosing how many ads
to show and the lowest price it will take.

Each page view runs an auction among the advertisers whose ads fit it.  Each advertiser knows what a click is worth to
it and how likely its ad is to be clicked here (its quality); the platform ranks ads by bid times quality and charges
each winner, per click, the least it could have bid to keep its place (the generalized second price), and never less
than the reserve.  Targeting is what lets an advertiser's value depend on who is looking; without it, every advertiser
bids the same for every viewer and the auction loses its sorting.  More ads earn more today but drive some users away,
so the publisher's choice plays out over years.  No manim.

    >>> m = Market()
    >>> round(1000 * m.page(slots=3)["revenue"], 1)
    117.8
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from functools import lru_cache

import numpy as np


def gsp(scores: np.ndarray, quality: np.ndarray, ctr: np.ndarray, reserve: float = 0.0):
    """One auction.  ``scores`` are bid x quality; ``ctr`` the click-through rate of each slot for an ad of quality 1.
    Returns the winners (indices, best first) and each winner's price per click."""
    order = np.argsort(-scores)
    eligible = [i for i in order if scores[i] >= reserve * quality[i] and scores[i] > 0]
    wins = eligible[: len(ctr)]
    prices = []
    for k, i in enumerate(wins):
        nxt = scores[eligible[k + 1]] if k + 1 < len(eligible) else 0.0
        prices.append(max(nxt / quality[i], reserve))
    return wins, np.array(prices)


@dataclass(frozen=True)
class Market:
    """Advertisers bidding for one kind of page view.  Money is in dollars per page view unless stated."""

    advertisers: int = 10           # advertisers whose ads fit a typical page
    value: float = 1.0              # median value of a click, $
    spread: float = 0.6             # spread of advertisers' values (log standard deviation)
    match: float = 0.8              # spread of how much a given viewer is worth to a given advertiser (log sd)
    quality_sd: float = 0.3         # spread of ads' quality (log sd)
    ctr1: float = 0.04              # chance the top slot is clicked, for an ad of quality 1
    decay: float = 0.6              # each lower slot is clicked this fraction as often as the one above
    targeted: bool = True           # advertisers can tell who is looking
    draws: int = 4000
    seed: int = 5

    def with_(self, **kw) -> "Market":
        return replace(self, **kw)

    def ctr(self, slots: int) -> np.ndarray:
        return self.ctr1 * self.decay ** np.arange(slots)

    def page(self, slots: int = 3, reserve: float = 0.0) -> dict:
        return _page(self, int(slots), float(reserve))


@lru_cache(maxsize=None)
def _page(m: Market, slots: int, reserve: float) -> dict:
    """Average over ``draws`` page views: the publisher's revenue, the value created for advertisers, clicks, and the
    share of slots left empty by the reserve."""
    if slots <= 0:
        return dict(revenue=0.0, value=0.0, clicks=0.0, empty=0.0, cpc=0.0, cpm=0.0)
    rng = np.random.default_rng(m.seed)
    ctr = m.ctr(slots)
    rev = val = clk = empty = 0.0
    a = m.value * np.exp(m.spread * rng.standard_normal((m.draws, m.advertisers)) - m.spread ** 2 / 2)
    fit = np.exp(m.match * rng.standard_normal((m.draws, m.advertisers)) - m.match ** 2 / 2)
    q = np.exp(m.quality_sd * rng.standard_normal((m.draws, m.advertisers)) - m.quality_sd ** 2 / 2)
    for d in range(m.draws):
        true = a[d] * fit[d]                            # what a click from this viewer is really worth
        bid = true if m.targeted else a[d]              # without targeting, bid the average viewer's worth
        wins, price = gsp(bid * q[d], q[d], ctr, reserve)
        for k, i in enumerate(wins):
            c = ctr[k] * q[d][i]
            clk += c
            rev += c * price[k]
            val += c * true[i]
        empty += slots - len(wins)
    n = m.draws
    return dict(revenue=float(rev / n), value=float(val / n), clicks=float(clk / n), empty=float(empty / (n * slots)),
                cpc=float(rev / clk) if clk else 0.0, cpm=float(1000 * rev / n / slots))


@dataclass(frozen=True)
class Publisher:
    """A site or app that sells its page views through the :class:`Market`."""

    users0: float = 10e6            # users at the start
    pages: float = 400.0            # page views per user a year
    growth: float = 0.15            # new users a year, as a share of users
    churn: float = 0.08             # users lost a year with no ads
    annoy: float = 0.025            # extra share of users lost a year for each ad slot on a page
    years: int = 5
    market: Market = Market()

    def with_(self, **kw) -> "Publisher":
        return replace(self, **kw)

    def run(self, slots: int = 3, reserve: float = 0.0) -> dict:
        p = self.market.page(slots, reserve)
        users, out = self.users0, dict(users=[], revenue=[])
        for _ in range(self.years):
            out["users"].append(users)
            out["revenue"].append(users * self.pages * p["revenue"])
            users *= 1 + self.growth - self.churn - self.annoy * slots
        return dict(out, total=sum(out["revenue"]), first=out["revenue"][0], last_users=users, per_page=p["revenue"],
                    arpu=p["revenue"] * self.pages, cpm=p["cpm"], empty=p["empty"])

    def sweep(self, loads=range(0, 9), reserve: float = 0.0) -> dict:
        return {k: self.run(k, reserve) for k in loads}


def chain(spend: float = 1.0, agency: float = 0.05, dsp: float = 0.216, data: float = 0.05, exchange: float = 0.20) -> list:
    """Where an advertiser's dollar goes on its way to a publisher through the open web: each intermediary takes its
    share of what reaches it.  Returns (stage, amount kept by that stage) with the publisher last."""
    out, left = [], spend
    for name, cut in (("agency", agency), ("buying platform", dsp), ("data and verification", data), ("exchange", exchange)):
        out.append((name, left * cut))
        left *= 1 - cut
    out.append(("publisher", left))
    return out


def myerson_reserve(value: float = 1.0, spread: float = 0.6) -> float:
    """The revenue-maximizing reserve for one bidder with a lognormal value (median ``value``, log sd ``spread``): the
    price r that maximizes r x P(value > r)."""
    best, arg = -1.0, 0.0
    for r in np.linspace(0.01, 5 * value, 2000):
        z = (math.log(r / value) + spread ** 2 / 2) / spread
        p = 0.5 * math.erfc(z / math.sqrt(2))
        if r * p > best:
            best, arg = r * p, r
    return arg

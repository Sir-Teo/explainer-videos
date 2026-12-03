"""The Works' toll collectors (Part 49): a standard that customers find costly to leave, and the businesses built on one.
No manim.

``Feed`` is a data feed or index licence sold to a thousand customers.  Each year its owner raises the price; a customer
leaves when the extra it pays over a cheaper alternative, for the next few years, exceeds its one-off cost of switching
(rebuilding the workflows, contracts and models that name the feed).  As customers leave, the alternative improves and
switching gets cheaper for the rest, so the departures can cascade.

``venues`` lets two exchanges compete for orders: a trader's cost is the fee plus the spread, and the spread narrows with
the venue's share of trading, so liquidity attracts liquidity and a fee cut has to beat it.

``clearing`` nets random trades among dealers bilaterally and through a central counterparty; ``shopping`` lets an issuer
ask several rating agencies and publish the best answer.

    >>> f = Feed()
    >>> slow, fast = f.run(0.05), f.run(0.25)
    >>> slow["customers"][-1] > fast["customers"][-1]
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Feed:
    n: int = 1000                 # customers
    price0: float = 100.0         # first year's price per customer ($ thousand a year)
    alt: float = 60.0             # the alternative's price
    horizon: float = 3.0          # years of savings a customer weighs against the cost of switching
    switch_median: float = 800.0  # median one-off cost of switching ($ thousand)
    switch_sigma: float = 0.8     # spread of switching costs (log scale)
    spillover: float = 0.5        # how much easier switching gets as others leave (0: not at all; 1: free when all have)
    years: int = 15
    rate: float = 0.08            # discount rate for the owner's revenue
    seed: int = 7

    def with_(self, **kw) -> "Feed":
        return replace(self, **kw)

    def costs(self) -> np.ndarray:
        rng = np.random.default_rng(self.seed)
        return np.sort(self.switch_median * np.exp(self.switch_sigma * rng.standard_normal(self.n)))

    def run(self, raise_pct: float) -> dict:
        """Raise the price by ``raise_pct`` each year.  Returns prices, customers, revenue each year and the present value."""
        m = self.costs()
        stay = np.ones(self.n, dtype=bool)
        prices, cust, rev = [], [], []
        p = self.price0
        for t in range(self.years):
            if t:
                p *= 1 + raise_pct
            # switching gets cheaper as others leave: the alternative gains users, tools and staff who know it
            gone = 1 - stay.mean()
            premium = max(0.0, p - self.alt) * self.horizon
            for _ in range(50):  # leave until no one else wants to (a cascade settles within the year)
                eff = m * (1 - self.spillover * gone)
                newly = stay & (eff < premium)
                if not newly.any():
                    break
                stay &= ~newly
                gone = 1 - stay.mean()
            k = int(stay.sum())
            prices.append(p)
            cust.append(k)
            rev.append(p * k / 1000.0)  # $ million
        pv = sum(r / (1 + self.rate) ** t for t, r in enumerate(rev))
        return {"price": prices, "customers": cust, "revenue": rev, "pv": pv}

    def sweep(self, raises=None) -> dict:
        raises = list(raises) if raises is not None else [round(x, 3) for x in np.arange(0.0, 0.301, 0.01)]
        return {r: self.run(r) for r in raises}

    def best(self, raises=None) -> float:
        s = self.sweep(raises)
        return max(s, key=lambda r: s[r]["pv"])

    def cliff(self, raise_pct: float, frac: float = 0.5):
        """The first year in which fewer than ``frac`` of the customers remain (None if never)."""
        c = self.run(raise_pct)["customers"]
        for t, k in enumerate(c):
            if k < frac * self.n:
                return t
        return None


def venues(fee_a: float = 0.30, fee_b: float = 0.30, share_a: float = 0.9, spread0: float = 1.0, depth: float = 4.0,
           noise: float = 0.05, steps: int = 40) -> list:
    """Two exchanges.  A trader's cost on a venue is its fee plus its spread, spread0 / (1 + depth x share); traders move
    toward the cheaper venue (a logit with scale ``noise``).  Returns venue A's share after each step."""
    path = [share_a]
    s = share_a
    for _ in range(steps):
        ca = fee_a + spread0 / (1 + depth * s)
        cb = fee_b + spread0 / (1 + depth * (1 - s))
        target = 1 / (1 + math.exp((ca - cb) / noise))
        s = 0.7 * s + 0.3 * target
        path.append(s)
    return path


def clearing(dealers: int = 10, trades: int = 400, seed: int = 3) -> dict:
    """Random trades (in $ million, either direction) among dealers.  Gross exposure is the sum of every trade; bilateral
    netting offsets trades within each pair; a central counterparty nets each dealer's trades against everyone at once."""
    rng = np.random.default_rng(seed)
    pos = np.zeros((dealers, dealers))
    gross = 0.0
    for _ in range(trades):
        i, j = rng.choice(dealers, 2, replace=False)
        x = float(rng.lognormal(3.0, 0.8))
        pos[i, j] += x
        pos[j, i] -= x
        gross += x
    bilateral = float(np.abs(np.triu(pos, 1)).sum())
    multilateral = float(np.abs(pos.sum(axis=1)).sum() / 2)
    return {"gross": gross, "bilateral": bilateral, "ccp": multilateral, "dealers": dealers, "trades": trades}


def shopping(k: int, noise: float, n: int = 200_000, seed: int = 5) -> float:
    """An issuer asks ``k`` agencies, each of which sees the security's true quality plus independent noise (sd ``noise``,
    in rating notches), and publishes only the best answer.  Returns the average overstatement in notches."""
    rng = np.random.default_rng(seed)
    return float(np.max(noise * rng.standard_normal((n, k)), axis=1).mean())


def toll(volume: float, bps: float) -> float:
    """A fee of ``bps`` hundredths of a per cent on ``volume``."""
    return volume * bps / 10_000.0

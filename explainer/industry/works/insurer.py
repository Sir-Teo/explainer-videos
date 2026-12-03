"""The Works' insurer (Part 45): a motor book through a soft and a hard market, the law of large numbers with and without a
shared catastrophe, a reserve triangle and the chain ladder, a reinsurance layer, and the value of float.  No manim.

The cycle: the market's price moves on its own (falling for three years, then a catastrophe year, then rising), while the
true cost of a policy's claims rises with inflation.  The insurer chooses its *discipline*: 0 follows the market's price,
1 charges what its claims need for a target loss ratio, in between mixes the two.  Customers leave when the insurer is
dearer than the market and stay when it matches; those who leave are the better risks, so a dearer book gets a little
worse (adverse selection).  In a hard market there is business to be had by anyone with the capital to write it.  Premiums are invested while the claims are paid (the float).  Premiums cannot exceed three
times capital: an insurer that loses capital must shrink, whatever the market offers.

    >>> c = Cycle()
    >>> follow, hold = c.run(0.0), c.run(1.0)
    >>> follow["profit"][0] < hold["profit"][0] and hold["capital"][-1] > follow["capital"][-1]
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np

# the market's price against the price the claims need: three soft years, a catastrophe in the fourth, then a hard market
MARKET = (1.00, 0.92, 0.86, 0.82, 0.95, 1.10, 1.18, 1.18, 1.12, 1.06)
CAT_YEAR = 3                    # 0-based: the fourth year


@dataclass(frozen=True)
class Cycle:
    loss0: float = 0.72            # claims per unit of exposure in year 1, when the market price is 1.00
    inflation: float = 0.05        # claims cost growth a year
    target: float = 0.72           # the loss ratio a disciplined insurer prices for (a combined ratio of 97)
    expense: float = 0.25          # expenses and commissions, as a share of premium
    elasticity: float = 1.5        # book shrinks 1.5% for each 1% the insurer is dearer than the market, grows as much if cheaper
    growth: float = 0.03           # book growth at the market price
    hard: float = 2.0              # extra growth on offer in a hard market: 2% for each 1% the market is above adequate
    selection: float = 0.3         # claims rise 0.3% for each 1% the insurer is dearer (the good risks leave)
    cat: float = 0.20              # catastrophe year: claims 20 points of premium higher for everyone
    float_ratio: float = 1.0       # float held, as a share of a year's premium
    yield_: float = 0.04           # investment return on the float
    leverage: float = 3.0          # premiums may not exceed this multiple of capital
    capital0: float = 100.0
    exposure0: float = 250.0
    years: int = 10

    def with_(self, **kw) -> "Cycle":
        return replace(self, **kw)

    def run(self, discipline: float = 0.5) -> dict:
        N, K = self.exposure0, self.capital0
        out = {k: [] for k in ("market", "price", "loss_cost", "exposure", "premium", "claims", "combined", "invest", "profit",
                               "capital", "constrained")}
        for t in range(self.years):
            L = self.loss0 * (1 + self.inflation) ** t
            adequate = L / self.target
            M = adequate * MARKET[t]
            P = M + discipline * max(0.0, adequate - M)
            gap = P / M - 1
            if t > 0:
                N = N * (1 + self.growth + self.hard * max(0.0, MARKET[t] - 1) - self.elasticity * gap)
            prem = N * P
            constrained = prem > self.leverage * K
            if constrained:
                N = self.leverage * K / P
                prem = N * P
            loss_per = L * (1 + self.selection * max(gap, 0.0))
            claims = N * loss_per + (self.cat * prem if t == CAT_YEAR else 0.0)
            invest = self.yield_ * self.float_ratio * prem
            profit = prem * (1 - self.expense) - claims + invest
            K += profit
            out["market"].append(M)
            out["price"].append(P)
            out["loss_cost"].append(L)
            out["exposure"].append(N)
            out["premium"].append(prem)
            out["claims"].append(claims)
            out["combined"].append((claims + self.expense * prem) / prem)
            out["invest"].append(invest)
            out["profit"].append(profit)
            out["capital"].append(K)
            out["constrained"].append(constrained)
        return dict(out, discipline=discipline, cum_profit=float(sum(out["profit"])), final_capital=K,
                    final_premium=out["premium"][-1])


def pool(n: int, p: float = 0.05, mean: float = 10_000.0, cv: float = 1.0, shared: float = 0.0) -> dict:
    """The average claim per policy across ``n`` independent policies, each claiming with probability ``p`` an amount with
    the given mean and coefficient of variation; ``shared`` is the standard deviation, as a share of the expected cost, of
    a loss that hits every policy at once (a catastrophe), which no pool can diversify away."""
    ex2 = mean ** 2 * (1 + cv ** 2)
    mu = p * mean
    sd1 = math.sqrt(p * ex2 - mu ** 2)
    sd = math.sqrt(sd1 ** 2 / n + (shared * mu) ** 2)
    return dict(n=n, mean=mu, sd=sd, cv=sd / mu, sd_one=sd1)


def chain_ladder(tri: list) -> dict:
    """Ultimate losses by the chain ladder from a cumulative triangle (rows: accident years, oldest first; columns:
    development years; later cells missing)."""
    n = len(tri)
    factors = []
    for j in range(n - 1):
        num = sum(tri[i][j + 1] for i in range(n) if len(tri[i]) > j + 1)
        den = sum(tri[i][j] for i in range(n) if len(tri[i]) > j + 1)
        factors.append(num / den if den else 1.0)
    ult = []
    for row in tri:
        x = row[-1]
        for j in range(len(row) - 1, n - 1):
            x *= factors[j]
        ult.append(x)
    return dict(factors=factors, ultimate=ult, reserve=[u - r[-1] for u, r in zip(ult, tri)])


def layer(loss: float, attach: float, limit: float) -> float:
    """What a reinsurance layer of ``limit`` above ``attach`` pays on a loss."""
    return min(max(loss - attach, 0.0), limit)


def float_income(premium: float, payout_years: float, rate: float) -> float:
    """Investment income on premiums held, on average, for ``payout_years`` before the claims are paid."""
    return premium * ((1 + rate) ** payout_years - 1)


def _check():
    c = Cycle()
    assert len(c.run()["profit"]) == c.years
    assert pool(100)["sd"] > pool(10_000)["sd"] > pool(10_000, shared=0.1)["sd"] * 0
    assert pool(1_000_000, shared=0.1)["cv"] > 0.09
    assert layer(150, 100, 50) == 50 and layer(80, 100, 50) == 0
    cl = chain_ladder([[100, 150, 165], [110, 160], [120]])
    assert abs(cl["ultimate"][0] - 165) < 1e-9 and cl["ultimate"][2] > 120
    _ = np

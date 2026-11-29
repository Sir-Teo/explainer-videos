"""The Works' dealer (Part 44): a client wants to sell a large block of shares now; the dealer bids a discount, competes with
rivals' bids, and if it wins must sell the shares back into the market over the following days.

Everything is in per cent of the block's value.  The dealer wins if its discount is smaller than the best rival's, which is
normally distributed.  If it wins, it sells the block evenly over ``days`` trading days, where ``days`` is the block's
size in days of average volume divided by the share of each day's volume the dealer sells (its participation rate).
Selling faster pushes the price down more (a cost proportional to the participation rate) but leaves the dealer exposed
to the market for less time.  Some sellers know bad news that has not reached the price yet; when they do, the price falls
by ``news`` over ``news_days`` days, and the dealer loses on every share it still holds.  The dealer also pays for the
capital its risk ties up: a 99% value-at-risk, at the firm's cost of capital, for as long as it holds the shares.  No manim.

    >>> b = Block()
    >>> lo, mid, hi = (b.outcome(d)["expected"] for d in (0.01, 0.03, 0.06))
    >>> mid > lo and mid > hi and lo < 0
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np


def _phi(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


@dataclass(frozen=True)
class Block:
    value: float = 500.0            # the block, $ million
    days_volume: float = 3.0        # its size in days of the stock's average trading volume
    sigma: float = 0.02             # daily volatility of the stock
    rival: float = 0.03             # the best rival's discount, on average
    rival_sd: float = 0.01          # and its spread
    informed: float = 0.30          # chance the seller knows bad news
    news: float = 0.04              # how far the price falls when they do
    news_days: int = 5              # over how many days the news comes out
    impact: float = 0.02            # price pushed down per unit of participation rate
    participation: float = 0.20     # share of each day's volume the dealer sells
    cost_of_capital: float = 0.15   # a year, on the capital the position ties up
    var_z: float = 2.326            # a 99% one-day value-at-risk, in standard deviations

    def with_(self, **kw) -> "Block":
        return replace(self, **kw)

    def days(self, participation: float | None = None) -> int:
        p = self.participation if participation is None else participation
        return max(1, math.ceil(self.days_volume / p - 1e-9))

    def win(self, discount: float) -> float:
        """Chance the client takes the dealer's bid: the dealer's discount is below the best rival's."""
        return 1.0 - _phi((discount - self.rival) / self.rival_sd)

    def news_loss(self, days: int) -> float:
        """Average loss per share, as a share of the price, when the seller knew bad news: each day's slice is sold after
        the news has come out in proportion to the days elapsed."""
        return self.news * float(np.mean([min(t, self.news_days) / self.news_days for t in range(1, days + 1)]))

    def spread_of(self, days: int) -> float:
        """Standard deviation of the market's move on the inventory, as a share of the block, selling evenly."""
        return self.sigma * math.sqrt(sum((1 - (t - 1) / days) ** 2 for t in range(1, days + 1)))

    def outcome(self, discount: float, participation: float | None = None) -> dict:
        p = self.participation if participation is None else participation
        T = self.days(p)
        impact = self.impact * p
        news = self.news_loss(T)
        sd_mkt = self.spread_of(T)
        capital = self.var_z * sd_mkt * self.cost_of_capital * T / 250
        m_un = discount - impact - capital                 # profit if the seller knew nothing
        m_in = m_un - news                                 # profit if the seller knew bad news
        mean = (1 - self.informed) * m_un + self.informed * m_in
        sd = math.sqrt(sd_mkt ** 2 + self.informed * (1 - self.informed) * news ** 2)
        lose = (1 - self.informed) * _phi(-m_un / sd_mkt) + self.informed * _phi(-m_in / sd_mkt)
        w = self.win(discount)
        return dict(discount=discount, participation=p, days=T, win=w, impact=impact, news=self.informed * news,
                    news_if=news, capital=capital, cost=impact + self.informed * news + capital, mean_if_win=mean,
                    m_un=m_un, m_in=m_in, sd=sd, sd_mkt=sd_mkt, lose=lose, expected=w * mean,
                    expected_m=w * mean * self.value, mean_if_win_m=mean * self.value, sd_m=sd * self.value)

    def best(self, participation: float | None = None, grid=None) -> dict:
        grid = np.round(np.arange(0.0, 0.0801, 0.001), 4) if grid is None else grid
        return max((self.outcome(float(d), participation) for d in grid), key=lambda r: r["expected"])

    def paths(self, n: int = 12, seed: int = 4, participation: float | None = None) -> list:
        """Illustrative price paths over the unwind, as a share of the price paid, with the news falling on the informed."""
        rng = np.random.default_rng(seed)
        T = self.days(participation)
        out = []
        for k in range(n):
            inf = k < round(n * self.informed)
            x, path = 0.0, [0.0]
            for t in range(1, T + 1):
                x += self.sigma * rng.standard_normal() - (self.news / self.news_days if inf and t <= self.news_days else 0.0)
                path.append(x)
            out.append(dict(informed=inf, path=path))
        return out


def _check():
    b = Block()
    assert b.days(0.2) == 15 and b.days(0.5) == 6
    assert b.win(0.0) > 0.99 and b.win(0.06) < 0.01
    fast, slow = b.outcome(0.03, 0.5), b.outcome(0.03, 0.1)
    assert fast["impact"] > slow["impact"] and fast["sd_mkt"] < slow["sd_mkt"]

"""The Works' studio (Part 39): a slate of titles whose returns are dominated by a few hits, the windows a film is sold
through, the bundle that sold channels together, and a streamer's subscriber arithmetic.

A studio is offered more projects than it can afford.  Each project's revenue, as a multiple of its cost, is lognormal:
the median title loses money and a few earn many times their cost.  The studio judges each pitch with error and makes
the ones it likes best.  Nobody knows which will hit, so the studio's real product is the slate.  No manim.

    >>> s = Slate()
    >>> r = s.run("judgment")
    >>> round(r["p_loss"], 2) < round(s.run("random")["p_loss"], 2)
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from functools import lru_cache

import numpy as np


@dataclass(frozen=True)
class Slate:
    """A year's choice of titles.  Money is in dollars."""

    pitches: int = 30               # projects offered
    slate: int = 10                 # projects the budget can make
    budget: float = 60e6            # cost of each title, made and marketed
    mu: float = -0.6                # log of the median title's revenue multiple
    sigma: float = 1.1              # spread of log multiples: how unpredictable hits are
    noise: float = 2.0              # error in the studio's judgment of a pitch (log sd)
    sims: int = 4000
    seed: int = 9

    def with_(self, **kw) -> "Slate":
        return replace(self, **kw)

    def mean_multiple(self) -> float:
        return math.exp(self.mu + self.sigma ** 2 / 2)

    def median_multiple(self) -> float:
        return math.exp(self.mu)

    def run(self, rule: str = "judgment") -> dict:
        return _run(self, rule)


@lru_cache(maxsize=None)
def _run(s: Slate, rule: str) -> dict:
    """Simulate ``sims`` years.  ``rule``: 'judgment' makes the pitches the studio rates best, 'random' makes any ten,
    'perfect' the ten that will actually earn most.  Returns the average profit, the chance of a losing year, the share of
    revenue from the year's biggest title, the share of titles that lose money and a sample of slates."""
    rng = np.random.default_rng(s.seed)
    z = s.mu + s.sigma * rng.standard_normal((s.sims, s.pitches))
    sig = z + s.noise * rng.standard_normal((s.sims, s.pitches))
    if rule == "judgment":
        pick = np.argsort(-sig, axis=1)[:, : s.slate]
    elif rule == "perfect":
        pick = np.argsort(-z, axis=1)[:, : s.slate]
    else:
        pick = np.argsort(rng.random((s.sims, s.pitches)), axis=1)[:, : s.slate]
    m = np.take_along_axis(np.exp(z), pick, axis=1)          # revenue multiples of the titles made
    rev = s.budget * m
    profit = rev.sum(axis=1) - s.budget * s.slate
    top = rev.max(axis=1) / rev.sum(axis=1)
    srt = np.sort(m, axis=1)[:, ::-1]
    return dict(rule=rule, profit=float(profit.mean()), median_profit=float(np.median(profit)), p_loss=float((profit < 0).mean()),
                top_share=float(np.median(top)), losers=float((m < 1).mean()), ret=float(profit.mean() / (s.budget * s.slate)),
                sample=[[float(x) for x in srt[k]] for k in range(5)], p10=float(np.percentile(profit, 10)),
                p90=float(np.percentile(profit, 90)), avg_sorted=[float(x) for x in srt.mean(axis=0)])


WINDOWS = (("cinema", 0.0, 0.35), ("home rental and sale", 0.3, 0.12), ("pay TV and streaming", 0.75, 0.30),
           ("free TV", 2.5, 0.08), ("library", 4.0, 0.15))


def windows(revenue: float = 1.0, shares=WINDOWS) -> list:
    """A film's revenue sold window by window: (window, years after release it opens, revenue)."""
    return [(n, t, revenue * w) for n, t, w in shares]


def amortize(cost: float, revenue_by_year) -> list:
    """The individual-film-forecast method: each year's share of the film's cost is its share of the film's forecast
    revenue.  Returns (revenue, amortization, profit) by year."""
    tot = float(sum(revenue_by_year))
    return [(r, cost * r / tot, r - cost * r / tot) for r in revenue_by_year]


def bundle(channels: int = 20, viewers: int = 4000, zero: float = 0.7, seed: int = 4) -> dict:
    """Sell ``channels`` channels to ``viewers`` who each care about few of them: a channel is worth nothing to a viewer
    with probability ``zero``, otherwise an exponential amount with mean $10 a month.  Compare the best price for each
    channel sold alone with the best price for all of them together."""
    rng = np.random.default_rng(seed)
    v = rng.exponential(10.0, (viewers, channels)) * (rng.random((viewers, channels)) > zero)
    grid = np.linspace(0.1, 60, 600)
    sep = 0.0
    for j in range(channels):
        col = v[:, j]
        rev = grid * (col[:, None] >= grid[None, :]).sum(axis=0)
        sep += rev.max()
    tot = v.sum(axis=1)
    g2 = np.linspace(1, tot.max(), 3000)
    rb = g2 * (tot[:, None] >= g2[None, :]).sum(axis=0)
    k = int(rb.argmax())
    value = float(v.sum())
    return dict(separate=sep / viewers, bundle=float(rb[k]) / viewers, price=float(g2[k]), value=value / viewers,
                served=float((tot >= g2[k]).mean()), channels=channels)


def steady(adds: float, churn: float) -> float:
    """Subscribers a service settles at when it signs ``adds`` a month and loses a share ``churn`` a month."""
    return adds / churn


def lifetime(price: float, churn: float, margin: float = 1.0) -> float:
    """What a subscriber pays over their life, at ``price`` a month, leaving at rate ``churn`` a month."""
    return price * margin / churn

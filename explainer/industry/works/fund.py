"""The Works' fund family (Part 46): an active manager whose index rival halves its fee, the arithmetic of a fee charged on
a stock of assets, the arithmetic of active management, luck, and the fees of hedge funds.  No manim.

The fee war: an active manager runs $100bn at 0.60% a year.  Its costs are partly fixed (portfolio managers, analysts,
systems) and partly proportional to assets (distribution, administration).  Its funds earn the market's return before
fees, as active funds do on average (Sharpe's arithmetic).  New money arrives at a steady rate; customers leave faster the
more the fee exceeds the index rival's.  The fee is charged on the whole stock of assets every year, while flows move only a
few per cent of it a year: that is why keeping a fee usually beats cutting it, for decades, even as customers leave.

    >>> f = Family()
    >>> keep, cut = f.outcome(0.0060), f.outcome(0.0030)
    >>> keep["profit"] > cut["profit"] and cut["aum"] > keep["aum"]
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Family:
    aum0: float = 100.0         # US$ billion under management at the start
    fee: float = 0.0060         # its fee, a share of assets a year
    rival: float = 0.0010       # the index rival's fee before the cut
    rival_cut: float = 0.0005   # ... and after it halves it, from the first year
    market: float = 0.06        # the market's return a year before fees
    pull: float = 0.03          # new money a year, as a share of assets, if the fees were equal
    sensitivity: float = 12.0   # assets lost a year per unit of fee gap (12: 1.2% a year per 0.1 percentage point)
    fixed: float = 0.20         # US$ billion a year of costs that do not scale with assets
    variable: float = 0.0015    # costs per dollar of assets a year
    years: int = 10

    def with_(self, **kw) -> "Family":
        return replace(self, **kw)

    def flow_rate(self, fee: float, rival: float | None = None) -> float:
        """Net new money a year as a share of assets: the steady pull, less the customers a fee above the rival's drives
        away."""
        rv = self.rival_cut if rival is None else rival
        return self.pull - self.sensitivity * max(0.0, fee - rv)

    def path(self, fee: float | None = None, years: int | None = None, returns=None) -> dict:
        """Year by year: assets at the start of each year, net flows, revenue (the fee on those assets), costs, profit and
        margin; ``returns`` overrides the market's return year by year.  ``end`` is the assets after the last year."""
        fee = self.fee if fee is None else fee
        n = self.years if years is None else years
        rets = [self.market] * n if returns is None else list(returns)[:n]
        a = self.aum0
        out = {k: [] for k in ("aum", "flows", "growth", "revenue", "costs", "profit", "margin")}
        for t in range(n):
            rev = fee * a
            cost = self.fixed + self.variable * a
            flow = a * self.flow_rate(fee)
            growth = a * (rets[t] - fee)
            out["aum"].append(a)
            out["flows"].append(flow)
            out["growth"].append(growth)
            out["revenue"].append(rev)
            out["costs"].append(cost)
            out["profit"].append(rev - cost)
            out["margin"].append((rev - cost) / rev if rev else 0.0)
            a = a + growth + flow
        res = {k: np.array(v) for k, v in out.items()}
        res["end"] = a
        res["fee"] = fee
        return res

    def outcome(self, fee: float, years: int | None = None, returns=None) -> dict:
        """The run summed up: cumulative profit, assets at the end, the last year's profit and margin, and the first year's."""
        p = self.path(fee, years, returns)
        return {"fee": fee, "profit": float(p["profit"].sum()), "aum": float(p["end"]), "last": float(p["profit"][-1]),
                "margin_last": float(p["margin"][-1]), "first": float(p["profit"][0]), "margin_first": float(p["margin"][0]),
                "flow_rate": self.flow_rate(fee)}

    def choices(self, fees=(0.0060, 0.0045, 0.0030), years: int | None = None, returns=None) -> list[dict]:
        return [self.outcome(f, years, returns) for f in fees]

    def lowest_fee(self) -> float:
        """The lowest fee that covers its costs at today's assets: fixed costs spread over the assets, plus the variable."""
        return self.variable + self.fixed / self.aum0


def grow(amount: float, fee: float, years: int, market: float = 0.06) -> float:
    """What an investment grows to at the market's return less a fee, compounded."""
    return amount * (1 + market - fee) ** years


def fee_take(amount: float, fee: float, years: int, market: float = 0.06) -> float:
    """What the fee costs the investor over the years: the fee-free outcome less the outcome after the fee."""
    return grow(amount, 0.0, years, market) - grow(amount, fee, years, market)


def sharpe(market: float, index_fee: float, active_fee: float) -> dict:
    """Sharpe's arithmetic (1991): before costs, index investors and active investors as a group each earn the market,
    because together they own the market; after costs the group that pays more must, on average, earn less."""
    return {"market": market, "index": market - index_fee, "active": market - active_fee, "gap": active_fee - index_fee}


def luck(managers: int = 1000, years: int = 10, seed: int = 7) -> dict:
    """A thousand managers with no skill, each with an even chance of beating the market in any year: how many beat it in
    every one of the first k years (expected and in one simulated draw), and how many beat it in most years."""
    rng = np.random.default_rng(seed)
    wins = rng.random((managers, years)) < 0.5
    streak = {k: int(wins[:, :k].all(axis=1).sum()) for k in range(1, years + 1)}
    expected = {k: managers * 0.5 ** k for k in range(1, years + 1)}
    beat = wins.sum(axis=1)
    return {"streak": streak, "expected": expected, "most": int((beat >= math.ceil(0.7 * years)).sum()),
            "hist": np.bincount(beat, minlength=years + 1)}


def two_and_twenty(gross: float, mgmt: float = 0.02, perf: float = 0.20) -> float:
    """An investor's net return from a fund charging a management fee on assets and a performance fee on any gain after
    it (no hurdle, no high-water mark: a simplification)."""
    after = gross - mgmt
    return after - perf * max(0.0, after)


def fund_of_funds(gross: float, inner=(0.02, 0.20), outer=(0.01, 0.10)) -> float:
    """Two layers of fees: the hedge funds' own, then the fund of funds' on what is left."""
    return two_and_twenty(two_and_twenty(gross, *inner), *outer)


def leverage(revenue: float, costs: float, fixed_share: float, fall: float) -> dict:
    """Operating leverage: revenue falls by ``fall`` with the market; only the variable part of costs falls with it."""
    rev = revenue * (1 - fall)
    cost = costs * fixed_share + costs * (1 - fixed_share) * (1 - fall)
    return {"revenue": rev, "costs": cost, "profit": rev - cost, "margin": (rev - cost) / rev,
            "profit0": revenue - costs, "margin0": (revenue - costs) / revenue}


def compound(returns) -> float:
    """Cumulative gain from a run of yearly returns (per cent)."""
    g = 1.0
    for r in returns:
        g *= 1 + r / 100
    return 100 * (g - 1)

"""The Works' model lab (Part 42): a frontier model trained once and sold by the token against a cheaper rival, the
cost of a GPU cluster and its depreciation, and the revenue a build-out needs to earn back.

A lab spends a large fixed sum to train a model, then sells its use by the million tokens.  Each token costs something
to serve.  Customers choose between the lab's model and a rival's cheaper one; the lab's lead in quality shrinks month by
month as rivals catch up, so the training bill must be earned back while the lead lasts.  No manim.

    >>> m = Model()
    >>> r = m.run(price=8.0)
    >>> r["share"][0] > r["share"][-1]          # the lead fades
    True
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np


@dataclass(frozen=True)
class Model:
    """A frontier model sold for ``months`` months.  Money in dollars; prices per million tokens."""

    train: float = 5e9               # cost to train the model
    serve: float = 1.5               # cost to serve a million tokens (compute, power, the data centre)
    rival: float = 0.5               # the rival model's price per million tokens
    lead: float = 3.5                # the lead in quality at launch, in units of customers' utility
    floor: float = 1.0               # what remains of the lead once rivals catch up: brand, integration, trust
    half_life: float = 6.0           # months for the lead above the floor to halve as rivals catch up
    tokens0: float = 400e12          # tokens a month bought from the two models at launch
    growth: float = 0.05             # monthly growth of tokens bought
    elasticity: float = 1.5          # how strongly customers react to price (on log price)
    months: int = 18
    people: float = 60e6             # staff and other costs a month

    def with_(self, **kw) -> "Model":
        return replace(self, **kw)

    def run(self, price: float = 8.0) -> dict:
        out = dict(share=[], revenue=[], serving=[], margin=[], cum=[], tokens=[])
        cum = -self.train
        payback = None
        for t in range(self.months):
            lead = self.floor + (self.lead - self.floor) * 0.5 ** (t / self.half_life)
            u = lead - self.elasticity * math.log(price)
            ur = -self.elasticity * math.log(self.rival)
            share = math.exp(u) / (math.exp(u) + math.exp(ur))
            tok = self.tokens0 * (1 + self.growth) ** t * share
            rev = tok / 1e6 * price
            srv = tok / 1e6 * self.serve
            cum += rev - srv - self.people
            if payback is None and cum >= 0:
                payback = t + 1
            out["share"].append(share)
            out["revenue"].append(rev)
            out["serving"].append(srv)
            out["margin"].append(1 - srv / rev)
            out["cum"].append(cum)
            out["tokens"].append(tok)
        return dict(out, price=price, profit=cum, payback=payback, revenue_total=sum(out["revenue"]),
                    serving_total=sum(out["serving"]), gross_margin=1 - sum(out["serving"]) / sum(out["revenue"]))

    def sweep(self, prices=None) -> dict:
        prices = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40] if prices is None else prices
        return {p: self.run(float(p)) for p in prices}

    def best(self, prices=None) -> tuple:
        sw = self.sweep(prices)
        p = max(sw, key=lambda k: sw[k]["profit"])
        return p, sw[p]


@dataclass(frozen=True)
class Cluster:
    """A cluster of accelerators rented out by the hour."""

    gpus: int = 100_000
    cost: float = 50_000.0           # per accelerator, with its share of the servers and network
    building: float = 15_000.0       # per accelerator: the data hall, power and cooling
    life: float = 5.0                # years over which the accelerators are depreciated
    building_life: float = 20.0
    rent: float = 2.5                # $ an hour per accelerator
    utilization: float = 0.75
    power: float = 0.25              # $ an hour per accelerator for electricity and running costs

    def year(self) -> dict:
        hours = 8760 * self.utilization
        revenue = self.gpus * hours * self.rent
        dep = self.gpus * (self.cost / self.life + self.building / self.building_life)
        running = self.gpus * 8760 * self.power
        return dict(revenue=revenue, depreciation=dep, running=running, profit=revenue - dep - running,
                    capex=self.gpus * (self.cost + self.building), breakeven_rent=(dep + running) / (self.gpus * hours))


def needed_revenue(capex: float, life: float = 5.0, rate: float = 0.10, margin: float = 0.5) -> float:
    """Yearly revenue needed for a year's capital spending to earn back its cost and a return over its life: the annuity
    that repays ``capex`` over ``life`` years at ``rate``, divided by the share of revenue left after running costs."""
    annuity = capex * rate / (1 - (1 + rate) ** -life)
    return annuity / margin


def _check():
    m = Model()
    assert m.run(8.0)["share"][0] > 0.5
    assert np.isfinite(needed_revenue(1e9))

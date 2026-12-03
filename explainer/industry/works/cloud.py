"""The Works' cloud (Part 37): a region whose capacity must be built a year ahead of demand, the arithmetic of pooling
many customers' peaks, and a data-centre landlord's hall.

A cloud region sells computing by the hour, but it must decide a year in advance how many megawatts of data hall and
servers to have ready.  Demand grows on average but is uncertain.  Build too little and the customers it turns away
take some of their business elsewhere for good; build too much and the servers depreciate in empty halls.  The servers
are most of the cost, and how many years the accountants spread them over changes the reported profit.  No manim.

    >>> r = Region()
    >>> y = r.simulate(buffer=0.15, paths=200)
    >>> round(100 * y["utilization"]), round(100 * y["margin"])
    (74, 31)
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace
from statistics import NormalDist

import numpy as np


@dataclass(frozen=True)
class Region:
    """A cloud region measured in megawatts (MW) of IT load.  Money a year unless stated."""

    demand0: float = 80.0           # MW of demand in year 0
    growth: float = 0.25            # expected growth of demand a year
    sigma: float = 0.12             # spread of each year's growth (standard deviation)
    capacity0: float = 100.0        # MW ready in year 0
    max_util: float = 0.85          # the most of its capacity a region can sell before customers notice
    revenue_mw: float = 18e6        # revenue a year per MW in use
    hall_mw: float = 11e6           # land, building, power and cooling per MW
    hall_life: float = 25.0         # years
    servers_mw: float = 30e6        # servers and network per MW
    server_life: float = 6.0        # years, as depreciated
    opex_mw: float = 3e6            # staff, engineering, sales, network per MW built
    power_price: float = 80.0       # $ per MWh
    pue: float = 1.25               # total power over IT power
    idle_draw: float = 0.35         # an idle server's draw relative to a busy one
    leave: float = 0.5              # share of turned-away demand that never comes back
    years: int = 8

    def with_(self, **kw) -> "Region":
        return replace(self, **kw)

    def _year(self, cap: float, demand: float) -> dict:
        used = min(demand, self.max_util * cap)
        turned = demand - used
        revenue = used * self.revenue_mw
        dep = cap * (self.hall_mw / self.hall_life + self.servers_mw / self.server_life)
        energy = (used + self.idle_draw * (cap - used)) * 8760 * self.pue * self.power_price
        opex = cap * self.opex_mw
        profit = revenue - dep - energy - opex
        return dict(cap=cap, demand=demand, used=used, turned=turned, revenue=revenue, dep=dep, energy=energy, opex=opex,
                    profit=profit)

    def path(self, buffer: float, shocks) -> list:
        """One run: each year capacity for next year is set to the expected demand, grossed up for the utilization ceiling
        and the ``buffer``; it can only grow."""
        demand, cap, out = self.demand0, self.capacity0, []
        for s in shocks:
            y = self._year(cap, demand)
            out.append(y)
            demand = (demand - self.leave * y["turned"]) * (1 + self.growth + self.sigma * s)
            want = (y["demand"] - self.leave * y["turned"]) * (1 + self.growth) / self.max_util * (1 + buffer)
            cap = max(cap, want)
        return out

    def simulate(self, buffer: float = 0.15, paths: int = 400, seed: int = 7) -> dict:
        """Average over ``paths`` runs of ``years`` years with common random numbers."""
        z = np.random.default_rng(seed).standard_normal((paths, self.years))
        runs = [self.path(buffer, z[i]) for i in range(paths)]
        tot = {k: float(np.mean([sum(y[k] for y in run) for run in runs])) for k in ("revenue", "dep", "energy", "opex",
                                                                                     "profit", "used", "cap", "turned", "demand")}
        last = [run[-1] for run in runs]
        return dict(buffer=buffer, **tot, utilization=tot["used"] / tot["cap"], margin=tot["profit"] / tot["revenue"],
                    lost=tot["turned"] / tot["demand"], cap_last=float(np.mean([y["cap"] for y in last])),
                    demand_last=float(np.mean([y["demand"] for y in last])),
                    one=self.path(buffer, z[0]))

    def sweep(self, buffers=None, paths: int = 400) -> dict:
        buffers = np.arange(-0.2, 0.61, 0.05) if buffers is None else buffers
        return {float(round(b, 2)) + 0.0: self.simulate(float(b), paths) for b in buffers}

    def dollar(self, util: float = 0.75) -> dict:
        """A year of one MW built, used at ``util``: where its revenue goes."""
        y = self.with_(max_util=1.0)._year(1.0, util)
        return {k: y[k] for k in ("revenue", "dep", "energy", "opex", "profit")} | dict(
            servers=self.servers_mw / self.server_life, hall=self.hall_mw / self.hall_life)


def pooling(n: int, cv: float = 0.5, quantile: float = 0.99) -> dict:
    """Capacity needed to serve ``n`` customers whose demands are independent with mean 1 and coefficient of variation
    ``cv``, so that the combined peak is covered ``quantile`` of the time; against each building its own."""
    z = NormalDist().inv_cdf(quantile)
    alone = n * (1 + z * cv)
    pooled = n + z * cv * math.sqrt(n)
    return dict(n=n, alone=alone, pooled=pooled, util_alone=n / alone, util_pooled=n / pooled)


def colo(cost_mw: float = 11e6, rent_kw_month: float = 180.0, occupancy: float = 0.85, opex_share: float = 0.35,
         life: float = 25.0) -> dict:
    """A landlord's hall: built at ``cost_mw`` per MW, leased at ``rent_kw_month`` dollars per kW a month to tenants who
    bring their own servers, at ``occupancy``; operating costs a share of rent.  Returns the yearly yield on cost."""
    rent = rent_kw_month * 1000 * 12 * occupancy
    noi = rent * (1 - opex_share)
    return dict(rent=rent, noi=noi, yield_=noi / cost_mw, after_dep=(noi - cost_mw / life) / cost_mw)

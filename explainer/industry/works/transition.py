"""The Works' energy transition (Part 56): technologies on learning curves, what it costs to subsidize them down to the
price at which they compete, the levelized cost of electricity and its sensitivity to the cost of capital, and the
arithmetic of hydrogen.  numpy only; no manim.

**Learning curves.**  A technology's unit cost falls by a fixed share, its learning rate, every time cumulative output
doubles (Wright's law; for solar modules, Swanson's): ``c(q) = c0 (q / q0)^-b`` with ``b = -log2(1 - rate)``.  If it
must reach a target cost to compete, the subsidy that buys it down is the area between its cost curve and the target,
from today's cumulative output to the output at parity: ``integral of (c(q) - target) dq``.  ``Tech.buydown`` gives
that area; ``Tech.spend`` runs a budget down the curve and reports where it stops; ``split`` divides a budget among
technologies.

**Cost of capital.**  ``lcoe`` levels a plant's capital cost over its life at a discount rate (the capital recovery
factor), adds operating and fuel costs, and divides by the energy produced.  Capital-heavy plants (solar, wind,
nuclear) are far more sensitive to the rate than fuel-heavy ones (gas).

**Hydrogen.**  ``hydrogen`` costs a kilogram made by electrolysis from the electricity it uses and the electrolyser's
capital, against one made from natural gas.

    >>> t = Tech("x", cost=2.0, target=1.0, cumulative=10.0, rate=0.2)
    >>> round(t.cost_at(20.0), 3), round(t.parity(), 1)
    (1.6, 86.1)
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Tech:
    name: str
    cost: float          # today's unit cost (e.g. US$ per kW)
    target: float        # the cost at which it competes unaided
    cumulative: float    # cumulative output so far (e.g. GW)
    rate: float          # learning rate: the fall in cost per doubling of cumulative output
    unit: str = "US$/kW"
    scale: float = 1e-3  # converts cost x output into US$ billion (US$/kW x GW = US$ million, so 1e-3)

    def with_(self, **kw) -> "Tech":
        return replace(self, **kw)

    @property
    def b(self) -> float:
        return -math.log2(1 - self.rate) if self.rate > 0 else 0.0

    def cost_at(self, q: float) -> float:
        return self.cost * (q / self.cumulative) ** (-self.b)

    def parity(self) -> float:
        """Cumulative output at which cost reaches the target (infinite if it never learns, today's if already there)."""
        if self.cost <= self.target:
            return self.cumulative
        if self.b == 0:
            return math.inf
        return self.cumulative * (self.cost / self.target) ** (1 / self.b)

    def _area(self, q1: float) -> float:
        """Integral of (c(q) - target) from today's output to q1 (q1 not beyond parity), in US$ billion."""
        q0, b = self.cumulative, self.b
        if q1 <= q0:
            return 0.0
        if abs(b - 1) < 1e-12:
            integral = self.cost * q0 * math.log(q1 / q0)
        else:
            integral = self.cost * q0 ** b * (q1 ** (1 - b) - q0 ** (1 - b)) / (1 - b)
        return (integral - self.target * (q1 - q0)) * self.scale

    def buydown(self) -> float:
        """The subsidy (US$ billion) that carries the technology from today to parity."""
        q = self.parity()
        return math.inf if math.isinf(q) else self._area(q)

    def spend(self, budget: float) -> dict:
        """Spend ``budget`` (US$ billion) paying the gap between cost and target on extra output.  Returns the output
        bought, the cost reached, whether parity was reached and any money left over."""
        need = self.buydown()
        if budget >= need:
            q = self.parity()
            return {"name": self.name, "output": q - self.cumulative, "cost": min(self.cost, self.target), "parity": True,
                    "left": budget - need, "spent": need, "share": 1.0}
        lo, hi = self.cumulative, self.cumulative * 2.0
        while self._area(hi) < budget:
            hi *= 2.0
            if hi > 1e15:
                break
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if self._area(mid) < budget:
                lo = mid
            else:
                hi = mid
        q = 0.5 * (lo + hi)
        gap0 = self.cost - self.target
        return {"name": self.name, "output": q - self.cumulative, "cost": self.cost_at(q), "parity": False, "left": 0.0,
                "spent": budget, "share": (self.cost - self.cost_at(q)) / gap0 if gap0 > 0 else 1.0}


def split(techs, budgets) -> list:
    """Spend each technology's budget (US$ billion) and report each one's outcome."""
    return [t.spend(b) for t, b in zip(techs, budgets)]


def learning_rate(xs, ys) -> tuple:
    """Fit log(cost) = a - b log2(cumulative) by least squares; return (learning rate, b, R^2)."""
    lx = [math.log2(x) for x in xs]
    ly = [math.log(y) for y in ys]
    n = len(lx)
    mx, my = sum(lx) / n, sum(ly) / n
    sxx = sum((x - mx) ** 2 for x in lx)
    sxy = sum((x - mx) * (y - my) for x, y in zip(lx, ly))
    slope = sxy / sxx
    resid = [y - (my + slope * (x - mx)) for x, y in zip(lx, ly)]
    sst = sum((y - my) ** 2 for y in ly)
    r2 = 1 - sum(e * e for e in resid) / sst if sst else 1.0
    return 1 - math.exp(slope), -slope / math.log(2), r2


def crf(rate: float, years: int) -> float:
    """Capital recovery factor: the level annual payment per dollar of capital at ``rate`` over ``years``."""
    if rate == 0:
        return 1 / years
    return rate / (1 - (1 + rate) ** -years)


def lcoe(capex: float, fixed_om: float, cf: float, years: int, rate: float, fuel: float = 0.0) -> dict:
    """Levelized cost of electricity in US$ per MWh: capital (US$/kW) recovered at ``rate`` over ``years``, fixed
    operating cost (US$/kW a year), capacity factor ``cf`` and fuel and variable cost (US$/MWh)."""
    mwh = 8.76 * cf                      # MWh a year per kW
    cap = capex * crf(rate, years) / mwh
    om = fixed_om / mwh
    return {"capital": cap, "om": om, "fuel": fuel, "total": cap + om + fuel, "capital_share": cap / (cap + om + fuel)}


def hydrogen(power: float, kwh_per_kg: float = 52.0, capex: float = 2000.0, utilization: float = 0.5, rate: float = 0.08,
             years: int = 20, om_share: float = 0.03) -> dict:
    """Cost of a kilogram of hydrogen by electrolysis: electricity at ``power`` US$/MWh times ``kwh_per_kg``, plus the
    electrolyser's capital (US$ per kW of input) and upkeep spread over the kilograms it makes at ``utilization``."""
    elec = power * kwh_per_kg / 1000
    kg_per_kw_year = 8760 * utilization / kwh_per_kg
    cap = capex * (crf(rate, years) + om_share) / kg_per_kw_year
    return {"electricity": elec, "capital": cap, "total": elec + cap}
